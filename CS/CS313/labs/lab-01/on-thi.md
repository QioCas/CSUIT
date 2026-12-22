### Tại sao phải kiểm định giả thuyết thông kê

Kiểm định giả thuyết xuất phát từ một vấn đề rất đơn giản: những gì quan sát thấy trong dữ liệu có thể chỉ là dao động ngẫu nhiên.

Giả sử bạn muốn biết sinh viên một trường ngủ trung bình bao nhiêu giờ mỗi đêm. Bạn khảo sát 10 người, thấy trung bình là 7,2 giờ.

Bạn có thể khẳng định toàn trường ngủ trung bình 7,2 giờ không? Chưa thể. Nếu khảo sát 10 người khác, trung bình có thể là 6,7 hoặc 7,5 giờ.

Ở đây, ta cần phân biệt:

| Khái niệm             | Trong ví dụ                                        |
| --------------------- | -------------------------------------------------- |
| Tổng thể — population | Tất cả sinh viên của trường                        |
| Mẫu — sample          | 10 sinh viên được khảo sát                         |
| Tham số tổng thể      | Trung bình giờ ngủ thật của toàn trường, ký hiệu μ |
| Thống kê mẫu          | Trung bình tính từ 10 người, ký hiệu x̄             |

Ta biết x̄=7,2, nhưng chưa biết μ.

Thống kê suy luận dùng mẫu để đưa ra nhận định về tổng thể, đồng thời tính đến sự không chắc chắn. Kiểm định giả thuyết là một công cụ trong thống kê suy luận.

---

Một giả thuyết thống kê là một phát biểu về tổng thể hoặc mô hình sinh ra dữ liệu.

Ví dụ, có một nhận định:

> Sinh viên của trường ngủ trung bình 6 giờ mỗi đêm.

Ta muốn kiểm tra nhận định đó:

H₀:μ=6

H₁:μ≠6

Trong đó:

- H₀: giả thuyết không, hay giả thuyết gốc.
- H₁: giả thuyết đối, diễn tả điều khác với H₀ mà ta muốn tìm bằng chứng.

Trong ví dụ này, H₀ đưa ra mốc 6 giờ; H₁ nói trung bình thật khác mốc đó.

Một điểm rất quan trọng: giả thuyết được viết về μ, không phải về x̄.

Viết H₀:x̄=6 là sai mục tiêu, vì x̄ đã tính được trực tiếp từ dataset. Điều chưa biết cần suy luận là μ.

Tương tự, khi so sánh hai nhóm, ta kiểm định:

H₀:μ*{A}=μ*{B}

chứ không kiểm định hai trung bình mẫu có bằng nhau về mặt số học hay không.

———

Logic của kiểm định là tạm giả sử H₀ đúng, rồi xem dữ liệu quan sát có bất thường trong hoàn cảnh đó không.

Vẫn với H₀:μ=6:

- Nếu mẫu có trung bình 6,01 giờ, kết quả có vẻ khá phù hợp với H₀.
- Nếu mẫu có trung bình 9 giờ, kết quả có thể khó giải thích hơn bằng dao động lấy mẫu.

Tuy nhiên, chỉ nhìn độ chênh lệch chưa đủ.

Chênh 1 giờ trên mẫu 5 người rất khác chênh 1 giờ trên mẫu 5.000 người. Chênh 1 giờ khi mọi người ngủ khá giống nhau cũng khác chênh 1 giờ khi số giờ ngủ dao động rất mạnh.

Vì vậy, kiểm định cần kết hợp:

1. Mức chênh lệch so với H₀.
2. Mức biến động của dữ liệu.
3. Kích thước mẫu.

Một dạng công thức thường gặp là:

                     Ước lượng từ mẫu-Giá trị theo H₀

Thống kê kiểm định = ────────────────────────────────
Sai số chuẩn của ước lượng

Ý nghĩa: kết quả quan sát cách giá trị giả thuyết bao nhiêu đơn vị sai số chuẩn?

———

Độ lệch chuẩn và sai số chuẩn mô tả hai loại biến động khác nhau.

Độ lệch chuẩn mẫu, ký hiệu s, mô tả mức phân tán giữa các cá nhân: số giờ ngủ của từng người khác nhau nhiều hay ít.

Sai số chuẩn của trung bình, ký hiệu SE(x̄), mô tả mức dao động của trung bình mẫu nếu ta lặp lại việc lấy mẫu.

Với các quan sát độc lập, cùng phân phối:

       s

SE(x̄)=────
√(n)

Do đó:

- Dữ liệu phân tán nhiều hơn → khó ước lượng trung bình chính xác.
- Mẫu lớn hơn → thường ước lượng trung bình chính xác hơn.

