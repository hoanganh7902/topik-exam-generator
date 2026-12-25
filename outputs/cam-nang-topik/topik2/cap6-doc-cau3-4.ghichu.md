# Ghi chú duyệt: Chọn cấu trúc gần nghĩa (Đọc 3–4) · TOPIK II cấp 6

Tệp: `cap6-doc-cau3-4.json` → `cap6-doc-cau3-4.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi; cảnh báo còn lại xem mục "Từ ngoài danh mục NIKL". Vị trí đáp án: câu mẫu 1 ③, 2 ①, 3 ④. Độ dài đề 20, 16, 21 chữ Hàn (giới hạn 15–23).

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

- Bảy cặp gần nghĩa do Miwiz chọn. Vế "gần nghĩa với" nhiều mục không có mục riêng trong danh mục (-다 보면, 에 상관없이, -는 일이 많다, 매우): ghi rõ trong ô lưu ý của bài.
- -기 일쑤이다, -기 짝이 없다, -어 치우다: nghĩa tiếng Việt Miwiz viết, cần duyệt.
- Cấp ghi cho ngữ pháp thấp: -는데도 5급, -으려고 1급, -어 버리다 4급 (đối chiếu danh mục).

## Từ ngoài danh mục NIKL (cảnh báo giữ lại và lý do)

- `르` (trong "를 막론하고"): Kiwi tách sai trợ từ, không phải từ thật; giữ.

## Điểm cần người duyệt xem

- Câu mẫu 2: ② 나선 뒤에 là phương án dễ bị cãi nhất (gần nghĩa, khác thời điểm: "sau khi đã ra" so với "khi vừa định ra"); xin giáo viên bản ngữ xác nhận không đúng.
- Câu mẫu 1: ① 노력했으므로 sai vì nguyên nhân thay cho tương phản.
- Câu mẫu 3: ③ 나이 때문에 sai vì nêu nguyên nhân.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

1. 그는 밤낮으로 노력했건만 끝내 합격하지 못했다. || ① 노력했으므로 ② 노력한 덕분에 ③ 노력했는데도 ④ 노력하려고
2. 아침에 집을 나설라치면 꼭 전화가 온다. || ① 나서려고 하면 ② 나선 뒤에 ③ 나서는 바람에 ④ 나서는 대신
3. 이 버스는 나이를 막론하고 누구나 무료로 탈 수 있다. || ① 나이를 제외하고 ② 나이에 따라 ③ 나이 때문에 ④ 나이에 상관없이

## Lưu ý chung

- Ngữ pháp: mọi mục trong bảng đối chiếu từng mục với danh mục NIKL; mục ghi "không có mục riêng" là cách ghép thông dụng, không phải mục của danh mục. Không có ngữ pháp cấp 7 trở lên.
- Chủ đề đã `grep` trong `topik2/*.json` mọi cap3–6 (Nghe, Đọc, Viết) trước khi giữ; các chủ đề đã dùng trong yêu cầu không xuất hiện.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập. Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
- Bộ thẻ đề xuất 18 thẻ = 7 cặp + 8 từ + 3 câu mẫu.
