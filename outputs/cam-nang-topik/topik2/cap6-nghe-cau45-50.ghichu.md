# Ghi chú duyệt: Bài giảng và thái độ người nói (Nghe 45–50) · TOPIK II cấp 6

Tệp: `cap6-nghe-cau45-50.json` → `cap6-nghe-cau45-50.html`. Kết quả `kiem_bai.py` (trần từ vựng 6): ĐẠT, 0 lỗi, 6 cảnh báo. `dung_html.py` dựng xong.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Số câu, điểm, câu 21–50 phát 2 lần | [CHUẨN] `standard/pbt/PBT-standard.md`; `03-topik2-nghe.md` mục A1 |
| Câu lệnh, loại câu hỏi, số lượt, độ dài chữ Hàn (220–321), độ dài phương án | [ĐO] `design-guide/pbt/topik2-nghe.md`; câu lệnh chép nguyên văn |
| Cấp 6 = 230/300; Nghe khoảng 78/100 = 39 câu | `03-topik2-nghe.md` mục A2 (chia đều, Miwiz tính) |
| Vùng cần chắc: cả đề; lộ trình tuần 3–7 | `03-topik2-nghe.md` mục A4, B2 (Miwiz suy, không phải quy định). Cách chia 14/16, 4/6, 3/8 là gợi ý của Miwiz |
| Năng lực cần có | [TC-NIIED] `03-topik2-nghe.md` mục A3 |
| Họ bẫy B, C, D, K, N | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược, ghi trong ngoặc ở bảng giải |
| Lần 1 nắm ý, lần 2 xác nhận; không để trống | `03-topik2-nghe.md` mục E1. Chỉ nói ô bỏ trống chắc chắn 0 điểm |
| Công thức, kinh nghiệm, luyện mỗi ngày | Miwiz soạn, dựa trên `03-topik2-nghe.md` mục C1, E8–E9 |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/*.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Câu mẫu, ví dụ tiếng Hàn, nghĩa từ | Miwiz soạn, không chép đề thật; cần giáo viên bản ngữ duyệt |

## Cảnh báo kiểm máy còn giữ

- Từ không có trong danh mục NIKL: 편향, 확증, 줄임, 매몰, 일상어, 국어학자. Đều là danh từ nội dung (tên khái niệm, đồ vật, thuật ngữ) hoặc từ ghép/gốc bị tách; giữ vì là từ thật của chủ đề, có nghĩa ở bảng từ vựng hoặc ở bảng giải.

## Từ cấp 6 và ngữ pháp

- Trần từ vựng 6 (bằng cấp bài), nên không có từ vượt cấp cần bổ sung ngoài bảng. Ngữ pháp: Cấp 6: -는 한이 있어도, -ㄴ다는, -ㄴ 마당에; cấp 5 nhắc lại: -은 채; cấp 4 nhắc lại: -든 -든. Đối chiếu bằng tay với `nikl-ngu-phap-cap.tsv`.

## Chủ đề và độ dài

- Ba mẫu: thiên kiến xác nhận (확증 편향), từ viết tắt và từ mới, chi phí chìm (매몰 비용). Đã grep: không trùng 방관자 효과, 도시 재생, 공유지의 비극 (cấp 5).
- Độ dài: 270, 276, 292 chữ Hàn; phương án trung bình 19,2–22,2 chữ. Giới hạn theo guide: 220–321.
- Đáp án: 45 ③, 46 ④; 47 ①, 48 ②; 49 ④, 50 ②. Vị trí đáp án đã đổi giữa các câu mẫu.

## Điểm cần người duyệt xem

- Mẫu 1 và 3 giải thích khái niệm tâm lý và kinh tế học theo định nghĩa thông thường; ví dụ phim, đọc báo chính sách là hư cấu. Người duyệt xác minh định nghĩa "확증 편향", "매몰 비용의 오류".
- Mẫu 2: lập luận của nhà ngôn ngữ ("từ mới hầu hết biến mất khi hết thịnh hành") là nhận định chung, không có số liệu; người duyệt xem có cần hedge thêm.
- Câu 46 ④ và 48 ②: phương án đúng gộp hai bước (nhận rồi đề xuất, nêu nguy cơ rồi khuyên). Người duyệt xem các phương án sai có thể bị cãi là "một nửa đúng" không.
- Câu 50: dùng cách hỏi 말하는 방식; câu 46 và 48 dùng 태도 (mỗi đề thật chỉ in một cách).

## Lưu ý chung

- Nghĩa từ do Miwiz chọn theo ngữ cảnh đề; đã đối chiếu `tra_krdict.py` một mẫu (계좌, 시각, 사은품, 날카롭다, 가라앉다, 해치다, 부러지다, 빈틈, 거스르다...) và không thấy lệch nghĩa; các từ còn lại chưa duyệt từng nghĩa, cần giáo viên bản ngữ duyệt.
- Mục tiêu cấp 6 nói thật theo mục A2, A3, A4 của cẩm nang: 39 câu đúng trên 50; không hứa đỗ hay điểm số; ô bỏ trống chắc chắn 0 điểm.
