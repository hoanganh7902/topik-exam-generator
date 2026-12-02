# Evals vòng 1 cho TOPIK II (PBT): phần khác với TOPIK I

Đặc tả gốc là `skill/evals/evals-vong1.md` (viết cho TOPIK I). File này chỉ ghi **những gì khác** khi đề là TOPIK II, và việc cần làm để script chạy được. **Chưa có bản nháp TOPIK II nào và chưa có khung T2 cho đề cụ thể**, nên các điều chỉnh dưới đây chưa được chạy thử. Khi có nháp T2 đầu tiên thì làm theo mục 4 rồi chạy thử trước khi dùng.

## 1. Cấu trúc đề (theo `standard/pbt/PBT-standard.md`)

| Mục | TOPIK I | TOPIK II |
|---|---|---|
| Câu | Nghe 30, Đọc 40 (câu 1–70) | Nghe 50, Đọc 50, Viết 4 (câu 51–54 của bài Viết) |
| Điểm | 200 (Nghe 100, Đọc 100) | 300 (Nghe 100, Đọc 100, Viết 100) |
| Xếp cấp | cấp 1: 80–139; cấp 2: 140–200 | cấp 3: 120–149; cấp 4: 150–189; cấp 5: 190–229; cấp 6: 230–300 |
| Tệp đề | một tệp Nghe rồi Đọc | hai tệp: Nghe + Viết, và Đọc |
| Audio | 31 tệp, khoảng 41,8 phút | 51 tệp, khoảng 62,0 phút; câu 1–20 đọc một lần, từ câu 21 đọc hai lần (media-standard 1.3–1.6b) |
| Từ vựng | trần cấp 2 | trần cấp 6; đề thật khoảng 64% từ cấp 1–2, phần còn lại cấp 3–6 hoặc ngoài kho |

## 2. Mục dùng nguyên, mục phải đổi

**Dùng nguyên** (không phụ thuộc loại đề): A1–A7, A9, A10, A12, C1–C5, D2 (đổi con số phân bố: mỗi phương án 11–14 lần trong mỗi phần 50 câu), D5, D7, E, F, G1, G2 (đổi số tệp 51 và lời dẫn T2), G7–G9, H1–H4, H7, J1, K. Các file vai trong `skill/evals/vai/` dùng biến `{LOAI_DE}`, `{TRINH_DO}`, `{DESIGN_GUIDE}`; `b5_round.py` đã có bảng cho PBT-T2 nên không phải sửa lời giao việc.

**Phải đổi tham số:**

| Mục | Đổi gì |
|---|---|
| B1, B2 | trần từ vựng theo cột `tran_tu_vung` của khung T2 (cấp 3–6), giới hạn từ ngoài trần theo design-guide T2 |
| B5 | danh sách chặn ngữ pháp cấp 1–2 không dùng được; cần danh mục mẫu cấp 3–6 (hiện `vocab/grammar_patterns.tsv` có quyển 1–6, nhưng danh sách CHẶN tay chỉ cho TOPIK I) |
| B6, B7 | danh mục chủ đề: TOPIK II được dùng chủ đề xã hội, kinh tế, lịch sử trung lập (`chung.md` mục 8) |
| B9, G5, A11 | độ dài, số lượt thoại, câu lệnh chuẩn lấy từ `design-guide/pbt/topik2-nghe.md`, `topik2-doc.md`, `topik2-viet.md` thay cho `topik1-*` |
| C6 | bảng mục tiêu: `reference-docs/item-design-docs-topik/_text/khung-danh-gia_TOPIK-II.tsv` |
| D1 | tổng điểm: Nghe 100, Đọc 100, Viết 100, cả đề 300 |
| D4 | ngưỡng 120 / 150 / 190 / 230 cho cấp 3, 4, 5, 6; xác suất giả định cho từng cấp ngưỡng cần đặt lại (chưa có) |
| G6 | khoảng thời lượng audio 60–62 phút; hằng số đọc cần đo riêng cho độc thoại và hội thoại T2 |
| J2 | so với đề thật TOPIK II: `standard/pbt/_work/topik2_items.jsonl` |

**Cần mục mới cho T2:**

- **Viết (câu 51–54).** Không có phương án nên A2–A4, D2, D5, D6 không áp dụng. Cần: (a) câu 51, 52: mỗi chỗ trống một câu, có đáp án mẫu và quy tắc chấm ở `PBT-standard.md` mục 5; (b) câu 53: tài liệu cho sẵn đủ thông tin để viết 200–300 ký tự, số liệu nhất quán (A8, H6); (c) câu 54: đề bài có hướng triển khai rõ, không lệ thuộc kiến thức chuyên môn (B7); (d) barem A–F đủ cho người chấm. Kiểm bằng mô hình; script chỉ kiểm cấu trúc đề bài (độ dài yêu cầu ghi đúng, số lượng ý).
- **Câu có đồ thị và bảng (Nghe câu 3, Đọc 9–12, Viết 53).** Đây là loại E của kịch bản ảnh; cần mẫu kiểm H6 (số liệu, tổng, thứ hạng) khi có đề đầu tiên dùng loại E.
- **Đoạn nghe dài chuyên đề (Nghe 37–50)**: kiểm G8 (khả năng nhớ) theo cấp 3–6, không theo cấp 1–2.

## 3. Việc cần làm trong code

1. `b5_check_structure.py`: bỏ giới hạn mã `PBT-T1-…`; `load_limits` và `load_chia` đọc `topik2-*.md`; xử lý khung 104 dòng (có Viết) và nhóm đoạn dài dùng chung 2–3 câu; trần từ vựng theo khung.
2. `b5_check_extra.py`: tương tự mã đề; tham số D1, D4, G6, J2, C6 theo mục 2; các kiểm F, I4, A8 dùng lại nguyên.
3. `b5_check_grammar.py`: danh sách chặn cho T2 (chỉ chặn mẫu quá khó hoặc không thuộc cấp 3–6, không chặn mẫu cấp 3–5).
4. `b4_gen_scripts.py`: đã có khuôn lời dẫn T2 (media-standard 1.6b); cần thử với nháp T2.
5. `tests/test_scripts.py`: thêm test cho từng thay đổi trên (đề giả T2 nhỏ).

## 4. Thứ tự khi có đề T2 đầu tiên

1. Dựng khung T2 (`b2_build_frame.py 2`), soạn nháp theo design-guide T2.
2. Làm các thay đổi mục 3, chạy `python3 tests/run_tests.py`.
3. Chạy tầng 1 và đọc kỹ báo cáo: số báo nhầm cao nghĩa là hằng số hoặc danh sách chưa phù hợp T2, hiệu chỉnh trước khi mở tầng 2.
4. Tầng 2, tầng 3 làm đúng như TOPIK I theo `skill/evals/vai/quy-tac-chung.md`; người duyệt phải nắm trình độ cấp 3–6, không dùng mẫu "cấp 1–2".
