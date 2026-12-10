import sys
from types import SimpleNamespace

from core.embedding_service import EmbeddingProfile, SentenceTransformerEmbedder


def test_embedding_is_lazy_offline_by_default_and_uses_e5_prefixes(monkeypatch):
    calls = []

    class FakeModel:
        def __init__(self, name, **kwargs):
            calls.append((name, kwargs))

        def get_sentence_embedding_dimension(self):
            return 2

        def encode(self, texts, **kwargs):
            calls.append((texts, kwargs))
            vectors = [[1.0, 0.0] for _ in texts] if isinstance(texts, list) else [1.0, 0.0]
            return SimpleNamespace(tolist=lambda: vectors)

    monkeypatch.setitem(sys.modules, "sentence_transformers", SimpleNamespace(SentenceTransformer=FakeModel))
    model = SentenceTransformerEmbedder(EmbeddingProfile("fixture", "revision", 2))
    assert model.embed_documents([]) == [] and not calls
    assert model.embed_documents(["Tiếng Việt"]) == [[1.0, 0.0]]
    assert model.embed_query("Question") == [1.0, 0.0]
    assert calls[0][1]["local_files_only"] and not calls[0][1]["trust_remote_code"]
    assert calls[0][1]["revision"] == "revision"
    assert calls[1][0] == ["passage: Tiếng Việt"] and calls[2][0] == "query: Question"
    assert calls[1][1]["normalize_embeddings"] and len(calls) == 3
