"""SQLite source of truth for document status, passages, and persisted relationships."""
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from core.types import Chunk, DocumentMetadata, DocuMindError


class Database:
    def __init__(self, path: Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    @contextmanager
    def connect(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(self.path, timeout=15)
        try:
            connection.row_factory = sqlite3.Row
            connection.execute("PRAGMA foreign_keys=ON")
            with connection:
                yield connection
        finally:
            connection.close()

    def initialize(self) -> None:
        schema = Path(__file__).with_name("schema.sql").read_text(encoding="utf-8-sig")
        with self.connect() as connection:
            connection.executescript(schema)

    def claim_document(self, document: DocumentMetadata) -> tuple[str, bool]:
        with self.connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute("SELECT id, processing_status FROM documents WHERE file_hash=?",
                                     (document.file_hash,)).fetchone()
            if row is None:
                connection.execute(
                    """INSERT INTO documents(id,filename,file_hash,file_type,upload_timestamp,page_count,
                        file_size,processing_status) VALUES(?,?,?,?,?,NULL,?,'processing')""",
                    (document.document_id, document.filename, document.file_hash,
                     document.file_type, document.upload_timestamp, document.file_size),
                )
                return document.document_id, True
            if row["processing_status"] == "processed":
                return row["id"], False
            if row["processing_status"] == "processing":
                raise DocuMindError("Tài liệu đang được xử lý hoặc một lần xử lý trước đã bị gián đoạn.")
            connection.execute("UPDATE documents SET filename=?, processing_status='processing', error_message=NULL WHERE id=?",
                               (document.filename, row["id"]))
            return row["id"], True

    def complete_index(self, document_id: str, page_count: int, chunks: list[Chunk]) -> None:
        with self.connect() as connection:
            connection.execute("DELETE FROM chunks WHERE document_id=?", (document_id,))
            connection.executemany(
                "INSERT INTO chunks(id,document_id,chunk_index,page_number,content,vector_id) VALUES(?,?,?,?,?,?)",
                [(c.id, c.document_id, c.chunk_index, c.page_number, c.content, c.vector_id) for c in chunks],
            )
            updated = connection.execute(
                "UPDATE documents SET page_count=?, processing_status='processed' WHERE id=? AND processing_status='processing'",
                (page_count, document_id),
            )
            if updated.rowcount != 1:
                raise DocuMindError("Trạng thái tài liệu thay đổi trước khi hoàn tất lập chỉ mục.")

    def mark_failed(self, document_id: str, error_code: str) -> None:
        with self.connect() as connection:
            connection.execute("UPDATE documents SET processing_status='failed', error_message=? WHERE id=? AND processing_status='processing'",
                               (error_code, document_id))

    def mark_interrupted(self, document_id: str) -> None:
        """Maintenance only: call after verifying no ingestion process is active."""
        self.mark_failed(document_id, "InterruptedIndexing")

    def list_documents(self) -> list[dict]:
        with self.connect() as connection:
            return [dict(row) for row in connection.execute("SELECT * FROM documents ORDER BY upload_timestamp DESC")]

    def processed_ids(self) -> list[str]:
        with self.connect() as connection:
            return [row[0] for row in connection.execute("SELECT id FROM documents WHERE processing_status='processed'")]

    def indexed_chunks(self, vector_ids: list[str]) -> dict[str, Chunk]:
        if not vector_ids:
            return {}
        placeholders = ",".join("?" for _ in vector_ids)
        with self.connect() as connection:
            rows = connection.execute(
                f"""SELECT c.*, d.filename FROM chunks c JOIN documents d ON d.id=c.document_id
                WHERE d.processing_status='processed' AND c.vector_id IN ({placeholders})""", vector_ids,
            )
            return {r["vector_id"]: Chunk(r["id"], r["document_id"], r["filename"], r["chunk_index"],
                                           r["page_number"], r["content"], r["vector_id"]) for r in rows}

    def delete_document_metadata(self, document_id: str) -> None:
        with self.connect() as connection:
            connection.execute("DELETE FROM documents WHERE id=?", (document_id,))
