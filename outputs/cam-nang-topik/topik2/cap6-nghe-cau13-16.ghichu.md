# Ghi chú duyệt: Chọn nội dung giống (Nghe 13–16) · TOPIK II cấp 6

Tệp: `cap6-nghe-cau13-16.json` → `cap6-nghe-cau13-16.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 8 cảnh báo giữ lại (`tran_tu_vung: 6`); `dung_html.py` đã dựng.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-nghe.md` |
| Câu 1–20 phát 1 lần | [CHUẨN], [ĐỀ-ÂM] (`03-topik2-nghe.md` mục A1) |
| Cấp 6 = 230/300; Nghe khoảng 78/100 = 39 câu đúng (chia đều ba phần) | `03-topik2-nghe.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc: cả đề; không sai câu nào ở 1–20 thì cần thêm khoảng 19 câu trong 21–50 (số học 39 − 20) | `03-topik2-nghe.md` mục A4 và B2 (Miwiz suy, không phải quy định); cấp tính theo tổng điểm [CHUẨN]. Bài không hứa đỗ hay điểm số |
| Năng lực cần có | [TC-NIIED] (`03-topik2-nghe.md` mục A3, cấp 6) |
| Số lượt, độ dài chữ Hàn, độ dài phương án, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik2-nghe.md`; chủ yếu ở cận trên của khung |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược của họ |
| Công thức các bước, mẹo, luyện mỗi ngày, lộ trình | Miwiz soạn, dựa trên `03-topik2-nghe.md` mục B2, C1, E (gợi ý của Miwiz, không phải quy định) |
| Nhắc AI chỉ để soát lỗi khi luyện, cấm thiết bị AI trong phòng thi | Quy định thi; đề luyện chỉ dẫn topik.go.kr và Miwiz |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/*.tsv`; từ vựng kiểm bằng `kiem_bai.py` (trần 6) |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi dưới |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; chủ đề đã grep trong `topik2/*.json`, không trùng cấp 3–5 |

## Từ ngoài danh mục NIKL (cảnh báo giữ, từ nội dung thật của chủ đề)

- 수거 (thu gom), 가전/폐가전 (đồ điện gia dụng), 코드 (dây điện, trong 전원 코드), 목공 (nghề mộc), 재료비, 교육청, 헌책방/책방: là danh từ của đúng tình huống; không có từ thay nghĩa tương đương trong danh mục mà vẫn tự nhiên. Đã bỏ 누리집 (dùng 홈페이지) và 강가 (dùng 강 옆 공원).

## Nghĩa KRDICT lệch hoặc tự viết (cần duyệt)

- 공방: có 3 mục đồng âm; bài dùng "phòng thủ công, xưởng nhỏ" (mục 1). 불어나다: bài ghi "dâng lên, tăng thêm" (KRDICT mục 1 nghĩa chung "tăng thêm"). 폐가전, 수거, 전원, 참석 nghĩa tự viết theo từ ghép, Miwiz soạn, cần duyệt.

## Ngữ pháp (đối chiếu tay với `nikl-ngu-phap-cap.tsv`)

- -기 일쑤이다: 6급 (giải thích trong bảng). -는 데다가, -더라고요: 5급. -는 바람에, -을 뻔하다, -는다면서요: 4급. -는 만큼: 3급.

## Điểm cần người duyệt xem

- Mọi câu mẫu là hư cấu: dã ngoại của một công ty, thông báo của một 주민센터, bản tin của một 교육청 (số 30 kg, 10 trường là số tự đặt, không phải thống kê thật), chủ tiệm sách cũ. Không có tên người hay nghiên cứu thật.
- Câu 14: ③ "하루 전까지" (đúng là 이틀 전까지) là phương án sai; kiểm xem có ai coi "một ngày trước" vẫn nằm trong hạn không. Chính sách "chỉ thu đồ cỡ lớn" là hư cấu.
- Câu 15: ③ dùng lại con số 30 của lượng thức ăn thừa làm số trường, bẫy gán sai số; đáp án ④ không nêu số.
- Câu 16: ① "문을 닫을 뻔한" thành "đã đóng" là bẫy suýt-thành-đã làm; ③ dựa 10/40 để loại "대부분".
- Vị trí đáp án: 13③, 14①, 15④, 16②; khác cấp 5 (②④①③).
- Độ dài lời nghe (chữ Hàn): 13: 169, 14: 155, 15: 154, 16: 165 (khung 80–171).
