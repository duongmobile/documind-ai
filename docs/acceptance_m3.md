# Nghiệm thu Milestone 3 — Giao diện và luồng sản phẩm

| Hạng mục | Trạng thái | Bằng chứng |
|---|---|---|
| Dashboard số liệu thật từ SQLite | Unit tested, render-tested | Đếm tài liệu, trạng thái, trang và câu hỏi từ DB. |
| Upload PDF/TXT, kiểm tra, trạng thái, thư viện | Implemented, render-tested | Streamlit uploader nhiều tệp; validate backend; chỉ mục qua DocumentService. Dịch vụ ingestion có tích hợp test ở M2, nhưng chưa thực hiện tải tệp thủ công qua trình duyệt. |
| Xóa tài liệu | Unit tested | UI yêu cầu xác nhận; vector xóa trước, DB sau; xóa tệp theo UUID và cascade chunks. |
| Semantic search, lọc tài liệu, nguồn | Implemented, render-tested | Form gọi Retriever, hiển thị điểm cosine, trang/chunk/passages. Lõi đã kiểm thử Chroma + E5 ở M2. |
| Chat và lịch sử | Implemented, render-tested | Lịch sử SQLite; mỗi lượt truy xuất bằng chứng mới; citation được hydrate từ SQLite, không dùng lịch sử làm bằng chứng. |
| Chat OpenAI | Implemented, mocked | Mặc định tắt. Cần API key, `OPENAI_ENABLED=true`, checkbox đồng ý chia sẻ trong UI; chưa gọi API thật. |
| Evaluation dashboard | Implemented, render-tested | Chỉ hiện run đo lường đã lưu; nếu rỗng hiện `No measured evaluation results available.` |
| Điều hướng Streamlit | Integration tested | AppTest chuyển qua cả 5 trang không lỗi; suite hiện có 26 kiểm thử đạt. HTTP health endpoint đã trả 200 trong smoke test. |
| Xác thực / nhiều người dùng | Deferred | Ứng dụng cục bộ một người dùng; chưa có đăng nhập/phân quyền. |

## Khởi chạy

```powershell
.\.venv\Scripts\Activate.ps1
Copy-Item .env.example .env # lần đầu; để OPENAI_ENABLED=false
streamlit run app.py
```

Tệp `.env` đọc từ thư mục dự án. Model E5 tải tự động tắt mặc định; tải model cần được cho phép và cache theo revision đã ghim. Chat có thể phát sinh chi phí; chỉ bật sau khi quyết định rõ về việc gửi câu hỏi và các đoạn trích tới OpenAI.

## Giới hạn

Chưa có benchmark retrieval, đánh giá chất lượng câu trả lời live hoặc thử nghiệm usability. AppTest và HTTP health xác nhận khởi chạy/render, không thay cho kiểm thử tương tác đầy đủ trên trình duyệt. Chưa có biểu đồ đánh giá vì chưa có số đo.
