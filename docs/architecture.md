# Kiến trúc DocuMind AI

```mermaid
flowchart LR
 U[Người dùng] --> UI[Streamlit]
 UI --> S[Dịch vụ ứng dụng]
 S --> C[Lõi AI: trích xuất, chia đoạn, nhúng, truy xuất, RAG]
 S --> DB[(SQLite: metadata, lịch sử, đánh giá)]
 C --> V[(ChromaDB: vector và khóa lọc)]
 S --> FS[(Tệp gốc theo UUID)]
```

```mermaid
flowchart LR
 A[PDF/TXT] --> B[Kiểm tra phần mở rộng, chữ ký, UTF-8, dung lượng]
 B --> C[Trích xuất theo trang]
 C --> D[Làm sạch và chia đoạn]
 D --> E[Sentence Transformers E5]
 E --> F[ChromaDB]
 F --> G[Xác minh vector]
 G --> H[SQLite: nội dung, metadata và trạng thái]
 H --> I[Chỉ hiện tài liệu processed]
```

```mermaid
flowchart LR
 Q[Câu hỏi mới] --> E[Nhúng truy vấn]
 E --> R[Top-K vector theo tài liệu chọn]
 R --> S[SQLite hydrate nguồn]
 S --> X[Context JSON có ID, giới hạn ký tự]
 X --> L[OpenAI, opt-in]
 L --> V[Parse schema và đối chiếu ID]
 V --> O[Trả lời + citation SQLite hoặc từ chối an toàn]
```

```mermaid
erDiagram
 DOCUMENTS ||--o{ CHUNKS : contains
 CONVERSATIONS ||--o{ MESSAGES : contains
```

## Phân lớp

- **Presentation:** `app.py` định tuyến các trang Streamlit; `ui/` chỉ trình bày và gọi dịch vụ.
- **Application services:** `services/chat_service.py` lắp dependency; `document_service.py` điều phối ingestion/trạng thái; `history.py` lưu hội thoại; `dashboard.py` truy vấn số liệu.
- **AI core:** `core/` kiểm tra/trích xuất tệp, chia đoạn theo trang, nhúng E5, tìm vector, dựng context, gọi OpenAI có cấu trúc và kiểm tra citation.
- **Persistence:** SQLite là nguồn dữ liệu chuẩn cho metadata, văn bản chunk, hội thoại, ID nguồn và evaluation. ChromaDB giữ vector và document ID phục vụ lọc. Tệp gốc tại `data/uploads/<UUID>.<ext>`.

## Lý do chọn RAG và luồng bằng chứng

RAG truy xuất các đoạn liên quan ở mỗi câu hỏi, thay vì mặc định gửi toàn bộ tài liệu. Có thể lọc nguồn và đính kèm trang/chunk. Mỗi lượt truy vấn lại bằng chứng; lịch sử không phải sự kiện. Context là JSON có ID nguồn, giới hạn độ dài, loại đoạn trùng. Văn bản tài liệu được coi là dữ liệu không tin cậy. Citation được resolve từ SQLite và chỉ hợp lệ nếu ID nằm trong context của câu hỏi hiện tại.

E5 multilingual chạy cục bộ, prefix `query: `/`passage: `, revision/dimension được ghim, chuẩn hóa L2 và cosine. Nạp model lười; cho phép tải model là cấu hình riêng. Không có ngưỡng tin cậy đã hiệu chỉnh; đoạn gần nhất không nhất thiết đủ bằng chứng. Retrieval metrics chưa đo.

## Nhất quán, riêng tư và rủi ro

SQLite và Chroma không chia sẻ transaction. Ingestion dùng trạng thái `processing`, xác minh vector, rồi ghi chunks/trạng thái `processed` trong transaction SQLite. Chỉ tài liệu `processed` được truy xuất. Khi lỗi, ứng dụng thử bù trừ vector và đánh dấu `failed`. Mất tiến trình đột ngột vẫn cần khôi phục thủ công.

Xóa tài liệu xóa vector trước, rồi tệp gốc theo UUID và hàng SQLite; nếu xóa vector thất bại thì giữ metadata để thử lại. SQLite cascade xóa chunk. Các tin nhắn trỏ tới nguồn đã xóa được giữ, nhưng UI báo nguồn không còn. Hội thoại rỗng được giữ; chưa có chức năng xóa hội thoại.

OpenAI mặc định tắt. Dù có API key, chỉ bật khi `OPENAI_ENABLED=true` và người dùng đồng ý trong UI. Chỉ câu hỏi cùng đoạn context được gửi, nhưng một chunk có thể chứa toàn bộ tài liệu ngắn. Provider xử lý dữ liệu theo chính sách của họ. Không gửi tệp gốc, không ghi nội dung tài liệu vào log. Citation xác minh nguồn chứ không chứng minh từng mệnh đề; prompt injection chưa được loại trừ.

PDF scan không có text layer bị từ chối; OCR, hybrid search, reranking, auth, benchmark, đa người dùng, xử lý phân tán và backup tự động chưa có. Sản phẩm hiện nhắm người dùng cục bộ đơn lẻ.

Chi tiết trạng thái và tái chạy: [nghiệm thu M2](acceptance_m2.md), [nghiệm thu M3](acceptance_m3.md).
