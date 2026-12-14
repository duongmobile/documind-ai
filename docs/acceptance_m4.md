Nghiệm thu Milestone 4 – Đánh giá, kiểm thử và bảo mật
Trạng thái: hoàn tất; chờ phê duyệt người dùng trước milestone tiếp theo.

Kết quả
Đã tạo bộ dữ liệu đánh giá tổng hợp song ngữ: 20 câu hỏi (17 answerable, 3 unanswerable) cùng corpus 17 tài liệu tổng hợp.

Đã đo retrieval offline bằng intfloat/multilingual-e5-base, revision d128750597153bb5987e10b1c3493a34e5a4502a, 768 chiều, CPU, Top-K=5; không gọi OpenAI. Đoạn cleanup Windows được sửa bằng cách đóng PersistentClient trong finally trước khi xóa thư mục tạm.

Metrics đo được (ngày 2026-12-08): Precision@5 0.0588, Recall@5 0.2941, MRR@5 0.2471, nDCG@5 0.2581, Top-1 accuracy 0.2353 trên 17 câu trả lời được. Latency truy vấn trung bình 85.86 ms, median 73.08 ms trên 20 câu. Phân nhóm MRR: EN 0.4571, VI 0.1000.

Đây là kết quả yếu, đặc biệt với truy vấn tiếng Việt; cần xem đây là phát hiện cần cải thiện, không phải thành tích chất lượng. Corpus tổng hợp nhỏ không cho phép kết luận ngoài tập này. Ranking metrics không đo độ đúng/độ an toàn của câu trả lời; unanswerable cases không được chấm ranking.

Metric/report được lưu vào SQLite và evaluation_report.md. Bộ kiểm thử metrics/dataset, Unicode và app hiện có: 34 passed. compileall thành công. pip check: không có dependency lỗi.

Rà soát các bề mặt: không tìm thấy chuỗi khớp với mẫu credential phổ biến trong mã nguồn/cấu hình/docs đã quét; logs/ chỉ có .gitkeep. .gitignore loại .env, uploads, vector DB, SQLite, logs, cache model và môi trường Python khỏi chia sẻ thông thường.

Tài liệu demo, dàn ý thuyết trình và 22 câu hỏi phỏng vấn đã thêm.

Kiểm chứng tái lập

powershell
$env:HF_HUB_OFFLINE='1'
$env:TRANSFORMERS_OFFLINE='1'
.\.venv\Scripts\python.exe -m evaluation.evaluate --offline --top-k 5
.\.venv\Scripts\python.exe -m compileall -q .
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m pip check
Phạm vi / rủi ro còn lại
Đánh giá dùng dữ liệu tổng hợp, chạy trên một máy/CPU; chưa benchmark thực, chưa có đánh giá người dùng hoặc generation. Secret scan chỉ là tìm mẫu, không phải kiểm toán bảo mật toàn diện. Chưa có auth, encryption-at-rest, OCR, hiệu chỉnh ngưỡng abstention hay loại bỏ prompt injection. Không có OpenAI API request.

Quyết định
Milestone 4 hoàn tất. Không triển khai Milestone 5 hoặc thay đổi ngoài phạm vi trước khi người dùng phê duyệt riêng.