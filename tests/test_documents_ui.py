from core.types import Chunk, DocumentMetadata
from database.db import Database
from ui.documents import delete_document


class Vectors:
    def __init__(self):
        self.deleted = []

    def delete_document(self, document_id):
        self.deleted.append(document_id)


def test_delete_document_removes_vector_file_and_sqlite_row(tmp_path):
    db = Database(tmp_path / "db.sqlite3")
    db.initialize()
    document = DocumentMetadata("doc", "report.txt", "hash", "txt", "time", 1, 4)
    db.claim_document(document)
    db.complete_index("doc", 1, [Chunk("chunk", "doc", "report.txt", 0, 1, "text", "chunk")])
    upload_path = tmp_path / "uploads"
    upload_path.mkdir()
    original = upload_path / "doc.txt"
    original.write_bytes(b"text")
    vectors = Vectors()
    delete_document(db, vectors, upload_path, db.list_documents()[0])
    assert vectors.deleted == ["doc"]
    assert not original.exists() and db.list_documents() == []
from core.types import Chunk, DocumentMetadata, DocuMindError
from database.db import Database
from ui.documents import delete_document
import pytest


class BrokenVectors:
    def delete_document(self, document_id):
        raise RuntimeError("store unavailable")


def test_vector_delete_failure_preserves_original_and_metadata(tmp_path):
    db = Database(tmp_path / "db.sqlite3")
    db.initialize()
    document = DocumentMetadata("doc", "report.txt", "hash", "txt", "time", 1, 4)
    db.claim_document(document)
    db.complete_index("doc", 1, [Chunk("chunk", "doc", "report.txt", 0, 1, "text", "chunk")])
    uploads = tmp_path / "uploads"
    uploads.mkdir()
    original = uploads / "doc.txt"
    original.write_bytes(b"text")
    with pytest.raises(RuntimeError):
        delete_document(db, BrokenVectors(), uploads, db.list_documents()[0])
    assert original.read_bytes() == b"text"
    assert db.list_documents()[0]["id"] == "doc"
