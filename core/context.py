"""Serialize bounded, untrusted evidence and track exactly what the model sees."""
import json
from dataclasses import dataclass

from .types import Chunk, RetrievedChunk


@dataclass(frozen=True)
class Evidence:
    payload: str
    sources: dict[str, Chunk]


def build_context(chunks: list[RetrievedChunk], max_chars: int = 12_000) -> Evidence:
    sources: dict[str, Chunk] = {}
    passages: set[str] = set()
    blocks: list[str] = []
    used = 2  # JSON array delimiters
    for result in chunks:
        chunk = result.chunk
        key = " ".join(chunk.content.split()).casefold()
        if not key or chunk.id in sources or key in passages:
            continue
        block = json.dumps({"source_id": chunk.id, "text": chunk.content}, ensure_ascii=False)
        cost = len(block) + bool(blocks)
        if used + cost > max_chars:
            continue
        blocks.append(block)
        used += cost
        sources[chunk.id] = chunk
        passages.add(key)
    return Evidence("[" + ",".join(blocks) + "]", sources)
