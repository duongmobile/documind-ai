import json
from pathlib import Path

import pytest

from evaluation.metrics import ndcg_at_k, precision_at_k, recall_at_k, reciprocal_rank_at_k


def test_ranking_metrics_known_order():
    ranked = ["wrong", "relevant-a", "relevant-b", "other"]
    relevant = {"relevant-a", "relevant-b"}
    assert precision_at_k(ranked, relevant, 4) == .5
    assert recall_at_k(ranked, relevant, 4) == 1.0
    assert reciprocal_rank_at_k(ranked, relevant, 4) == .5
    expected = (1 / __import__("math").log2(3) + 1 / __import__("math").log2(4)) / (1 + 1 / __import__("math").log2(3))
    assert ndcg_at_k(ranked, relevant, 4) == pytest.approx(expected)


def test_metrics_bound_cutoff_missing_results_and_unanswerable():
    assert precision_at_k(["hit"], {"hit"}, 5) == .2
    assert recall_at_k(["miss"], {"hit"}, 5) == 0
    assert reciprocal_rank_at_k(["miss"], {"hit"}, 5) == 0
    assert ndcg_at_k(["miss"], {"hit"}, 5) == 0
    assert recall_at_k(["any"], set(), 5) == 0


@pytest.mark.parametrize("metric", [precision_at_k, recall_at_k, reciprocal_rank_at_k, ndcg_at_k])
def test_metrics_reject_invalid_cutoff(metric):
    with pytest.raises(ValueError):
        metric([], set(), 0)


def test_synthetic_bilingual_dataset_has_twenty_labeled_cases():
    root = Path(__file__).parents[1] / "evaluation"
    dataset = json.loads((root / "dataset.json").read_text(encoding="utf-8"))
    corpus = json.loads((root / "synthetic_corpus.json").read_text(encoding="utf-8"))
    assert len(dataset["cases"]) == 20
    assert {case["language"] for case in dataset["cases"]} == {"vi", "en"}
    assert sum(case["answerable"] for case in dataset["cases"]) == 17
    assert all(case["expected_answer"] and case["relevant_document"] and case["relevant_page"] == 1
               for case in dataset["cases"] if case["answerable"])
    assert all(not case["expected_answer"] and not case["relevant_document"]
               for case in dataset["cases"] if not case["answerable"])
    assert all(case["relevant_document"] in {doc["filename"] for doc in corpus["documents"]}
               for case in dataset["cases"] if case["answerable"])
    assert all(doc["synthetic"] for doc in corpus["documents"])
