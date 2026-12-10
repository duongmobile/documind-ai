"""DocuMind AI local Streamlit application."""
import logging

import streamlit as st

from config import Settings
from services.chat_service import create_services
from services.dashboard import get_overview
from services.history import History
from ui import chat, dashboard, documents, evaluation, search


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
    handlers=[logging.StreamHandler()],
)
st.set_page_config(page_title="DocuMind AI", page_icon=":material/description:", layout="wide")


@st.cache_resource(show_spinner=False)
def get_services(settings: Settings):
    return create_services(settings)


def main() -> None:
    try:
        settings = Settings.from_env()
        services = get_services(settings)
    except Exception:
        logging.exception("service initialization failed")
        st.error("Không khởi tạo được dịch vụ cục bộ. Kiểm tra cấu hình, dependencies và nhật ký.")
        st.stop()

    st.title("DocuMind AI")
    if not settings.openai_api_key:
        st.sidebar.warning("Chưa cấu hình OPENAI_API_KEY. Tìm kiếm vẫn hoạt động; chat cần API key.")
    elif not settings.openai_enabled:
        st.sidebar.info("OpenAI đang tắt. Bật OPENAI_ENABLED=true trong .env chỉ sau khi đồng ý gửi dữ liệu và chi phí API.")
    if not settings.embedding_allow_download:
        st.sidebar.caption("Tải model embedding tự động đang tắt.")

    view = st.sidebar.radio(
        "Điều hướng", ["Tổng quan", "Tài liệu", "Trợ lý", "Tìm kiếm", "Đánh giá"],
        label_visibility="collapsed", key="navigation",
    )
    if view == "Tổng quan":
        dashboard.render(get_overview(services.database))
    elif view == "Tài liệu":
        documents.render(services.database, services.documents, services.documents.vector_store,
                         settings.upload_path, settings.max_file_size_mb)
    elif view == "Trợ lý":
        chat.render(services.chat, History(services.database), services.database.list_documents(), settings)
    elif view == "Tìm kiếm":
        search.render(services.search, services.database.list_documents(), settings.top_k)
    else:
        evaluation.render(services.database)


if __name__ == "__main__":
    main()
