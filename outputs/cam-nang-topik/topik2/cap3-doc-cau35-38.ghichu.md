# Ghi chú duyệt: Chọn chủ đề (Đọc 35–38) · TOPIK II cấp 3

Tệp: `cap3-doc-cau35-38.json` → `cap3-doc-cau35-38.html`. Kết quả `kiem_bai.py` (chạy ngày 2026-12-18):

```
== cap3-doc-cau35-38.json: ĐẠT (0 lỗi, 3 cảnh báo) · từ trên cấp đã giải nghĩa: 경쟁 (4급), 오히려 (4급), 아깝다 (4급), 단골 (4급)
  CB  Từ không có trong danh mục NIKL: 단골손님 trong «khách quen, mối quen (단골손님: khách quen)»
  CB  Từ không có trong danh mục NIKL: 누리 trong «Lộ trình cấp 3:  lộ trình 8 tuần của cấp»
  CB  Từ không có trong danh mục NIKL: 학당 trong «Lộ trình cấp 3:  lộ trình 8 tuần của cấp»
```

Cảnh báo giữ lại và lý do: 단골손님 (ghép 단골 4급 + 손님 1급, đã giải nghĩa trong ô 단골), 누리, 학당 (tên nền tảng). Bốn từ 4급 trong trần, đã giải nghĩa: 경쟁, 오히려, 아깝다, 단골.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm, Đọc đánh số lại từ 1 | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-doc.md` |
| Cấp 3 = 120/300; Đọc khoảng 40/100 = 20 câu (chia đều ba phần) | `04-topik2-doc.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc câu 1–18; nhóm 25–50 cấp 3 không cần chắc hết | `04-topik2-doc.md` mục A4 (Miwiz suy, không phải quy định); 1–18 tối đa 36 điểm tính từ [CHUẨN] |
| Chia giờ (1–18 khoảng 15 phút; 19–41 khoảng 30; 42–50 khoảng 20; kiểm phiếu 5) | `04-topik2-doc.md` mục F1 (gợi ý Miwiz theo [ĐO]); thời gian mỗi câu trong bài là phép chia của Miwiz |
| "Cách lấy thêm điểm", câu nên làm trước | Miwiz soạn, ghi rõ là gợi ý, không phải quy định |
| Năng lực cần có, mức cấp của loại văn bản | [TC-NIIED] (`04-topik2-doc.md` mục A3, D2) |
| Độ dài văn bản, độ dài phương án, tỉ lệ từ cấp 1–2, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik2-doc.md` (giới hạn và đòn bẩy độ khó của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược của họ, ghi mã trong ngoặc ở bảng giải |
| Công thức các bước, mẹo | Miwiz soạn, dựa trên `04-topik2-doc.md` mục E ([TK], [TT], [WEB]) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Luyện mỗi ngày | `04-topik2-doc.md` mục C1, C2; ôn giãn cách [NC-GD] |
| Lộ trình tuần | `04-topik2-doc.md` mục B (cột cấp 3 không có tuần riêng cho câu 25–50; Miwiz suy: luyện thêm tuần 6–7); gợi ý, không phải quy định |
| Đề để luyện, giáo trình miễn phí | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz; 누리-세종학당 theo `04-topik2-doc.md` mục C3. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; tên người, nơi chốn, tác phẩm hư cấu |
| Trần từ vựng 4 | Giao việc: tran_tu_vung 4; mọi từ 4급 trong câu mẫu có trong bảng từ kèm nghĩa (script kiểm) |
| Vị trí câu chủ đề (đầu, cuối, ngầm) | [ĐO] design-guide; ba câu mẫu chọn ba vị trí |
| Họ D (D1, D3–D6) | [TK] `chung.md` mục 4; `04-topik2-doc.md` mục E8 |
| Ý chính ở câu cuối hoặc sau 그러나, 하지만 | `04-topik2-doc.md` mục E8 [WEB] |
| Từ nối báo câu chủ đề | Miwiz soạn từ E7, E8 |
| Câu mẫu 3 (nghỉ trưa ở công ty) | Hư cấu; "kết quả khảo sát" là của công ty trong truyện, không phải nghiên cứu thật |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 오히려: khớp nghĩa 1 ("ngược lại, trái lại").
- 아깝다: KRDICT có ba nghĩa "tiếc"; bài ghi "tiếc (vì phí)" theo văn cảnh 아까운 시간.
- 질: KRDICT có mục cùng chữ nghĩa khác (cao cấp); bài dùng mục trung cấp "chất lượng".
- 단골: KRDICT có hai nghĩa (tiệm quen, khách quen); bài ghi cả hai.

## Điểm cần người duyệt xem

- Câu 35 ④ 부모는 아이를 잘 키우기 위해 많이 노력해야 한다 (D4, quá rộng): đúng nói chung nhưng không phải chủ đề. Người duyệt xác nhận không cãi được.
- Câu 37 ① 회사는 직원들에게 점심 뒤에 낮잠 시간을 주어야 한다 (D6): hẹp hơn chủ đề. Người duyệt xác nhận ③ là chủ đề rõ hơn.
- Câu 36 ① ghi D1 dù đoạn viết 싸지 않고, phương án nói 비싼 편이다 (diễn đạt lại).
- Đã đổi: -더라도 (4급) → -어도; 되풀이하다 (4급) → 여러 번 하다.
- Độ dài: 129, 139, 148 chữ (giới hạn 120–180); 5, 4, 5 câu; phương án trung bình 21, 20, 20,5 chữ (giới hạn 19–26,5). Vị trí đáp án: 35 ②, 36 ④, 37 ③.
- Bài có 3 câu mẫu cho nhóm 4 câu; câu 38 không có mẫu riêng.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `văn bản [câu hỏi] || phương án`; các dòng còn lại là câu, cụm ví dụ trong bảng.

1. 하지만, 그러나
2. 그러므로, 따라서
3. 실제로
4. 이유가 여기에 있다
5. 경쟁
6. 단골
7. 오히려
8. 아깝다
9. 휴식
10. 질
11. 해결
12. 스스로 고칠 수 있도록 기다려 준다.
13. 경쟁하려면 관계를 잘 만들어야 한다.
14. 손님과 가까워져야 경쟁할 수 있다.
15. 일을 끝내지 못할까 봐 걱정했다.
16. 아까운 시간이 아니라 필요한 시간이다.
17. 작은 가게는 큰 마트보다 물건값이 비싼 편이다.
18. 부모는 아이의 실수를 보면 바로 고쳐 주어야 한다.
19. 직원들은 실수를 줄이기 위해 노력해야 한다.
20. 회사는 직원들에게 낮잠 시간을 주어야 한다.
21. 35. 아이가 실수를 하면 바로 고쳐 주는 부모가 많다. 아이가 같은 실수를 다시 하지 않기를 바라는 마음 때문이다. 하지만 아이는 스스로 문제를 찾고 해결해 볼 때 더 많이 배운다. 부모가 모든 것을 대신해 주면 아이는 혼자 생각하는 힘을 기르기 어렵다. 그러므로 아이가 실수를 해도 스스로 고칠 수 있도록 기다려 주는 것이 필요하다. || ① 부모는 아이의 실수를 보면 바로 고쳐 주어야 한다. ② 아이가 스스로 실수를 고칠 때까지 부모가 기다려 주어야 한다. ③ 아이들은 같은 실수를 여러 번 하는 경우가 많다. ④ 부모는 아이를 잘 키우기 위해 많이 노력해야 한다.
22. Câu cuối sau 그러므로: 스스로 고칠 수 있도록 기다려 주는 것이 필요하다. Câu sau 하지만 là lý do
23. 36. 동네의 작은 가게가 큰 마트와 경쟁하려면 손님과 가까운 관계를 만들어야 한다. 작은 가게는 큰 마트보다 물건값이 싸지 않고 물건의 종류도 적다. 하지만 가게 주인이 손님의 이름을 기억하고 손님이 자주 사는 물건을 미리 준비해 두면 손님은 그 가게를 다시 찾게 된다. 실제로 오래된 동네 가게들 중에는 이런 방법으로 단골손님을 많이 만든 곳이 많다. || ① 작은 가게는 큰 마트보다 물건값이 비싼 편이다. ② 작은 가게는 큰 마트와 경쟁해서 이길 수 없다. ③ 오래된 동네 가게에는 모두 단골손님이 많이 있다. ④ 작은 가게는 손님과 가까워져야 큰 마트와 경쟁할 수 있다.
24. 37. 한 회사가 직원들에게 점심을 먹은 뒤에 30분 동안 낮잠을 잘 수 있게 했다. 처음에는 일하는 시간이 줄어서 일을 다 끝내지 못할까 봐 걱정하는 사람이 많았다. 그러나 몇 달 뒤에 조사해 보니 직원들의 실수가 줄고 일의 결과도 더 좋아졌다. 짧은 휴식이 오히려 일의 질을 높인 것이다. 쉬는 시간을 아까운 시간이 아니라 일을 위해 꼭 필요한 시간으로 보아야 하는 이유가 여기에 있다. || ① 회사는 직원들에게 점심 뒤에 낮잠 시간을 주어야 한다. ② 일하는 시간이 줄면 해야 할 일을 다 끝낼 수 없다. ③ 일을 잘하기 위해서는 적당한 휴식이 꼭 필요하다. ④ 직원들은 일할 때 실수를 줄이기 위해 노력해야 한다.

## Lưu ý chung

- Ngữ pháp trong đoạn 1–3급 (-도록, -으려면, -어야, -을까 봐, -이/가 아니라, -어 보니, -기 어렵다).
- Bộ thẻ đề xuất 19 thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
