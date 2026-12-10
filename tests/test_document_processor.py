import pytest
from core.document_processor import extract_document, validate_upload
from core.types import ExtractionError, FileValidationError


def test_txt_vietnamese_unicode_normalization_and_page_metadata():
    decomposed = "Tiếng Việt có dấu.\n  Nội dung   thử nghiệm."
    pages, metadata = extract_document("báo_cáo.txt", decomposed.encode("utf-8"))
    assert pages[0].page_number == 1
    assert pages[0].text == "Tiếng Việt có dấu.\nNội dung thử nghiệm."
    assert metadata["filename"] == "báo_cáo.txt"


def test_reject_bad_extension_non_utf8_and_size_limit():
    with pytest.raises(FileValidationError):
        validate_upload("a.doc", b"x")
    with pytest.raises(FileValidationError):
        validate_upload("a.txt", b"\xff")
    with pytest.raises(FileValidationError):
        validate_upload("a.txt", b"1234", max_size_mb=0)


def test_empty_text_rejected():
    with pytest.raises(ExtractionError):
        extract_document("a.txt", b"  ")


def test_filename_path_is_reduced_to_safe_leaf():
    pages, metadata = extract_document("../../secret.txt", "nội dung".encode())
    assert metadata["filename"] == "secret.txt"
    assert pages[0].text == "nội dung"
