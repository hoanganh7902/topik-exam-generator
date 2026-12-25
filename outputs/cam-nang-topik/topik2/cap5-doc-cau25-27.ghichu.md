# Ghi chú duyệt: Hiểu tiêu đề bài báo (Đọc 25–27) · TOPIK II cấp 5

Tệp: `cap5-doc-cau25-27.json` → `cap5-doc-cau25-27.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 9 cảnh báo; từ trên cấp đã giải nghĩa: 역대, 한파, 상인, 고용, 폭염, 절전 (6급)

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

- 역대, 호소, 한파, 폭염, 절전, 고용, 상인: nghĩa theo KRDICT, rút gọn. 한파 thêm nghĩa bóng "thời kỳ khó khăn" (취업 한파): Miwiz soạn, cần duyệt.
- 울상, 껑충, 야시장, 취업자: không có trong danh mục NIKL, nghĩa Miwiz soạn theo cách dùng ở tiêu đề báo, cần duyệt (울상: vẻ mặt sắp khóc, nghĩa bóng ủ rũ, khó xử).
- 급감, 빨간불, 청신호, 불티 (bảng "Đã học ở cấp 4"): nhắc lại từ bài cấp 4 cùng dạng.

## Từ ngoài danh mục NIKL được giữ (cảnh báo còn lại)

- `누리`, `학당`: trong tên 누리-세종학당 ở mục lộ trình, là tên riêng, giữ nguyên.
- `울상`, `껑충`, `야시장`, `취업자`: từ báo chí, nghĩa trong bảng từ vựng của bài. `빨간불`, `청신호`, `불티나다`: nhắc lại từ cấp 4.

## Điểm cần người duyệt xem

- Câu 26 (thay 2026-12-23 theo góp ý, chủ đề cũ về du lịch quá tải đã bỏ): ③ là đáp án; ④ giữ nửa đúng (ô bán chạy) nhưng đổi 울상 thành "làm ăn tốt"; xin người duyệt xác nhận ④ sai rõ.
- Câu 25 ③ đúng nửa đầu, sai nửa sau (chính phủ không đối phó); câu 25 ① thêm quyết định tăng giá điện mà tiêu đề không nói.
- Câu 27 ②: đọc 한파 thành rét thật; xin xác nhận không ai cãi đây là cách đọc hợp lý.
- Ba tiêu đề là tin giả định, không có sự kiện hay số liệu thật.
- Chủ đề đã đối chiếu với `cap5-nghe-*`, `cap5-viet-*` (không có 장마, 야시장).
- Vị trí đáp án: câu 25 ④, 26 ③, 27 ①.
- Độ dài (chữ Hàn): tiêu đề 17, 19, 15; phương án trung bình 26,5 · 26,3 · 27,3 (giới hạn tiêu đề 11–24, phương án 20–28,5).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

- 25. 폭염 속 전력 수요 ‘역대 최고’, 정부 절전 호소; 26. 장마 길어져 우산 판매 ‘껑충’, 야시장 상인은 ‘울상’; 27. 청년 취업자 감소 계속, 고용 시장 ‘한파’ và 12 phương án.
- Mục ngữ pháp 4 dòng: -는 가운데, -는데도, -자고 호소하다, -기로 하다.
