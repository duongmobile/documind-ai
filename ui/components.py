"""Shared evidence rendering; never interpret model or document text as HTML/Markdown."""
import streamlit as st

from core.types import Citation


def document_filter(documents: list[dict], key: str) -> list[str] | None:
    labels = {doc["id"]: f"{doc['filename']} · {doc['id'][:8]}" for doc in documents
              if doc["processing_status"] == "processed"}
    selected = st.multiselect("Giới hạn theo tài liệu", list(labels), format_func=labels.__getitem__,
                              help="Để trống để tìm trong tất cả tài liệu đã xử lý.", key=key)
    return selected or None


def show_source(source: Citation, *, expanded: bool = False) -> None:
    page = f"Trang {source.page_number}" if source.page_number is not None else "Không có số trang"
    # Keep the user-controlled name out of the Markdown-enabled expander title.
    with st.expander(f"{page} · {source.chunk_id[:8]}", expanded=expanded):
        st.text(source.document_name)
        st.caption(f"ID đoạn: `{source.chunk_id}`")
        st.text(source.passage)
