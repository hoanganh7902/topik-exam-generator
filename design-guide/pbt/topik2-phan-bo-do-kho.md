# TOPIK II PBT: tiến trình dạng câu và độ khó mục tiêu

Áp dụng cho khung mới sau yêu cầu ngày 2026-12-24. Không tự thay khung đề đã soạn; `--keep-from` giữ nhãn và đáp án cũ.

## Căn cứ quan sát

Dữ liệu cục bộ `standard/pbt/_work/topik2_measures.tsv`: 400 dòng Nghe/Đọc của kỳ 41, 47, 52, 60. Bản đồ nhóm dạng đã đối chiếu tại `standard/pbt/PBT-standard.md` mục 4; đặc trưng từng nhóm ở `topik2-nghe.md`, `topik2-doc.md`. Không có dữ liệu tỷ lệ làm đúng của thí sinh.

| Câu thật | Chữ nội dung trung bình Nghe | Từ cấp 1–2 Nghe | Chữ nội dung trung bình Đọc | Từ cấp 1–2 Đọc |
|---|---:|---:|---:|---:|
| 1–12 | 67 | 88% | 28 | 84% |
| 13–24 | 144 | 83% | 155 | 70% |
| 25–36 | 235 | 68% | 118 | 58% |
| 37–50 | 268 | 54% | 284 | 55% |

Số liệu là trung bình theo dòng câu, làm tròn; đoạn dùng chung được tính theo từng dòng câu, không dùng để suy ra tổng thời lượng. `body_chars` gồm nội dung/câu hỏi theo bộ đo, hình không có chữ trích được có thể bằng 0. Vì vậy không dùng trung bình gộp này làm giới hạn độ dài từng câu. Đọc 25–36 ngắn hơn 13–24 do có nhóm tiêu đề báo; ngắn hơn không đồng nghĩa dễ hơn.

## Quy tắc biên soạn

| Câu thật Nghe/Đọc | Nhãn được chọn | Mục tiêu |
|---|---|---|
| 1–12 | dễ, vừa | Giữ tình huống, phản hồi và văn bản cơ bản của các nhóm mở đầu |
| 13–36 | dễ, vừa, khó | Chuyển tiếp qua văn bản, diễn đạt lại và suy luận, theo giới hạn từng dạng |
| 37–50 | vừa, khó | Giữ yêu cầu đoạn chuyên đề, lập luận, thái độ và liên kết văn bản |

Đây là **dải mục tiêu biên soạn**, không phải phân bố chính thức hoặc ranh giới cấp 3/4/5/6 của NIIED. Không khẳng định câu 37 luôn khó hơn câu 36 hoặc nhãn khó ở hai dạng tương đương nhau về xác suất làm đúng. Dải dựa trên tiến trình quan sát được, cần hiệu chuẩn khi có dữ liệu thí sinh.

- Không ép dễ/vừa/khó bằng nhau trên toàn phần rồi xáo ngẫu nhiên. Khung chọn nhãn trong cùng nhóm dạng và dải cho phép, không bắt từng câu tăng dần.
- Giữ nhóm số câu, loại văn bản, chức năng câu hỏi và điểm theo bản đồ đề thật. Một nhóm chung đoạn có thể có câu suy luận và câu chi tiết với mức khác nhau.
- Với nhóm dùng chung đoạn, rút một nhãn nền cho cả nhóm để chọn mục tiêu độ dài nhất quán. Không ép cặp vừa/khó rồi lấy mức cao nhất, khiến mọi đoạn cuối bài đều phải dài. Các câu vẫn giữ chức năng riêng; nhãn nền không khẳng định hai câu có xác suất làm đúng bằng nhau.
- Giới hạn về từ vựng, ngữ pháp, độ dài, số lượt thoại của guide từng nhóm ưu tiên hơn nhãn; không tăng từ hiếm hoặc kéo dài câu để đủ quota khó.
- Mỗi phần vẫn 50 câu, 100 điểm; đáp án đúng mỗi vị trí 11–14 lần, không quá 3 câu liên tiếp cùng đáp án.
- Trong khung lưu, Đọc dùng số phẳng 55–104; khi chọn dải hoặc in đề dùng số thật 1–50. Không áp dải cuối bài nhầm cho toàn phần Đọc.
- Viết giữ cố định câu 51–54, điểm 10/10/30/50, hai chỗ trống ở 51–52, bài 200–300 ký tự ở 53, bài 600–700 ký tự ở 54. Không rút nhãn dễ/vừa/khó ngẫu nhiên cho Viết.
- Ma trận D4 cũ là giả định dựa trên quota 1/3, chưa hiệu chuẩn cho chính sách này; không điều chỉnh câu để ép điểm kỳ vọng khớp ma trận đó.
- Tốc độ voice giữ +0%; không dùng tốc độ để sửa feedback về độ khó nội dung.
