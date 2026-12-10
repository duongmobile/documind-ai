"""Chat with local history, per-turn retrieval, and explicit external sharing consent."""
import streamlit as st

from config import Settings
from core.rag_pipeline import RAGPipeline
from core.types import DocuMindError
from services.history import History
from ui.components import document_filter, show_source


def render(chat: RAGPipeline, history: History, documents: list[dict], settings: Settings) -> None:
    st.header("Trợ lý tài liệu")
    st.caption("Lịch sử lưu trên máy này. Mỗi câu hỏi lấy bằng chứng mới; các lượt trước không được gửi làm ngữ cảnh.")
    conversations = history.conversations()
    labels = ["Cuộc trò chuyện mới", *[f"{title} · {key[:8]}" for key, title in conversations.items()]]
    ids = [None, *conversations]
    active = st.session_state.get("active_conversation")
    index = ids.index(active) if active in ids else 0
    selected_label = st.selectbox("Lịch sử cuộc trò chuyện", labels, index=index)
    selected = ids[labels.index(selected_label)]
    st.session_state.active_conversation = selected
    for message in history.messages(selected):
        with st.chat_message(message.role):
            st.text(message.text)
            for citation in message.citations:
                show_source(citation)
            if message.has_missing_sources:
                st.caption("Một hoặc nhiều nguồn không còn trong thư viện.")
    if not any(doc["processing_status"] == "processed" for doc in documents):
        st.info("Hãy lập chỉ mục ít nhất một tài liệu trước khi đặt câu hỏi.")
        return
    scope = document_filter(documents, "chat_documents")
    if not settings.openai_api_key:
        st.info("Chưa cấu hình OPENAI_API_KEY. Bạn vẫn có thể tìm kiếm cục bộ.")
        return
    if not settings.openai_enabled:
        st.info("Chat OpenAI đang tắt. Xem OPENAI_ENABLED trong .env.example.")
        return
    consent = st.checkbox(
        "Cho phép gửi câu hỏi và các đoạn trích liên quan tới OpenAI (API có thể tính phí).",
        help="Một đoạn trích có thể chứa toàn bộ nội dung của tài liệu rất ngắn.", key="chat_consent",
    )
    prompt = st.chat_input("Hỏi bằng tiếng Việt hoặc tiếng Anh", key="chat_prompt", max_chars=2000,
                           disabled=not consent)
    if not (consent and prompt and prompt.strip()):
        return
    prompt = prompt.strip()
    with st.chat_message("user"):
        st.text(prompt)
    try:
        conversation = history.add_question(selected, prompt)
        st.session_state.active_conversation = conversation
        with st.chat_message("assistant"):
            with st.spinner("Đang truy xuất bằng chứng và soạn câu trả lời…"):
                result = chat.ask(prompt, scope)
            st.text(result.answer)
            for citation in result.citations:
                show_source(citation)
        history.add_answer(conversation, result)
    except DocuMindError as error:
        st.error(str(error))
    except Exception:
        st.error("Không thể hoàn tất yêu cầu. Kiểm tra cấu hình và dịch vụ.")
