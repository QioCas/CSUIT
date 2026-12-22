Statements:

1. Define clustering in your own words.

2. Why does k-means assume spherical clusters?

3. Explain what happens if k-means is initialized with poor centroids.

4. Describe one real-world application where clustering can be useful.

5. Given the following 2D data points: 

(1, 1), (1.5, 2), (3, 4), (5, 7), (3.5, 5), (4.5, 5), (3.5, 4.5) 

and initial centroids C1 = (1, 1), C2 = (5, 7). 

Show one iteration of the k-means algorithm (assign each point to its nearest centroid and then compute new centroids).


---

Bài làm:

1. Define clustering in your own words.

Clustering là phương pháp học không dám sát, Clustering là phương pháp phân nhóm dữ liệu sao cho các dữ liệu cùng một nhóm có đặc điểm giống nhau, và các dữ liệu khác nhóm nhau có sự khác nhau nào đó. 

2. Why does k-means assume spherical clusters?

Vì k-means phân cụm dữ liệu dựa vào khoảng cách Euclidean, thuật toán giảm tổng bình phương khoảng cách từ các điểm đến tâm cụm, do đó K-means thường hoạt động tốt với các cụm có dạng hình cầu. 
Lấy ví dụ với hình trăng khuyết, 2 cụm có hình dạng hai vầng trăng lồng vào nhau thì K-means sẽ khó có thể tách được. Một ví dụ khác là 2 vòng tròn đồng tâm thì 2 cụm có trùng tâm nên cũng không thể tách được. 
3. Explain what happens if k-means is initialized with poor centroids.

Với thuật toán k-means, nếu tâm cụm được khởi tạo ban đầu không tốt:
- các điểm dữ liệu có thể bị phân vào những cụm không phù hợp.
- Kết quả cuối cùng có thể không tối ưu.
- Thuật toán có thể khó hội tụ hơn.

4. Describe one real-world application where clustering can be useful.

Một ứng dụng thực tế của Clustering là phân nhóm khách hàng trong buôn bán kinh doanh.

Một cửa hàng có thể sử dụng clustering để chia tập khách hàng thành các nhóm dựa trên nhiều yếu tố (số tiền khách hàng chi tiêu, tần suất quay lại, độ tuổi, v.v) để từ đó có thể xây dựng chương trình khuyến mãi phù hợp đánh đúng với từng tệp khách hàng.

5. Given the following 2D data points: 

(1, 1), (1.5, 2), (3, 4), (5, 7), (3.5, 5), (4.5, 5), (3.5, 4.5) 

and initial centroids C1 = (1, 1), C2 = (5, 7). 

Show one iteration of the k-means algorithm (assign each point to its nearest centroid and then compute new centroids).

Ta assume khoảng cách giữa 2 điểm, ta sử dụng khoảng cách Euclidean.

Gọi a = (1, 1), b = (1.5, 2), c = (3, 4), d = (5, 7), e = (3.5, 5), f = (4.5, 5), g = (3.5, 4.5)

dist(a, C1) = 0;    dist(a, C2) = 7.21  → a thuộc cụm 1
dist(b, C1) = 1.12; dist(b, C2) = 6.10  → b thuộc cụm 1
dist(c, C1) = 3.61; dist(c, C2) = 3.61  → c thuộc cụm 1
dist(d, C1) = 7.21; dist(d, C2) = 0     → d thuộc cụm 2
dist(e, C1) = 4.72; dist(e, C2) = 2.50  → e thuộc cụm 2
dist(f, C1) = 5.32; dist(f, C2) = 2.06  → f thuộc cụm 2
dist(g, C1) = 4.30; dist(g, C2) = 2.92  → g thuộc cụm 2

Cụm 1 gồm a = (1, 1), b = (1.5, 2), c = (3, 4)
Cụm 2 gồm d = (5, 7), e = (3.5, 5), f = (4.5, 5), g = (3.5, 4.5)

$$
C_1'=\left(\frac{1+1.5+3}{3},\frac{1+2+4}{3}\right)
$$
=> C_1'=(1.83, 2.33)

$$
C_2'=\left(\frac{5+3.5+4.5+3.5}{4},\frac{7+5+5+4.5}{4}\right)
$$
=> C_2'=(4.125, 5.375)


=> Như vậy sau một vòng lặp: C_1'=(1.83, 2.33) và C_2'=(4.125, 5.375)
