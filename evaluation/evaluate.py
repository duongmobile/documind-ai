"""Run a reproducible retrieval-only evaluation on the labeled synthetic corpus.

Usage: python -m evaluation.evaluate [--top-k 5] [--offline]
No OpenAI request is made. Embeddings run locally using the pinned model.
"""
import argparse
import json
import logging
import statistics
import tempfile
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

from config import Settings
from core.embedding_service import EmbeddingProfile, SentenceTransformerEmbedder
from core.vector_store import ChromaVectorStore
from database.db import Database
from services.document_service import DocumentService
from core.retrieval import Retriever
from .metrics import abstention_metrics, ndcg_at_k, precision_at_k, recall_at_k, reciprocal_rank_at_k

ROOT = Path(__file__).resolve().parents[1]
LOG = logging.getLogger("documind.evaluation")


def run_evaluation(settings: Settings, top_k: int = 5) -> dict:
    dataset = json.loads((ROOT / "evaluation/dataset.json").read_text(encoding="utf-8"))
    corpus = json.loads((ROOT / "evaluation/synthetic_corpus.json").read_text(encoding="utf-8"))
    profile = EmbeddingProfile(settings.embedding_model, settings.embedding_revision, settings.embedding_dimension)
    latencies = []
    answerable_rows = []
    scored_cases = []
    with tempfile.TemporaryDirectory(prefix="documind-eval-") as temporary:
        work = Path(temporary)
        db = Database(work / "evaluation.sqlite3")
        db.initialize()
        embedder = SentenceTransformerEmbedder(
            profile, allow_download=settings.embedding_allow_download,
            cache_path=settings.embedding_cache_path,
        )
        vectors = ChromaVectorStore(work / "vectors", profile)
        try:
            ingest = DocumentService(db, embedder, vectors, work / "uploads",
                                     max_size_mb=1, chunk_size=settings.chunk_size,
                                     overlap=settings.chunk_overlap, min_length=settings.min_chunk_length)
            document_ids = {item["filename"]: ingest.ingest(item["filename"], item["text"].encode("utf-8"))
                            for item in corpus["documents"]}
            retriever = Retriever(db, embedder, vectors)
            for case in dataset["cases"]:
                started = time.perf_counter()
                hits = retriever.retrieve(case["question"], top_k)
                latencies.append((time.perf_counter() - started) * 1000)
                max_score = hits[0].score if hits else None
                scored_cases.append({"id": case["id"], "answerable": case["answerable"],
                                     "language": case["language"], "max_score": max_score})
                if case["answerable"]:
                    relevant_id = document_ids[case["relevant_document"]]
                    relevant = {relevant_id}
                    ranked = [hit.chunk.document_id for hit in hits]
                    answerable_rows.append({
                        "id": case["id"],
                        "precision": precision_at_k(ranked, relevant, top_k),
                        "recall": recall_at_k(ranked, relevant, top_k),
                        "mrr": reciprocal_rank_at_k(ranked, relevant, top_k),
                        "ndcg": ndcg_at_k(ranked, relevant, top_k),
                        "top_document": hits[0].chunk.document_name if hits else None,
                        "max_similarity": max_score,
                        "correct_top1": bool(hits and hits[0].chunk.document_id == relevant_id),
                        "latency_ms": latencies[-1],
                        "language": case["language"],
                    })
        finally:
            vectors.close()
    def mean(key: str, rows: list[dict]) -> float:
        return round(statistics.fmean(row[key] for row in rows), 4) if rows else 0.0
    by_language = {}
    for language in sorted({row["language"] for row in answerable_rows}):
        subset = [row for row in answerable_rows if row["language"] == language]
        by_language[language] = {metric: mean(metric, subset) for metric in ("precision", "recall", "mrr", "ndcg")}
    score_thresholds = [0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
    abstention_curve = [abstention_metrics(scored_cases, threshold) for threshold in score_thresholds]
    score_summary = {}
    for label, answerable in (("answerable", True), ("unanswerable", False)):
        scores = [case["max_score"] for case in scored_cases
                  if case["answerable"] is answerable and case["max_score"] is not None]
        score_summary[label] = {
            "count": len(scores),
            "min": round(min(scores), 4) if scores else None,
            "mean": round(statistics.fmean(scores), 4) if scores else None,
            "max": round(max(scores), 4) if scores else None,
        }
    return {
        "dataset": dataset["name"], "synthetic": True, "openai_called": False,
        "model": settings.embedding_model, "revision": settings.embedding_revision,
        "dimension": settings.embedding_dimension, "top_k": top_k,
        "cases_total": len(dataset["cases"]), "answerable_cases": len(answerable_rows),
        "unanswerable_cases": sum(not case["answerable"] for case in dataset["cases"]),
        "precision_at_k": mean("precision", answerable_rows),
        "recall_at_k": mean("recall", answerable_rows),
        "mrr_at_k": mean("mrr", answerable_rows), "ndcg_at_k": mean("ndcg", answerable_rows),
        "top1_accuracy": mean("correct_top1", answerable_rows),
        "latency_ms_mean_all_cases": round(statistics.fmean(latencies), 2) if latencies else 0.0,
        "latency_ms_p50_all_cases": round(statistics.median(latencies), 2) if latencies else 0.0,
        "by_question_language": by_language,
        "max_similarity_by_answerability": score_summary,
        "abstention_threshold_analysis": abstention_curve,
        "abstention_cases": scored_cases,
        "details": answerable_rows,
        "configuration": {"chunk_size": settings.chunk_size, "chunk_overlap": settings.chunk_overlap,
                          "embedding_prefixes": ["query: ", "passage: "], "normalized": True,
                          "distance": "cosine", "context_chars": settings.max_context_chars,
                          "configured_application_min_retrieval_score": settings.min_retrieval_score},
        "notes": "Ranking metrics use raw retrieval before the optional application score floor. Threshold outcomes are a synthetic diagnostic only, not calibrated for production. This small synthetic corpus is not a real-world benchmark. Unanswerable cases are excluded from ranking metrics. No generation or answer correctness measured.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--top-k", type=int, default=None)
    parser.add_argument("--offline", action="store_true", help="Disable Hugging Face network access for this run.")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
    if args.offline:
        import os
        os.environ["HF_HUB_OFFLINE"] = "1"
        os.environ["TRANSFORMERS_OFFLINE"] = "1"
    settings = Settings.from_env()
    top_k = args.top_k or settings.top_k
    if not 1 <= top_k <= 100:
        parser.error("top-k must be between 1 and 100")
    started = time.perf_counter()
    results = run_evaluation(settings, top_k)
    results["duration_seconds"] = round(time.perf_counter() - started, 2)
    results["created_at"] = datetime.now(timezone.utc).isoformat()
    run_id = str(uuid.uuid4())
    db = Database(settings.sqlite_db_path)
    db.initialize()
    with db.connect() as connection:
        connection.execute("INSERT INTO evaluation_runs(id,dataset_name,model_name,configuration,metrics,created_at) VALUES(?,?,?,?,?,?)",
                           (run_id, results["dataset"], results["model"],
                            json.dumps(results["configuration"], ensure_ascii=False),
                            json.dumps(results, ensure_ascii=False), results["created_at"]))
    report = "# Retrieval Evaluation Report\n\n" + json.dumps(results, ensure_ascii=False, indent=2) + "\n"
    (ROOT / "docs/evaluation_report.md").write_text(report, encoding="utf-8")
    print(json.dumps({key: value for key, value in results.items() if key != "details"}, ensure_ascii=False, indent=2))
    print(f"Persisted evaluation run: {run_id}")


if __name__ == "__main__":
    main()
