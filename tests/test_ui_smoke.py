from pathlib import Path

import pytest


@pytest.mark.filterwarnings("ignore::UserWarning")
def test_all_streamlit_views_start_without_provider_or_model(monkeypatch, tmp_path):
    testing = pytest.importorskip("streamlit.testing.v1")
    monkeypatch.setenv("OPENAI_API_KEY", "")
    monkeypatch.setenv("OPENAI_ENABLED", "false")
    monkeypatch.setenv("EMBEDDING_ALLOW_DOWNLOAD", "false")
    monkeypatch.setenv("SQLITE_DB_PATH", str(tmp_path / "app.sqlite3"))
    monkeypatch.setenv("VECTOR_DB_PATH", str(tmp_path / "vectors"))
    monkeypatch.setenv("UPLOAD_PATH", str(tmp_path / "uploads"))
    monkeypatch.setenv("EMBEDDING_CACHE_PATH", str(tmp_path / "cache"))
    app_test = testing.AppTest.from_file(str(Path(__file__).parents[1] / "app.py"))
    app_test.run(timeout=30)
    assert not app_test.exception
    assert app_test.title and app_test.title[0].value == "DocuMind AI"
    assert any("Chưa có tài liệu" in item.value for item in app_test.info)
    assert [metric.label for metric in app_test.metric] == ["Tài liệu", "Đã xử lý", "Trang đã xử lý", "Câu hỏi"]
    for view in ("Tài liệu", "Trợ lý", "Tìm kiếm", "Đánh giá", "Tổng quan"):
        app_test.sidebar.radio[0].set_value(view).run(timeout=30)
        assert not app_test.exception, f"View {view}: {[error.message for error in app_test.exception]}"
        if view == "Đánh giá":
            assert any("No measured evaluation results available." in item.value for item in app_test.info)