Đây là lý do kích thước mẫu xuất hiện trong công thức kiểm định.

———

P-value trả lời câu hỏi “dữ liệu này bất thường đến mức nào nếu H₀ đúng?”.

Cụ thể:

> P-value là xác suất thu được thống kê kiểm định cực đoan ít nhất như giá trị đã quan sát, giả sử H₀ và các giả định của phép kiểm định đúng.

“Cực đoan” phụ thuộc vào H₁. Với kiểm định hai phía, ta quan tâm những giá trị lệch xa theo cả hai hướng.

Nếu p=0,003, cách hiểu là:

> Nếu H₀ đúng, xác suất thu được thống kê kiểm định cực đoan ít nhất như vậy là 0,3%.

Không được hiểu là “xác suất H₀ đúng bằng 0,3%”. Đó là hai xác suất khác nhau.

Trước khi kiểm định, ta chọn mức ý nghĩa α, thường là 0,05:

| Kết quả | Quyết định                      |
| ------- | ------------------------------- |
| p≤α     | Bác bỏ H₀                       |
| p>α     | Chưa đủ bằng chứng để bác bỏ H₀ |

Ví dụ, p=0,18 không có nghĩa là đã chứng minh H₀ đúng. Có thể H₀ đúng, nhưng cũng có thể mẫu quá nhỏ để phát hiện khác biệt.

Vì vậy, khi làm bài, nên viết “chưa đủ bằng chứng bác bỏ H₀”, thay vì “chấp nhận H₀ là đúng”.

———

Mức ý nghĩa α liên quan đến khả năng đưa ra kết luận sai.

| Thực tế | Quyết định của ta | Kết quả         |
| ------- | ----------------- | --------------- |
| H₀ đúng | Bác bỏ H₀         | Sai lầm loại I  |
| H₀ sai  | Không bác bỏ H₀   | Sai lầm loại II |

Với phép kiểm định hợp lệ, α=0,05 kiểm soát xác suất sai lầm loại I ở mức tối đa 5% theo các điều kiện của kiểm định.

Khả năng phát hiện được một khác biệt thật gọi là power, hay lực kiểm định. Mẫu nhỏ và dữ liệu nhiều nhiễu thường làm power thấp.

Bạn chưa cần học sâu cách tính power ngay, nhưng cần nhớ: không có ý nghĩa thống kê chưa chắc là không có khác biệt thật.

———

Khi gặp một dataset, hãy bắt đầu bằng câu hỏi về dữ liệu trước khi chọn phép kiểm định.

Giả sử dataset có các cột:

| Cột         | Ý nghĩa                  |
| ----------- | ------------------------ |
| student_id  | Mã sinh viên             |
| study_hours | Số giờ tự học mỗi tuần   |
| score       | Điểm thi                 |
| method      | Phương pháp học A hoặc B |
| passed      | Đậu hoặc rớt             |

Một dataset như vậy có thể phục vụ nhiều câu hỏi. Mỗi câu hỏi dẫn đến một cặp giả thuyết khác nhau.

| Câu hỏi nghiên cứu                                                   | H₀               | H₁                     |
| -------------------------------------------------------------------- | ---------------- | ---------------------- |
| Điểm trung bình có khác 7 không?                                     | μ\_{score}=7     | μ\_{score}≠7           |
| Hai phương pháp có điểm trung bình khác nhau không?                  | μ*{A}-μ*{B}=0    | μ*{A}-μ*{B}≠0          |
| Giờ học và điểm có tương quan tuyến tính không?                      | ρ=0              | ρ≠0                    |
| Phương pháp học và kết quả đậu/rớt có độc lập không?                 | Hai biến độc lập | Hai biến không độc lập |
| Trong mô hình hồi quy, giờ học có liên hệ tuyến tính với điểm không? | βₕₒᵤᵣₛ=0         | βₕₒᵤᵣₛ≠0               |

Ở đây:

- μ: trung bình tổng thể.
- ρ: hệ số tương quan tổng thể.
- βⱼ: hệ số thật trong mô hình hồi quy.

Cách hình thành giả thuyết là chuyển câu hỏi bằng lời thành phát biểu về một đại lượng cụ thể.

Bạn có thể tự hỏi theo thứ tự:

1. Mỗi dòng dữ liệu đại diện cho ai hoặc cái gì?
2. Mình muốn suy luận cho tổng thể nào?
3. Mình đang quan tâm trung bình, tỷ lệ, sự phụ thuộc hay hệ số hồi quy?
4. Mốc so sánh là số nào, nhóm nào hoặc trạng thái nào?
5. Mình muốn tìm khác biệt bất kỳ hay khác biệt theo một hướng?

