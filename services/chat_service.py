"""Compose the application services without loading models or making requests."""
from dataclasses import dataclass

from config import Settings
from core.embedding_service import EmbeddingProfile, SentenceTransformerEmbedder
from core.llm_service import OpenAIAnswerGenerator
from core.rag_pipeline import RAGPipeline
from core.retrieval import Retriever
from core.vector_store import ChromaVectorStore
from database.db import Database
from services.document_service import DocumentService


@dataclass(frozen=True)
class LocalServices:
    database: Database
    documents: DocumentService
    search: Retriever
    chat: RAGPipeline


def create_services(settings: Settings) -> LocalServices:
    db = Database(settings.sqlite_db_path)
    db.initialize()
    profile = EmbeddingProfile(settings.embedding_model, settings.embedding_revision, settings.embedding_dimension)
    embedder = SentenceTransformerEmbedder(
        profile, allow_download=settings.embedding_allow_download,
        cache_path=settings.embedding_cache_path,
    )
    vectors = ChromaVectorStore(settings.vector_db_path, profile)
    documents = DocumentService(
        db, embedder, vectors, settings.upload_path, max_size_mb=settings.max_file_size_mb,
        chunk_size=settings.chunk_size, overlap=settings.chunk_overlap,
        min_length=settings.min_chunk_length,
    )
    search = Retriever(db, embedder, vectors)
    generator = OpenAIAnswerGenerator(
        settings.openai_api_key, settings.openai_model, enabled=settings.openai_enabled,
    )
    chat = RAGPipeline(search, generator, settings.top_k, settings.max_context_chars,
                        settings.min_retrieval_score)
    return LocalServices(db, documents, search, chat)
