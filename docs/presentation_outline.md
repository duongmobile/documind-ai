Đề xuất thuyết trình portfolio (10 slide)
1. DocuMind AI – Trợ lý tài liệu có căn cứ: Giới thiệu dự án, phạm vi MVP và nhóm người dùng mục tiêu.

2. Vấn đề cần giải quyết: Tìm kiếm bằng từ khóa còn hạn chế về ngữ nghĩa; câu trả lời do AI tạo ra thiếu nguồn tham chiếu, gây khó khăn cho việc kiểm chứng.

3. Demo ngắn: Minh họa quy trình tải lên tài liệu PDF/TXT, tìm kiếm nội dung, đặt câu hỏi và nhận câu trả lời kèm trích dẫn nguồn.

4. Kiến trúc hệ thống: Giới thiệu các thành phần chính: Streamlit, các dịch vụ xử lý, mô hình E5 Multilingual, ChromaDB, SQLite và cơ chế lưu trữ cục bộ.

5. Quy trình Ingestion: Kiểm tra đầu vào → Trích xuất nội dung theo trang → Chia nhỏ văn bản (Chunking) → Tạo Embedding → Ghi và xác minh Vector → Cập nhật trạng thái Processed.

6. Retrieval/RAG: Sử dụng prefix phù hợp với mô hình E5, tìm kiếm Cosine Similarity theo Top-K, giới hạn Context, kiểm tra ID bằng chứng để hiển thị Citation. Lịch sử hội thoại không được xem là nguồn bằng chứng.

7. Đánh giá hiệu năng: Sử dụng bộ dữ liệu song ngữ tổng hợp để đánh giá Precision@K, Recall@K, MRR, nDCG và Latency. Số liệu phải được trích dẫn từ docs/evaluation_report.md. Nếu chưa có kết quả đo, cần ghi rõ là chưa thực hiện đánh giá. Phân biệt kết quả Retrieval với chất lượng Generation.

8. An toàn và quyền riêng tư: Mặc định tắt tích hợp OpenAI, chỉ kích hoạt khi người dùng chủ động đồng ý (Opt-in). Giới hạn dung lượng tải lên, xử lý dữ liệu đầu vào không đáng tin cậy và công khai các rủi ro còn tồn tại như Prompt Injection, thiếu cơ chế xác thực (Authentication) và mã hóa (Encryption).

9. Đánh đổi và giới hạn: Ưu tiên CPU và kiến trúc Local-first; chưa hỗ trợ OCR, Hybrid Search và Reranking. SQLite và ChromaDB chưa có cơ chế giao dịch đồng bộ (Distributed Transaction). Bộ benchmark hiện tại chưa đại diện đầy đủ cho hành vi người dùng thực tế.

10. Roadmap và bài học kinh nghiệm: Tập trung vào kiểm thử dữ liệu, cơ chế phục hồi lỗi (Recovery), hiệu chỉnh Retrieval, giám sát hệ thống (Observability) và xác thực người dùng. Phân biệt rõ các tính năng đã hoàn thành với những hạng mục mới chỉ nằm trong kế hoạch phát triển.

Nguyên tắc trình bày
Tính trung thực: Mọi số liệu đánh giá phải được trích dẫn từ docs/evaluation_report.md. Không tự tạo hoặc ước lượng kết quả benchmark.

Tính minh bạch: Ghi rõ bộ dữ liệu đánh giá là dữ liệu tổng hợp (Synthetic Dataset), không phải dữ liệu người dùng thực tế.

Phạm vi đánh giá: Nếu chưa đo chất lượng Generation, cần ghi rõ chưa đánh giá Generation; không suy diễn chất lượng câu trả lời từ các chỉ số Retrieval.

Quyền riêng tư: Không sử dụng dữ liệu cá nhân trong phần demo.

Tích hợp AI: Không gửi tài liệu hoặc dữ liệu người dùng đến OpenAI nếu chưa có sự chấp thuận riêng.

Trạng thái phát triển: Không giới thiệu các hạng mục trong Roadmap như những tính năng đã hoàn thành.