Đừng bắt đầu bằng “dataset này chạy được những test nào?”, vì rất dễ chạy nhiều phép kiểm định rồi chỉ chọn kết quả có p-value nhỏ.

———

Hướng của giả thuyết phải đi theo câu hỏi nghiên cứu.

Nếu hỏi “hai phương pháp có khác nhau không?”:

H₀:μ*{A}-μ*{B}=0, H₁:μ*{A}-μ*{B}≠0

Đây là kiểm định hai phía.

Nếu câu hỏi đã được xác định từ trước là “phương pháp A có điểm trung bình cao hơn B không?”:

H₀:μ*{A}-μ*{B}≤0, H₁:μ*{A}-μ*{B}>0

Đây là kiểm định một phía. Khi tính toán, ta thường xét biên của H₀, tức chênh lệch bằng 0.

Không xem dữ liệu thấy A cao hơn rồi mới đổi sang kiểm định một phía để p-value nhỏ hơn.

———

Chọn phép kiểm định dựa trên đại lượng cần kiểm tra và cách dữ liệu được thu thập.

| Bài toán                                                     | Phép kiểm định thường gặp       |
| ------------------------------------------------------------ | ------------------------------- |
| Một trung bình so với một mốc, chưa biết phương sai tổng thể | One-sample t-test               |
| Hai trung bình từ hai nhóm độc lập                           | Welch’s t-test                  |
| Trung bình trước/sau trên cùng đối tượng                     | Paired t-test                   |
| Trung bình của từ ba nhóm độc lập trở lên                    | ANOVA hoặc Welch ANOVA          |
| Hai biến phân loại có độc lập không                          | Chi-square test of independence |
| Hai biến định lượng có tương quan tuyến tính không           | Kiểm định tương quan Pearson    |
| Một hệ số hồi quy tuyến tính có bằng 0 không                 | t-test cho hệ số hồi quy        |
| Các hệ số dốc của hồi quy có đồng thời bằng 0 không          | F-test tổng thể                 |

Đây là bảng định hướng, chưa thay thế việc kiểm tra điều kiện.

Hai tình huống dễ nhầm:

- Hai nhóm độc lập: 30 sinh viên học A và 30 sinh viên khác học B.
- Dữ liệu ghép cặp: điểm trước và sau của cùng 30 sinh viên.

Ở trường hợp ghép cặp, ta xét chênh lệch trong từng người:

\[
d_i=\text{điểm sau}\_i-\text{điểm trước}\_i
\]

rồi kiểm định trung bình của dᵢ.

Một số điều kiện cần chú ý:

- Các quan sát có độc lập không? Nhiều dòng của cùng một người thường không độc lập.
- Với t-test mẫu nhỏ, giả định chuẩn của biến được xét — hoặc của chênh lệch với paired t-test — có phù hợp không?
- Welch’s t-test không yêu cầu phương sai hai nhóm bằng nhau.
- Chi-square cần tần số kỳ vọng đủ lớn; bảng 2×2 thưa có thể phù hợp hơn với Fisher’s exact test.
- Pearson xét liên hệ tuyến tính và nhạy với ngoại lệ.

Cũng không nên dùng quy tắc máy móc “Shapiro có p nhỏ thì đổi ngay sang Mann–Whitney”. Phép kiểm định khác có thể kiểm tra một giả thuyết khác; Mann–Whitney không mặc nhiên là kiểm định hai trung vị bằng nhau.

———

Ta thử làm trọn một ví dụ để thấy các khái niệm nối với nhau thế nào.

Giả sử có một mẫu ngẫu nhiên gồm 10 sinh viên, mỗi người cung cấp một quan sát số giờ ngủ trung bình mỗi đêm:

[6, 7, 8, 7, 6, 8, 7, 9, 6, 8]

Câu hỏi:

> Giờ ngủ trung bình của tổng thể có khác 6 giờ không?

Giả thuyết:

H₀:μ=6, H₁:μ≠6

Chọn α=0,05. Giả sử các quan sát độc lập và giả định phân phối chuẩn là phù hợp cho ví dụ mẫu nhỏ này.

Ta chưa biết độ lệch chuẩn tổng thể, nên dùng one-sample t-test:

X̄-μ₀
T=──────
S/√(n)

Khi H₀ đúng, dưới các giả định trên:

T∼ tₙ₋₁

Từ dữ liệu:

n=10, x̄=7,2, s≈1,033

             7,2-6

t\_{obs} = ─────────── ≈3,674
1,033/√(10)

