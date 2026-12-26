# Quiz: Small Language Models (Mở rộng)

Câu hỏi và đáp án đúng, trích từ file kết quả Wayground (file xuất không có các lựa chọn sai).

1. Luận điểm trung tâm của Textbooks Are All You Need là gì?

   **Đáp án:** Dữ liệu chất lượng cao có thể giúp model nhỏ đạt hiệu năng rất cao

2. CodeTextbook được dùng như thế nào trong pipeline phi-1?

   **Đáp án:** Dùng cho pretraining để tạo phi-1-base

3. CodeExercises được dùng ở giai đoạn nào để tạo phi-1 hoàn chỉnh?

   **Đáp án:** Fine-tuning sau pretraining

4. Contamination trong đánh giá HumanEval có nghĩa là gì?

   **Đáp án:** Đáp án hoặc bài benchmark vô tình xuất hiện trong training data

5. Data pruning trong paper nhằm mục đích gì?

   **Đáp án:** Xóa các bài CodeExercises bị nghi giống HumanEval rồi huấn luyện lại

6. Tại sao teacher được yêu cầu sinh nhiều reasoning paths cho cùng một câu hỏi?

   **Đáp án:** Vì một trajectory có thể sai; sampling nhiều paths tăng cơ hội thu được lời giải đúng

7. Sample matching khác distribution matching ở điểm nào?

   **Đáp án:** Sample matching chỉ truyền một trajectory cụ thể; distribution matching truyền phân phối xác suất token

8. Tại sao cần tokenizer alignment trong distribution distillation?

   **Đáp án:** Vì teacher và student có thể tokenize cùng một string thành các token khác nhau

9. Dynamic programming được dùng trong tokenizer alignment để làm gì?

   **Đáp án:** Tìm alignment có tổng cost nhỏ nhất giữa chuỗi token teacher và student

10. Sau specialization, training format ảnh hưởng behavior như thế nào?

    **Đáp án:** Train bằng in-context giữ được cả in-context và zero-shot; train bằng zero-shot làm in-context suy giảm mạnh
