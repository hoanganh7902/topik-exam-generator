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

## 2b. Hằng số T2 đã chốt (2026-12-03, giả định, hiệu chỉnh khi có đề và audio thật)

- **D1:** Nghe 100, Đọc 100, Viết 100, tổng 300. **Phân bố đáp án:** mỗi phương án 11–14 lần trên mỗi phần 50 câu.
- **D4, xác suất làm đúng của thí sinh ngưỡng (dễ / vừa / khó):** cấp 3 (120): 0,75 / 0,40 / 0,10; cấp 4 (150): 0,85 / 0,50 / 0,15; cấp 5 (190): 0,90 / 0,70 / 0,30; cấp 6 (230): 0,95 / 0,85 / 0,50. Đây là ma trận giả định cũ dựng theo quota 1/3, không phải số liệu thí sinh. Từ 2026-12-24 bỏ quota 1/3 để bám nhóm dạng đề thật (`design-guide/pbt/topik2-phan-bo-do-kho.md`); ma trận chưa được hiệu chuẩn lại nên không dùng điểm kỳ vọng để ép cân tỷ lệ dễ/vừa/khó. D4 chỉ tính Nghe và Đọc; Viết giả định đạt cùng tỷ lệ.
- **G6:** CẢNH BÁO nếu thời lượng audio ước lượng ngoài 50–64 phút (hạ ngày 2026-12-03, trước đó 52–66) (đề thật 62,0; thời gian làm bài 60). Hằng số đọc `SYL_PER_SEC_BASE` đo riêng cho T2 khi có audio thật.
- **B5 ngữ pháp:** không có danh sách chặn tay. Mọi mẫu có trong `vocab/grammar_patterns.tsv` (quyển 1–6) hợp lệ; mẫu ngoài bảng chỉ CẢNH BÁO để người duyệt bản ngữ quyết (trần T2 là cấp 6 nên không có mẫu "vượt cấp" để chặn cứng).
- **Viết:** khuôn khối `[VIẾT]` ở `skill/SKILL.md` (mục "Phần Viết TOPIK II"); số ký tự tính cả dấu cách và dấu câu. Số hóa Miwiz: thẻ type 1 kèm "Ý chính" gạch đầu dòng.

## 3. Việc cần làm trong code

**Trạng thái 2026-12-03 (đã làm, mới thử bằng đề giả `tests/test_t2.py`):** **số câu phẳng** (người dùng chốt 2026-12-03; `skill/scripts/t2num.py`): trong `de-nhap.md`, `khung.tsv` (cột `so_cau`; số thật ở cột `so_cau_de`) và mọi báo cáo, Nghe 1–50, Viết 51–54, Đọc 55–104 (số thật + 54), vì Nghe và Đọc cùng đánh số 1–50; đề in và bộ thẻ vẫn hiện số thật; de-nhap.md T2 có ba dòng `# PHẦN NGHE`, `# PHẦN VIẾT`, `# PHẦN ĐỌC`; mục 1 (`b5_check_structure.py`, thêm kiểm Viết 53 và 54, chạy từng nhóm bằng `--cau nghe:1-3|doc:5-8|viet:51-52|all`), mục 2 (`b5_check_extra.py`, kiểm từng PHẦN), mục 3 (`b5_check_grammar.py`), mục 4 (`b4_gen_scripts.py`) đã làm; `b8_build_pdf.py`, `b10_build_deck.py` đã hỗ trợ T2. **Đã chỉnh thêm (cùng ngày):** chuỗi evals `chuan-bi` chạy được với đề giả T2 (bản mù bỏ Viết; chia duyệt bản A: câu 1–54, bản B: 55–104), `b9_check_media.py` kiểm hai tệp đề, hai bảng đáp án, audio 58–64 phút; `b2_build_frame.py` sửa lỗi cũ lấy khoảng chia độ dài của Nghe cho Đọc (khóa theo kỹ năng). **Chưa làm / chưa thử:** `gom`, đợt 2 và `07-sua-loi` với T2 (chưa có đề thật để chạy), `b7_make_audio.py` và ảnh với T2 (chưa tạo audio thử), các vai trong `skill/evals/vai/` còn câu "Đề TOPIK I chỉ dùng kho cấp 1–2" (03, 04, 05, quy-tac-chung) và `01-kiem-script.md` ghi ngữ pháp "vượt cấp 2": cần đề xuất sửa trước khi chạy T2 (chưa sửa vì là file chuẩn). Các mục dưới đây là bản mô tả gốc.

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

