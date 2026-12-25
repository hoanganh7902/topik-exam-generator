# Ghi chú duyệt: Hiểu tiêu đề bài báo (Đọc 25–27) · TOPIK II cấp 4

Tệp: `cap4-doc-cau25-27.json` → `cap4-doc-cau25-27.html`. Kết quả `kiem_bai.py` (chạy ngày 2026-12-23):

```
== cap4-doc-cau25-27.json: ĐẠT (0 lỗi, 8 cảnh báo) · từ trên cấp đã giải nghĩa: 뚝 (5급), 탓 (5급), 급 (5급)
  CB  Từ không có trong danh mục NIKL: 급감 trong «Từ chỉ biến đổi (급감, 뚝, 급증) · từ nghĩa b»
  CB  Từ không có trong danh mục NIKL: 빨간불 trong «Từ chỉ biến đổi (급감, 뚝, 급증) · từ nghĩa b»
  CB  Từ không có trong danh mục NIKL: 청신호 trong «Từ chỉ biến đổi (급감, 뚝, 급증) · từ nghĩa b»
  CB  Từ không có trong danh mục NIKL: 불티 trong «Từ chỉ biến đổi (급감, 뚝, 급증) · từ nghĩa b»
  CB  Từ không có trong danh mục NIKL: 불티나다 trong «불티나다»
  CB  Từ không có trong danh mục NIKL: 신간 trong «인기 작가 신간 ‘불티’»
  CB  Từ không có trong danh mục NIKL: 누리 trong «Lộ trình cấp 4:  lộ trình 8 tuần của cấp»
  CB  Từ không có trong danh mục NIKL: 학당 trong «Lộ trình cấp 4:  lộ trình 8 tuần của cấp»
```

