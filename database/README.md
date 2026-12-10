# Lược đồ dữ liệu
`schema.sql` định nghĩa SQLite dự kiến; chưa triển khai lớp truy cập DB ở Milestone 1.
`documents` 1-n `chunks`; `conversations` 1-n `messages`. Khóa ngoại bật trên mỗi kết nối. Hash tài liệu duy nhất hỗ trợ phát hiện trùng. Vector DB và SQLite không có giao dịch chung; luồng lập chỉ mục về sau phải dùng trạng thái và khả năng phục hồi, không tuyên bố tính nguyên tử xuyên hệ thống.