Ý nghĩa: trung bình mẫu nằm cao hơn mốc 6 giờ khoảng 3,674 sai số chuẩn.

Với kiểm định hai phía:

p=P*{H₀}(|T|≥|t*{obs}|) ≈0,00512

Vì 0,00512<0,05, ta bác bỏ H₀.

Cách viết kết luận:

> Ở mức ý nghĩa 5%, có đủ bằng chứng thống kê cho rằng giờ ngủ trung bình của tổng thể khác 6 giờ. Trung bình mẫu là 7,2 giờ, cao hơn mốc so sánh 1,2 giờ.

Code thực hành:

import numpy as np
from scipy import stats

x = np.array([6, 7, 8, 7, 6, 8, 7, 9, 6, 8], dtype=float)

alpha = 0.05
result = stats.ttest_1samp(x, popmean=6)

print(f"n = {len(x)}")
print(f"Mean = {x.mean():.3f}")
print(f"SD = {x.std(ddof=1):.3f}")
print(f"t = {result.statistic:.3f}")
print(f"p-value = {result.pvalue:.5f}")
print("Khoảng tin cậy 95%:", result.confidence_interval())

if result.pvalue <= alpha:
print("Bác bỏ H0")
else:
print("Chưa đủ bằng chứng bác bỏ H0")

Mình đã chạy kiểm tra đoạn này. Khoảng tin cậy 95% của trung bình xấp xỉ:

[6,461; 7,939]

Khoảng này không chứa 6, phù hợp với kết quả bác bỏ H₀:μ=6 trong kiểm định hai phía ở mức 5%.

Khi báo cáo, nên có cả ước lượng, khoảng tin cậy và p-value. P-value cho biết bằng chứng chống lại H₀; mức chênh lệch cho biết kết quả lớn đến đâu về mặt thực tế.

———

Bây giờ nối sang trọng tâm hồi quy trong note của bạn.

Giả sử mô hình điểm thi là:

\[
Y_i=\beta_0+\beta_1\,\text{study_hours}\_i+\varepsilon_i
\]

Trong đó:

- β₀: hệ số chặn.
- β₁: mức thay đổi của kỳ vọng điểm thi khi giờ học tăng một đơn vị, theo mô hình.
- εᵢ: phần sai số mà mô hình chưa giải thích.

Sau khi fit, bạn có thể thu được:

\[
\widehat Y=4+0{,}3\,\text{study_hours}
\]

Nhưng β̂₁=0,3 được tính từ một mẫu. Mẫu khác có thể cho 0,2 hoặc 0,4. Ngay cả khi hệ số thật bằng 0, dữ liệu có nhiễu vẫn thường cho hệ số ước lượng khác 0.

Vì vậy, ta đặt:

H₀:β₁=0, H₁:β₁≠0

Ta kiểm định hệ số thật β₁, không chỉ nhìn xem hệ số ước lượng β̂₁ có khác 0 hay không.

Thống kê kiểm định:

    β̂ⱼ-0

tⱼ=──────
SE(β̂ⱼ)

Ví dụ minh họa:

| Hệ số ước lượng | Sai số chuẩn |   t |
| --------------: | -----------: | --: |
|             0,3 |         0,05 |   6 |
|             0,3 |         0,50 | 0,6 |

Cùng một hệ số 0,3 nhưng độ chắc chắn rất khác nhau. Muốn diễn giải bằng chứng thống kê, cần xét cả sai số chuẩn.

Với hồi quy nhiều biến:

Yᵢ=β₀+β₁Xᵢ₁+⋯+βₖXᵢₖ+εᵢ

kiểm định H₀:βⱼ=0 hỏi:

> Sau khi tính đến các biến còn lại trong mô hình, có bằng chứng về mối liên hệ tuyến tính giữa Xⱼ và Y hay không?

Điều này chưa tự chứng minh quan hệ nhân quả. Chẳng hạn, số giờ học có liên hệ với điểm thi không đồng nghĩa đã chứng minh tăng giờ học sẽ gây ra đúng mức tăng điểm đó.

———

Có vài chỗ trong note cần sửa khi học.

Trong note ngày 13/10 (2026-10-13.md:43), công thức ước lượng hệ số bị ghi nhầm. Công thức bình phương tối thiểu thông thường là:

\[
\hat{\boldsymbol\beta}
=
(X^\top X)^{-1}X^\top\mathbf y
\]

khi X có các cột độc lập tuyến tính. Nếu mô hình có hệ số chặn, X bao gồm một cột toàn số 1.

Với mô hình sai số chuẩn cổ điển:

