# Ghi chú duyệt: Đọc quảng cáo, thông báo (Đọc 5–8) · TOPIK II cấp 5

Tệp: `cap5-doc-cau5-8.json` → `cap5-doc-cau5-8.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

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

- 대여 (5급), 돌아다니다, 반납, 보관, 관람, 촬영, 입장, 좌석, 환불: nghĩa theo KRDICT, rút gọn.
- 청소기, 선풍기, 냉장고, 세탁기: từ danh mục NIKL, không cần giải nghĩa thêm.

## Điểm cần người duyệt xem

- Câu mẫu 1: ① 선풍기, ③ 냉장고, ④ 세탁기 là đồ điện gia dụng khác; xin người duyệt xác nhận không ai cãi 선풍기 "là đồ làm sạch" (quạt chỉ tạo gió).
- Câu mẫu 2 ② 물건 보관: nguy cơ bị cãi vì bài có 집 안에 둘 자리가 없어도; đã giải thích là lý do khỏi phải mua, bài nói mượn rồi trả. ① 중고 판매 loại vì trái 사지 말고.
- Câu mẫu 3 ④ 공연 소개: bài có từ 공연 nhưng chỉ nêu quy định; xin xác nhận không ai cãi là đúng.
- Ba văn bản là mô tả bằng chữ của hình trong đề; khi dựng ảnh cần dùng khung quảng cáo, không có tên sản phẩm.
- Vị trí đáp án: ②, ④, ③.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

1.  외출한 사이에 바닥이 깨끗해집니다. / 버튼만 누르면 알아서 집 안을 돌아다닙니다. / 계단 앞에서는 스스로 멈춥니다. || ① 선풍기 ② 로봇 청소기 ③ 냉장고 ④ 세탁기
2.  사지 말고 빌려 쓰세요. / 필요한 기간만 쓰고 / 다 쓰면 돌려주면 됩니다. / 집 안에 둘 자리가 없어도 걱정 없습니다. || ① 중고 판매 ② 물건 보관 ③ 이사 서비스 ④ 물건 대여
3.  ● 공연이 시작된 뒤에는 들어갈 수 없습니다. ● 공연 중에는 사진이나 영상을 찍으면 안 됩니다. ● 음식물은 가지고 들어갈 수 없습니다. || ① 좌석 예약 ② 표 환불 ③ 관람 규칙 ④ 공연 소개

## Lưu ý chung

- Ngữ pháp cấp 5 lấy từ danh mục NIKL (5급): đã đối chiếu từng mục trong bảng. Không dùng ngữ pháp cấp 7 trở lên (không có) và không có mục cấp 6 trong câu mẫu.
- Ngữ pháp cấp 5 trong bài: -기만 하면 (từ -기만 하다), -기에 앞서, -는 동시에, 에 관한 (từ 에 관하여); -든지 là 4급, -도록 là 3급 (nhắc lại). Ví dụ trong bảng là câu Miwiz soạn.
- Bộ thẻ đề xuất 20 thẻ = 12 từ + 5 ngữ pháp + 3 câu mẫu.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
