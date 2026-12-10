"""Ranking metrics for chunk/document retrieval with binary relevance."""
from collections.abc import Iterable


def _validate(k: int) -> None:
    if k < 1:
        raise ValueError("k must be at least 1")


def precision_at_k(ranked: Iterable[str], relevant: set[str], k: int) -> float:
    _validate(k)
    results = list(ranked)[:k]
    # Standard cutoff precision uses k even when fewer than k results were returned.
    return sum(item in relevant for item in results) / k


def recall_at_k(ranked: Iterable[str], relevant: set[str], k: int) -> float:
    _validate(k)
    if not relevant:
        return 0.0
    return sum(item in relevant for item in list(ranked)[:k]) / len(relevant)


def reciprocal_rank_at_k(ranked: Iterable[str], relevant: set[str], k: int) -> float:
    _validate(k)
    for rank, item in enumerate(list(ranked)[:k], start=1):
        if item in relevant:
            return 1.0 / rank
    return 0.0


def ndcg_at_k(ranked: Iterable[str], relevant: set[str], k: int) -> float:
    _validate(k)
    import math
    dcg = sum(1.0 / math.log2(rank + 1) for rank, item in enumerate(list(ranked)[:k], start=1)
              if item in relevant)
    ideal = sum(1.0 / math.log2(rank + 1) for rank in range(1, min(k, len(relevant)) + 1))
    return dcg / ideal if ideal else 0.0
