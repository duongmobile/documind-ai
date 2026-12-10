"""Local semantic search with document scope and source inspection."""
import streamlit as st

from core.retrieval import Retriever
from core.types import Citation, DocuMindError
from ui.components import document_filter, show_source


def render(search: Retriever, documents: list[dict], top_k: int) -> None:
    st.header("Tìm kiếm ngữ nghĩa")
    if not any(doc["processing_status"] == "processed" for doc in documents):
        st.info("Hãy tải và lập chỉ mục tài liệu trước khi tìm kiếm.")
        return
    with st.form("semantic_search"):
        scope = document_filter(documents, "search_documents")
        query = st.text_input("Câu hỏi hoặc nội dung cần tìm", max_chars=2000, key="search_query")
        count = st.number_input("Số kết quả", 1, 100, top_k, key="search_top_k")
        submitted = st.form_submit_button("Tìm kiếm", type="primary")
    if not submitted:
        return
    if not query.strip():
        st.warning("Hãy nhập nội dung cần tìm.")
        return
    with st.spinner("Đang tìm bằng chứng…"):
        try:
            results = search.retrieve(query, int(count), scope)
        except DocuMindError as error:
            st.error(str(error))
            return
        except Exception:
            st.error("Truy xuất thất bại. Kiểm tra model embedding và kho vector.")
            return
    if not results:
        st.info("Không tìm thấy đoạn phù hợp.")
    for result in results:
        chunk = result.chunk
        if result.score is not None:
            st.caption(f"Độ tương đồng cosine: {result.score:.3f}")
        show_source(Citation(chunk.id, chunk.document_id, chunk.document_name, chunk.page_number, chunk.content),
                    expanded=True)
