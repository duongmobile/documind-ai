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
  "latency_ms_mean_all_cases": 60.94,
  "latency_ms_p50_all_cases": 58.38,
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
  "max_similarity_by_answerability": {
    "answerable": {
      "count": 17,
      "min": 0.768,
      "mean": 0.8267,
      "max": 0.921
    },
    "unanswerable": {
      "count": 3,
      "min": 0.7362,
      "mean": 0.7537,
      "max": 0.7663
    }
  },
  "abstention_threshold_analysis": [
    {
      "threshold": 0.3,
      "true_accept": 17,
      "false_accept": 3,
      "true_abstain": 0,
      "false_abstain": 0,
      "answer_coverage": 1.0,
      "unanswerable_rejection_rate": 0.0
    },
    {
      "threshold": 0.4,
      "true_accept": 17,
      "false_accept": 3,
      "true_abstain": 0,
      "false_abstain": 0,
      "answer_coverage": 1.0,
      "unanswerable_rejection_rate": 0.0
    },
    {
      "threshold": 0.5,
      "true_accept": 17,
      "false_accept": 3,
      "true_abstain": 0,
      "false_abstain": 0,
      "answer_coverage": 1.0,
      "unanswerable_rejection_rate": 0.0
    },
    {
      "threshold": 0.6,
      "true_accept": 17,
      "false_accept": 3,
      "true_abstain": 0,
      "false_abstain": 0,
      "answer_coverage": 1.0,
      "unanswerable_rejection_rate": 0.0
    },
    {
      "threshold": 0.7,
      "true_accept": 17,
      "false_accept": 3,
      "true_abstain": 0,
      "false_abstain": 0,
      "answer_coverage": 1.0,
      "unanswerable_rejection_rate": 0.0
    },
    {
      "threshold": 0.8,
      "true_accept": 14,
      "false_accept": 0,
      "true_abstain": 3,
      "false_abstain": 3,
      "answer_coverage": 0.8235,
      "unanswerable_rejection_rate": 1.0
    },
    {
      "threshold": 0.9,
      "true_accept": 2,
      "false_accept": 0,
      "true_abstain": 3,
      "false_abstain": 15,
      "answer_coverage": 0.1176,
      "unanswerable_rejection_rate": 1.0
    }
  ],
  "abstention_cases": [
    {
      "id": "case-01",
      "answerable": true,
      "language": "vi",
      "max_score": 0.8362295627593994
    },
    {
      "id": "case-02",
      "answerable": true,
      "language": "en",
      "max_score": 0.8068645000457764
    },
    {
      "id": "case-03",
      "answerable": true,
      "language": "vi",
      "max_score": 0.8439169526100159
    },
    {
      "id": "case-04",
      "answerable": true,
      "language": "en",
      "max_score": 0.8441916108131409
    },
    {
      "id": "case-05",
      "answerable": true,
      "language": "vi",
      "max_score": 0.7702848315238953
    },
    {
      "id": "case-06",
      "answerable": true,
      "language": "en",
      "max_score": 0.8022342920303345
    },
    {
      "id": "case-07",
      "answerable": true,
      "language": "vi",
      "max_score": 0.7745847105979919
    },
    {
      "id": "case-08",
      "answerable": true,
      "language": "en",
      "max_score": 0.8233630061149597
    },
    {
      "id": "case-09",
      "answerable": true,
      "language": "vi",
      "max_score": 0.8296877145767212
    },
    {
      "id": "case-10",
      "answerable": true,
      "language": "en",
      "max_score": 0.8303140997886658
    },
    {
      "id": "case-11",
      "answerable": true,
      "language": "vi",
      "max_score": 0.8324657678604126
    },
    {
      "id": "case-12",
      "answerable": true,
      "language": "en",
      "max_score": 0.8059607744216919
    },
    {
      "id": "case-13",
      "answerable": true,
      "language": "vi",
      "max_score": 0.9026673436164856
    },
    {
      "id": "case-14",
      "answerable": true,
      "language": "en",
      "max_score": 0.8183548450469971
    },
    {
      "id": "case-15",
      "answerable": true,
      "language": "vi",
      "max_score": 0.9209938049316406
    },
    {
      "id": "case-16",
      "answerable": true,
      "language": "vi",
      "max_score": 0.8442715406417847
    },
    {
      "id": "case-17",
      "answerable": true,
      "language": "vi",
      "max_score": 0.7680184245109558
    },
    {
      "id": "case-18",
      "answerable": false,
      "language": "en",
      "max_score": 0.7585232257843018
    },
    {
      "id": "case-19",
      "answerable": false,
      "language": "vi",
      "max_score": 0.7362029552459717
    },
    {
      "id": "case-20",
      "answerable": false,
      "language": "en",
      "max_score": 0.7662979364395142
    }
  ],
  "details": [
    {
      "id": "case-01",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "return_policy.txt",
      "max_similarity": 0.8362295627593994,
      "correct_top1": true,
      "latency_ms": 59.18279999968945,
      "language": "vi"
    },
    {
      "id": "case-02",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "library_hours.txt",
      "max_similarity": 0.8068645000457764,
      "correct_top1": true,
      "latency_ms": 53.18270000134362,
      "language": "en"
    },
    {
      "id": "case-03",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "meeting_room.txt",
      "max_similarity": 0.8439169526100159,
      "correct_top1": true,
      "latency_ms": 56.762599997455254,
      "language": "vi"
    },
    {
      "id": "case-04",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "water_policy.txt",
      "max_similarity": 0.8441916108131409,
      "correct_top1": true,
      "latency_ms": 60.87710000065272,
      "language": "en"
    },
    {
      "id": "case-05",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "parking.txt",
      "max_similarity": 0.7702848315238953,
      "correct_top1": true,
      "latency_ms": 116.86439999903087,
      "language": "vi"
    },
    {
      "id": "case-06",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "lunch.txt",
      "max_similarity": 0.8022342920303345,
      "correct_top1": true,
      "latency_ms": 64.51449999804026,
      "language": "en"
    },
    {
      "id": "case-07",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 0.25,
      "ndcg": 0.43067655807339306,
      "top_document": "lunch.txt",
      "max_similarity": 0.7745847105979919,
      "correct_top1": false,
      "latency_ms": 56.26280000069528,
      "language": "vi"
    },
    {
      "id": "case-08",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "holiday.txt",
      "max_similarity": 0.8233630061149597,
      "correct_top1": true,
      "latency_ms": 55.308499999227934,
      "language": "en"
    },
    {
      "id": "case-09",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "shipping.txt",
      "max_similarity": 0.8296877145767212,
      "correct_top1": true,
      "latency_ms": 51.48629999894183,
      "language": "vi"
    },
    {
      "id": "case-10",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "wifi.txt",
      "max_similarity": 0.8303140997886658,
      "correct_top1": true,
      "latency_ms": 58.58100000114064,
      "language": "en"
    },
    {
      "id": "case-11",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "training.txt",
      "max_similarity": 0.8324657678604126,
      "correct_top1": true,
      "latency_ms": 59.54980000024079,
      "language": "vi"
    },
    {
      "id": "case-12",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "recycling.txt",
      "max_similarity": 0.8059607744216919,
      "correct_top1": true,
      "latency_ms": 55.06429999877582,
      "language": "en"
    },
    {
      "id": "case-13",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "expense.txt",
      "max_similarity": 0.9026673436164856,
      "correct_top1": true,
      "latency_ms": 58.013499998196494,
      "language": "vi"
    },
    {
      "id": "case-14",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "backup.txt",
      "max_similarity": 0.8183548450469971,
      "correct_top1": true,
      "latency_ms": 60.11880000005476,
      "language": "en"
    },
    {
      "id": "case-15",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "garden.txt",
      "max_similarity": 0.9209938049316406,
      "correct_top1": true,
      "latency_ms": 58.98460000025807,
      "language": "vi"
    },
    {
      "id": "case-16",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 1.0,
      "ndcg": 1.0,
      "top_document": "security.txt",
      "max_similarity": 0.8442715406417847,
      "correct_top1": true,
      "latency_ms": 56.29939999926137,
      "language": "vi"
    },
    {
      "id": "case-17",
      "precision": 0.2,
      "recall": 1.0,
      "mrr": 0.5,
      "ndcg": 0.6309297535714575,
      "top_document": "backup.txt",
      "max_similarity": 0.7680184245109558,
      "correct_top1": false,
      "latency_ms": 54.26840000291122,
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
    "context_chars": 12000,
    "configured_application_min_retrieval_score": null
  },
  "notes": "Ranking metrics use raw retrieval before the optional application score floor. Threshold outcomes are a synthetic diagnostic only, not calibrated for production. This small synthetic corpus is not a real-world benchmark. Unanswerable cases are excluded from ranking metrics. No generation or answer correctness measured.",
  "duration_seconds": 19.34,
  "created_at": "2026-12-15T09:47:28.012791+00:00"
}
