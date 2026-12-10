"""Dashboard: persisted document and chat metrics."""
import streamlit as st

from services.dashboard import Overview


def render(stats: Overview) -> None:
    st.header("Tổng quan")
    for col, label, value in zip(st.columns(4), ("Tài liệu", "Đã xử lý", "Trang đã xử lý", "Câu hỏi"),
                                 (stats.documents, stats.processed, stats.pages, stats.questions), strict=True):
        col.metric(label, value)
    st.subheader("Tài liệu tải gần đây")
    if not stats.recent:
        st.info("Chưa có tài liệu. Mở Thư viện để tải PDF hoặc TXT.")
    for doc in stats.recent:
        st.text(f"{doc['filename']} · {doc['processing_status']} · {doc['upload_timestamp'][:16].replace('T', ' ')} UTC")
