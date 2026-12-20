# DocuMind AI

**Trợ lý tài liệu thông minh — biến tài liệu dài thành câu trả lời có căn cứ.** Đây là MVP portfolio chạy cục bộ: lập chỉ mục PDF/TXT, tìm kiếm ngữ nghĩa bằng Sentence Transformers và ChromaDB, metadata/lịch sử bằng SQLite, giao diện Streamlit, cùng RAG có đối chiếu ID nguồn.

## Tính năng hiện có

- PDF có text layer và TXT UTF-8; giữ số trang, làm sạch Unicode, kiểm tra loại tệp/dung lượng và lưu dưới UUID.
- Embedding `intfloat/multilingual-e5-base` revision ghim, CPU, E5 query/passage prefixes; ChromaDB persistent và cosine retrieval.
- SQLite là nguồn chuẩn cho nội dung chunk và citation. Lọc theo tài liệu, top-K, citation hiện hành và xử lý thiếu nguồn an toàn.
- Giao diện Dashboard, Tài liệu, Trợ lý, Tìm kiếm, Đánh giá; lịch sử hội thoại cục bộ.
- Dataset tổng hợp song ngữ 20 câu, gồm câu trả lời được và không được; Precision@K, Recall@K, MRR@K, nDCG@K.

## Kiến trúc

Streamlit → dịch vụ ứng dụng → lõi trích xuất/chunk/embedding/retrieval/RAG. SQLite lưu metadata, đoạn văn, hội thoại, đánh giá; Chroma lưu vector và khóa lọc; tệp gốc đặt tên bằng UUID. Sơ đồ, luồng ingestion/RAG, quyết định và rủi ro tại [`docs/architecture.md`](docs/architecture.md).

## Yêu cầu và cài đặt

Dự án đã được kiểm tra trên Windows x64 với Python 3.14.6 trong `.venv`; các dependency trực tiếp được ghim trong `requirements.txt`.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Có thể dùng Python 3.14 nếu wheel tương thích có sẵn cho các dependency. Không dùng virtualenv thuộc dự án khác.

### Model embedding

Model E5 được nạp lười. Trọng số không thuộc Git và việc tải tự động tắt mặc định. Nếu chưa có model trong cache, bật `EMBEDDING_ALLOW_DOWNLOAD=true` một lần trong `.env` và chạy tìm kiếm/evaluation trong môi trường có mạng. Phiên bản model và 768 chiều cần giữ nhất quán với Chroma collection; thay revision/model cần lập chỉ mục lại bằng kho vector mới. CPU được hỗ trợ nhưng tốc độ tùy máy.

### Chạy ứng dụng

```powershell
streamlit run app.py
```

Dashboard và thư viện hoạt động cục bộ. Lần đầu dùng tìm kiếm cần model trong cache. PDF scan/OCR chưa hỗ trợ.

### OpenAI (tùy chọn, có thể tính phí)

Mặc định `OPENAI_ENABLED=false`. Muốn sử dụng chat: đặt `OPENAI_API_KEY` trong `.env`, bật `OPENAI_ENABLED=true`, mở ứng dụng và đồng ý trong checkbox trước khi gửi. Request chỉ gồm câu hỏi hiện tại và các đoạn truy xuất, nhưng đoạn trích có thể bao phủ toàn bộ một tài liệu ngắn. Nội dung được gửi sẽ chịu chính sách của nhà cung cấp. Không bật nếu chưa cân nhắc quyền chia sẻ và chi phí. Có khóa API không tự động có nghĩa là đã bật hoặc được người dùng đồng ý.

## Kiểm thử

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Kiểm thử không dùng khóa API và không tải model lớn. Evaluation retrieval tùy chọn cần model trong cache và không gọi OpenAI:

```powershell
.\.venv\Scripts\python.exe -m evaluation.evaluate --offline
```

Lệnh đánh giá dùng thư mục tạm cho corpus/vector, không thêm tài liệu tổng hợp vào thư viện người dùng; chỉ bản ghi metric được thêm vào SQLite và `docs/evaluation_report.md`. Dữ liệu tổng hợp không đại diện benchmark thực tế.

## Đánh giá

Khi đã chạy, metric retrieval tổng hợp và cấu hình có trong [`docs/evaluation_report.md`](docs/evaluation_report.md); trước khi chạy ghi rõ: **No measured evaluation results available.** Dataset/corpus tại `evaluation/`. Metrics đo thứ hạng truy xuất, không đo độ chính xác câu trả lời hay an toàn generation. Các truy vấn không trả lời được được ghi nhận nhưng loại khỏi metric ranking. Kết quả không phải benchmark bên ngoài.

## Bảo mật và riêng tư

- Không commit `.env`, upload, SQLite, vector DB, log hoặc cache model (xem `.gitignore`). Không ghi API key hoặc nội dung tài liệu vào log.
- Tệp được giới hạn loại/size, kiểm tra chữ ký PDF và UTF-8 TXT, đặt tên nội bộ bằng UUID; nội dung upload không được thực thi.
- SQLite và Chroma không có transaction chung; trạng thái giúp ẩn tài liệu chưa xử lý. Hỏng/crash vẫn có thể để lại trạng thái cần phục hồi thủ công.
- Trích dẫn xác nhận chunk ID đến từ bằng chứng hiện tại, không chứng minh câu trả lời đúng. Prompt injection chưa được loại bỏ hoàn toàn.
- Ứng dụng cục bộ một người dùng; chưa có authentication, mã hóa-at-rest hoặc kiểm toán độc lập. Bảo vệ thiết bị và bản sao lưu dữ liệu là trách nhiệm người dùng.

## Hạn chế và cải tiến tương lai

Chưa có OCR, hybrid search, reranking, benchmark dữ liệu thực, multi-user auth, orchestration phân tán, migration nâng cao, backup automation hoặc monitoring nâng cao. Chưa có kiểm thử live OpenAI hoặc đánh giá bởi người dùng.

## Chuẩn bị demo và phỏng vấn

- Kịch bản demo 3–5 phút: [`docs/demo_script.md`](docs/demo_script.md).
- 8–10 slide thuyết trình: [`docs/presentation_outline.md`](docs/presentation_outline.md).
- Câu hỏi và trả lời kỹ thuật: [`docs/interview_preparation.md`](docs/interview_preparation.md).
- Trạng thái nghiệm thu: [`docs/acceptance_m2.md`](docs/acceptance_m2.md), [`docs/acceptance_m3.md`](docs/acceptance_m3.md), [`docs/acceptance_m4.md`](docs/acceptance_m4.md), [`docs/acceptance_m6.md`](docs/acceptance_m6.md).

Không tạo commit hoặc push GitHub trong các milestone này.
