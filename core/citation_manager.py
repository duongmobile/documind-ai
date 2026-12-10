"""Resolve references locally, never from provider-supplied metadata."""
import json
from dataclasses import dataclass

from .types import Chunk, Citation


@dataclass(frozen=True)
class GeneratedAnswer:
    answer: str
    source_ids: tuple[str, ...]


def parse_response(raw: str) -> GeneratedAnswer | None:
    try:
        response = json.loads(raw)
    except (ValueError, RecursionError):
        return None
    if not isinstance(response, dict) or response.keys() != {"answer", "source_ids"}:
        return None
    answer, refs = response["answer"], response["source_ids"]
    if not isinstance(answer, str) or not answer.strip() or not isinstance(refs, list):
        return None
    if any(not isinstance(ref, str) for ref in refs):
        return None
    return GeneratedAnswer(answer.strip(), tuple(refs))


def resolve_citations(refs: tuple[str, ...], sources: dict[str, Chunk]) -> list[Citation]:
    if not refs or any(ref not in sources for ref in refs):
        return []
    return [
        Citation(c.id, c.document_id, c.document_name, c.page_number, c.content)
        for ref in dict.fromkeys(refs) for c in [sources[ref]]
    ]
