# Ghi chú duyệt: Chọn cấu trúc gần nghĩa (Đọc 3–4) · TOPIK II cấp 4

Tệp: `cap4-doc-cau3-4.json` → `cap4-doc-cau3-4.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 1 cảnh báo (떠드).

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm, Đọc đánh số lại từ 1 | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-doc.md` |
| Cấp 4 = 150/300; Đọc khoảng 50/100 = 25 câu (chia đều ba phần) | `04-topik2-doc.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc câu 1–24, thêm câu 32–38 | `04-topik2-doc.md` mục A4 (Miwiz suy, không phải quy định); cấp tính theo tổng điểm [CHUẨN] |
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

- 곧바로: dùng nghĩa "ngay lập tức" của KRDICT.
- 떠들다: KRDICT liệt kê 4 nghĩa, bài chỉ dùng "làm ồn, nói to".
- 사이: nghĩa "khoảng giữa, lúc" Miwiz rút gọn; cần duyệt.
- 하도, 아무리, 지키다: nghĩa theo KRDICT, rút gọn.

## Điểm cần người duyệt xem

- Bảng cặp D3 của `04-topik2-doc.md` là Miwiz chọn. Đã xác nhận bằng KRDICT: -는 대로 (nghĩa "ngay khi" cùng nhóm với -자마자), -는 바람에 / -는 통에 (cùng "nguyên nhân dẫn tới kết quả không tốt"), -더라도 ("dù"), -고자 ("mục đích"), -으므로 ("nguyên nhân"). Cặp -는 사이에 ≈ -는 동안에 chỉ đối chiếu ngữ nghĩa, KRDICT chưa tra; cần giáo viên duyệt.
- Câu mẫu 2: -는 통에 thích hợp vì cảnh ồn ào; nếu người duyệt thấy -는 탓에 cũng hợp thì không có trong phương án, đã tránh.
- Câu mẫu 1 ② 도착하더라도 loại vì ngược nghĩa; ④ -고자 là mục đích.
- Câu mẫu 3 ② 지키므로 loại vì đảo nguyên nhân; xin người duyệt xác nhận không ai cãi là đúng.
- Bảng bẫy M2: -는 대로 "theo như" (말씀하신 대로) là ví dụ minh họa, không phải câu trắc nghiệm.
- Vị trí đáp án: ③, ②, ①. Độ dài câu đề: 15, 20, 17 chữ (giới hạn 15–23); câu mẫu 1 và 3 sát cận dưới giới hạn.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `văn bản || phương án`; các dòng sau là câu ví dụ trong bảng.

1.  집에 도착하<u>는 대로</u> 연락드리겠습니다. || ① 도착하기 전에 ② 도착하더라도 ③ 도착하자마자 ④ 도착하고자
2.  아이들이 떠드<u>는 바람에</u> 전화 소리를 듣지 못했다. || ① 떠들고자 ② 떠드는 통에 ③ 떠드는 대로 ④ 떠들더라도
3.  건강을 지키<u>고자</u> 매일 아침 운동을 한다. || ① 지키려고 ② 지키므로 ③ 지키더라도 ④ 지키는 바람에

## Lưu ý chung

- Ngữ pháp câu mẫu và phương án ≤ 4급 (đối chiếu bằng tay): -는 대로, -는 바람에, -는 통에, -더라도, -고자, -으므로 (4급); -자마자, -으려고, -어도 (≤3급).
- Cảnh báo kiểm: 떠드 do thẻ <u> chia đôi từ 떠드는 trong câu mẫu 2, giữ.
- Bộ thẻ đề xuất 18 thẻ = 6 cặp + 9 từ + 3 câu mẫu.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
