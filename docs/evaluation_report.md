# Retrieval Evaluation Report

{
  "dataset": "documind-synthetic-bilingual-v1",
  "synthetic": true,
  "openai_called": false,
  "model": "intfloat/multilingual-e5-base",
  "revision": "d128750597153bb5987e10b1c3493a34e5a4502a",
  "dimension": 768,
  "top_k": 5,
  "cases_total": 20,
  "answerable_cases": 17,
  "unanswerable_cases": 3,
  "precision_at_k": 0.0588,
  "recall_at_k": 0.2941,
  "mrr_at_k": 0.2471,
  "ndcg_at_k": 0.2581,
  "top1_accuracy": 0.2353,
  "latency_ms_mean_all_cases": 85.86,
  "latency_ms_p50_all_cases": 73.08,
  "by_question_language": {
    "en": {
      "precision": 0.1143,
      "recall": 0.5714,
      "mrr": 0.4571,
      "ndcg": 0.4838
    },
    "vi": {
      "precision": 0.02,
      "recall": 0.1,
      "mrr": 0.1,
      "ndcg": 0.1
    }
  },
  "details": [
    {
      "id": "case-01",
      "precision": 0.0,
      "recall": 0.0,
      "mrr": 0.0,
      "ndcg": 0.0,
      "top_document": "lunch.txt",
      "correct_top1": false,
      "latency_ms": 104.27490000074613,
      "language": "vi"
    },
    {
      "id": "case-02",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 0.2,
      "ndcg": 0.38685280723454163,
      "top_document": "holiday.txt",
      "correct_top1": false,
      "latency_ms": 68.2766999998421,
      "language": "en"
    },
    {
      "id": "case-03",
      "precision": 0.0,
      "recall": 0.0,
      "mrr": 0.0,
      "ndcg": 0.0,
      "top_document": "lunch.txt",
      "correct_top1": false,
      "latency_ms": 72.95130000056815,
      "language": "vi"
    },
    {
      "id": "case-04",
      "precision": 0.0,
      "recall": 0.0,
      "mrr": 0.0,
      "ndcg": 0.0,
      "top_document": "return_policy.txt",
      "correct_top1": false,
      "latency_ms": 71.39599999936763,
      "language": "en"
    },
    {
      "id": "case-05",
      "precision": 0.0,
      "recall": 0.0,
      "mrr": 0.0,
      "ndcg": 0.0,
      "top_document": "garden.txt",
      "correct_top1": false,
      "latency_ms": 77.55929999984801,
      "language": "vi"
    },
    {
      "id": "case-06",
      "precision": 0.0,
      "recall": 0.0,
      "mrr": 0.0,
      "ndcg": 0.0,
      "top_document": "water_policy.txt",
      "correct_top1": false,
      "latency_ms": 67.17500000013388,
      "language": "en"
    },
    {
      "id": "case-07",
      "precision": 0.0,
      "recall": 0.0,
      "mrr": 0.0,
      "ndcg": 0.0,
      "top_document": "lunch.txt",
      "correct_top1": false,
      "latency_ms": 95.45929999876535,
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
      "latency_ms": 70.10810000065248,
      "language": "en"
    },
    {
      "id": "case-09",
      "precision": 0.0,
      "recall": 0.0,
      "mrr": 0.0,
      "ndcg": 0.0,
      "top_document": "library_hours.txt",
      "correct_top1": false,
      "latency_ms": 69.33229999776813,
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
      "latency_ms": 81.20490000146674,
      "language": "en"
    },
    {
      "id": "case-11",
      "precision": 0.0,
      "recall": 0.0,
      "mrr": 0.0,
      "ndcg": 0.0,
      "top_document": "library_hours.txt",
      "correct_top1": false,
      "latency_ms": 168.30769999796757,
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
      "latency_ms": 81.84059999985038,
      "language": "en"
    },
    {
      "id": "case-13",
      "precision": 0.0,
      "recall": 0.0,
      "mrr": 0.0,
      "ndcg": 0.0,
      "top_document": "lunch.txt",
      "correct_top1": false,
      "latency_ms": 202.6153999977396,
      "language": "vi"
    },
    {
      "id": "case-14",
      "precision": 0.0,
      "recall": 0.0,
      "mrr": 0.0,
      "ndcg": 0.0,
      "top_document": "holiday.txt",
      "correct_top1": false,
      "latency_ms": 87.37219999966328,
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
      "latency_ms": 73.20959999924526,
      "language": "vi"
    },
    {
      "id": "case-16",
      "precision": 0.0,
      "recall": 0.0,
      "mrr": 0.0,
      "ndcg": 0.0,
      "top_document": "lunch.txt",
      "correct_top1": false,
      "latency_ms": 75.24239999838755,
      "language": "vi"
    },
    {
      "id": "case-17",
      "precision": 0.0,
      "recall": 0.0,
      "mrr": 0.0,
      "ndcg": 0.0,
      "top_document": "garden.txt",
      "correct_top1": false,
      "latency_ms": 64.30170000021462,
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
  "notes": "Synthetic retrieval-only smoke evaluation; not a real-world benchmark. Unanswerable cases are not scored for ranking metrics. No generation or answer correctness measured.",
  "duration_seconds": 19.94,
  "created_at": "2026-12-08T09:47:08.050435+00:00"
}
