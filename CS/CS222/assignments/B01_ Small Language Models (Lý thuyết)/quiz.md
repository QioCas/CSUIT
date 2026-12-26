# Quiz: Small Language Models (Lý thuyết)

Câu hỏi và đáp án đúng, trích từ file kết quả Wayground (file xuất không có các lựa chọn sai).

1. Vì sao SLM phù hợp với thiết bị có tài nguyên hạn chế?

   **Đáp án:** SLM thường cần ít bộ nhớ và tính toán hơn mô hình lớn.

2. Trong SLM dựa trên Transformer, lớp embedding có vai trò gì?

   **Đáp án:** Chuyển ID của token thành vector để đưa vào các khối Transformer.

3. Khi huấn luyện SLM sinh văn bản tự hồi quy, vì sao cần causal mask trong self-attention?

   **Đáp án:** Để dự đoán tại một vị trí không nhìn thấy các token ở vị trí sau nó.

4. Khi LLM tạo dữ liệu chứa sự kiện có thể đã lỗi thời, kỹ thuật nào giúp đưa tri thức từ nguồn ngoài vào quá trình tạo dữ liệu?

   **Đáp án:** RAG

5. Vì sao BF16 giữ được dải biểu diễn số rộng dù chỉ dùng 16 bit?

   **Đáp án:** Vì BF16 giữ exponent 8 bit như FP32.

6. Một thiết bị chỉ hỗ trợ tính toán hiệu quả trên ma trận dày đặc. Nếu muốn tăng tốc suy luận bằng cắt tỉa, lựa chọn nào phù hợp hơn?

   **Đáp án:** Loại bỏ trọn kênh hoặc attention head để tạo ma trận nhỏ hơn.

7. Một SLM dùng dữ liệu bệnh án nhạy cảm, có ít VRAM để tinh chỉnh và cần suy luận W8A8 khi kích hoạt có nhiều giá trị ngoại lai. Bộ kỹ thuật nào giải quyết đúng ba yêu cầu theo thứ tự?

   **Đáp án:** Differential Privacy; LoRA; SmoothQuant.

8. Hai mô hình được đo PPL trên cùng tập kiểm tra, tokenizer và quy trình đánh giá. Mô hình X có PPL = 12, mô hình Y có PPL = 18. Kết luận nào đúng theo metric này?

   **Đáp án:** X dự đoán token tốt hơn.

9. Mô hình A có TTFT(Time to first token) = 0,2 giây và TPOT(Time per output token) = 100 ms; mô hình B có TTFT = 0,8 giây và TPOT = 40 ms. Giả sử mỗi mô hình tạo 101 token đầu ra, TPOT áp dụng cho 100 token sau token đầu tiên. Nhận định nào đúng?

   **Đáp án:** A đưa ra token đầu tiên sớm hơn, nhưng B hoàn thành toàn bộ sớm hơn.

10. Khi đánh giá chatbot, metric nào đo thời gian từ lúc gửi yêu cầu đến khi nhận token đầu tiên?

    **Đáp án:** Time to First Token (TTFT)
