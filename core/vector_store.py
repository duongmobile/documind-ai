"""Persistent Chroma adapter; SQLite owns all citation metadata and text."""
from dataclasses import dataclass
from math import isfinite
from pathlib import Path
from threading import Lock
from typing import Protocol

from .embedding_service import EmbeddingProfile
from .types import Chunk, DocuMindError


@dataclass(frozen=True)
class VectorHit:
    vector_id: str
    distance: float


class VectorStore(Protocol):
    def upsert(self, chunks: list[Chunk], vectors: list[list[float]]) -> None: ...
    def query(self, vector: list[float], top_k: int, document_ids: list[str]) -> list[VectorHit]: ...
    def delete_document(self, document_id: str) -> None: ...


class ChromaVectorStore:
    def __init__(self, path: Path, profile: EmbeddingProfile, collection_name: str = "documind_chunks"):
        self.path = path
        self.profile = profile
        self.collection_name = collection_name
        self._collection = None
        self._client = None
        self._lock = Lock()

    def _get(self):
        with self._lock:
            if self._collection is None:
                import chromadb
                from chromadb.config import Settings
                from chromadb.errors import NotFoundError

                client = chromadb.PersistentClient(str(self.path), settings=Settings(anonymized_telemetry=False))
                self._client = client
                expected = self.profile.metadata()
                try:
                    collection = client.get_collection(self.collection_name, embedding_function=None)
                except NotFoundError:
                    collection = client.create_collection(
                        self.collection_name, embedding_function=None,
                        configuration={"hnsw": {"space": "cosine"}}, metadata=expected,
                    )
                if collection.metadata != expected:
                    raise DocuMindError("Model, phiên bản hoặc thiết lập embedding không khớp kho vector; cần lập chỉ mục lại.")
                self._collection = collection
            return self._collection

    def _validate(self, vector: list[float]) -> None:
        if len(vector) != self.profile.dimension or not all(isfinite(x) for x in vector) or not any(vector):
            raise DocuMindError("Vector embedding không hợp lệ hoặc sai kích thước.")

    def upsert(self, chunks: list[Chunk], vectors: list[list[float]]) -> None:
        if len(chunks) != len(vectors):
            raise DocuMindError("Số vector không khớp số đoạn.")
        for vector in vectors:
            self._validate(vector)
        if not chunks:
            return
        collection = self._get()
        for start in range(0, len(chunks), 128):
            batch = chunks[start:start + 128]
            ids = [chunk.vector_id for chunk in batch]
            collection.upsert(ids=ids, embeddings=vectors[start:start + 128],
                              metadatas=[{"document_id": chunk.document_id} for chunk in batch])
            if set(collection.get(ids=ids, include=[])["ids"]) != set(ids):
                raise DocuMindError("Không tìm thấy toàn bộ vector sau khi ghi.")

    def query(self, vector: list[float], top_k: int, document_ids: list[str]) -> list[VectorHit]:
        if not document_ids:
            return []
        self._validate(vector)
        result = self._get().query(query_embeddings=[vector], n_results=top_k,
                                  where={"document_id": {"$in": document_ids}}, include=["distances"])
        ids, distances = result["ids"][0], result["distances"][0]
        return [VectorHit(key, distance) for key, distance in zip(ids, distances, strict=True)]

    def delete_document(self, document_id: str) -> None:
        self._get().delete(where={"document_id": document_id})

    def close(self) -> None:
        """Release the persistent Chroma client and its SQLite/file handles."""
        with self._lock:
            client, self._client = self._client, None
            self._collection = None
            if client is not None:
                client.close()
