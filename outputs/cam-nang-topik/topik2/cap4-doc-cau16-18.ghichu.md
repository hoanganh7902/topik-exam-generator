# Ghi chú duyệt: Điền nội dung (Đọc 16–18) · TOPIK II cấp 4

Tệp: `cap4-doc-cau16-18.json` → `cap4-doc-cau16-18.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm, Đọc đánh số lại từ 1 | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-doc.md` |
| Cấp 4 = 150/300; Đọc khoảng 50/100 = 25 câu (chia đều ba phần) | `04-topik2-doc.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc câu 1–24, thêm câu 32–38; câu 16–18 chắc một phần | `04-topik2-doc.md` mục A4 (Miwiz suy, không phải quy định); phần ước lượng 10–12 câu còn lại là phép trừ 25 câu cần trừ 13–15 câu đúng của câu 1–15, Miwiz suy |
| Chia giờ | `04-topik2-doc.md` mục F1 (gợi ý Miwiz theo [ĐO]); 1–18 khoảng 15 phút |
| Năng lực cần có | [TC-NIIED] (`04-topik2-doc.md` mục A3, cấp 4) |
| Độ dài văn bản, độ dài phương án, tỉ lệ từ cấp 1–2 | [ĐO] `design-guide/pbt/topik2-doc.md` (giới hạn của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một họ nhiễu, ghi trong ngoặc ở bảng giải |
| Công thức các bước, mẹo | Miwiz soạn, dựa trên `04-topik2-doc.md` mục E ([TK], [TT], [WEB]) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Luyện mỗi ngày, lộ trình tuần | `04-topik2-doc.md` mục B, C1, C2 (gợi ý của Miwiz, không phải quy định); ôn giãn cách [NC-GD] |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; tên người, địa danh hư cấu |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 떼다: bài ghi "bớt ra, dành lại" (nghĩa thứ hai của KRDICT).
- 매달리다: bài ghi "miệt mài theo đuổi, bám lấy" (nghĩa 일에 매달리다).
- 가져다주다: dùng nghĩa "mang tới cho".
- 비닐, 따로, 저금, 포장: theo KRDICT, rút gọn.
- 반대로: danh mục có 반대 (2급), bài ghi nghĩa trạng từ "ngược lại" của Miwiz.

## Điểm cần người duyệt xem

- Mục tiêu cấp 4 cho 16–18: bài nói thật "chắc một phần", ước lượng 10–12 câu là phép tính của Miwiz, không phải quy định.
- Câu mẫu 1 ② 월급이 오르는 속도가 물가보다 느리기: người duyệt xem có bị cãi là lý do hợp lý không (đã dùng 한 달을 지내는 동안 để buộc ý chi tiêu trong tháng).
- Câu mẫu 2 ③: lấy lại 가게에 가다 của câu hai; xin xác nhận không ai cãi là đúng.
- Câu mẫu 3 ④ 일을 끝낸 뒤에 오래 쉬는 것이: chỉ sai vì đoạn nói về nghỉ ngắn giữa chừng; người duyệt xem có tranh cãi không.
- Nội dung "nghỉ ngắn làm tăng tốc độ" là kiến thức thường thức, không dẫn nghiên cứu; người duyệt xác nhận nghe tự nhiên.
- Vị trí đáp án: ③, ①, ②. Số chữ Hàn của đoạn: đã đếm bằng script, trong 93–136.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `văn bản || phương án`; các dòng sau là câu ví dụ trong bảng.

1.  월급을 받으면 먼저 쓸 만큼 쓰고 남은 돈을 저금하려는 사람이 많다. 그러나 이런 방법으로는 돈을 모으기가 어렵다. 한 달을 지내는 동안 ( ) 때문이다. 그래서 돈을 모으려면 월급을 받자마자 저금할 돈을 따로 떼어 놓고 나머지 돈으로 생활하는 것이 좋다. || ① 필요한 물건을 사지 않고 참기 ② 월급이 오르는 속도가 물가보다 느리기 ③ 쓸 곳이 계속 생겨서 남는 돈이 거의 없기 ④ 저금할 돈을 먼저 따로 떼어 놓기
2.  요즘에는 집 앞까지 물건을 가져다주는 택배 서비스를 많이 이용한다. 직접 가게에 가지 않아도 되어서 시간을 아낄 수 있다. 하지만 ( ). 작은 물건 하나를 주문해도 큰 상자와 비닐 포장이 함께 오기 때문이다. 이런 쓰레기는 대부분 한 번 쓰고 버려진다. || ① 편리한 만큼 쓰레기도 많이 나오는 문제가 있다 ② 시간을 아낄 수 있는 사람이 많지 않다 ③ 직접 가게에 가는 사람이 더 많아졌다 ④ 물건 값이 가게보다 훨씬 비싸다
3.  많은 직장인들은 일이 많으면 쉬는 시간도 줄이고 일에 매달린다. 그러나 쉬지 않고 계속 일하면 시간이 갈수록 집중하기가 어려워지고 실수도 늘어난다. 반대로 한 시간 일하고 잠깐 쉬는 사람은 다시 일을 시작할 때 머리가 맑아져서 일을 더 빨리 끝내는 경우가 많다. 이렇게 보면 ( ) 오히려 일의 속도를 높이는 방법이 될 수 있다. || ① 바쁠 때 쉬는 시간을 줄이는 것이 ② 일하는 중간에 잠깐 쉬어 주는 것이 ③ 힘들어도 쉬지 않고 계속 일하는 것이 ④ 일을 끝낸 뒤에 오래 쉬는 것이
4. 길이 막혔기 때문이다.
5. 시간이 갈수록 집중하기 어렵다.
6. 힘들더라도 매일 해야 한다.
7. 돈을 모으려면 따로 떼어 놓는다.
8. 돈을 따로 떼어 놓았다.

## Lưu ý chung

- Ngữ pháp trong câu mẫu ≤ 4급 (đối chiếu bằng tay): -을수록 (4급), -는 동안, -으려면, -자마자, -어 놓다, -기 때문이다.
- Bộ thẻ đề xuất 20 thẻ = 12 từ + 5 ngữ pháp + 3 câu mẫu.
- Trần từ vựng khai báo 5 theo giao việc; bài không dùng từ cấp 5 nào, từ cấp 4 đều có trong bảng từ vựng.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
