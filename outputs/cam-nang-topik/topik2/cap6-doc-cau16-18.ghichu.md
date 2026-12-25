# Ghi chú duyệt: Điền nội dung (Đọc 16–18) · TOPIK II cấp 6

Tệp: `cap6-doc-cau16-18.json` → `cap6-doc-cau16-18.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi; cảnh báo còn lại xem mục "Từ ngoài danh mục NIKL". Vị trí đáp án: câu mẫu 1 ②, 2 ④, 3 ①. Độ dài đoạn 104, 104, 110 chữ Hàn (giới hạn 93–136); phương án trung bình 14,3, 14,3, 15,0 chữ (giới hạn 6,8–16,5).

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

- 막상 (6급), 무난하다 (6급), 경향 (5급), 설정: nghĩa rút gọn hoặc Miwiz viết; 설정 không có trong danh mục.
- Khái niệm 계획 오류 (planning fallacy) và 도플러 효과 giải thích theo mức thường thức, không dẫn nghiên cứu cụ thể.

## Từ ngoài danh mục NIKL (cảnh báo giữ lại và lý do)

- 심리학, 알림, 설정, 파동, 촘촘하다, 사이렌, 도플러: từ nội dung thật; giữ. 라 (cảnh báo giả: Kiwi tách 라고).

## Điểm cần người duyệt xem

- Câu mẫu 1: ④ 계획이 늦어지면 곧바로 포기한다 loại vì đoạn không nói về bỏ cuộc; xin xác nhận không ai cãi.
- Câu mẫu 2: chỗ trống đối lập; ① 아무도 quá tuyệt đối; xin xác nhận ④ là đáp án duy nhất.
- Câu mẫu 3: ② là cơ chế đúng của hiệu ứng nhưng sai chiều (sóng phía trước giãn ra); xin kiểm vật lý của đáp án ① (nguồn âm tiến lại gần thì sóng phía trước ép lại, nghe cao hơn).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

16. 방학이 시작되기 전에는 ... 이처럼 사람들은 ( ). || ② 일이 끝나는 시간을 짧게 예상한다
17. 새 휴대 전화에는 ... 그러나 ( ). ... || ④ 대부분 처음 설정을 그대로 쓴다
18. 구급차가 사이렌을 울리며 ... ( ) 때문이다 ... 도플러 효과 || ① 앞쪽으로 가는 파동의 간격이 좁아지기

## Lưu ý chung

- Ngữ pháp: mọi mục trong bảng đối chiếu từng mục với danh mục NIKL; mục ghi "không có mục riêng" là cách ghép thông dụng, không phải mục của danh mục. Không có ngữ pháp cấp 7 trở lên.
- Chủ đề đã `grep` trong `topik2/*.json` mọi cap3–6 (Nghe, Đọc, Viết) trước khi giữ; các chủ đề đã dùng trong yêu cầu không xuất hiện.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập. Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
- Bộ thẻ đề xuất 21 thẻ = 12 từ + 6 ngữ pháp + 3 câu mẫu.
