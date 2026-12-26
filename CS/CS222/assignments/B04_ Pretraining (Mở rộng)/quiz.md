# Quiz: Pretraining (Mở rộng)

Câu hỏi và đáp án đúng, trích từ file kết quả Wayground (file xuất không có các lựa chọn sai).

1. Trong phương pháp TOP-Training, mô hình/công cụ nào được sử dụng để sinh ra tập context tổng hợp (synthetic context) từ các thực thể y khoa?

   **Đáp án:** Galactica

2. Sau khi tiếp tục pre-train trên corpus tổng hợp, quy trình fine-tune mô hình trong TOP-Training trải qua các bước nào?

   **Đáp án:** Fine-tune trên tập SQuAD (mở miền) trước, sau đó fine-tune trên tập y khoa đích.

3. Để kiểm tra nghi vấn rò rỉ thông tin (information leakage) trên COVID-QA, nhóm nghiên cứu TOP-Training đã điều chỉnh thực nghiệm như thế nào?

   **Đáp án:** Chia lại dữ liệu và chỉ trích xuất thực thể từ tập train để sinh corpus pre-training.

4. Định dạng đầu ra nào đạt kết quả F1 cao nhất (92.68%) trong thí nghiệm so sánh cách biểu diễn bài toán của GPT-NER?

   **Đáp án:** Đánh dấu span bằng ký tự `@@` và `##` trực tiếp trong câu gốc

5. Phương pháp truy xuất ví dụ few-shot nào mang lại điểm F1 cao nhất cho GPT-NER (tăng vượt trội so với chọn ngẫu nhiên)?

   **Đáp án:** KNN theo cấp độ token / thực thể (Token/Entity-level KNN)

6. Mục đích chính của bước Self-Verification (tự kiểm chứng) trong GPT-NER là gì?

   **Đáp án:** Hỏi lại LLM để xác nhận từng span và giảm thiểu các dự đoán thừa (false positives).

7. Quan sát thực nghiệm cốt lõi nào về activation trong mô hình Transformer đã dẫn đến ý tưởng của phương pháp CoLA?

   **Đáp án:** Activation có rank hiệu dụng (effective rank) thấp, các trị riêng (singular values) giảm rất nhanh.

8. Công thức biến đổi một lớp trong kiến trúc CoLA là . Vai trò quan trọng của hàm đặt giữa hai ma trận và là gì?

   **Đáp án:** Tạo ra đặc trưng phi tuyến tại bottleneck, giúp mô hình biểu diễn các hàm mà phép biến đổi tuyến tính thuần túy không thể đạt được.

9. Khác biệt căn bản về mặt kiến trúc giữa CoLA và LoRA trong việc biến đổi/huấn luyện là gì?

   **Đáp án:** LoRA cộng nhánh low-rank song song với ma trận gốc đóng đóng băng; còn CoLA thay thế lớp dày đặc bằng 2 ma trận nhỏ kèm phi tuyến ngay trong đường tính toán chính để pre-train từ đầu.

10. Biến thể CoLA-M giải quyết vấn đề bộ nhớ activation trong quá trình pre-training như thế nào?

    **Đáp án:** Chỉ lưu activation nhỏ ở không gian bottleneck và tính lại (re-compute) các phần cần thiết trong bước backward pass.
