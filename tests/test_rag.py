import json

import pytest

from core.rag_pipeline import INSUFFICIENT, RAGPipeline
from core.types import Chunk, RetrievedChunk


class StubRetriever:
    def __init__(self, *items):
        self.items = list(items)

    def retrieve(self, *args):
        return self.items


class StubGenerator:
    def __init__(self, output):
        self.output = output
        self.context = None

    def generate(self, question, context):
        self.context = context
        return self.output


def source(key="known", passage="Bằng chứng quan trọng."):
    return RetrievedChunk(Chunk(key, "doc", "report.txt", 0, 2, passage, key), .9)


def test_resolves_metadata_from_supplied_evidence():
    generator = StubGenerator(json.dumps({"answer": "Nội dung được hỗ trợ.", "source_ids": ["known", "known"]}))
    result = RAGPipeline(StubRetriever(source()), generator).ask("Hỏi")
    assert result.answer == "Nội dung được hỗ trợ."
    assert len(result.citations) == 1
    assert result.citations[0].page_number == 2 and result.citations[0].document_name == "report.txt"
    assert json.loads(generator.context) == [{"source_id": "known", "text": "Bằng chứng quan trọng."}]


@pytest.mark.parametrize("output", ["not JSON", '{"answer":"Claim","source_ids":["known","unknown"]}',
                                     '{"answer":"Claim","source_ids":[]}', '{"answer":"Claim","source_ids":[3]}'])
def test_malformed_or_unverifiable_generation_fails_closed(output):
    result = RAGPipeline(StubRetriever(source()), StubGenerator(output)).ask("Q")
    assert result.insufficient_evidence and result.answer == INSUFFICIENT and not result.citations


def test_omitted_and_duplicate_passages_are_not_citable():
    output = json.dumps({"answer": "Wrong", "source_ids": ["omitted"]})
    generator = StubGenerator(output)
    result = RAGPipeline(StubRetriever(source(), source("duplicate"), source("omitted", "x" * 500)),
                         generator, max_context_chars=90).ask("Q")
    assert result.answer == INSUFFICIENT
    assert len(generator.context) <= 90
    assert [block["source_id"] for block in json.loads(generator.context)] == ["known"]


@pytest.mark.parametrize("results", [[], [source()]])
def test_no_context_never_calls_provider(results):
    generator = StubGenerator("x")
    assert RAGPipeline(StubRetriever(*results), generator, max_context_chars=2).ask("Q").answer == INSUFFICIENT
    assert generator.context is None

def test_retrieval_score_floor_abstains_before_calling_generator():
    generator = StubGenerator(json.dumps({"answer": "Claim", "source_ids": ["known"]}))
    weak = RetrievedChunk(source("weak").chunk, .35)
    result = RAGPipeline(StubRetriever(weak), generator, min_retrieval_score=.5).ask("Q")
    assert result.insufficient_evidence and result.answer == INSUFFICIENT
    assert generator.context is None


def test_retrieval_score_floor_keeps_evidence_at_boundary():
    generator = StubGenerator(json.dumps({"answer": "Supported", "source_ids": ["known"]}))
    result = RAGPipeline(StubRetriever(source()), generator, min_retrieval_score=.9).ask("Q")
    assert result.answer == "Supported" and not result.insufficient_evidence
