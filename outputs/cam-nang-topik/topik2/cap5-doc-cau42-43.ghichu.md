# Ghi chú duyệt: Đọc văn học (Đọc 42–43) · TOPIK II cấp 5

Tệp: `cap5-doc-cau42-43.json` → `cap5-doc-cau42-43.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 7 cảnh báo; từ trên cấp đã giải nghĩa: 홀가분하다, 후련하다, 씁쓸하다, 못마땅하다, 애틋하다, 녹슬다, 슬그머니 (6급)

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

- 애틋하다: KRDICT mục 1 ghi "lo lắng, lo âu", lệch với cách dùng thường gặp; bài dùng "thương nhớ day dứt, trìu mến" (mục 2 và cách dùng chung), cần duyệt.
- 씁쓸하다: KRDICT ghi "cay đắng, hơi không thích"; bài viết "chua chát, đắng lòng".
- 뭉클하다, 허전하다, 후련하다, 홀가분하다, 못마땅하다, 난처하다, 녹슬다, 슬그머니, 가장자리: nghĩa theo KRDICT, rút gọn.
- 자물쇠, 느티나무, 만지작거리다: không có trong danh mục NIKL, nghĩa Miwiz soạn.

## Từ ngoài danh mục NIKL được giữ (cảnh báo còn lại)

- `누리`, `학당`: trong tên 누리-세종학당 ở mục lộ trình, là tên riêng, giữ nguyên.
- `뭉클`: tách gốc của 뭉클하다 (5급), nằm trong danh mục. `자물쇠`, `느티나무`, `만지작거리다`, `퇴근길`: từ thật của nội dung, đã giải nghĩa trong bảng hoặc là từ ghép thường.

## Điểm cần người duyệt xem

- Câu 42 mẫu 1: ② 홀가분하다 và ④ 난처하다 bị loại vì không có gánh nặng được gỡ hay tình huống khó xử; ① 못마땅하다 trái với cảnh ông nhớ lại lời cha bên gốc cây. Xin xác nhận không ai cãi 홀가분하다 hợp (ông về quê sau 20 năm).
- Câu 42 mẫu 2: ③ 난처하다 loại vì không có tình huống bí; ① 후련하다 và ② 흐뭇하다 trái chiều. Xin xác nhận 서운하다 là duy nhất; nếu người duyệt thấy 아쉽다 hay 섭섭하다 cũng hợp thì cần bỏ từ đó khỏi bảng.
- Câu 43: ba phương án sai chỉ lệch một chi tiết (mùa, tuần, người thông báo).
- Truyện hư cấu, không trích tác phẩm. Không dùng lại cấp 3 (tài xế xe buýt, 민수), cấp 4 (thợ sửa giày, thi thông dịch) và cap5 câu 19–24 (thi chạy).
- Vị trí đáp án: câu 42 ③, 43 ② (mẫu 1); câu 42 ④, 43 ④ (mẫu 2).
- Độ dài (chữ Hàn): truyện 436 và 391 (giới hạn 358–467); phương án câu 43 trung bình 22,0 và 21,5.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

- Hai đoạn truyện, hai câu 42 và hai câu 43 (tổng 8 phương án câu 43, 8 từ tâm trạng).
