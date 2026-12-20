"""Retrieve anew for each question and fail closed on invalid evidence references."""
from .citation_manager import parse_response, resolve_citations
from .context import build_context
from .llm_service import AnswerGenerator, INSUFFICIENT
from .retrieval import Retriever
from .types import RAGAnswer


class RAGPipeline:
    def __init__(self, retriever: Retriever, generator: AnswerGenerator,
                 top_k: int = 5, max_context_chars: int = 12_000,
                 min_retrieval_score: float | None = None):
        self.retriever = retriever
        self.generator = generator
        self.top_k = top_k
        self.max_context_chars = max_context_chars
        if min_retrieval_score is not None and not 0.0 <= min_retrieval_score <= 1.0:
            raise ValueError("min_retrieval_score must be between 0 and 1")
        self.min_retrieval_score = min_retrieval_score

    def ask(self, question: str, document_ids: list[str] | None = None) -> RAGAnswer:
        found = self.retriever.retrieve(question, self.top_k, document_ids)
        if self.min_retrieval_score is not None:
            found = [item for item in found
                     if item.score is not None and item.score >= self.min_retrieval_score]
        evidence = build_context(found, self.max_context_chars)
        if evidence.sources:
            response = parse_response(self.generator.generate(question, evidence.payload))
            if response and response.answer != INSUFFICIENT:
                citations = resolve_citations(response.source_ids, evidence.sources)
                if citations:
                    return RAGAnswer(response.answer, citations, False, found)
        return RAGAnswer(INSUFFICIENT, insufficient_evidence=True, retrieved=found)
