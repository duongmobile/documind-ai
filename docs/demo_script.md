# Kịch bản demo DocuMind AI (3–5 phút)

## Trước buổi demo
- Khởi chạy `streamlit run app.py`; dùng dữ liệu tổng hợp, không tải tài liệu riêng tư.
- Xác nhận E5 đã có trong cache. Giữ `OPENAI_ENABLED=false` để demo không cần khóa/API.
- Có sẵn PDF/TXT mẫu có nội dung bạn được phép chia sẻ; nếu chưa, dùng bộ dữ liệu tổng hợp trong `evaluation/` cho phần đánh giá.

## Luồng trình diễn
1. **Bài toán (20 giây):** tìm thông tin trong tài liệu dài, cần nguồn để người dùng tự kiểm tra.
2. **Thư viện (45 giây):** tải PDF có text layer hoặc TXT UTF-8; chỉ rõ trạng thái xử lý, trang và kiểm tra đầu vào. Cho thấy trạng thái lỗi được hiển thị thay vì lập chỉ mục một phần.
3. **Tìm kiếm (45 giây):** đặt câu hỏi cụ thể, điều chỉnh Top-K/lọc tài liệu; mở kết quả để xem đoạn, trang và điểm tương đồng.
4. **Chat có căn cứ (60 giây):** hỏi câu có câu trả lời; chỉ ra citation trỏ tới chunk hiển thị. Giải thích lịch sử không được dùng thay bằng chứng mới. Khi OpenAI tắt, demo tìm kiếm vẫn hoạt động; không bật dịch vụ live trong buổi demo nếu chưa được đồng ý về dữ liệu/chi phí.
5. **Đánh giá (45 giây):** mở màn hình Evaluation và `docs/evaluation_report.md`; nếu đây là corpus tổng hợp, retrieval-only, không phải benchmark thực tế và không đo độ đúng của câu trả lời.
6. **Kiến trúc/rủi ro (30 giây):** SQLite là nguồn chuẩn cho text/citation; Chroma giữ vector; dữ liệu cục bộ; app MVP chưa có xác thực hay mã hóa-at-rest.

## Nếu có sự cố
- Model chưa cache: bỏ qua truy xuất live, trình bày report đã đo nếu có; không tuyên bố đã chạy thành công nếu chưa có report.
- Tệp scan: giải thích chưa có OCR, dùng mẫu có text layer.
- Chat không có khóa: dùng tìm kiếm và nếu OpenAI opt-in; không nhập khóa vào lúc demo.
- Dùng dữ liệu tổng hợp thay tài liệu nhạy cảm; xóa tài liệu mẫu sau demo.