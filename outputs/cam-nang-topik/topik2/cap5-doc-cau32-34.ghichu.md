# Ghi chú duyệt: Chọn nội dung giống (Đọc 32–34) · TOPIK II cấp 5

Tệp: `cap5-doc-cau32-34.json` → `cap5-doc-cau32-34.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 10 cảnh báo

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-doc.md` |
| Cấp 5 = 190/300; Đọc khoảng 64/100 = 32 câu trên 50 (chia đều ba phần) | `04-topik2-doc.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc (câu 1–41 phần lớn) | `04-topik2-doc.md` mục A4 (Miwiz suy, không phải quy định) |
| Chia giờ | `04-topik2-doc.md` mục F1 (gợi ý Miwiz theo [ĐO]) |
| Năng lực cần có | [TC-NIIED] (`04-topik2-doc.md` mục A3, cấp 5) |
| Độ dài văn bản, độ dài phương án, tỉ lệ từ cấp 1–2 | [ĐO] `design-guide/pbt/topik2-doc.md` (giới hạn của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một họ nhiễu, ghi trong ngoặc ở bảng giải |
| Lộ trình tuần, luyện mỗi ngày | `04-topik2-doc.md` mục B, C1 (gợi ý của Miwiz, không phải quy định) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; hư cấu |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 지휘자, 악장, 단원, 악보, 빠르기, 합주: không có trong danh mục NIKL ở dạng này; nghĩa Miwiz soạn (악장: nghệ sĩ đứng đầu nhóm vĩ cầm; trong từ điển 악장 còn nghĩa "chương nhạc", bài dùng nghĩa trên), cần duyệt.
- 일벌, 꽁무니, 벌집, 메아리: không có trong danh mục NIKL; nghĩa Miwiz soạn.

## Từ ngoài danh mục NIKL được giữ (cảnh báo còn lại)

- `누리`, `학당`: trong tên 누리-세종학당 ở mục lộ trình, là tên riêng, giữ nguyên.
- `꽁무니`, `메아리`, `벌집`, `지휘자`, `악장`, `단원`, `악보`, `합주`: từ thật của nội dung, đã giải nghĩa trong bảng hoặc ở phương án.

## Điểm cần người duyệt xem

- Câu 32: ① đổi gần ↔ xa, ③ đảo thứ tự, ④ hoán đổi hướng và khoảng cách; mỗi chỗ sai chỉ ra được bằng một câu trong đoạn.
- Câu 33 (thay theo góp ý, đoạn 판소리 đã bỏ, chủ đề dàn nhạc): ① trái câu 1 (chỉ huy không chơi nhạc cụ), ② gán sai vai (악장 không chỉ huy bằng tay), ③ trái câu 3 (nhạc công đọc bản nhạc); xin người duyệt xác nhận vai trò 악장 mô tả đúng.
- Câu 34: đáp án ③ nói ngược lại cùng ý (gần hơn 17 m thì khó nghe); xin xác nhận đáp án vẫn là diễn đạt lại.
- Sự thật: điệu nhảy của ong thợ (vòng tròn khi gần, hình số 8 khi xa, thời gian rung bụng ứng với khoảng cách, hướng ứng với góc so với mặt trời); tiếng vang cần mặt phản xạ cách xa tối thiểu khoảng 17 m (0,1 giây × 340 m/giây ÷ 2). Cần người duyệt xác minh.
- Chủ đề đã đối chiếu với `cap5-nghe-*`, `cap5-viet-*` (không có 오케스트라, 지휘).
- Vị trí đáp án: câu 32 ②, 33 ④, 34 ③.
- Độ dài (chữ Hàn): đoạn 161, 163, 171 (giới hạn 141–182); phương án trung bình 21,3 · 24,0 · 22,5 (giới hạn 17,8–24,5).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

- Ba đoạn 32–34 và 12 phương án; mục ngữ pháp 5 dòng.
