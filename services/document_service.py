"""Idempotent ingestion; incomplete documents remain invisible to retrieval."""
import hashlib
import logging
import uuid
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile

from core.chunker import chunk_pages
from core.document_processor import extract_document, sanitize_filename, validate_upload
from core.embedding_service import Embedder
from core.types import DocuMindError, DocumentMetadata, ExtractionError
from core.vector_store import VectorStore
from database.db import Database

LOG = logging.getLogger(__name__)


class DocumentService:
    def __init__(self, db: Database, embedder: Embedder, vector_store: VectorStore,
                 upload_path: Path, *, max_size_mb: int = 25,
                 chunk_size: int = 800, overlap: int = 120, min_length: int = 1):
        self.db = db
        self.embedder = embedder
        self.vector_store = vector_store
        self.upload_path = upload_path
        self.max_size_mb = max_size_mb
        self.chunk_size = chunk_size
        self.overlap = overlap
        self.min_length = min_length

    def ingest(self, filename: str, data: bytes) -> str:
        kind = validate_upload(filename, data, self.max_size_mb)
        safe_name = sanitize_filename(filename)
        digest = hashlib.sha256(data).hexdigest()
        doc = DocumentMetadata(str(uuid.uuid5(uuid.NAMESPACE_URL, "documind:" + digest)), safe_name,
                               digest, kind, datetime.now(timezone.utc).isoformat(), None, len(data))
        doc_id, claimed = self.db.claim_document(doc)
        if not claimed:
            return doc_id
        try:
            pages, _ = extract_document(safe_name, data, self.max_size_mb)
            chunks = chunk_pages(pages, doc_id, safe_name, self.chunk_size, self.overlap, self.min_length)
            if not chunks:
                raise ExtractionError("Không có đoạn văn bản đủ dài để lập chỉ mục.")
            # Remove leftovers from a previous attempt, before upserting stable IDs.
            self.vector_store.delete_document(doc_id)
            for start in range(0, len(chunks), 64):
                batch = chunks[start:start + 64]
                self.vector_store.upsert(batch, self.embedder.embed_documents([c.content for c in batch]))
            self._store_original(uuid.UUID(doc_id), kind, data)
            self.db.complete_index(doc_id, len(pages), chunks)
            LOG.info("ingestion document_id=%s status=processed chunks=%d", doc_id, len(chunks))
            return doc_id
        except Exception as error:
            # Keep the claim while compensating so a retry cannot lose its new vectors.
            try:
                self.vector_store.delete_document(doc_id)
            except Exception:
                LOG.warning("ingestion document_id=%s vector_cleanup=incomplete", doc_id)
            self.db.mark_failed(doc_id, type(error).__name__)
            LOG.warning("ingestion document_id=%s status=failed error=%s", doc_id, type(error).__name__)
            if isinstance(error, DocuMindError):
                raise
            raise DocuMindError("Không thể lập chỉ mục tài liệu; có thể tải lại để thử lại.") from None

    def _store_original(self, doc_id: uuid.UUID, kind: str, data: bytes) -> None:
        self.upload_path.mkdir(parents=True, exist_ok=True)
        target = self.upload_path / f"{doc_id}.{kind}"
        tmp_path: Path | None = None
        try:
            with NamedTemporaryFile(dir=self.upload_path, prefix=".ingest-", delete=False) as handle:
                tmp_path = Path(handle.name)
                handle.write(data)
            tmp_path.replace(target)
        finally:
            if tmp_path is not None:
                tmp_path.unlink(missing_ok=True)
