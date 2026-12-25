# Ghi chú duyệt: Đối thoại chuyên đề (Nghe 39–40) · TOPIK II cấp 6

Tệp: `cap6-nghe-cau39-40.json` → `cap6-nghe-cau39-40.html`. Kết quả `kiem_bai.py` (trần từ vựng 6): ĐẠT, 0 lỗi, 8 cảnh báo. `dung_html.py` dựng xong.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Số câu, điểm, câu 21–50 phát 2 lần | [CHUẨN] `standard/pbt/PBT-standard.md`; `03-topik2-nghe.md` mục A1 |
| Câu lệnh, loại câu hỏi, số lượt, độ dài chữ Hàn (224–283), độ dài phương án | [ĐO] `design-guide/pbt/topik2-nghe.md`; câu lệnh chép nguyên văn |
| Cấp 6 = 230/300; Nghe khoảng 78/100 = 39 câu | `03-topik2-nghe.md` mục A2 (chia đều, Miwiz tính) |
| Vùng cần chắc: cả đề; lộ trình tuần 3–7 | `03-topik2-nghe.md` mục A4, B2 (Miwiz suy, không phải quy định). Cách chia 14/16, 4/6, 3/8 là gợi ý của Miwiz |
| Năng lực cần có | [TC-NIIED] `03-topik2-nghe.md` mục A3 |
| Họ bẫy B, C, D, K, N | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược, ghi trong ngoặc ở bảng giải |
| Lần 1 nắm ý, lần 2 xác nhận; không để trống | `03-topik2-nghe.md` mục E1. Chỉ nói ô bỏ trống chắc chắn 0 điểm |
| Công thức, kinh nghiệm, luyện mỗi ngày | Miwiz soạn, dựa trên `03-topik2-nghe.md` mục C1, E8–E9 |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/*.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Câu mẫu, ví dụ tiếng Hàn, nghĩa từ | Miwiz soạn, không chép đề thật; cần giáo viên bản ngữ duyệt |

## Cảnh báo kiểm máy còn giữ

- Từ không có trong danh mục NIKL: 공구, 대여료, 사다리, 드릴, 누리집, 항해사, 톱, 길고양이. Đều là danh từ nội dung (tên khái niệm, đồ vật, thuật ngữ) hoặc từ ghép/gốc bị tách; giữ vì là từ thật của chủ đề, có nghĩa ở bảng từ vựng hoặc ở bảng giải.

## Từ cấp 6 và ngữ pháp

- Trần từ vựng 6 (bằng cấp bài), nên không có từ vượt cấp cần bổ sung ngoài bảng. Ngữ pháp: Cấp 6: -자니, -으니만큼; cấp 5 nhắc lại: -는 데다가; cấp 4 nhắc lại: -을수록. Đối chiếu bằng tay với `nikl-ngu-phap-cap.tsv`.

## Chủ đề và độ dài

- Ba mẫu: thư viện cho mượn dụng cụ của thành phố, ngân sách do cư dân quyết định, sự kiện "thư viện sống" (mượn người). Dự án, số liệu (số loại dụng cụ, số người dùng, số "sách người") đều hư cấu, nói rõ là ví dụ.
- Độ dài: 252, 255, 282 chữ Hàn; phương án trung bình 17,2–23,0 chữ. Giới hạn theo guide: 224–283.
- Đáp án: 39 ③, 40 ④ (hỏi 뒤); 39 ①, 40 ② (hỏi 전); 39 ④, 40 ① (hỏi 뒤). Vị trí đáp án đã đổi giữa các câu mẫu.

## Điểm cần người duyệt xem

- Mẫu 2 (hỏi 전): đáp án nằm ở câu đầu của người dẫn (<i>앞에서 ~ 하셨습니다</i>) theo đúng kiểu cap5; ba phương án sai đều là nội dung trong đoạn (N5). Người duyệt xem câu hỏi có bị cãi vì đáp án cũng nằm trong đoạn nghe hay không.
- Mẫu 1 câu 39 ④: người dẫn báo trước chỉ cách làm thẻ và lưu ý khi mượn; "cách dùng dụng cụ" bị loại vì không được báo (N4). Người duyệt xem có quá giống ③ hay không.
- Mẫu 3: "항해사" và "길고양이를 돌보는 분" chỉ là ví dụ về "người sách", không phải người thật.

## Lưu ý chung

- Nghĩa từ do Miwiz chọn theo ngữ cảnh đề; đã đối chiếu `tra_krdict.py` một mẫu (계좌, 시각, 사은품, 날카롭다, 가라앉다, 해치다, 부러지다, 빈틈, 거스르다...) và không thấy lệch nghĩa; các từ còn lại chưa duyệt từng nghĩa, cần giáo viên bản ngữ duyệt.
- Mục tiêu cấp 6 nói thật theo mục A2, A3, A4 của cẩm nang: 39 câu đúng trên 50; không hứa đỗ hay điểm số; ô bỏ trống chắc chắn 0 điểm.
