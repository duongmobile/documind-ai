# Quyết định kỹ thuật ban đầu
- Python 3.11+, Streamlit, PyMuPDF, OpenAI SDK, Sentence Transformers, ChromaDB, SQLite, pytest; không dùng LangChain/LangGraph.
- SQLite phù hợp MVP một người dùng, triển khai cục bộ; ChromaDB giữ vector và metadata truy xuất.
- Chọn `intfloat/multilingual-e5-base` làm mặc định dự kiến cho tiếng Việt/Anh; cần kiểm chứng prefix query/passage, chất lượng và tài nguyên ở Milestone 2.
- Cấu hình qua biến môi trường; không lưu API key trong DB hoặc mã nguồn.
- Các phiên bản direct dependency được ghim tại `requirements.txt`; chưa xác minh cài đặt do Python launcher không chạy được trong môi trường.
- OCR, hybrid search, reranking, auth đa người dùng và giám sát nâng cao được hoãn.
