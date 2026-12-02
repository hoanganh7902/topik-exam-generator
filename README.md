# topik-exam-generator

Project xây dựng skill **tạo đề thi TOPIK** đúng cấu trúc chính thức, dùng từ vựng từ giáo trình theo từng cấp. Phạm vi: TOPIK I và II. Làm PBT (đề giấy) trước, IBT (thi máy) sau, tách riêng từng loại. Đầu ra: Word/PDF in được. Cách skill chạy xem `skill/SKILL.md`; nguồn của các quy tắc xem `SOURCES.md`.

**Trạng thái:** kho từ vựng và bản chuẩn cấu trúc PBT đã chốt. Design-guide PBT (chung, TOPIK I Nghe và Đọc, TOPIK II Nghe, Đọc và Viết) đã chốt (2026-11-27).

| Thư mục | Nội dung |
|---|---|
| `standard/` | Cấu trúc đề (số câu, điểm, thời gian, cấp). `standard/pbt/PBT-standard.md` là bản chuẩn PBT |
| `design-guide/` | Hướng dẫn soạn từng dạng câu |
| `samples/`, `exams/` | Đề mẫu; đề thật các kỳ 41–96 và văn bản đã trích; kho đề tạo ra |
| `textbooks/`, `vocab/` | Giáo trình gốc và bản trích; kho từ vựng theo cấp (`vocab_final.tsv`), từ điển KRDICT |
| `skill/` | `SKILL.md` và các script |
| `reference-docs/` | Tài liệu gốc để đối chiếu, gồm `official-docs-topik-pbt/` (cấu trúc TOPIK PBT, Quy định NIIED số 218) và `item-design-docs-topik/` (khung đánh giá, câu lệnh, độ khó). **Chỉ đọc lại khi người dùng yêu cầu** |
| `tests/` | Đề thử để kiểm skill |
