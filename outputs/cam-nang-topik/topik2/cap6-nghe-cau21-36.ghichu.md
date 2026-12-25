# Ghi chú duyệt: Nghe một đoạn, trả lời hai câu hỏi (Nghe 21–36) · TOPIK II cấp 6

Tệp: `cap6-nghe-cau21-36.json` → `cap6-nghe-cau21-36.html`. Kết quả `kiem_bai.py` (trần từ vựng 6): ĐẠT, 0 lỗi, 7 cảnh báo. `dung_html.py` dựng xong.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Số câu, điểm, câu 21–50 phát 2 lần | [CHUẨN] `standard/pbt/PBT-standard.md`; `03-topik2-nghe.md` mục A1 |
| Câu lệnh, loại câu hỏi, số lượt, độ dài chữ Hàn (239–291 theo guide 21–36 (29–30: 223–287; 31–32: 203–251; 35–36: 209–291)), độ dài phương án | [ĐO] `design-guide/pbt/topik2-nghe.md`; câu lệnh chép nguyên văn |
| Cấp 6 = 230/300; Nghe khoảng 78/100 = 39 câu | `03-topik2-nghe.md` mục A2 (chia đều, Miwiz tính) |
| Vùng cần chắc: cả đề; lộ trình tuần 3–7 | `03-topik2-nghe.md` mục A4, B2 (Miwiz suy, không phải quy định). Cách chia 14/16, 4/6, 3/8 là gợi ý của Miwiz |
| Năng lực cần có | [TC-NIIED] `03-topik2-nghe.md` mục A3 |
| Họ bẫy B, C, D, K, N | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược, ghi trong ngoặc ở bảng giải |
| Lần 1 nắm ý, lần 2 xác nhận; không để trống | `03-topik2-nghe.md` mục E1. Chỉ nói ô bỏ trống chắc chắn 0 điểm |
| Công thức, kinh nghiệm, luyện mỗi ngày | Miwiz soạn, dựa trên `03-topik2-nghe.md` mục C1, E8–E9 |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/*.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Câu mẫu, ví dụ tiếng Hàn, nghĩa từ | Miwiz soạn, không chép đề thật; cần giáo viên bản ngữ duyệt |

## Cảnh báo kiểm máy còn giữ

- Từ không có trong danh mục NIKL: 과학관, 내빈, 폐교, 전시물, 숲길, 화학자, 입장객. Đều là danh từ nội dung (tên khái niệm, đồ vật, thuật ngữ) hoặc từ ghép/gốc bị tách; giữ vì là từ thật của chủ đề, có nghĩa ở bảng từ vựng hoặc ở bảng giải.

## Từ cấp 6 và ngữ pháp

- Trần từ vựng 6 (bằng cấp bài), nên không có từ vượt cấp cần bổ sung ngoài bảng. Ngữ pháp: Cấp 6: -기 일쑤이다, -ㄴ 마당에, -라는 것; cấp 3 nhắc lại: -었더니. Đối chiếu bằng tay với `nikl-ngu-phap-cap.tsv`.

## Chủ đề và độ dài

- Ba mẫu (phỏng vấn người pha nước hoa, tranh luận thu điện thoại trong giờ học, phát biểu khai trương bảo tàng khoa học thiếu nhi) đều là tình huống hư cấu, không viện dẫn nghiên cứu hay số liệu thật. Đã grep mọi cap3 đến cap6 (Nghe, Đọc, Viết), thay hai mẫu đầu vì trùng với cap6-nghe-cau17-20 (thông dịch thủ ngữ) và cap6-nghe-cau13-16 (hiệu sách cũ).
- Độ dài: 270, 250, 273 chữ Hàn; phương án trung bình 15,0–22,8 chữ. Giới hạn theo guide: 239–291 theo guide 21–36 (29–30: 223–287; 31–32: 203–251; 35–36: 209–291).
- Đáp án: 29 ②, 30 ④; 31 ①, 32 ③; 35 ④, 36 ①. Vị trí đáp án đã đổi giữa các câu mẫu.

## Điểm cần người duyệt xem

- Câu 31 mẫu 2: câu chốt gộp hai ý (một ví dụ không đủ + đề xuất quy định chung do giáo viên và học sinh cùng lập). Người duyệt xem ① có đủ bao quát để không bị cãi với đề xuất ở lượt cuối.
- Câu 32 mẫu 2: ④ (nhận ví dụ và đòi siết chặt) đối lập rõ, nhưng người duyệt xem có cần hạ mức ② (phản đối quy định) để không giống ①.
- Câu 29 mẫu 1: ① (người lên kế hoạch quảng cáo) và ④ (nhà hóa học) bị loại vì bài không nhắc; người duyệt xem có cần thêm manh mối.
- Câu 30 mẫu 1: ④ dựa vào đoạn khách hàng khóc khi nhớ bếp của mẹ; ý "mùi hương gợi lại ký ức" là cảm nhận của nhân vật, không phải tuyên bố khoa học.
- Câu 36 mẫu 3: ④ (hàng xóm mua dụng cụ mới) sai vì bài nói gom dụng cụ cũ.

## Lưu ý chung

- Nghĩa từ do Miwiz chọn theo ngữ cảnh đề; đã đối chiếu `tra_krdict.py` một mẫu (계좌, 시각, 사은품, 날카롭다, 가라앉다, 해치다, 부러지다, 빈틈, 거스르다...) và không thấy lệch nghĩa; các từ còn lại chưa duyệt từng nghĩa, cần giáo viên bản ngữ duyệt.
- Mục tiêu cấp 6 nói thật theo mục A2, A3, A4 của cẩm nang: 39 câu đúng trên 50; không hứa đỗ hay điểm số; ô bỏ trống chắc chắn 0 điểm.
