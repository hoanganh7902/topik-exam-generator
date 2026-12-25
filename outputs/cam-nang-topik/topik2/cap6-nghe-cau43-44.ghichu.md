# Ghi chú duyệt: Phim tài liệu (Nghe 43–44) · TOPIK II cấp 6

Tệp: `cap6-nghe-cau43-44.json` → `cap6-nghe-cau43-44.html`. Kết quả `kiem_bai.py` (trần từ vựng 6): ĐẠT, 0 lỗi, 21 cảnh báo. `dung_html.py` dựng xong.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Số câu, điểm, câu 21–50 phát 2 lần | [CHUẨN] `standard/pbt/PBT-standard.md`; `03-topik2-nghe.md` mục A1 |
| Câu lệnh, loại câu hỏi, số lượt, độ dài chữ Hàn (239–292), độ dài phương án | [ĐO] `design-guide/pbt/topik2-nghe.md`; câu lệnh chép nguyên văn |
| Cấp 6 = 230/300; Nghe khoảng 78/100 = 39 câu | `03-topik2-nghe.md` mục A2 (chia đều, Miwiz tính) |
| Vùng cần chắc: cả đề; lộ trình tuần 3–7 | `03-topik2-nghe.md` mục A4, B2 (Miwiz suy, không phải quy định). Cách chia 14/16, 4/6, 3/8 là gợi ý của Miwiz |
| Năng lực cần có | [TC-NIIED] `03-topik2-nghe.md` mục A3 |
| Họ bẫy B, C, D, K, N | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược, ghi trong ngoặc ở bảng giải |
| Lần 1 nắm ý, lần 2 xác nhận; không để trống | `03-topik2-nghe.md` mục E1. Chỉ nói ô bỏ trống chắc chắn 0 điểm |
| Công thức, kinh nghiệm, luyện mỗi ngày | Miwiz soạn, dựa trên `03-topik2-nghe.md` mục C1, E8–E9 |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/*.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Câu mẫu, ví dụ tiếng Hàn, nghĩa từ | Miwiz soạn, không chép đề thật; cần giáo viên bản ngữ duyệt |

## Cảnh báo kiểm máy còn giữ

- Từ không có trong danh mục NIKL: 모루, 풀무, 애벌레, 하구, 물살, 다슬기, 개울가, 반딧불이, 은빛, 작업장, 받침대, 풀숲, 깜빡이다, 여름밤, 풀잎, 연어, 대장간, 낫, 호미, 이렇게, 꽁무니. Đều là danh từ nội dung (tên khái niệm, đồ vật, thuật ngữ) hoặc từ ghép/gốc bị tách; giữ vì là từ thật của chủ đề, có nghĩa ở bảng từ vựng hoặc ở bảng giải.

## Từ cấp 6 và ngữ pháp

- Trần từ vựng 6 (bằng cấp bài), nên không có từ vượt cấp cần bổ sung ngoài bảng. Ngữ pháp: Cấp 6: -을지언정, -을라치면; cấp 5 nhắc lại: -은 채로; cấp 4 nhắc lại: -ㄴ 탓에. Đối chiếu bằng tay với `nikl-ngu-phap-cap.tsv`.

## Chủ đề và độ dài

- Ba mẫu: cá hồi (연어), lò rèn (대장간), đom đóm (반딧불이). Đã grep: không trùng 해녀, 기러기, 김장 (cấp 5), 염전 (cấp 4).
- Độ dài: 243, 245, 251 chữ Hàn; phương án trung bình 14,0–19,5 chữ. Giới hạn theo guide: 239–292.
- Đáp án: 43 ①, 44 ③; 43 ③, 44 ①; 43 ②, 44 ④. Vị trí đáp án đã đổi giữa các câu mẫu.

## Điểm cần người duyệt xem

- SỰ THẬT (mẫu 1): cá hồi về sông đẻ trứng, ít ăn khi ngược dòng, chết sau khi đẻ (đúng với cá hồi Thái Bình Dương); giả thuyết ghi nhớ mùi nước sông đã hedge bằng "완전히 밝혀지지 않았지만 ... 본다". Người duyệt xác minh.
- SỰ THẬT (mẫu 2): rèn nung, đập lấp chỗ rỗng, nhúng nước nguội nhanh rồi nung nhẹ để nguội chậm (tôi và ram). Người duyệt xác minh thuật ngữ trong tiếng Hàn.
- SỰ THẬT (mẫu 3): ấu trùng một số loài sống dưới nước và ăn ốc; con đực bay và nháy sáng, con cái đậu trên lá đáp lại; ánh sáng đêm cản việc tìm bạn đời. Bài nói "종" nên không đại diện toàn bộ loài; người duyệt xem có cần nói rõ là đom đóm nhỏ ở suối.
- Mẫu 2 câu 44 ③: 풀무 (bễ) và 모루 (đe) đổi chỗ; người duyệt xem có bị cãi hay không.

## Lưu ý chung

- Nghĩa từ do Miwiz chọn theo ngữ cảnh đề; đã đối chiếu `tra_krdict.py` một mẫu (계좌, 시각, 사은품, 날카롭다, 가라앉다, 해치다, 부러지다, 빈틈, 거스르다...) và không thấy lệch nghĩa; các từ còn lại chưa duyệt từng nghĩa, cần giáo viên bản ngữ duyệt.
- Mục tiêu cấp 6 nói thật theo mục A2, A3, A4 của cẩm nang: 39 câu đúng trên 50; không hứa đỗ hay điểm số; ô bỏ trống chắc chắn 0 điểm.
