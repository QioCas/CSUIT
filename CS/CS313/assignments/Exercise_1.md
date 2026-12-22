Đề: 
1. Một công ty thương mại điện tử muốn phân tích dữ liệu giao dịch của hàng triệu khách hàng để dự đoán hành vi mua hàng. Hãy xác định ba vấn đề/thách thức về dữ liệu mà công ty có thể gặp phải khi thực hiện Data Mining và đề xuất cách giải quyết cho từng vấn đề.

2. Cho các thuộc tính: Age, Gender, Income, Education Level, Number of Purchases, Purchase Date. Hãy phân loại từng thuộc tính theo loại dữ liệu phù hợp và giải thích lựa chọn của bạn.

3. Một thành phố thu thập dữ liệu GPS của phương tiện giao thông theo thời gian thực. Hãy xây dựng một bài toán Spatial-temporal Data Mining dựa trên dữ liệu này, xác định dữ liệu đầu vào, quy luật cần phát hiện và lợi ích thực tế của bài toán.


---
Bài làm:
1. Một công ty thương mại điện tử muốn phân tích dữ liệu giao dịch của hàng triệu khách hàng để dự đoán hành vi mua hàng. 
Hãy xác định ba vấn đề/thách thức về dữ liệu mà công ty có thể gặp phải khi thực hiện Data Mining và đề xuất cách giải quyết cho từng vấn đề.

3 thách thức chính về dữ liệu mà công ty có thể gặp phải khi thực hiện Data mining là: 
- Kích thước dữ liệu lớn, và đòi hỏi khả năng mở rộng.
-> Các gỉai quyết: Sử dụng hệ thống lưu trữ và xử lý phân tán cho dữ liệu lớn. Ngoài ra, chọn các thuật toán phù hợp với dữ liệu lớn ví dụ như market basket analysis, ...

- Sự đa dạng của dữ liệu
-> Xây dựng quy trình tích hợp dữ liệu từ nhiều nguồn về một cấu trúc thống nhất. Bên cạnh đó, chọn phương pháp khai phá phù hợp với từng loại dữ liệu.

- Quyền riêng tư và bảo mật.
-> Ẩn danh hóa hoặc mã hóa các thông tin định danh cá nhân trước khi phân tích.
-> Chỉ thu thập và sử dụng những dữ liệu cần thiết cho mục tiêu khai phá. 
-> Phân quyền truy cập dữ liệu theo vai trò và ghi log các thao tác với dữ liệu nhạy cảm.

2. Cho các thuộc tính: Age, Gender, Income, Education Level, Number of Purchases, Purchase Date. 
Hãy phân loại từng thuộc tính theo loại dữ liệu phù hợp và giải thích lựa chọn của bạn.

- Age: Transactional data. Vì dữ liệu này thường là dữ liệu về độ tuổi của khánh hàng xuất hiện trong giao dịch chuyển khoản.

- Gender: Transactional data. Tương tự, dữ liệu về độ tuổi của khách hàng trong dữ liệu giao dịch.

- Income: Transactional data. Thu nhập là thông tin bổ sung về khách hàng và cũng nằm trong dữ liệu giao dịch.

- Education Level: Transactional data. Trình độ học vấn là thuộc tính mô tả khách hàng trong dữ liệu giao dịch.

- Number of Purchases: Transactional data. Thuộc tính này phản ánh số lần mua hàng của khách hàng trong hệ thống.

- Purchase Date: Sequence data, cụ thể là time-series data khi được phân tích theo thời gian. 


3. Một thành phố thu thập dữ liệu GPS của phương tiện giao thông theo thời gian thực. 
Hãy xây dựng một bài toán Spatial-temporal Data Mining dựa trên dữ liệu này, xác định dữ liệu đầu vào, quy luật cần phát hiện và lợi ích thực tế của bài toán.

Bài toán đề xuất: Khai phá các mẫu tắc nghẽn giao thông theo không gian và thời gian để dự đoán điểm/nút đường có nguy cơ ùn tắc.

Dữ liệu đầu vào:
- Mã phương tiện đã được ẩn danh hóa.
- Vị trí GPS gồm kinh độ và vĩ độ.
- Thời gian ghi nhận vị trí.
- Tốc độ, hướng di chuyển và trạng thái dừng/chạy của phương tiện.
- Đoạn đường hoặc nút giao thông tương ứng với vị trí GPS.
- Có thể bổ sung dữ liệu về khung giờ cao điểm, ngày trong tuần, thời tiết, sự kiện lớn hoặc tai nạn giao thông nếu có.

Quy luật/mẫu cần phát hiện:
- Các đoạn đường thường xuyên bị tắc vào một khoảng thời gian cụ thể, ví dụ 7:00-9:00 sáng hoặc 17:00-19:00 chiều.
- Các sub-trajectories có tính phân biệt giữa giờ cao điểm và ngoài cao điểm, tương tự ý tưởng khai phá spatial-temporal data trong slide W1.
- Các cụm phương tiện di chuyển chậm bất thường trên cùng một khu vực.
- Các mẫu di chuyển lặp lại của phương tiện, từ đó phát hiện tuyến đường phổ biến hoặc tuyến đường có nguy cơ quá tải.
- Các điểm bất thường, ví dụ tốc độ giảm đột ngột trên một tuyến đường, có thể là dấu hiệu của tai nạn hoặc sự cố.

Lợi ích thực tế:
- Hỗ trợ trung tâm điều hành giao thông dự đoán tắc đường theo thời gian thực.
- Điều chỉnh đèn tín hiệu giao thông linh hoạt theo mật độ phương tiện.
- Gợi ý lộ trình thay thế cho người dân để giảm thời gian di chuyển.
- Hỗ trợ quy hoạch hạ tầng giao thông, mở rộng đường hoặc bố trí thêm phương tiện công cộng tại các khu vực có nhu cầu cao.
- Phát hiện sớm sự cố giao thông để cảnh báo và điều phối lực lượng xử lý kịp thời.