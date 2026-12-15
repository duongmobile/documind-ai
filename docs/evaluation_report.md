# Retrieval Evaluation Report

{
  "dataset": "documind-synthetic-bilingual-v2",
  "synthetic": true,
  "openai_called": false,
  "model": "intfloat/multilingual-e5-base",
  "revision": "d128750597153bb5987e10b1c3493a34e5a4502a",
  "dimension": 768,
  "top_k": 5,
  "cases_total": 20,
  "answerable_cases": 17,
  "unanswerable_cases": 3,
  "precision_at_k": 0.2,
  "recall_at_k": 1.0,
  "mrr_at_k": 0.9265,
  "ndcg_at_k": 0.9448,
  "top1_accuracy": 0.8824,
  "latency_ms_mean_all_cases": 93.15,
  "latency_ms_p50_all_cases": 88.91,
  "by_question_language": {
    "en": {
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0
    },
    "vi": {
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 0.875,
      "ndcg": 0.9062
    }
  },
  "details": [
    {
      "id": "case-01",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "return_policy.txt",
      "correct_top1": true,
      "latency_ms": 123.6683000024641,
      "language": "vi"
    },
    {
      "id": "case-02",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "library_hours.txt",
      "correct_top1": true,
      "latency_ms": 89.15250000063679,
      "language": "en"
    },
    {
      "id": "case-03",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "meeting_room.txt",
      "correct_top1": true,
      "latency_ms": 86.93270000003395,
      "language": "vi"
    },
    {
      "id": "case-04",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "water_policy.txt",
      "correct_top1": true,
      "latency_ms": 93.79819999958272,
      "language": "en"
    },
    {
      "id": "case-05",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "parking.txt",
      "correct_top1": true,
      "latency_ms": 106.87959999995655,
      "language": "vi"
    },
    {
      "id": "case-06",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "lunch.txt",
      "correct_top1": true,
      "latency_ms": 104.74120000071707,
      "language": "en"
    },
    {
      "id": "case-07",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 0.25,
      "ndcg": 0.43067655807339306,
      "top_document": "lunch.txt",
      "correct_top1": false,
      "latency_ms": 119.90979999973206,
      "language": "vi"
    },
    {
      "id": "case-08",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "holiday.txt",
      "correct_top1": true,
      "latency_ms": 61.80060000042431,
      "language": "en"
    },
    {
      "id": "case-09",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "shipping.txt",
      "correct_top1": true,
      "latency_ms": 113.98060000283294,
      "language": "vi"
    },
    {
      "id": "case-10",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "wifi.txt",
      "correct_top1": true,
      "latency_ms": 88.59749999828637,
      "language": "en"
    },
    {
      "id": "case-11",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "training.txt",
      "correct_top1": true,
      "latency_ms": 88.36689999952796,
      "language": "vi"
    },
    {
      "id": "case-12",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "recycling.txt",
      "correct_top1": true,
      "latency_ms": 68.77870000244002,
      "language": "en"
    },
    {
      "id": "case-13",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "expense.txt",
      "correct_top1": true,
      "latency_ms": 72.72350000130245,
      "language": "vi"
    },
    {
      "id": "case-14",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "backup.txt",
      "correct_top1": true,
      "latency_ms": 89.63629999925615,
      "language": "en"
    },
    {
      "id": "case-15",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "garden.txt",
      "correct_top1": true,
      "latency_ms": 80.08780000091065,
      "language": "vi"
    },
    {
      "id": "case-16",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "security.txt",
      "correct_top1": true,
      "latency_ms": 109.61440000028233,
      "language": "vi"
    },
    {
      "id": "case-17",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 0.5,
      "ndcg": 0.6309297535714575,
      "top_document": "backup.txt",
      "correct_top1": false,
      "latency_ms": 77.84429999810527,
      "language": "vi"
    }
  ],
  "configuration": {
    "chunk_size": 800,
    "chunk_overlap": 120,
    "embedding_prefixes": [
      "query: ",
      "passage: "
    ],
    "normalized": true,
    "distance": "cosine",
    "context_chars": 12000
  },
  "notes": "Synthetic retrieval-only smoke evaluation; not a real-world benchmark. Dataset v2 restores Vietnamese Unicode and supersedes prior metrics affected by corrupted diacritics. Unanswerable cases are not scored for ranking metrics. No generation or answer correctness measured.",
  "duration_seconds": 83.03,
  "created_at": "2026-12-15T09:22:18.921803+00:00"
}
