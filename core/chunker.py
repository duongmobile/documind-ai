"""Chunk normalized text without crossing page boundaries."""
from uuid import NAMESPACE_URL, uuid5

from .types import Chunk, PageText


def chunk_pages(pages: list[PageText], document_id: str, document_name: str,
                chunk_size: int = 800, overlap: int = 120, min_length: int = 1) -> list[Chunk]:
    if not (0 <= overlap < chunk_size and 1 <= min_length <= chunk_size):
        raise ValueError("Kích thước, độ chồng lấn hoặc độ dài tối thiểu không hợp lệ.")
    result: list[Chunk] = []
    for page in pages:
        text = page.text.strip()
        if len(text) < min_length:
            continue
        start = 0
        while start < len(text):
            end = min(start + chunk_size, len(text))
            if end < len(text):
                boundary = max(text.rfind(" ", start, end), text.rfind("\n", start, end))
                if boundary >= start + max(chunk_size // 2, overlap + 1, min_length):
                    end = boundary
            if end == len(text) and len(text[start:end].strip()) < min_length:
                start = max(0, end - min_length)
            content = text[start:end].strip()
            if content:
                index = len(result)
                chunk_id = str(uuid5(NAMESPACE_URL, f"documind:{document_id}:{page.page_number}:{index}:{content}"))
                result.append(Chunk(chunk_id, document_id, document_name, index, page.page_number, content, chunk_id))
            if end == len(text):
                break
            start = max(start + 1, end - overlap)
    return result
