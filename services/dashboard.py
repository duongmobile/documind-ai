"""Read persisted counters and activity without exposing SQL to the UI."""
from dataclasses import dataclass

from database.db import Database


@dataclass(frozen=True)
class Overview:
    documents: int
    processed: int
    pages: int
    questions: int
    recent: list[dict]


def get_overview(db: Database) -> Overview:
    with db.connect() as connection:
        documents, processed, pages = connection.execute(
            """SELECT COUNT(*), COUNT(CASE WHEN processing_status='processed' THEN 1 END),
               COALESCE(SUM(CASE WHEN processing_status='processed' THEN page_count END), 0) FROM documents""",
        ).fetchone()
        questions = connection.execute("SELECT COUNT(*) FROM messages WHERE role='user'").fetchone()[0]
        recent = [dict(row) for row in connection.execute(
            "SELECT filename, upload_timestamp, processing_status FROM documents ORDER BY upload_timestamp DESC LIMIT 8"
        )]
    return Overview(documents, processed, pages, questions, recent)
