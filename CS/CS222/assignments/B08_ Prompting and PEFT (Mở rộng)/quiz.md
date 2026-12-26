# Quiz: Prompting & PEFT (Mở rộng)

Câu hỏi và đáp án đúng, trích từ file kết quả Wayground (file xuất không có các lựa chọn sai).

1. GEPA tối ưu điều gì trong hệ thống nhiều LLM (Compound AI System)?

   **Đáp án:** Các prompt (π) của từng module, giữ đóng băng trọng số θ của mô hình gốc

2. Cơ chế chọn lọc trên biên Pareto (Pareto frontier) của GEPA giữ lại những ứng viên nào?

   **Đáp án:** Các ứng viên đạt điểm cao nhất trên ít nhất một mẫu dữ liệu (không bị thống trị hoàn toàn)

3. Trong bước Reflective Prompt Mutation, GEPA chẩn đoán lỗi của module π_i dựa trên gì?

   **Đáp án:** Execution traces và phản hồi lỗi f từ lần chạy thử minibatch

4. Minibatch Gating trong GEPA có tác dụng gì?

   **Đáp án:** Chạy thử ứng viên mới trên chính minibatch M; nếu điểm không tăng thì loại bỏ ngay để tiết kiệm Rollout Budget

5. Điểm mạnh cốt lõi của GEPA so với GRPO là gì?

   **Đáp án:** GEPA đọc trực tiếp execution traces để biết vì sao sai và cần ít lượt rollout hơn hẳn GRPO

6. Text-to-LoRA (T2L) tạo ra gì từ một mô tả tác vụ bằng ngôn ngữ tự nhiên?

   **Đáp án:** Các ma trận adapter LoRA cho mô hình ngôn ngữ, sinh ra trong một lượt forward của hypernetwork

7. Vì sao T2L thêm thông tin 'layer thứ mấy' và 'module key hay value' vào đầu vào của hypernetwork?

   **Đáp án:** Để giảm số tham số đầu ra: thay vì sinh toàn bộ 64 cặp (A, B) cùng lúc, hypernetwork sinh từng cặp theo điều kiện lớp và module

8. T2L dùng text encoder nào và vì sao?

   **Đáp án:** gte-large-en, vì tại thời điểm công bố nó mạnh và nhẹ (khoảng 400M tham số)

9. Khi huấn luyện hypernetwork của T2L, phương pháp nào cho kết quả tốt hơn Reconstruction và vì sao?

   **Đáp án:** SFT, vì Reconstruction thiếu đồng nhất về nghiệm tối ưu và MSE không biểu diễn được độ tốt thực tế của mô hình

10. Theo bài toán Downstream Task Adaptation, đầu ra của một mô hình M trên input x phụ thuộc vào những thành phần nào?

    **Đáp án:** Phụ thuộc vào cả prompt π và phần cập nhật trọng số Δθ: y = M(x; π, θ₀ + Δθ)
