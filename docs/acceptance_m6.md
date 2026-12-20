Milestone 6 – Tin cậy retrieval và từ chối khi thiếu bằng chứng

Trạng thái: Hoàn tất các bước, chờ chỉ đạo cho bước tiếp theo.

Phạm vi đã làm
Thêm MIN_RETRIEVAL_SCORE dưới dạng tùy chọn. Khi được cấu hình, RAG chỉ gửi các chunk có cosine similarity lớn hơn hoặc bằng ngưỡng tại bước tạo câu trả lời. Nếu không có bằng chứng đạt ngưỡng, pipeline trả về trạng thái thiếu bằng chứng mà không gọi LLM.
Mặc định để trống, giữ nguyên hành vi trước đây. Không tự động bật một ngưỡng dựa trên corpus tổng hợp nhỏ.
Evaluation lưu similarity cao nhất cho mỗi truy vấn, phân bổ score theo answerability và các chỉ số true/false accept/abstain, answer coverage và unanswerable rejection rate tại các ngưỡng từ 0.3 đến 0.9.
Bổ sung kiểm thử ngưỡng biên, từ chối trước khi gọi provider, kiểm tra cấu hình và tính toán confusion matrix/coverage.
Kết quả kiểm thử
Toàn bộ test suite: 38 passed.
Kiểm thử mục tiêu trước full suite: 21 passed.
Không gọi OpenAI; evaluation chạy offline trên CPU với dataset tổng hợp v2.
Kết quả đo ngày 2026-12-15

Retrieval, Top-K = 5, gồm 17 truy vấn có đáp án:

Precision@5: 0.2000; Recall@5: 1.0000.
MRR@5: 0.9265; nDCG@5: 0.9448; Top-1 accuracy: 0.8824.
Latency trung bình: 60.94 ms; median: 58.38 ms trên 20 truy vấn.
Similarity cao nhất:
Câu có đáp án: min/mean/max = 0.7680 / 0.8267 / 0.9210.
Câu không có đáp án: min/mean/max = 0.7362 / 0.7537 / 0.7663.
Ngưỡng	Chấp nhận đúng	Chấp nhận sai	Từ chối đúng	Từ chối nhầm	Coverage câu có đáp án	Tỷ lệ từ chối câu không có đáp án
0.70	17	3	0	0	100%	0%
0.80	14	0	3	3	82.35%	100%
0.90	2	0	3	15	11.76%	100%

Đây là phân tích trade-off trên 3 truy vấn không có đáp án, không phải hiệu chỉnh độ tin cậy.

Score không phải xác suất. Không khuyến nghị một giá trị ngưỡng cụ thể cho production; cần tập kiểm định lớn hơn, đa dạng và có tính đại diện cao hơn.

Tệp đã tạo hoặc sửa
config.py, .env.example, services/chat_service.py, core/rag_pipeline.py
evaluation/metrics.py, evaluation/evaluate.py, docs/evaluation_report.md
tests/test_evaluation.py, tests/test_rag.py, tests/test_settings.py
README.md, docs/architecture.md
Giới hạn còn lại

Ngưỡng hiện chỉ lọc theo điểm chunk cao nhất; chưa đánh giá được mức độ đúng của câu trả lời, độ phủ evidence từ nhiều chunk hay prompt injection.

Corpus tổng hợp nhỏ dễ tạo ra kết quả lạc quan và không đại diện cho dữ liệu thực tế.

Ngưỡng hiện chưa được bật mặc định.