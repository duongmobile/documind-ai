import pytest

from config import Settings


def test_environment_settings_are_parsed_and_key_is_not_repr(monkeypatch, tmp_path):
    monkeypatch.setenv("OPENAI_API_KEY", "private-test-key")
    monkeypatch.setenv("OPENAI_ENABLED", "true")
    monkeypatch.setenv("TOP_K", "7")
    monkeypatch.setenv("MIN_RETRIEVAL_SCORE", "0.72")
    monkeypatch.setenv("UPLOAD_PATH", str(tmp_path / "uploads"))
    settings = Settings.from_env()
    assert settings.openai_api_key == "private-test-key" and settings.openai_enabled
    assert settings.top_k == 7 and settings.upload_path == tmp_path / "uploads"
    assert settings.min_retrieval_score == .72
    assert "private-test-key" not in repr(settings)


def test_invalid_retrieval_configuration_is_rejected():
    with pytest.raises(ValueError):
        Settings(top_k=0)
    with pytest.raises(ValueError):
        Settings(chunk_size=10, chunk_overlap=10)
    with pytest.raises(ValueError):
        Settings(min_retrieval_score=1.1)
