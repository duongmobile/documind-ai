"""Project-local configuration. External requests and model downloads are opt-in."""
import os
from dataclasses import dataclass, field
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
DEFAULT_EMBEDDING_REVISION = "d128750597153bb5987e10b1c3493a34e5a4502a"


def _optional_float(name: str) -> float | None:
    value = os.getenv(name, "").strip()
    return float(value) if value else None


def _path(name: str, default: str) -> Path:
    path = Path(os.getenv(name, default))
    return path if path.is_absolute() else ROOT_DIR / path


@dataclass(frozen=True)
class Settings:
    openai_api_key: str = field(default="", repr=False)
    openai_enabled: bool = False
    openai_model: str = "gpt-4o-mini"
    embedding_model: str = "intfloat/multilingual-e5-base"
    embedding_revision: str = DEFAULT_EMBEDDING_REVISION
    embedding_dimension: int = 768
    embedding_cache_path: Path = ROOT_DIR / "data/model_cache"
    embedding_allow_download: bool = False
    chunk_size: int = 800
    chunk_overlap: int = 120
    min_chunk_length: int = 1
    top_k: int = 5
    min_retrieval_score: float | None = None
    max_file_size_mb: int = 25
    max_context_chars: int = 12_000
    upload_path: Path = ROOT_DIR / "data/uploads"
    vector_db_path: Path = ROOT_DIR / "data/vector_db"
    sqlite_db_path: Path = ROOT_DIR / "data/documind.sqlite3"

    def __post_init__(self) -> None:
        if not 0 <= self.chunk_overlap < self.chunk_size or not 1 <= self.min_chunk_length <= self.chunk_size:
            raise ValueError("Cấu hình kích thước đoạn không hợp lệ.")
        if not 1 <= self.top_k <= 100 or min(self.max_file_size_mb, self.embedding_dimension) < 1:
            raise ValueError("TOP_K, dung lượng tệp hoặc kích thước vector không hợp lệ.")
        if self.min_retrieval_score is not None and not 0.0 <= self.min_retrieval_score <= 1.0:
            raise ValueError("MIN_RETRIEVAL_SCORE must be between 0 and 1.")
        if self.max_context_chars < 2:
            raise ValueError("MAX_CONTEXT_CHARS phải từ 2 trở lên.")

    @classmethod
    def from_env(cls) -> "Settings":
        from dotenv import load_dotenv
        load_dotenv(ROOT_DIR / ".env", override=False, interpolate=False)
        return cls(
            openai_api_key=os.getenv("OPENAI_API_KEY", "").strip(),
            openai_enabled=os.getenv("OPENAI_ENABLED", "false").lower() == "true",
            openai_model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            embedding_model=os.getenv("EMBEDDING_MODEL", "intfloat/multilingual-e5-base"),
            embedding_revision=os.getenv("EMBEDDING_REVISION", DEFAULT_EMBEDDING_REVISION),
            embedding_dimension=int(os.getenv("EMBEDDING_DIMENSION", "768")),
            embedding_allow_download=os.getenv("EMBEDDING_ALLOW_DOWNLOAD", "false").lower() == "true",
            chunk_size=int(os.getenv("CHUNK_SIZE", "800")),
            chunk_overlap=int(os.getenv("CHUNK_OVERLAP", "120")),
            min_chunk_length=int(os.getenv("MIN_CHUNK_LENGTH", "1")),
            top_k=int(os.getenv("TOP_K", "5")),
            min_retrieval_score=_optional_float("MIN_RETRIEVAL_SCORE"),
            max_file_size_mb=int(os.getenv("MAX_FILE_SIZE_MB", "25")),
            max_context_chars=int(os.getenv("MAX_CONTEXT_CHARS", "12000")),
            upload_path=_path("UPLOAD_PATH", "data/uploads"),
            embedding_cache_path=_path("EMBEDDING_CACHE_PATH", "data/model_cache"),
            vector_db_path=_path("VECTOR_DB_PATH", "data/vector_db"),
            sqlite_db_path=_path("SQLITE_DB_PATH", "data/documind.sqlite3"),
        )
