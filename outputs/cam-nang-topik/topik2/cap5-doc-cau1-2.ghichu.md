# Ghi chú duyệt: Điền ngữ pháp (Đọc 1–2) · TOPIK II cấp 5

Tệp: `cap5-doc-cau1-2.json` → `cap5-doc-cau1-2.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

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

- 차라리, 게다가, 심지어, 책임, 후회: nghĩa theo KRDICT, rút gọn. 게다가 dịch "thêm vào đó" (tránh cụm bị cấm "Hơn nữa").
- 지나치다: KRDICT có nhiều nghĩa, bài chỉ dùng "quá mức, quá đà".

## Điểm cần người duyệt xem

- Quan hệ -을뿐더러, -다가는, -느니, -은 나머지, -는 이상, -는 데다가, -을지라도: ý nghĩa và ràng buộc là Miwiz tổng hợp từ 한국어기초사전 và tài liệu ngữ pháp; cần giáo viên bản ngữ xác nhận cột "Không dùng khi".
- Câu mẫu 1 ③ 한 나머지: loại vì -은 나머지 kể kết quả đã xảy ra, vế sau là dự đoán 떨어질 수 있다. Xin người duyệt xác nhận không ai cãi là đúng.
- Câu mẫu 1 ① 하느니: không có so sánh hai lựa chọn nên bị loại; câu mẫu 3 ④ -을지라도 loại vì đi với 차라리 không tự nhiên.
- Câu mẫu 2 ② -는 이상 và ③ -는 탓에: loại vì đi với nghĩa vụ và nguyên nhân xấu, trái với ưu điểm ở vế sau.
- Bẫy F4: 놀기만 하다가 / 하다가는 trước 큰일 난다: 하다가 không có ý cảnh báo; cần duyệt.
- Vị trí đáp án: ②, ④, ①. Độ dài câu đề khoảng 14–17 chữ Hàn (giới hạn 11–17).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

1.  매일 게임만 ( ) 시험에 떨어질 수 있다. || ① 하느니 ② 하다가는 ③ 한 나머지 ④ 할뿐더러
2.  이 식당은 음식이 ( ) 가격도 싸서 손님이 많다. || ① 맛있는 이상 ② 맛있을지라도 ③ 맛있는 탓에 ④ 맛있을뿐더러
3.  싫은 모임에 억지로 ( ) 차라리 쉬는 편이 낫다. || ① 나가느니 ② 나가는 이상 ③ 나가다가는 ④ 나갈지라도

## Lưu ý chung

- Ngữ pháp cấp 5 lấy từ danh mục NIKL (5급): đã đối chiếu từng mục trong bảng. Không dùng ngữ pháp cấp 7 trở lên (không có) và không có mục cấp 6 trong câu mẫu.
- Cảnh báo kiểm: không còn (đã đổi câu bẫy 놀( ) thành 놀란 ( ) để tránh mảnh từ).
- Bộ thẻ đề xuất 18 thẻ = 7 ngữ pháp + 8 từ + 3 câu mẫu.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
