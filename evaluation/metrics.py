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


def abstention_metrics(cases: list[dict], threshold: float) -> dict[str, float | int]:
    """Measure a similarity-floor decision against answerability labels."""
    if not 0.0 <= threshold <= 1.0:
        raise ValueError("threshold must be between 0 and 1")
    tp = fp = tn = fn = 0
    for case in cases:
        accepted = case["max_score"] is not None and case["max_score"] >= threshold
        answerable = bool(case["answerable"])
        if accepted and answerable:
            tp += 1
        elif accepted and not answerable:
            fp += 1
        elif not accepted and not answerable:
            tn += 1
        else:
            fn += 1
    return {
        "threshold": threshold,
        "true_accept": tp, "false_accept": fp,
        "true_abstain": tn, "false_abstain": fn,
        "answer_coverage": round(tp / (tp + fn), 4) if tp + fn else 0.0,
        "unanswerable_rejection_rate": round(tn / (tn + fp), 4) if tn + fp else 0.0,
    }