\[
\boldsymbol\varepsilon\mid X\sim
N(\mathbf0,\sigma^2I)
\]

ta có:

\[
\widehat{\operatorname{Var}}(\hat{\boldsymbol\beta})
=
\hat\sigma^2(X^\top X)^{-1}
\]

     ∑ᵢ(yᵢ-ŷᵢ)²

σ̂² = ──────────
n-k-1

Từ đó lấy căn của phần tử đường chéo tương ứng để có SE(β̂ⱼ), rồi tính:

     β̂ⱼ

tⱼ=────── ∼ tₙ₋ₖ₋₁ khi H₀ đúng
SE(β̂ⱼ)

Ở đây k là số biến giải thích, chưa tính hệ số chặn.

Bạn chưa cần thuộc ngay phần ma trận. Trước hết hãy nắm chuỗi:

┌─────────────────────────────────────────────────────┐
│ Fit mô hình →β̂ⱼ → SE(β̂ⱼ) → tⱼ → p-value →kết luận │
└─────────────────────────────────────────────────────┘

Ngoài ra, hệ số có trị tuyệt đối lớn hơn không mặc nhiên là biến quan trọng hơn: độ lớn hệ số còn phụ thuộc đơn vị đo và các biến khác trong mô hình. P-value nhỏ cũng không có nghĩa biến đó cải thiện dự đoán nhiều.

———

File W4/main.py minh họa đúng một ý nền tảng: phân phối của thống kê kiểm định khi H₀ đúng.

Trong file này (W4/main.py:4), dữ liệu được sinh từ phân phối chuẩn với trung bình 0 và độ lệch chuẩn 1. Code tính:

X̄-0
Z=──────
1/√(n)

Đây là trường hợp biết độ lệch chuẩn tổng thể. Dưới H₀:μ=0:

Z∼ N(0,1)

P-value hai phía được tính bằng:

p=2min{Φ(z*{obs}),1-Φ(z*{obs})}

Điểm đáng học ở biểu đồ cuối file: khi H₀ đúng và kiểm định liên tục được tính chính xác, các p-value có phân phối đều trên [0,1].

Vì vậy, ngay cả khi H₀ đúng, đôi khi vẫn xuất hiện p-value nhỏ hơn 0,05. Với nhiều lần lặp, tỷ lệ đó sẽ xấp xỉ 5%. Đây chính là ý nghĩa của sai lầm loại I; không phải cứ thấy một p-value nhỏ là kết luận của ta chắc chắn đúng.

———

Trong bài thi thực hành, bạn có thể làm theo trình tự sau.

1. Hiểu dữ liệu: mỗi dòng là gì, các cột mang ý nghĩa gì, có quan sát lặp hay ghép cặp không.
2. Kiểm tra dữ liệu: kiểu dữ liệu, giá trị thiếu, trùng lặp, ngoại lệ; không tự động xóa hay điền giá trị thiếu mà chưa hiểu nguyên nhân.
3. Nêu câu hỏi nghiên cứu: xác định tổng thể, đại lượng và mốc so sánh.
4. Viết H₀,H₁, chọn α: xác định một phía hay hai phía trước khi xem kết quả kiểm định.
5. Chọn phép kiểm định và giải thích điều kiện: vì sao phép kiểm định phù hợp với câu hỏi và thiết kế dữ liệu.
6. Chạy và báo cáo: số mẫu, thống kê mô tả, thống kê kiểm định, bậc tự do nếu có, p-value và khoảng tin cậy phù hợp.
7. Kết luận bằng ngôn ngữ của bài toán: nói rõ có bằng chứng cho điều gì, ở mức ý nghĩa nào.

Mẫu câu kết luận bạn có thể dùng:

> Với mức ý nghĩa α=…, phép kiểm định … cho p=…. Vì p … α, ta … H₀. Dữ liệu cung cấp/chưa cung cấp đủ bằng chứng cho rằng … trong tổng thể được xét.

Nếu thử nhiều giả thuyết, chẳng hạn kiểm định riêng 20 feature, cần chú ý vấn đề kiểm định nhiều lần: xác suất xuất hiện ít nhất một kết quả có ý nghĩa do ngẫu nhiên sẽ tăng.

Để tự kiểm tra phần nền tảng, bạn thử trả lời ba câu này:

1. Hai nhóm có trung bình mẫu khác nhau thì đã đủ kết luận trung bình tổng thể khác nhau chưa?
2. p=0,2 có chứng minh H₀ đúng không?
3. Fit hồi quy được β̂ⱼ=0,8: vì sao vẫn cần biết SE(β̂ⱼ) trước khi kết luận?
