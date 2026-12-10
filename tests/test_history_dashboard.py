from core.types import Chunk, DocumentMetadata, RAGAnswer, Citation
from database.db import Database
from services.dashboard import get_overview
from services.history import History


def seeded_db(tmp_path):
    db = Database(tmp_path / "documind.sqlite3")
    db.initialize()
    document = DocumentMetadata("doc", "report.txt", "hash", "txt", "2026-12-08T00:00:00+00:00", None, 10)
    db.claim_document(document)
    chunk = Chunk("chunk", "doc", "report.txt", 0, 1, "Bằng chứng.", "chunk")
    db.complete_index("doc", 1, [chunk])
    return db, chunk


def test_history_persists_citations_and_marks_deleted_sources(tmp_path):
    db, chunk = seeded_db(tmp_path)
    history = History(db)
    conversation = history.add_question(None, "Câu hỏi")
    answer = RAGAnswer("Trả lời", [Citation(chunk.id, chunk.document_id, chunk.document_name, chunk.page_number, chunk.content)])
    history.add_answer(conversation, answer)
    messages = history.messages(conversation)
    assert [message.role for message in messages] == ["user", "assistant"]
    assert messages[1].citations[0].chunk_id == "chunk"
    db.delete_document_metadata("doc")
    deleted_messages = history.messages(conversation)
    assert deleted_messages[1].has_missing_sources and not deleted_messages[1].citations


def test_dashboard_uses_persisted_counts(tmp_path):
    db, _ = seeded_db(tmp_path)
    history = History(db)
    history.add_question(None, "Một câu hỏi")
    overview = get_overview(db)
    assert (overview.documents, overview.processed, overview.pages, overview.questions) == (1, 1, 1, 1)
    assert overview.recent[0]["filename"] == "report.txt"
