import sqlite3

import pytest

from core.types import Chunk, DocumentMetadata, DocuMindError
from database.db import Database


def test_database_claim_recovery_and_hydration(tmp_path):
    db = Database(tmp_path / "test.sqlite3")
    db.initialize()
    doc = DocumentMetadata("d", "f.txt", "hash", "txt", "time", None, 4)
    assert db.claim_document(doc) == ("d", True)
    with pytest.raises(DocuMindError):
        db.claim_document(doc)
    db.mark_interrupted("d")
    assert db.claim_document(doc) == ("d", True)
    chunk = Chunk("c", "d", "f.txt", 0, 1, "text", "v")
    db.complete_index("d", 1, [chunk])
    assert db.indexed_chunks(["v"]) == {"v": chunk}
    assert db.claim_document(doc) == ("d", False)
    assert db.list_documents()[0]["page_count"] == 1
    with pytest.raises(sqlite3.IntegrityError):
        with db.connect() as connection:
            connection.execute("INSERT INTO chunks VALUES ('orphan','absent',0,1,'text','new')")
    with db.connect() as connection:
        with pytest.raises(sqlite3.IntegrityError):
            connection.execute("INSERT INTO documents VALUES ('dup','g.txt','hash','txt','time',1,1,'pending',NULL)")
