"""Rank by Chroma cosine distance, then hydrate from trusted SQLite rows."""
import logging
from time import perf_counter
from typing import Protocol

from .embedding_service import Embedder
from .types import Chunk, RetrievedChunk
from .vector_store import VectorStore

LOG = logging.getLogger(__name__)


class ChunkCatalog(Protocol):
    def processed_ids(self) -> list[str]: ...
    def indexed_chunks(self, vector_ids: list[str]) -> dict[str, Chunk]: ...


class Retriever:
    def __init__(self, catalog: ChunkCatalog, embedder: Embedder, vector_store: VectorStore):
        self.catalog = catalog
        self.embedder = embedder
        self.vector_store = vector_store

    def retrieve(self, question: str, top_k: int = 5,
                 document_ids: list[str] | None = None) -> list[RetrievedChunk]:
        if not question.strip() or not 1 <= top_k <= 100:
            return []
        start = perf_counter()
        selected = set(document_ids) if document_ids is not None else None
        allowed = {key for key in self.catalog.processed_ids() if selected is None or key in selected}
        if not allowed:
            return []
        vector = self.embedder.embed_query(question.strip())
        embedded = perf_counter()
        hits = self.vector_store.query(vector, top_k, sorted(allowed))
        chunks = self.catalog.indexed_chunks([hit.vector_id for hit in hits])
        results: list[RetrievedChunk] = []
        seen: set[str] = set()
        for hit in hits:
            chunk = chunks.get(hit.vector_id)
            if chunk is not None and chunk.document_id in allowed and chunk.id not in seen:
                results.append(RetrievedChunk(chunk, 1.0 - hit.distance))
                seen.add(chunk.id)
        LOG.info("retrieval chunks=%d elapsed_ms=%.1f embedding_ms=%.1f",
                 len(results), (perf_counter() - start) * 1000, (embedded - start) * 1000)
        return results
