"""Local conversation history; store source IDs, not copied passages."""
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from uuid import uuid4

from core.types import Citation, RAGAnswer
from database.db import Database


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


@dataclass(frozen=True)
class Message:
    role: str
    text: str
    citations: tuple[Citation, ...]
    has_missing_sources: bool


class History:
    def __init__(self, db: Database):
        self.db = db

    def conversations(self) -> dict[str, str]:
        with self.db.connect() as connection:
            rows = connection.execute("SELECT id, title FROM conversations ORDER BY created_at DESC")
            return {row["id"]: row["title"] for row in rows}

    def add_question(self, conversation: str | None, question: str) -> str:
        with self.db.connect() as connection:
            if conversation is None:
                conversation = str(uuid4())
                connection.execute("INSERT INTO conversations VALUES (?, ?, ?)",
                                   (conversation, question[:70], now()))
            connection.execute(
                "INSERT INTO messages VALUES (?, ?, 'user', ?, ?, '[]')",
                (str(uuid4()), conversation, question, now()),
            )
        return conversation

    def add_answer(self, conversation: str, result: RAGAnswer) -> None:
        with self.db.connect() as connection:
            connection.execute(
                "INSERT INTO messages VALUES (?, ?, 'assistant', ?, ?, ?)",
                (str(uuid4()), conversation, result.answer, now(),
                 json.dumps([source.chunk_id for source in result.citations], ensure_ascii=False)),
            )

    def messages(self, conversation: str | None) -> list[Message]:
        if conversation is None:
            return []
        with self.db.connect() as connection:
            rows = connection.execute(
                "SELECT role, content, source_metadata FROM messages WHERE conversation_id=? ORDER BY rowid",
                (conversation,),
            ).fetchall()
            refs: list[list[str]] = []
            for row in rows:
                try:
                    raw = json.loads(row["source_metadata"])
                except (ValueError, TypeError):
                    raw = []
                refs.append([key for key in raw if isinstance(key, str)] if isinstance(raw, list) else [])
            ids = {key for group in refs for key in group}
            sources: dict[str, Citation] = {}
            for key in ids:
                row = connection.execute(
                    """SELECT c.id, c.document_id, d.filename, c.page_number, c.content FROM chunks c
                       JOIN documents d ON c.document_id=d.id WHERE c.id=? AND d.processing_status='processed'""",
                    (key,),
                ).fetchone()
                if row:
                    sources[key] = Citation(*row)
        return [Message(row["role"], row["content"], tuple(sources[key] for key in keys if key in sources),
                        any(key not in sources for key in keys))
                for row, keys in zip(rows, refs, strict=True)]