Cảnh báo giữ lại và lý do: 급감, 빨간불, 청신호, 불티, 불티나다, 신간 là từ tiêu đề báo hoặc danh từ ghép ngoài danh mục NIKL (lấy từ `04-topik2-doc.md` mục D5 hoặc ghép từ hai từ trong danh mục); mỗi tiêu đề mẫu chỉ có 1–2 từ như vậy, trong giới hạn 3 từ ngoài kho mỗi câu của design-guide. 누리, 학당 là tên nền tảng 누리-세종학당. Từ cấp 5 (뚝, 석, 탓) đã giải nghĩa trong bảng từ.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm, Đọc đánh số lại từ 1 | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-doc.md` |
| Cấp 4 = 150/300; Đọc khoảng 50/100 = 25 câu (chia đều ba phần) | `04-topik2-doc.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc câu 1–24 và 32–38 | `04-topik2-doc.md` mục A4 (Miwiz suy, không phải quy định); 1–24 tối đa 48 điểm, 32–38 tối đa 14 điểm, tính từ [CHUẨN] |
| Chia giờ (1–18 khoảng 15 phút; 19–41 khoảng 30; 42–50 khoảng 20; kiểm phiếu 5) | `04-topik2-doc.md` mục F1 (gợi ý Miwiz theo [ĐO]); thời gian mỗi bài trong bài là phép chia của Miwiz |
| "Cách lấy thêm điểm", thứ tự làm câu | Miwiz soạn, ghi rõ là gợi ý, không phải quy định |
| Năng lực cần có, mức cấp của loại văn bản | [TC-NIIED] (`04-topik2-doc.md` mục A3, D2) |
| Độ dài văn bản, độ dài phương án, tỉ lệ từ cấp 1–2, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik2-doc.md` (giới hạn và đòn bẩy độ khó của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược của họ, ghi mã trong ngoặc ở bảng giải |
| Công thức các bước, mẹo | Miwiz soạn, dựa trên `04-topik2-doc.md` mục E ([TK], [TT], [WEB]) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Luyện mỗi ngày | `04-topik2-doc.md` mục C1, C2; ôn giãn cách [NC-GD] |
| Lộ trình tuần | `04-topik2-doc.md` mục B (cột cấp 4: tuần 5 câu 25–27 và 32–38; các nhóm còn lại không có tuần riêng, Miwiz suy: luyện thêm tuần 6–7); gợi ý, không phải quy định |
| Đề để luyện, giáo trình miễn phí | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz; 누리-세종학당 theo `04-topik2-doc.md` mục C3. Không dẫn tài liệu khác. Nhắc dùng AI chỉ để soát lỗi sau khi tự làm và cấm mang thiết bị AI vào phòng thi (`04` mục F2) |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; tên người, nơi chốn, tác phẩm hư cấu |
| Trần từ vựng 5 | Giao việc: tran_tu_vung 5; mọi từ 5급 trong câu mẫu có trong bảng từ kèm nghĩa (script kiểm) |
| Họ phương án nhiễu | [TK] `chung.md` mục 4 (họ L, F, C, D, H, K, E tùy nhóm) |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 뚝: KRDICT liệt kê nhiều nghĩa (âm thanh rơi, gãy, 'tùn tụt' khi thành tích tụt xuống). Bài chỉ dùng nghĩa 'giảm đột ngột' (성적이 뚝 떨어지다); đối chiếu D5.
- 불티: KRDICT chỉ có nghĩa 'tia lửa'; nghĩa 'bán chạy' lấy từ 불티나다 ở D5, rút gọn thành ‘불티’ như tiêu đề báo. Miwiz soạn, cần duyệt.
- 빨간불, 청신호: KRDICT có cả nghĩa gốc và nghĩa bóng; bài ghi cả hai.
- 급감: khớp KRDICT. 활기, 연속, 수출, 서점, 운영, 가능성, 신간: khớp KRDICT.
- 경기: KRDICT có 3 mục (trận đấu, tình hình kinh tế, co giật); bài chỉ nêu nghĩa kinh tế và nhắc có nghĩa 'trận đấu'.
- Cột 'Viết lại thành' (갑자기 크게 줄다, 문제가 생길 수 있다...) do Miwiz soạn.

## Điểm cần người duyệt xem

- Câu 25: ③ diễn giải ‘빨간불’ thành 운영하기 어려워질 수 있다 (nguy cơ, chưa chắc xảy ra). Người duyệt xác nhận ④ (합치기로 했다) bị loại hợp lý vì nói thành quyết định đã có, và ② chỉ nêu một mảnh.
- Câu 26: ‘불티’ đứng một mình là cách rút gọn của 불티나다; người duyệt xác nhận thí sinh bản ngữ hiểu được. ② có 활기를 되찾았다 (lấy lại sức sống) thêm sắc thái 'trước đó kém sôi động', cần xem có vượt tiêu đề không; nếu có thì đổi thành 활기가 생겼다.
- Câu 27: ‘청신호’ → 경기가 좋아질 가능성이 보인다. ① chỉ nêu một mảnh (L1), ② suy diễn giá hàng giảm (L2), ③ đảo chiều (L4).
- Ba tiêu đề là tin giả định, không phải tin thật; nguồn cuối bài đã ghi.

## Ngữ pháp trong câu mẫu

-을 수도 있다 (1급 + 도), -는 탓에 (4급), -으로 인하여/인해 (4급), -게 되다 (2급), N도 (1급). Trong 12 phương án chỉ dùng ngữ pháp ≤ 4급: -어서, -지 않아서, -고 있다, -기로 하다, -을 가능성이 보이다. Đã tránh -다는/-는다는.

## Số đo của câu mẫu

- Phương án 25. 아이 수 급감, 시골 학교 ‘빨간불’…: [23, 23, 27, 24], trung bình 24.2
- Phương án 26. 인기 작가 신간 ‘불티’, 동네 서점도 활기…: [24, 26, 26, 27], trung bình 25.8
- Phương án 27. 수출 석 달 연속 증가, 경기 ‘청신호’…: [12, 20, 24, 28], trung bình 21.0

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `văn bản [câu hỏi] || phương án`; các dòng còn lại là câu, cụm ví dụ trong bảng.

1. 갑자기 크게 줄다
2. 갑자기 크게 내려가다
3. 아주 잘 팔리다
4. 문제가 생길 수 있다
5. 좋아질 것 같다
6. 문을 닫을 수도 있다.
7. 아이가 줄어든 탓에 반이 줄었다.
8. 수출 증가로 인해 경기가 살아났다.
9. 문을 닫게 될 수도 있다.
10. 동네 서점도 활기
11. 25. 아이 수 급감, 시골 학교 ‘빨간불’ || ① 시골 학교가 늘어나서 아이들이 학교에 다니기 편해졌다. ② 시골에서 학교에 다니는 아이의 수가 갑자기 많이 줄었다. ③ 아이 수가 크게 줄어서 시골 학교를 계속 운영하기 어려워질 수 있다. ④ 아이 수가 줄어서 시골 학교들이 다른 학교와 합치기로 했다.
12. 26. 인기 작가 신간 ‘불티’, 동네 서점도 활기 || ① 인기 작가가 새 책을 내서 동네 서점에서 만남 행사를 열었다. ② 인기 작가의 새 책이 아주 잘 팔려서 동네 서점도 활기를 되찾았다. ③ 인기 작가의 새 책이 잘 팔리지 않아서 동네 서점이 문을 닫고 있다. ④ 인기 작가의 새 책값이 크게 올라서 동네 서점을 찾는 손님이 줄었다.
13. 27. 수출 석 달 연속 증가, 경기 ‘청신호’ || ① 수출이 석 달 동안 계속 늘었다. ② 수출이 늘어서 앞으로 물건값이 크게 내릴 것 같다. ③ 수출이 석 달 동안 계속 줄어서 경기가 나빠질 가능성이 크다. ④ 수출이 석 달 동안 계속 늘어서 앞으로 경기가 좋아질 가능성이 보인다.

## Lưu ý chung

- Bộ thẻ đề xuất ghi ở khối cuối bài; chưa tạo bộ thẻ, chưa đăng Miwiz.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt.
- Mục tiêu cấp 4 viết theo mục A2, A4 của cẩm nang tổng: ghi rõ câu cần chắc, nhóm này cấp 4 chỉ cần lấy một phần, không hứa đỗ hay điểm số.
