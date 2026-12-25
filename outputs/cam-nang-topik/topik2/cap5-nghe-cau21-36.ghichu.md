# Ghi chú duyệt: Nghe một đoạn, trả lời hai câu hỏi (Nghe 21–36) · TOPIK II cấp 5

Tệp: `cap5-nghe-cau21-36.json` → `cap5-nghe-cau21-36.html`. Kết quả `kiem_bai.py` (trần từ vựng 6): ĐẠT, 0 lỗi, 3 cảnh báo.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Số câu, điểm, câu 21–50 phát 2 lần | [CHUẨN] `standard/pbt/PBT-standard.md`; `03-topik2-nghe.md` mục A1 |
| Câu lệnh, loại câu hỏi, số lượt, độ dài chữ Hàn, độ dài phương án | [ĐO] `design-guide/pbt/topik2-nghe.md` mục 21–36; câu lệnh chép nguyên văn |
| Cấp 5 = 190/300; Nghe khoảng 64/100 = 32 câu | `03-topik2-nghe.md` mục A2 (chia đều, Miwiz tính) |
| Vùng cần chắc: câu 1–36 phần lớn; lộ trình tuần 3–5 | `03-topik2-nghe.md` mục A4, B2 (Miwiz suy, không phải quy định) |
| Năng lực cần có | [TC-NIIED] `03-topik2-nghe.md` mục A3 |
| Họ bẫy D, C, E, B, K | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược, ghi trong ngoặc ở bảng giải |
| Lần 1 nắm ý, lần 2 xác nhận; không để trống | `03-topik2-nghe.md` mục E1. Chỉ nói ô bỏ trống chắc chắn 0 điểm |
| Công thức, kinh nghiệm, luyện mỗi ngày | Miwiz soạn, dựa trên `03-topik2-nghe.md` mục C1, E8–E9 |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/*.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Câu mẫu, ví dụ tiếng Hàn, nghĩa từ | Miwiz soạn, không chép đề thật; cần giáo viên bản ngữ duyệt |

## Cảnh báo kiểm máy còn giữ

- 창간, 기념식, 구독자: danh từ ngành báo chí, đời thường, không có trong danh mục NIKL (창간 và 구독자 là mục 고급 của 한국어기초사전 theo tra KRDICT). Giữ vì cần cho lời phát biểu kỷ niệm báo (câu mẫu 3), có nghĩa trong bảng từ vựng.

## Từ cấp 6 đã đưa vào bảng từ vựng kèm nghĩa

취지, 후원자 (후원), 거르다 (끼니를 거르다): có trong bảng từ vựng. 거르다 ở KRDICT hiện nghĩa đầu là 'lọc'; nghĩa 'bỏ bữa' do Miwiz viết, cần duyệt.

## Điểm cần người duyệt xem

- Tất cả tình huống là hư cấu: tủ lạnh chung của khu phố (câu 25–26), thuế lưu trú du khách một thành phố (31–32, mức 천 원 tự đặt), tờ 「새벽마을신문」 (35–36). Không nêu như chính sách hay số liệu thật.
- Câu 25 ①: ý của những người lo vệ sinh; người duyệt xem có bị coi là chi tiết (D1) hay ý người khác (D2). Không ảnh hưởng đáp án đúng.
- Câu 31 ③ là lý do người nam nêu để đòi công khai; đã gắn D1 (chi tiết đúng, không phải kết luận). Người duyệt cân nhắc có bị cãi là ý chính hay không.
- Câu 32 ④ (đáp án) dài 23 chữ, hơi trên trung bình 12.8–22.8; trung bình bốn phương án 22.5.
- Đủ độ dài: câu mẫu 1 dài 280 chữ (khoảng 208–282, sát trần), câu mẫu 2 dài 236 (203–251), câu mẫu 3 dài 275 (209–291). Đếm chữ Hàn bằng script, không tính nhãn 여자/남자.
- Ngữ pháp cấp 5 dùng trong câu mẫu: -는 데다가, -는 이상, -는 동시에(cấp 5); -는다면 (cấp 4); đối chiếu bằng tay theo `nikl-ngu-phap-cap.tsv`. Tránh các dạng định ngữ trích dẫn -는다는, -자는 (cấp 6) bằng cách đổi câu.
- Phép tính 'đúng 12 trong 16 câu của nhóm này, cần thêm 2 câu ở 37–50' là phép tính Miwiz, không phải quy định.
- Bài chỉ có câu mẫu cho nhóm 25–26, 31–32, 35–36; các nhóm 21–22, 23–24, 27–28, 29–30, 33–34 mô tả trong bảng, cấp 4 đã có mẫu 21–22, 27–28.

- Đáp án: 25 ③, 26 ②, 31 ①, 32 ④, 35 ②, 36 ③.

## Lưu ý chung

- Nghĩa từ do Miwiz chọn theo ngữ cảnh đề, đối chiếu `tra_krdict.py` ở mức có mục từ; chưa duyệt từng nghĩa. Cần giáo viên bản ngữ duyệt.
- Bộ thẻ đề xuất chưa tạo. Đáp án do Miwiz tự giải lại; chưa có người giải mù hay giáo viên bản ngữ duyệt. Chưa đăng Miwiz.
