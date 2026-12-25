# Ghi chú duyệt: Sắp xếp câu (Đọc 13–15) · TOPIK II cấp 4

Tệp: `cap4-doc-cau13-15.json` → `cap4-doc-cau13-15.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi.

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

- 오히려, 한편, 반면에, 따라서, 이때, 그 결과: nghĩa Miwiz rút theo vai trò từ nối, KRDICT chỉ có nghĩa chung; cần duyệt.
- 이 때문에: tổ hợp Miwiz giải nghĩa "vì thế".

## Điểm cần người duyệt xem

- Độ dài đã đếm bằng script: câu mẫu 1 là 108 chữ, câu mẫu 2 là 111, câu mẫu 3 là 102 (giới hạn 89–116).
- Câu mẫu 1 ④ (나)-(가)-(라)-(다): (라) 그러나 ... trước (다) 그 결과; bài coi là sai vì 그 결과 ở (다) sẽ chỉ nhầm vào mặt trái. Người duyệt xem có tranh cãi không.
- Câu mẫu 3 nội dung khoa học: cây thải hơi nước qua lá làm mát xung quanh, đúng với kiến thức thường thức; người duyệt xác nhận cách diễn đạt "받아들여 잎으로 내보낸다".
- Bảng ngữ pháp có "-는 한편" ngoài danh mục (đã ghi chú trong bài).
- Vị trí đáp án: ①, ④, ③.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `văn bản || phương án`; các dòng sau là câu ví dụ trong bảng.

1.  (가) 이런 갈등을 줄이기 위해 집안일을 적은 표를 붙여 두는 가족이 늘고 있다. / (나) 맞벌이 부부가 많아지면서 집안일을 두고 다투는 일도 많아졌다. / (다) 그 결과 서로 하는 일을 쉽게 알 수 있게 되어 불만이 줄어든 집이 많다. / (라) 그러나 표만 만들고 지키지 않으면 오히려 갈등이 더 커질 수 있다. || ① (나)-(가)-(다)-(라) ② (나)-(다)-(가)-(라) ③ (다)-(나)-(가)-(라) ④ (나)-(가)-(라)-(다)
2.  (가) 그러나 요즘에는 낡은 물건의 오래된 느낌을 오히려 좋아하는 사람들이 늘고 있다. / (나) 옛날에는 새 물건이 좋고 낡은 것은 버려야 한다고 생각하는 사람이 많았다. / (다) 이런 사람들은 일부러 오래된 카메라나 낡은 가구를 찾아서 산다. / (라) 그래서 중고 물건을 파는 가게가 다시 인기를 얻고 있다. || ① (나)-(다)-(가)-(라) ② (가)-(나)-(다)-(라) ③ (나)-(가)-(라)-(다) ④ (나)-(가)-(다)-(라)
3.  (가) 이 때문에 나무가 많은 곳은 여름에도 주변보다 온도가 낮다. / (나) 나무는 뿌리로 땅속의 물을 받아들여 잎으로 공기 중에 내보낸다. / (다) 이때 물이 공기 중으로 나가면서 주변의 열도 함께 가져간다. / (라) 그래서 도시에서는 더위를 줄이기 위해 길가에 나무를 심는 곳이 많다. || ① (나)-(가)-(다)-(라) ② (다)-(나)-(가)-(라) ③ (나)-(다)-(가)-(라) ④ (나)-(다)-(라)-(가)
4. 길이 막히는 바람에 늦었다.
5. 비가 오므로 경기를 취소한다.
6. 갈등을 줄이기 위해 표를 만든다.
7. 조사한 결과 불만이 줄었다.
8. 값이 싼 한편 품질도 좋다.

## Lưu ý chung

- Ngữ pháp trong câu mẫu ≤ 4급 (đối chiếu bằng tay): -기 위해 (3급), -으면서, -으면 (≤3급), -을 수 있다 (1급); từ 탓 (5급) không dùng để khỏi vượt trần.
- Bộ thẻ đề xuất 18 thẻ = 10 từ + 5 ngữ pháp + 3 câu mẫu.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
