"""Validate file bytes and extract normalized, one-based page text."""
import re
import unicodedata
from pathlib import PurePosixPath

from .types import ExtractionError, FileValidationError, PageText


def clean_text(text: str) -> str:
    text = unicodedata.normalize("NFC", text).replace("\x00", "")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    return "\n".join(re.sub(r"[\t\f\v ]+", " ", line).strip() for line in text.split("\n")).strip()


def sanitize_filename(filename: str) -> str:
    leaf = PurePosixPath(filename.replace("\\", "/")).name
    stem, _, suffix = leaf.rpartition(".")
    safe = "".join("_" if unicodedata.category(ch).startswith("C") or ch in '<>:"|?*' else ch
                   for ch in unicodedata.normalize("NFC", stem)).strip(" .")
    return f"{safe[:240] or 'document'}.{suffix.lower()}"


def validate_upload(filename: str, data: bytes, max_size_mb: int = 25) -> str:
    kind = sanitize_filename(filename).rpartition(".")[2]
    if kind not in {"pdf", "txt"}:
        raise FileValidationError("Chỉ chấp nhận tệp PDF hoặc TXT.")
    if not data or len(data) > max_size_mb * 1024 * 1024:
        raise FileValidationError("Tệp rỗng hoặc vượt quá giới hạn dung lượng.")
    if kind == "pdf" and not data.startswith(b"%PDF-"):
        raise FileValidationError("Nội dung không có chữ ký PDF hợp lệ.")
    if kind == "txt":
        try:
            text = data.decode("utf-8-sig")
        except UnicodeDecodeError:
            raise FileValidationError("TXT phải được mã hóa UTF-8.") from None
        if any(ord(ch) < 32 and ch not in "\t\r\n\f\v" for ch in text):
            raise FileValidationError("Nội dung TXT chứa ký tự điều khiển không hợp lệ.")
    return kind


def extract_document(filename: str, data: bytes, max_size_mb: int = 25) -> tuple[list[PageText], dict[str, str]]:
    kind = validate_upload(filename, data, max_size_mb)
    safe_name = sanitize_filename(filename)
    if kind == "txt":
        text = clean_text(data.decode("utf-8-sig"))
        if not text:
            raise ExtractionError("Tệp TXT không có nội dung văn bản.")
        return [PageText(1, text)], {"filename": safe_name}
    try:
        import pymupdf
    except ImportError:
        raise ExtractionError("Cần cài PyMuPDF để trích xuất PDF.") from None
    try:
        with pymupdf.open(stream=data, filetype="pdf") as doc:
            if doc.needs_pass:
                raise ExtractionError("PDF được bảo vệ bằng mật khẩu.")
            if not doc.page_count:
                raise ExtractionError("PDF không có trang.")
            pages = [PageText(i + 1, clean_text(page.get_text("text", sort=True))) for i, page in enumerate(doc)]
            if not any(page.text for page in pages):
                raise ExtractionError("Không tìm thấy lớp văn bản. OCR cho PDF scan chưa được hỗ trợ.")
            metadata = doc.metadata or {}
            return pages, {"filename": safe_name, "title": metadata.get("title", ""),
                           "author": metadata.get("author", "")}
    except ExtractionError:
        raise
    except (RuntimeError, ValueError):
        raise ExtractionError("Không thể đọc PDF; tệp có thể bị hỏng.") from None
