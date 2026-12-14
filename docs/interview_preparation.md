Chuẩn bị phỏng vấn kỹ thuật – DocuMind AI
1. Tại sao sử dụng RAG?
RAG (Retrieval-Augmented Generation) cho phép hệ thống truy xuất những đoạn tài liệu liên quan đến câu hỏi trước khi tạo câu trả lời. Cách tiếp cận này giúp cung cấp nguồn tham chiếu để người dùng kiểm chứng, thay vì đưa toàn bộ tài liệu vào prompt.

2. Tại sao E5 cần prefix?
Mô hình E5 sử dụng prefix để phân biệt mục đích của văn bản đầu vào:

query:  dành cho câu truy vấn.

passage:  dành cho các đoạn tài liệu.

Cần duy trì tính nhất quán về model, revision và số chiều embedding trong toàn bộ pipeline.

3. Tại sao chọn Multilingual E5?
MVP cần hỗ trợ cả tiếng Việt và tiếng Anh bằng một mô hình embedding duy nhất. Multilingual E5 là lựa chọn phù hợp cho mục tiêu này. Tuy nhiên, hiệu năng thực tế cần được đánh giá trên corpus phù hợp trước khi đưa ra kết luận về chất lượng.

4. ChromaDB và SQLite đảm nhiệm vai trò gì?
Hai thành phần có nhiệm vụ khác nhau:

ChromaDB: Lưu trữ vector embedding và hỗ trợ tìm kiếm tương đồng.

SQLite: Là nguồn dữ liệu chuẩn (Source of Truth) cho metadata, nội dung chunk, lịch sử và thông tin citation.

Việc phân chia giúp hệ thống quản lý dữ liệu có cấu trúc và dữ liệu vector riêng biệt.

5. Citation được kiểm soát như thế nào?
Giao diện lấy thông tin nguồn từ SQLite và kiểm tra ID citation có thuộc context được truy xuất trong lượt hỏi hiện tại hay không.

Lịch sử hội thoại không được xem là bằng chứng. Tuy nhiên, việc kiểm tra ID chỉ xác nhận nguồn tham chiếu tồn tại và hợp lệ, không chứng minh nội dung câu trả lời hoàn toàn chính xác.

6. Chunking ảnh hưởng như thế nào đến Retrieval?
Kích thước chunk ảnh hưởng trực tiếp đến chất lượng truy xuất:

Chunk quá nhỏ có thể làm mất ngữ cảnh.

Chunk quá lớn có thể chứa nhiều thông tin không liên quan và tiêu tốn context.

Overlap giúp duy trì ngữ cảnh giữa các đoạn liền kề nhưng cũng làm tăng dung lượng lưu trữ.

Kích thước chunk và overlap cần được hiệu chỉnh dựa trên dữ liệu đánh giá thực tế.

7. Tại sao sử dụng Cosine Similarity?
Cosine Similarity được sử dụng để đo mức độ tương đồng về hướng giữa hai vector embedding.

Collection được cấu hình với metric cosine. Điểm tương đồng được dùng để xếp hạng kết quả, không phải xác suất câu trả lời đúng.

8. Precision@K và Recall@K là gì?
Precision@K: Tỷ lệ kết quả liên quan trong K kết quả được truy xuất đầu tiên.

Recall@K: Tỷ lệ tài liệu liên quan được tìm thấy trong K kết quả đầu tiên so với tổng số tài liệu liên quan.

Hai chỉ số giúp đánh giá độ chính xác và độ bao phủ của hệ thống Retrieval.

9. MRR và nDCG đo lường điều gì?
MRR (Mean Reciprocal Rank): Đánh giá thứ hạng xuất hiện của kết quả liên quan đầu tiên. Kết quả xuất hiện càng sớm thì điểm càng cao.

nDCG (Normalized Discounted Cumulative Gain): Đánh giá chất lượng xếp hạng dựa trên mức độ liên quan của kết quả, đồng thời giảm trọng số của những kết quả xuất hiện ở vị trí thấp hơn.

10. Benchmark hiện tại có đại diện cho môi trường Production không?
Chưa.

Dataset hiện tại gồm 20 truy vấn song ngữ và corpus tổng hợp. Đây là bộ dữ liệu phục vụ kiểm thử ban đầu, chưa đủ đại diện cho hành vi người dùng thực tế.

Để đánh giá sát Production hơn, cần bổ sung dữ liệu thực tế đã được ẩn danh, gán nhãn và đánh giá với sự tham gia của người dùng.

11. Evaluation hiện tại có đánh giá độ chính xác của câu trả lời không?
Chưa.

Evaluation hiện tại chỉ đánh giá thứ hạng kết quả Retrieval thông qua các chỉ số như Precision@K, Recall@K, MRR và nDCG.

Chưa có bước đánh giá Generation nên không thể kết luận về độ chính xác, tính đầy đủ hoặc mức độ bám sát nguồn của câu trả lời do AI tạo ra.

12. Hệ thống xử lý câu hỏi không có câu trả lời như thế nào?
Dataset có chứa các trường hợp không thể trả lời (Unanswerable Queries), nhưng hiện tại chưa đánh giá riêng khả năng từ chối trả lời của hệ thống.

Hướng cải tiến là bổ sung cơ chế Abstention với ngưỡng được hiệu chỉnh trên dữ liệu đánh giá, đồng thời đo lường:

False Accept: Hệ thống trả lời dù không có đủ bằng chứng.

False Reject: Hệ thống từ chối dù có đủ bằng chứng.