## 5. Bài học khi làm đề T2 đầu tiên (PBT-T2-0001, 2026-12-03)

- **Số câu phẳng:** soạn `de-nhap.md` và dựng khung với Nghe 1–50, Viết 51–54, Đọc 55–104 (số thật + 54); cột `so_cau_de` giữ số thật; PDF và bộ thẻ hiện số thật. Lý do: Nghe và Đọc cùng đánh số 1–50, mà mọi script (kiểm, evals) khóa theo số câu.
- **Soạn song song:** đề được soạn thành 5 phần (Nghe 1–30, Nghe 31–50, Viết, Đọc 55–79, Đọc 80–104) ghi ở `exams/pbt/PBT-T2-0001/parts/`, mỗi phần tự kiểm trong thư mục tạm bằng `b5_check_structure.py --so-de <tmp> --cau ...`, rồi gộp thành `de-nhap.md` (`# PHẦN NGHE`, `# PHẦN VIẾT`, `# PHẦN ĐỌC`). Khi gộp, nhóm bị chia đôi giữa hai phần (nhóm 79–81, tiêu đề bài báo) phải nối thành một nhóm. Phải phân chủ đề trước cho từng phần để không trùng; kiểm trùng chủ đề sau khi gộp bằng `b5_check_similar.py`.
- **Lỗi khung đã sửa:** `b2_build_frame.py` lấy khoảng chia độ dài của Nghe cho nhóm Đọc cùng nhãn (ví dụ 21–22); nay khóa theo kỹ năng.
- **A11 với "X 또는 Y":** design-guide T2 ghi hai cách hỏi nối bằng 또는 (Nghe 39, 46, 48, 50); đề thật chỉ in một. `lenh_hop_le` chấp nhận từng cách.
- **Câu giới thiệu loại nội dung (Nghe 37–48):** ghi ở dòng riêng `**Câu giới thiệu:**` của nhóm (ví dụ "다음은 교양 프로그램입니다. 잘 듣고 물음에 답하십시오."); `b4_gen_scripts.py` đưa vào kịch bản voice sau câu lệnh.
- **Thời lượng audio T2:** ước lượng ban đầu (hằng số của T1) cho 91–97 phút, sai. Tổng chữ Nghe của đề (khoảng 9.500 chữ Hàn tính cả lần đọc lại) nằm trong khoảng đề thật (8.150–9.930), nên nội dung không quá dài. Tổng hợp thử 7 tệp bằng edge-tts ở rate −20% và −35% (media-standard 1.3) cho hệ số lời đọc 0,662 so với hằng số T1; với hệ số đó đề này ước 67–70 phút, còn **vượt chuẩn 60–62 phút** khoảng 5–8 phút. Hằng số `SEC_PER_CHAR_T2` (b4) và hệ số 0,662 (b5_check_extra G6) mới đo trên 7 tệp; đo lại trên cả đề khi tạo audio. Hướng xử lý chưa chốt: rút gọn hội thoại Nghe hoặc xem lại rate T2 trong media-standard 1.3 (cần người dùng quyết).
- **Hình ở Viết 53:** có hai khối `[HÌNH]` cùng câu (đồ thị cột và tròn); kích thước hình văn bản dạng thư 1090x700 do người soạn đặt, chưa kiểm bằng `b7_make_text_images.py`.
- **Chưa kiểm:** cách đếm ký tự Viết 53–54 (cả dấu cách và dấu câu) so với cách tính của đề thật; tầng 2–3 evals (người duyệt bản ngữ phải nắm trình độ cấp 3–6); tranh loại A 715x477 chưa tạo.
- **Chạy evals vòng 1 cho T2 (2026-12-03, PBT-T2-0001):** `chuan-bi`, bốn vai, `gom`, phân xử đều chạy với số câu phẳng; bản mù bỏ Viết (51–54 không có trong `giai.json`, `b5_merge_tang2.py` bỏ qua câu khung không có đáp án). Sau lượt phân xử, `gom` có thể lặp lại "Đợt 2: phan-xu.md" khi còn CẢNH BÁO chưa quyết; lúc đó không phân xử thêm mà sang bước sửa: lời giao việc `sua-loi.md` chỉ được `gom` tự sinh khi không còn đợt 2, nên có thể dựng thủ công từ `b5_round.phieu_sua` và `role_body("07-sua-loi.md")` (xem lịch sử phiên 2026-12-03). Tầng 3 đọc lại cả 104 câu mỗi lượt khi tầng 3 chưa từng đạt (tốn). Lời giao việc ghi trình độ "cấp 1–2" ở gói duyệt (`goi-duyet-ban-ngu.md` từ `b5_make_review_pack.py`) cần chỉnh theo loại đề. Ba lượt sửa của đề này: (1) phiếu sửa theo câu, (2) sửa các câu còn CHẶN/CẢNH BÁO, (3) rút gọn Nghe cho audio còn khoảng 61,8 phút; sau lượt 3 còn 4 câu (44, 56, 60, 93).
- **Rút gọn Nghe T2 cho vừa 60–62 phút:** cắt riêng theo mục tiêu `do_dai_muc_tieu` của khung chỉ tiết kiệm được khoảng 2,4 phút; muốn về 60–62 phải rút xuống gần cận dưới khoảng độ dài của design-guide (D3 mềm chỉ ghi chú). Nhóm 13–20 rút gần một nửa (khoảng 80–100 chữ). Việc này làm một số nhóm ngắn hơn đề thật; hiệu chỉnh rate (media-standard 1.3) vẫn là hướng thay thế.
- **Tác nhân con (lịch sử 2026-12-03):** khi đó dùng Sonnet; từ 2026-12-11 chọn theo profile nền tảng ở `skill/agents/nen-tang.md`, không bắt Codex/host khác có Sonnet. Lỗi API 403 "insufficient balance" từng xảy ra ngẫu nhiên giữa các lượt, chạy lại đúng lệnh thì được.
- **Media T2 (2026-12-03, PBT-T2-0001):** audio đủ 51 tệp tổng 65,4 phút (chuẩn 60–62; `b9` M2 cảnh báo ngoài 58–64); hệ số lời đọc T2 đã hiệu chỉnh thành 0,713 (b4 `SEC_PER_CHAR_T2`, b5_check_extra G6), sau đó ước lượng khớp thực (65,4). Muốn về 60–62 cần rút thêm khoảng 5% chữ Nghe hoặc đổi rate (media-standard 1.3); chưa làm. Tranh AI câu 1–2 (8 tranh) đã xem từng tranh: đạt chi tiết cần đo; trang phục nhân vật nữ ở câu 2 chưa nhất quán giữa các tranh (quần jeans và kaki, sofa be và xám), chấp nhận. Khối đồ thị ghi `Trục ngang:` và `Trục dọc:` PHẢI ở hai dòng riêng (cùng dòng làm chữ Việt lọt vào hình). Dòng `(xem hình ...)` ở phần Viết là ghi chú soạn: b8 bỏ qua; `**Câu giới thiệu:**` không in trong đề (chỉ vào lời dẫn). PDF Viết: câu lệnh nhóm không in lặp ở câu. Vòng 2 phần máy: ĐẠT, 0 CHẶN, 2 CẢNH BÁO (M2 thời lượng; U1 chưa kiểm Miwiz). File xuất: `ouput/PBT-T2-0001/` (5 PDF, 21 ảnh, 51 voice).
- **Tốc độ đọc T2 đổi về bình thường (người dùng chốt 2026-12-03):** rate 0% cho cả độc thoại và hội thoại (trước: −20%/−35%; đã sửa `media-standard.md` 1.3 và `b4_gen_scripts.py`). Tạo lại audio PBT-T2-0001: 51,3 phút (trước đó 65,4 phút ở rate cũ), thấp hơn chuẩn 60–62 khoảng 9 phút vì nội dung đã rút gọn (khoảng 8.200 chữ Hàn tính cả lần đọc lại; đề thật khoảng 8.150–9.930). Hằng số ước lượng ở rate 0%: `SEC_PER_CHAR_T2` hệ số 0,513 (b4) và 0,80 (G6 của b5_check_extra), khớp 51,3/51,1. Khoảng G6 (52–66) và M2 (58–64) của `b9` cần chỉnh theo quyết định về độ dài chuẩn audio T2.

