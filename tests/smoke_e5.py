"""Optional offline smoke: python -m tests.smoke_e5 (requires cached weights)."""
from pathlib import Path
from tempfile import TemporaryDirectory

from config import Settings
from core.embedding_service import EmbeddingProfile, SentenceTransformerEmbedder
from core.retrieval import Retriever
from core.vector_store import ChromaVectorStore
from database.db import Database
from services.document_service import DocumentService


def main() -> None:
    settings = Settings()
    with TemporaryDirectory(ignore_cleanup_errors=True) as directory:
        path = Path(directory)
        db = Database(path / "smoke.sqlite3")
        db.initialize()
        profile = EmbeddingProfile(settings.embedding_model, settings.embedding_revision, settings.embedding_dimension)
        embed = SentenceTransformerEmbedder(profile, cache_path=settings.embedding_cache_path)
        store = ChromaVectorStore(path / "vectors", profile)
        ingest = DocumentService(db, embed, store, path / "uploads")
        en = ingest.ingest("returns.txt", b"Customers can return unopened products within 30 days of purchase.")
        vi = ingest.ingest("thu-vien.txt", "Thư viện mở cửa lúc tám giờ sáng từ thứ hai đến thứ sáu.".encode())
        ingest.ingest("weather.txt", b"The average summer temperature is 29 degrees Celsius.")
        retriever = Retriever(db, embed, store)
        for question, expected in [("Tôi có thể trả lại hàng trong bao lâu?", en),
                                   ("When does the library open?", vi)]:
            result = retriever.retrieve(question, 3)
            assert result and result[0].chunk.document_id == expected, "Unexpected top result"
            print(f"Top-1 correct: {result[0].chunk.document_name}, page={result[0].chunk.page_number}")


if __name__ == "__main__":
    main()
