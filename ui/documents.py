"""Document ingestion, metadata, and confirmed deletion UI."""
import logging
from pathlib import Path

import streamlit as st

from core.document_processor import validate_upload
from core.types import DocuMindError
from core.vector_store import VectorStore
from database.db import Database
from services.document_service import DocumentService

LOG = logging.getLogger(__name__)


def delete_document(db: Database, vectors: VectorStore, upload_path: Path, document: dict) -> None:
    """Delete vectors first and SQLite last, preserving retryable metadata on failure."""
    document_id = document["id"]
    kind = document["file_type"]
    root = upload_path.resolve()
    target = (root / f"{document_id}.{kind}").resolve()
    if target.parent != root or kind not in {"pdf", "txt"}:
        raise DocuMindError("Đường dẫn tệp tài liệu không hợp lệ.")
    vectors.delete_document(document_id)
    target.unlink(missing_ok=True)
    db.delete_document_metadata(document_id)


def render(db: Database, service: DocumentService, vectors: VectorStore, upload_path: Path,
           max_size_mb: int) -> None:
    st.header("Tài liệu")
    files = st.file_uploader(
        "Tải PDF hoặc TXT", type=["pdf", "txt"], accept_multiple_files=True,
        help=f"Tối đa {max_size_mb} MiB mỗi tệp.", key="document_upload",
    )
    if files and st.button("Lập chỉ mục tệp đã chọn", type="primary", key="ingest_selected"):
        progress = st.progress(0.0)
        for index, file in enumerate(files):
            try:
                data = file.getvalue()
                validate_upload(file.name, data, max_size_mb)
                document_id = service.ingest(file.name, data)
                st.success(f"{file.name}: đã sẵn sàng ({document_id[:8]}).")
            except (DocuMindError, ValueError) as error:
                st.error(f"{file.name}: {error}")
            except Exception:
                LOG.exception("document upload failed filename=%s", file.name)
                st.error(f"{file.name}: xử lý thất bại. Kiểm tra cấu hình embedding và nhật ký ứng dụng.")
            progress.progress((index + 1) / len(files))
    st.subheader("Thư viện")
    documents = db.list_documents()
    if not documents:
        st.caption("Chưa có tài liệu.")
        return
    for doc in documents:
        with st.container(border=True):
            left, right = st.columns([5, 1])
            with left:
                st.text(f"{doc['filename']} · {doc['processing_status']}")
                st.caption(f"{doc['file_type'].upper()} · {doc['file_size']:,} byte · {doc['page_count'] or '—'} trang · SHA-256 `{doc['file_hash'][:12]}`")
                if doc.get("error_message"):
                    st.caption(f"Lỗi xử lý: {doc['error_message']}")
            with right:
                if st.button("Xóa", key=f"delete_{doc['id']}", icon=":material/delete:"):
                    st.session_state[f"confirm_delete_{doc['id']}"] = True
                if st.session_state.get(f"confirm_delete_{doc['id']}"):
                    st.warning("Xóa tài liệu này cùng vector và dữ liệu SQLite?")
                    confirm, cancel = st.columns(2)
                    with confirm:
                        if st.button("Xác nhận", key=f"confirm_{doc['id']}"):
                            try:
                                delete_document(db, vectors, upload_path, doc)
                                st.session_state.pop(f"confirm_delete_{doc['id']}", None)
                                st.rerun()
                            except Exception:
                                LOG.exception("document deletion failed id=%s", doc["id"])
                                st.error("Chưa xóa được tài liệu. Thử lại sau khi kiểm tra trạng thái kho vector.")
                    with cancel:
                        if st.button("Hủy", key=f"cancel_{doc['id']}"):
                            st.session_state.pop(f"confirm_delete_{doc['id']}", None)
                            st.rerun()
