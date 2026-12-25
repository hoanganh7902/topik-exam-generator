# Ghi chú duyệt: Chọn cấu trúc gần nghĩa (Đọc 3–4) · TOPIK II cấp 5

Tệp: `cap5-doc-cau3-4.json` → `cap5-doc-cau3-4.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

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
| Lộ trình tuần, luyện mỗi ngày | `04-topik2-doc.md` mục B, C1 (gợi ý của Miwiz, không phải quy định); cấp 5 tuần 2 dồn câu 1–24 |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; tên người, địa danh hư cấu |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 게다가, 곧바로, 앞서, 무리, 상하다: nghĩa theo KRDICT, rút gọn (앞서 chọn nghĩa "trước, trước đó"; 무리 chọn nghĩa "quá sức").
- 밤을 새우다: KRDICT ghi mục 새우다; nghĩa "thức trắng đêm" là Miwiz ghép, cần duyệt.

## Điểm cần người duyệt xem

- -을 뿐만 아니라: danh mục Viện Quốc ngữ không có mục riêng, Miwiz đưa vào làm cặp gần nghĩa của -는 데다가 (đã ghi trong ô CHUY của bài). Cần giáo viên bản ngữ xác nhận cặp.
- Cặp -는 데다가 ≈ -을 뿐만 아니라, -기가 무섭게 ≈ -자마자, -다가는 ≈ -으면, -은 나머지 ≈ -어서, -을지라도 ≈ -더라도, -기에 앞서 ≈ -기 전에, 에도 불구하고 ≈ -지만: Miwiz chọn, đối chiếu ngữ nghĩa bằng tay, chưa tra KRDICT từng cặp.
- Câu mẫu 1 ① 비싸서: loại vì đổi cộng thêm thành nhân quả. Xin người duyệt xem có ai cho là đúng không.
- Câu mẫu 3 ④ 새우면: -다가는 mang ý cảnh báo, -으면 chỉ điều kiện; Miwiz coi gần nghĩa ở mức đủ để chọn trong đề. ③ 새우는 바람에 loại vì đi với kết quả đã xảy ra, không đi với 상할 것이다.
- Vị trí đáp án: ③, ①, ④. Độ dài câu đề 18–19 chữ Hàn (giới hạn 15–23).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

1.  이 가게는 값이 비싼 <u>데다가</u> 서비스도 나쁘다. || ① 비싸서 ② 비싸더라도 ③ 비쌀 뿐만 아니라 ④ 비싸기 전에
2.  그는 수업이 끝나<u>기가 무섭게</u> 교실을 나갔다. || ① 끝나자마자 ② 끝나기 전에 ③ 끝나더라도 ④ 끝나는 동안
3.  이렇게 매일 밤을 새우<u>다가는</u> 몸이 상할 것이다. || ① 새우더라도 ② 새우자마자 ③ 새우는 바람에 ④ 새우면

## Lưu ý chung

- Ngữ pháp cấp 5 lấy từ danh mục NIKL (5급): đã đối chiếu từng mục trong bảng. Không dùng ngữ pháp cấp 7 trở lên (không có) và không có mục cấp 6 trong câu mẫu.
- Bộ thẻ đề xuất 18 thẻ = 7 cặp + 8 từ + 3 câu mẫu.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
