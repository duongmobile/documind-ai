"""CPU-only, lazy E5 adapter. Download requires explicit configuration."""
from dataclasses import asdict, dataclass
from pathlib import Path
from threading import Lock
from typing import Protocol

from .types import ProviderError

DEFAULT_MODEL = "intfloat/multilingual-e5-base"


@dataclass(frozen=True)
class EmbeddingProfile:
    model_name: str
    revision: str
    dimension: int
    query_prefix: str = "query: "
    passage_prefix: str = "passage: "
    normalized: bool = True

    def metadata(self) -> dict[str, str | int | bool]:
        return asdict(self)


class Embedder(Protocol):
    def embed_documents(self, texts: list[str]) -> list[list[float]]: ...
    def embed_query(self, text: str) -> list[float]: ...


class SentenceTransformerEmbedder:
    def __init__(self, profile: EmbeddingProfile, *, allow_download: bool = False, cache_path: Path | None = None):
        self.profile = profile
        self.cache_path = cache_path
        self.allow_download = allow_download
        self._model = None
        self._lock = Lock()

    def _load(self):
        with self._lock:
            if self._model is None:
                try:
                    from sentence_transformers import SentenceTransformer
                    model = SentenceTransformer(
                        self.profile.model_name, revision=self.profile.revision,
                        device="cpu", cache_folder=str(self.cache_path) if self.cache_path else None, local_files_only=not self.allow_download,
                        trust_remote_code=False, model_kwargs={"use_safetensors": True},
                    )
                    if model.get_sentence_embedding_dimension() != self.profile.dimension:
                        raise ProviderError("Kích thước embedding không khớp cấu hình.")
                except ProviderError:
                    raise
                except Exception:
                    raise ProviderError("Không nạp được model embedding. Kiểm tra dependency, bộ nhớ và model trong cache hoặc cho phép tải model.") from None
                self._model = model
            return self._model

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        return self._load().encode(
            [self.profile.passage_prefix + text for text in texts],
            normalize_embeddings=self.profile.normalized, convert_to_numpy=True,
        ).tolist()

    def embed_query(self, text: str) -> list[float]:
        return self._load().encode(
            self.profile.query_prefix + text, normalize_embeddings=self.profile.normalized,
            convert_to_numpy=True,
        ).tolist()