13. Khi nào OpenAI được kích hoạt?
Tích hợp OpenAI mặc định bị tắt. Người dùng cần chủ động cấu hình cho phép sử dụng, cung cấp API key và xác nhận đồng ý rõ ràng trên giao diện.

Khi được kích hoạt, câu hỏi và context liên quan có thể được gửi đến nhà cung cấp bên ngoài. Điều này có thể phát sinh chi phí API và rủi ro chia sẻ dữ liệu, vì vậy cần thông báo rõ cho người dùng trước khi sử dụng.

14. Prompt Injection đã được giải quyết chưa?
Chưa được giải quyết triệt để.

Tài liệu tải lên được xem là dữ liệu không đáng tin cậy (Untrusted Input). Các cơ chế như Citation và JSON Schema giúp kiểm soát cấu trúc đầu ra và nguồn tham chiếu, nhưng không thể loại bỏ hoàn toàn nguy cơ Prompt Injection.

Cần bổ sung các biện pháp bảo vệ ở cấp độ xử lý dữ liệu, prompt, quyền truy cập và kiểm soát đầu ra.

15. Hệ thống kiểm tra file tải lên như thế nào?
Hệ thống áp dụng một số biện pháp kiểm tra đầu vào:

Chỉ cho phép định dạng PDF và TXT thông qua whitelist.

Giới hạn dung lượng file tải lên.

Kiểm tra chữ ký file PDF.

Kiểm tra và giải mã nội dung TXT theo UTF-8.

Các biện pháp này giúp hạn chế đầu vào không hợp lệ nhưng không thay thế được antivirus, sandbox hoặc quy trình kiểm tra bảo mật chuyên sâu.

16. Hệ thống có xử lý PDF scan không?
Chưa.

Phiên bản hiện tại chủ yếu xử lý PDF có lớp văn bản (Text-based PDF). PDF scan cần tích hợp OCR để nhận dạng nội dung hình ảnh thành văn bản.

Sau khi bổ sung OCR, cần kiểm tra chất lượng nhận dạng và lưu ý nguồn gốc nội dung OCR trước khi đưa vào indexing.

17. Điều gì xảy ra nếu ChromaDB ghi thành công nhưng SQLite thất bại?
ChromaDB và SQLite không có transaction chung, vì vậy không thể đảm bảo tính nguyên tử giữa hai hệ thống.

Pipeline hiện tại sử dụng trạng thái xử lý và cơ chế bù trừ khi phát hiện lỗi. Tuy nhiên, nếu ứng dụng bị dừng đột ngột, có thể xuất hiện trạng thái không đồng bộ giữa vector và metadata.

Hướng cải tiến là xây dựng cơ chế reconciliation, recovery và retry để phát hiện và xử lý dữ liệu không nhất quán.

18. Hệ thống đã có Authentication và Encryption-at-Rest chưa?
Chưa.

Đây là ứng dụng local-first, hướng đến kịch bản sử dụng cục bộ với một người dùng.

Phiên bản hiện tại chưa phù hợp để triển khai cho nhiều người dùng hoặc xử lý dữ liệu nhạy cảm nếu chưa bổ sung các cơ chế như:

Authentication và Authorization.

Mã hóa dữ liệu khi lưu trữ (Encryption-at-Rest).

Quản lý quyền truy cập tài liệu.

Sao lưu và khôi phục dữ liệu an toàn.

19. Tại sao các bài kiểm thử sử dụng Mock OpenAI?
Mock OpenAI giúp kiểm thử có tính xác định (Deterministic), không phụ thuộc vào dịch vụ bên ngoài và không phát sinh chi phí API.

Cách tiếp cận này cũng tránh gửi dữ liệu kiểm thử ra ngoài.

Nếu cần xác minh tích hợp với nhà cung cấp thực tế, cần xây dựng bộ Integration Test riêng, có sự đồng ý rõ ràng và sử dụng môi trường kiểm thử được kiểm soát.

20. Những cải tiến tiếp theo là gì?
Các hướng phát triển được ưu tiên theo mức độ rủi ro và nhu cầu:

Xây dựng benchmark có dữ liệu thực tế và được gán nhãn.

Hiệu chỉnh cơ chế Abstention.

Thử nghiệm Hybrid Retrieval và Reranking.

Bổ sung OCR cho PDF scan.

Cải thiện Migration, Recovery và đồng bộ dữ liệu.

Bổ sung Authentication và Encryption.

Xây dựng Backup, Monitoring và Observability.

Đây là các hạng mục trong kế hoạch phát triển, không phải những tính năng đã hoàn thành.

21. Làm thế nào để tái tạo kết quả Evaluation?
Để đảm bảo khả năng tái lập kết quả (Reproducibility), cần cố định:

Phiên bản các thư viện phụ thuộc (Dependency Versions).

Phiên bản mô hình (Model Revision).

Cấu hình và cache của mô hình.

Dataset sử dụng trong đánh giá.

Tham số Retrieval và cấu hình chạy.

Lệnh chạy đánh giá offline:


bash
python -m evaluation.evaluate --offline
Báo cáo cần lưu lại cấu hình đánh giá, thời điểm thực hiện và kết quả tương ứng để có thể đối chiếu giữa các lần chạy.

22. Latency trong Evaluation bao gồm những gì?
Latency hiện tại đo thời gian Retrieval cho mỗi truy vấn sau khi quá trình Ingestion và khởi tạo mô hình đã hoàn tất.

Chỉ số này không bao gồm thời gian tải mô hình và không phản ánh toàn bộ thời gian xử lý từ đầu đến cuối (End-to-End Latency) trong môi trường Production.