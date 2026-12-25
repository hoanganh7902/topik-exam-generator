# Ghi chú duyệt: Đọc quảng cáo, thông báo (Đọc 5–8) · TOPIK II cấp 6

Tệp: `cap6-doc-cau5-8.json` → `cap6-doc-cau5-8.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi; cảnh báo còn lại xem mục "Từ ngoài danh mục NIKL". Vị trí đáp án: câu mẫu 1 ③, 2 ①, 3 ④. Giới hạn từ ngoài kho tối đa 1 từ mỗi câu: đã thay 반려동물, 목줄, 케이스 để giữ đúng.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-doc.md` |
| Cấp 6 = 230/300; Đọc khoảng 78/100 = 39 câu trên 50 (chia đều ba phần) | `04-topik2-doc.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc (cả đề, gồm đoạn dài 42–50) | `04-topik2-doc.md` mục A4 (Miwiz suy, không phải quy định) |
| Chia giờ | `04-topik2-doc.md` mục F1 (gợi ý Miwiz theo [ĐO]) |
| Năng lực cần có | [TC-NIIED] (`04-topik2-doc.md` mục A3, cấp 6) |
| Độ dài văn bản, độ dài phương án, tỉ lệ từ cấp 1–2 | [ĐO] `design-guide/pbt/topik2-doc.md` (giới hạn của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một họ nhiễu, ghi trong ngoặc ở bảng giải |
| Lộ trình tuần, luyện mỗi ngày | `04-topik2-doc.md` mục B, C1 (gợi ý của Miwiz, không phải quy định) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | Miwiz viết theo 한국어기초사전 (đối chiếu KRDICT); mục ghi ở dưới là Miwiz soạn, cần duyệt |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; tên người, địa danh hư cấu |

## Nghĩa tự viết hoặc không có trong KRDICT, Miwiz chọn (cần duyệt)

- 장치 (5급), 수리, 방문, 고장, 보관함, 피우다, 방해: nghĩa rút gọn theo KRDICT; nghĩa của các mục không có trong danh mục (수리, 방문, 고장, 보관함) do Miwiz viết, cần duyệt.

## Từ ngoài danh mục NIKL (cảnh báo giữ lại và lý do)

- `르` (trong "를 막론하고"): Kiwi tách sai trợ từ, không phải từ thật; giữ.

## Điểm cần người duyệt xem

- Câu mẫu 1: ① 분실물 센터 có thể bị cãi vì cùng chuyện đồ bị mất; loại vì bài nói vật dán lên đồ để tự tìm, không nói nơi nhận đồ nhặt được. Xin xác nhận.
- Câu mẫu 2: ④ 제품 교환 và ③ 배송 설치 cùng lĩnh vực đồ điện; mỗi cái không khớp dòng "고쳐 드립니다".
- Câu mẫu 3: ba dòng quy tắc; ② 시설 소개, ③ 이용 요금 không có dòng nào khớp.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

1. 열쇠나 지갑에 붙여 두세요. ... || ① 분실물 센터 ② 열쇠 보관함 ③ 물건 찾는 장치 ④ 휴대 전화 요금
2. 고장 난 가전제품, 들고 나올 필요 없습니다. ... || ① 방문 수리 ② 중고 판매 ③ 배송 설치 ④ 제품 교환
3. ● 불은 정해진 곳에서만 피울 수 있되 밤 10시 이후에는 피울 수 없습니다. ... || ① 예약 방법 ② 시설 소개 ③ 이용 요금 ④ 이용 규칙

## Lưu ý chung

- Ngữ pháp: mọi mục trong bảng đối chiếu từng mục với danh mục NIKL; mục ghi "không có mục riêng" là cách ghép thông dụng, không phải mục của danh mục. Không có ngữ pháp cấp 7 trở lên.
- Chủ đề đã `grep` trong `topik2/*.json` mọi cap3–6 (Nghe, Đọc, Viết) trước khi giữ; các chủ đề đã dùng trong yêu cầu không xuất hiện.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập. Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
- Bộ thẻ đề xuất 23 thẻ = 14 từ + 6 ngữ pháp + 3 câu mẫu.
