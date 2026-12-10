# Nghiệm thu Milestone 2 — Lõi RAG

| Hạng mục | Trạng thái | Bằng chứng |
| --- | --- | --- |
| Kiểm tra PDF/TXT, Unicode tiếng Việt và số trang | Integration tested | PyMuPDF đọc PDF mẫu ba trang, gồm một trang trắng; từ chối PDF không có lớp chữ, có mật khẩu, hoặc hỏng. Pytest kiểm tra TXT UTF-8. |
| Chia đoạn theo trang và bảo toàn nguồn | Unit tested | Chuỗi dài nhiều trang; ID ổn định theo tài liệu, nội dung, vị trí và trang. |
| SQLite, tệp gốc và chống trùng | Integration tested | SQLite cục bộ xác minh khóa ngoại, hồ sơ trùng và đường dẫn lưu theo UUID. |
| Khôi phục lập chỉ mục | Unit tested | Giả lập lỗi sau khi ghi vector, kiểm tra dọn vector và tải lại; SQLite chỉ cho truy xuất hồ sơ `processed`. |
| ChromaDB bền vững và lọc theo tài liệu | Integration tested | Ghi từ tiến trình con, đọc từ tiến trình khác; kiểm tra lọc, xóa vector mẫu và từ chối cấu hình embedding không tương thích. |
| Nhúng và truy xuất Việt–Anh | Integration tested | E5 thật trên CPU, ngoại tuyến sau khi tải trọng số: đúng kết quả đầu tiên ở hai truy vấn mẫu, mỗi chiều ngôn ngữ một truy vấn. Không phải benchmark. |
| Context giới hạn, citation và thiếu bằng chứng | Unit tested | Nguồn ngoài context, alias trùng, JSON sai hoặc thiếu ID đều không thể tạo citation đã xác thực; kiểm tra luồng SQLite/Chroma cùng bộ sinh giả lập. |
| OpenAI: timeout, retry, structured output, lỗi | Unit tested | Kiểm thử cấu hình, schema yêu cầu và opt-in bằng SDK giả lập; không gọi endpoint thật. |
| OpenAI trực tiếp | Deferred | Cần cấp quyền gửi dữ liệu và sử dụng API có thể tính phí. |
| UI, quản lý vòng đời tài liệu từ UI và đánh giá | Deferred | Các milestone tiếp theo, chưa triển khai. |

## Cấu hình và dependency

- Môi trường đã kiểm tra: Windows x64, Python 3.14.6 trong `.venv`; `pip check` không báo lỗi. Các phiên bản dependency trực tiếp ở `requirements.txt`. ChromaDB 1.5.5 có wheel Windows, thay 0.6.3 vì bản cũ yêu cầu biên dịch `chroma-hnswlib` trong môi trường này. Không cài compiler hay phần mềm hệ thống.
- `Settings.from_env()` đọc `.env` tại gốc dự án. Khóa API không có trong `repr(Settings)`; `.env`, tệp người dùng, SQLite, ChromaDB và cache model được bỏ qua bởi Git.
- Model mặc định: `intfloat/multilingual-e5-base`, revision `d128750597153bb5987e10b1c3493a34e5a4502a`, 768 chiều, `query: ` / `passage: `, L2 normalization và cosine distance. Cache: `data/model_cache/`; tải model tự động tắt mặc định. Trọng số đã tải riêng cho kiểm thử cục bộ. Đổi model/revision/cấu hình vector cần tạo kho mới và lập chỉ mục lại.
- Mặc định đoạn 800 ký tự (chồng 120, tối thiểu 1), `TOP_K=5`, context JSON tối đa 12.000 ký tự, upload tối đa 25 MiB. TXT được coi như một trang logic. Context bỏ đoạn trùng và không cắt ngang block trích dẫn.
- `OPENAI_ENABLED=false` là mặc định, kể cả khi có khóa. Chỉ bật nếu người dùng đã đồng ý gửi câu hỏi và đoạn trích sang OpenAI, kể cả trường hợp một đoạn được chọn chứa toàn bộ nội dung của một tài liệu rất ngắn, và chấp nhận chi phí có thể phát sinh. Không gửi tệp gốc hoặc đính kèm toàn bộ thư viện. Dữ liệu gửi đi chịu chính sách của nhà cung cấp.

## Vấn đề và rủi ro còn lại

- Không có giao dịch chung giữa SQLite, ChromaDB và tệp gốc. Khi bị dừng đột ngột, hồ sơ `processing` không được dùng làm nguồn; quản trị có thể dùng `Database.mark_interrupted` sau khi xác minh không còn tiến trình lập chỉ mục, rồi tải lại cùng tệp để dọn vector và chạy lại. Chưa có đối soát tự động. Tệp bản gốc có thể vẫn tồn tại nếu lỗi xảy ra sau khi ghi tệp.
- Không OCR. PDF chỉ gồm ảnh không xử lý được; PDF có cả trang ảnh và trang văn bản chỉ lập chỉ mục được phần chữ trích xuất.
- Kiểm tra ID nguồn chỉ xác minh nguồn có thật và đã đưa cho model, không chứng minh từng mệnh đề đúng. Prompt injection vẫn có thể ảnh hưởng đến câu trả lời; không có công cụ thực thi được cấp cho model.
- Chưa kiểm tra chất lượng trên bộ đánh giá; chưa kiểm tra OpenAI live. No measured evaluation results available.

## Tái chạy kiểm thử

```powershell
.\.venv\Scripts\python.exe -m pytest -q
$env:HF_HUB_OFFLINE='1'
$env:TRANSFORMERS_OFFLINE='1'
.\.venv\Scripts\python.exe -m tests.smoke_e5
```

Lệnh smoke test cần cache model đã chuẩn bị. Cả hai không gọi OpenAI.
