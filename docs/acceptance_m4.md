# Nghiệm thu Milestone 4 – Đánh giá, kiểm thử và bảo mật

**Trạng thái: hoàn tất; các số liệu đã được đo lại sau khi sửa lỗi Unicode.**

## Kết quả

- Bộ dữ liệu tổng hợp song ngữ gồm 20 câu hỏi (17 answerable, 3 unanswerable) và 17 tài liệu.
- Kiểm tra phát hiện câu hỏi và văn bản corpus tiếng Việt trước đây đã bị thay dấu bằng ký tự `?` thật, không phải lỗi hiển thị. Vì vậy, kết quả ngày 2026-12-08 không phản ánh corpus tiếng Việt hợp lệ; không nên dùng các metric cũ để so sánh chất lượng retrieval.
- Đã khôi phục Unicode cho câu hỏi/corpus và chạy lại E5 offline trên CPU, Top-K=5, ngày 2026-12-14; không gọi OpenAI.
- Kết quả đã đo: Precision@5 **0.2000**, Recall@5 **1.0000**, MRR@5 **0.9265**, nDCG@5 **0.9448**, Top-1 accuracy **0.8824** trên 17 truy vấn answerable.
- Theo ngôn ngữ, MRR: EN **1.0000**, VI **0.8750**; nDCG: EN **1.0000**, VI **0.9062**. Latency retrieval trung bình **92.59 ms**, median **88.91 ms** trên 20 truy vấn.
- Kết quả lưu trong SQLite và [`evaluation_report.md`](evaluation_report.md). Synthetic corpus nhỏ chỉ là smoke evaluation, không phải benchmark thực; không đánh giá generation. Precision@5 bằng 0.20 là do một tài liệu liên quan trong 5 kết quả, không phải tỷ lệ chính xác của câu trả lời.

## Tái lập

```powershell
$env:HF_HUB_OFFLINE='1'
$env:TRANSFORMERS_OFFLINE='1'
.\.venv\Scripts\python.exe -m evaluation.evaluate --offline --top-k 5
```

## Phạm vi và rủi ro còn lại

Kết quả mới thay thế lần đo trước. Dataset/corpus vẫn nhỏ và tổng hợp, không đại diện hiệu năng ngoài tập này. Ba truy vấn unanswerable không được chấm ranking; chưa đo answer correctness, abstention hay an toàn. Rà soát secret chỉ dùng mẫu phổ biến, không phải kiểm toán bảo mật toàn diện.
