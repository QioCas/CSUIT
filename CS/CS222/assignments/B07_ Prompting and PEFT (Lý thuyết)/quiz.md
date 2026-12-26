# Quiz: Prompting & PEFT (Lý thuyết)

Câu hỏi và đáp án đúng, trích từ file kết quả Wayground (file xuất không có các lựa chọn sai).

1. Điểm khác biệt cốt lõi nhất giữa Prompting và Fine-tuning truyền thống là gì?

   **Đáp án:** Prompting điều khiển mô hình qua đầu vào và giữ nguyên tham số, còn Fine-tuning cập nhật tham số mô hình.

2. Trong các giả thuyết giải thích cơ chế In-Context Learning (ICL), giả thuyết nào cho rằng tầng Linear Self-Attention mô phỏng một bước tối ưu hóa ngay trong forward pass?

   **Đáp án:** Implicit Gradient Descent (Gradient Descent ngầm)

3. Phương pháp Self-Consistency cải thiện độ chính xác của Chain-of-Thought (CoT) bằng cách nào?

   **Đáp án:** Sinh nhiều chuỗi suy luận độc lập (với temperature > 0) rồi chọn đáp án theo đa số (majority vote).

4. Hiện tượng "Unfaithful Chain-of-Thought" (chuỗi suy luận không trung thực) đề cập đến hạn chế nào của LLM?

   **Đáp án:** Lời giải thích CoT được sinh ra không phản ánh đúng yếu tố thực sự chi phối đáp án (ví dụ bị lệch bởi gợi ý thiên lệch).

5. Khi phục vụ T tác vụ độc lập trên một mô hình tiền huấn luyện kích thước |theta_0|, PEFT giúp giảm chi phí lưu trữ từ T * |theta_0| xuống còn bao nhiêu (với |phi| << |theta_0|)?

   **Đáp án:** |theta_0| + T * |phi| (1 backbone dùng chung + T gói tham số nhỏ)

6. Theo Giả thuyết Vé số (Lottery Ticket Hypothesis), điều kiện cốt lõi nào giúp một mạng con thưa (winning ticket) tự huấn luyện từ đầu đạt chất lượng tương đương mạng gốc?

   **Đáp án:** Phải giữ lại cả cấu trúc mặt nạ thưa m lẫn đúng giá trị khởi tạo ban đầu m * theta_0.

7. Trong LoRA (Delta W = sBA), vì sao ma trận A được khởi tạo ngẫu nhiên Gaussian N(0, sigma^2) còn ma trận B được khởi tạo bằng 0?

   **Đáp án:** Để đảm bảo Delta W = 0 lúc xuất phát (giữ nguyên hành vi mô hình pre-trained) nhưng vẫn truyền được gradient.

8. Nhờ cơ chế nào mà LoRA không làm tăng độ trễ suy luận (zero added inference latency) so với mô hình gốc khi triển khai cho một tác vụ?

   **Đáp án:** Vì sau khi train, nhánh sBA có thể cộng gộp trực tiếp vào W_0 (W_merged = W_0 + sBA) thành một lớp duy nhất.

9. Điểm khác biệt kiến trúc chính giữa Prompt Tuning và Prefix Tuning thuộc nhóm Input-side PEFT là gì?

   **Đáp án:** Prompt Tuning chỉ thêm vector mềm ở tầng input embedding, còn Prefix Tuning chèn vector học được vào key/value ở mọi layer.

10. Đặc điểm nào sau đây đúng khi so sánh Adapters (Houlsby et al., 2019) với LoRA?

    **Đáp án:** Adapters chèn thêm module bottleneck phi tuyến vào trong layer nên tăng nhẹ latency, nhưng dễ ghép nhiều module (task + language adapter).
