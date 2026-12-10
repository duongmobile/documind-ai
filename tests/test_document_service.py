import pytest

from core.types import DocuMindError
from database.db import Database
from services.document_service import DocumentService


class Embed:
    def embed_documents(self, texts):
        return [[1., 0.] for _ in texts]


class Vectors:
    def __init__(self):
        self.items = []
        self.fail = False

    def upsert(self, chunks, vectors):
        self.items.extend(chunks)
        if self.fail:
            raise RuntimeError("simulated partial insertion")

    def delete_document(self, doc):
        self.items = [x for x in self.items if x.document_id != doc]


def test_partial_failure_cleanup_then_retry_and_duplicates(tmp_path):
    db = Database(tmp_path / "db.sqlite3")
    db.initialize()
    vectors = Vectors()
    upload_path = tmp_path / "uploads"
    service = DocumentService(db, Embed(), vectors, upload_path)
    data = "Xin chào thế giới.".encode()
    vectors.fail = True
    with pytest.raises(DocuMindError):
        service.ingest("viet.txt", data)
    assert not vectors.items and not db.processed_ids()
    assert db.list_documents()[0]["processing_status"] == "failed"
    vectors.fail = False
    doc = service.ingest(r"..\..\Tài liệu.txt", data)
    assert len(vectors.items) == 1 and service.ingest("duplicate.txt", data) == doc
    assert db.list_documents()[0]["processing_status"] == "processed"
    assert db.list_documents()[0]["filename"] == "Tài liệu.txt"
    assert (upload_path / f"{doc}.txt").read_bytes() == data
    assert len(db.list_documents()) == 1
