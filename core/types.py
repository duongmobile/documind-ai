"""Shared typed contracts for the document and RAG layers."""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class PageText:
    page_number: int
    text: str


@dataclass(frozen=True)
class DocumentMetadata:
    document_id: str
    filename: str
    file_hash: str
    file_type: str
    upload_timestamp: str
    page_count: int | None
    file_size: int
    processing_status: str = "pending"


@dataclass(frozen=True)
class Chunk:
    id: str
    document_id: str
    document_name: str
    chunk_index: int
    page_number: int | None
    content: str
    vector_id: str


@dataclass(frozen=True)
class RetrievedChunk:
    chunk: Chunk
    score: float | None = None


@dataclass(frozen=True)
class Citation:
    chunk_id: str
    document_id: str
    document_name: str
    page_number: int | None
    passage: str


@dataclass(frozen=True)
class RAGAnswer:
    answer: str
    citations: list[Citation] = field(default_factory=list)
    insufficient_evidence: bool = False
    retrieved: list[RetrievedChunk] = field(default_factory=list)


class DocuMindError(Exception):
    """Base for user-safe application errors."""


class FileValidationError(DocuMindError):
    """Uploaded bytes or file type do not satisfy validation rules."""


class ExtractionError(DocuMindError):
    """Document content could not be safely extracted."""


class ProviderError(DocuMindError):
    """Embedding or generation provider is unavailable or not enabled."""
