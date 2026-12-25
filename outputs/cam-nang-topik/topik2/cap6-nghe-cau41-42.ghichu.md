# Ghi chú duyệt: Bài giảng (Nghe 41–42) · TOPIK II cấp 6

Tệp: `cap6-nghe-cau41-42.json` → `cap6-nghe-cau41-42.html`. Kết quả `kiem_bai.py` (trần từ vựng 6): ĐẠT, 0 lỗi, 14 cảnh báo. `dung_html.py` dựng xong.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Số câu, điểm, câu 21–50 phát 2 lần | [CHUẨN] `standard/pbt/PBT-standard.md`; `03-topik2-nghe.md` mục A1 |
| Câu lệnh, loại câu hỏi, số lượt, độ dài chữ Hàn (224–292), độ dài phương án | [ĐO] `design-guide/pbt/topik2-nghe.md`; câu lệnh chép nguyên văn |
| Cấp 6 = 230/300; Nghe khoảng 78/100 = 39 câu | `03-topik2-nghe.md` mục A2 (chia đều, Miwiz tính) |
| Vùng cần chắc: cả đề; lộ trình tuần 3–7 | `03-topik2-nghe.md` mục A4, B2 (Miwiz suy, không phải quy định). Cách chia 14/16, 4/6, 3/8 là gợi ý của Miwiz |
| Năng lực cần có | [TC-NIIED] `03-topik2-nghe.md` mục A3 |
| Họ bẫy B, C, D, K, N | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược, ghi trong ngoặc ở bảng giải |
| Lần 1 nắm ý, lần 2 xác nhận; không để trống | `03-topik2-nghe.md` mục E1. Chỉ nói ô bỏ trống chắc chắn 0 điểm |
| Công thức, kinh nghiệm, luyện mỗi ngày | Miwiz soạn, dựa trên `03-topik2-nghe.md` mục C1, E8–E9 |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/*.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Câu mẫu, ví dụ tiếng Hàn, nghĩa từ | Miwiz soạn, không chép đề thật; cần giáo viên bản ngữ duyệt |

## Cảnh báo kiểm máy còn giữ

- Từ không có trong danh mục NIKL: 안료, 위엄, 오방색, 절기, 등분, 거두, 겨울잠, 경칩, 단청, 쓰임, 처서, 알록달록, 입춘, 하지. Đều là danh từ nội dung (tên khái niệm, đồ vật, thuật ngữ) hoặc từ ghép/gốc bị tách; giữ vì là từ thật của chủ đề, có nghĩa ở bảng từ vựng hoặc ở bảng giải.

## Từ cấp 6 và ngữ pháp

- Trần từ vựng 6 (bằng cấp bài), nên không có từ vượt cấp cần bổ sung ngoài bảng. Ngữ pháp: Cấp 6: -ㄴ다는; cấp 5 nhắc lại: -는 동시에; cấp 4 nhắc lại: -을수록. Đối chiếu bằng tay với `nikl-ngu-phap-cap.tsv`.

## Chủ đề và độ dài

- Ba mẫu: 『직지』, 단청, 이십사절기. Đã grep: không trùng 판소리, 동의보감, 돌잔치 (cấp 5), 온돌, 마루, 한지 (cấp 4) và các cấp thấp hơn.
- Độ dài: 284, 287, 263 chữ Hàn; phương án trung bình 14,5–21,8 chữ. Giới hạn theo guide: 224–292.
- Đáp án: 41 ④, 42 ②; 41 ②, 42 ④; 41 ③, 42 ①. Vị trí đáp án đã đổi giữa các câu mẫu.

## Điểm cần người duyệt xem

- SỰ THẬT CẦN XÁC MINH (mẫu 1): 『직지』 in năm 1377 (trong bài đọc bằng số Hàn "천삼백칠십칠 년"), tại chùa 흥덕사 ở 청주; cuối sách ghi nơi và thời gian in; được xem là sách in chữ rời kim loại còn lại cổ nhất; vào Di sản tư liệu thế giới UNESCO năm 2001. Người duyệt đối chiếu nguồn chính thức (Cục Di sản Hàn Quốc, UNESCO).
- SỰ THẬT (mẫu 2): ngũ phương sắc xanh-đông, đỏ-nam, vàng-giữa, trắng-tây, đen-bắc; nhà thường dân thời Joseon không làm 단청; thuốc màu chống ẩm và sâu "어느 정도" (đã hedge). Người duyệt xác minh.
- SỰ THẬT (mẫu 3): tiết khí chia theo vị trí mặt trời (khoảng nửa tháng một tiết), 경칩 là sâu và động vật ngủ đông thức dậy, 처서 là nóng lui. Người duyệt xác minh.
- Mẫu 1 câu 42 ④ sai vì 2001 là năm vào danh sách, không phải năm in; người duyệt xem cách nói này có gây hiểu lầm cho người học hay không.
- Mẫu 2 câu 42 ②: dùng "전혀" để đánh dấu tuyệt đối hóa (C6), còn bài nói "ở mức nào đó" (어느 정도).

## Lưu ý chung

- Nghĩa từ do Miwiz chọn theo ngữ cảnh đề; đã đối chiếu `tra_krdict.py` một mẫu (계좌, 시각, 사은품, 날카롭다, 가라앉다, 해치다, 부러지다, 빈틈, 거스르다...) và không thấy lệch nghĩa; các từ còn lại chưa duyệt từng nghĩa, cần giáo viên bản ngữ duyệt.
- Mục tiêu cấp 6 nói thật theo mục A2, A3, A4 của cẩm nang: 39 câu đúng trên 50; không hứa đỗ hay điểm số; ô bỏ trống chắc chắn 0 điểm.
