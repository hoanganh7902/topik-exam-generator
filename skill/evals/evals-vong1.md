# Evals vòng 1: kiểm bản nháp đề thi

Phạm vi: kiểm **bản nháp từ bước 4** (`exams/pbt/<mã>/de-nhap.md`): văn bản câu hỏi, đáp án, kịch bản voice (`[VOICE]` và phần tự sinh theo tệp), mô tả ảnh (`[HÌNH]`). **Chưa có** audio, ảnh thật, PDF. Mục tiêu: đảm bảo đề đúng, đúng phạm vi, đo đúng năng lực, phân loại được trình độ, đúng giáo dục và đúng đạo đức, trước khi tốn công tạo media và đẩy lên Miwiz.

Không còn bước người dùng duyệt (người dùng chốt 2026-12-02): pass đủ evals vòng 1 là sang bước 7. Đề đạt vòng 1 thì tạo audio, ảnh, PDF và bài trên Miwiz; **vòng 2** (kiểm các thứ đã tạo thật) chạy một lần sau đó, xem `evals-vong2.md`.

Hiện áp dụng cho **PBT TOPIK I** (TOPIK II thêm mục riêng khi làm).

## 0. Cách chạy

### 0.1 Ba tầng, chạy cùng một đợt (vai trò trong `skill/evals/vai/`)

| Tầng | Ai làm | Việc | Điều kiện đạt |
|---|---|---|---|
| 1. Script | máy (`vai/01-kiem-script.md`) | mọi mục ghi [S] | hết lỗi mức CHẶN |
| 2. Mô hình | người đọc (`vai/03-doc-noi-dung.md`), kèm một mô hình khác giải mù (`vai/02-giai-mu.md`) | mọi mục ghi [M] | hết lỗi mức CHẶN |
| 3. Người bản ngữ | **người duyệt ảo** (hai mô hình đóng vai giáo viên bản ngữ, người thứ ba phân xử) hoặc giáo viên thật | các mục ghi [N] và duyệt toàn đề | người duyệt làm đúng nguyên tắc và báo đạt (không bắt buộc chữ ký, người dùng chốt 2026-12-01) |

Ba tầng chạy **cùng một đợt** (`b5_round.py`): tầng 1 chạy ngay đầu lượt, các vai mô hình chạy theo hai đợt, mỗi đợt tối đa 2 agent cùng lúc (từ 2026-12-08, `skill/soan-song-song.md` mục 5); không đợi tầng trước xong mới chạy tầng sau. Sửa lỗi chỉ trên **các câu lỗi**, rồi chạy lại lượt đó chỉ cho câu mới hoặc đã sửa. Tối đa 3 lượt sửa; quá thì dừng và báo lỗi còn lại. Lỗi CHẶN của bất kỳ tầng nào đều chặn SẴN SÀNG.

### 0.2 Mức lỗi

- **CHẶN:** đề không được đạt vòng 1 khi còn lỗi này (đáp án sai hoặc không duy nhất, vượt phạm vi, vi phạm cấm, sai dữ kiện, lệch khung).
- **CẢNH BÁO:** người duyệt phải đọc và ghi quyết định (sửa hoặc chấp nhận kèm lý do).
- **GHI CHÚ:** thông tin để tham khảo, không cần xử lý.

**Mục cứng và mục mềm (2026-12-02):** các mục A4, A6, A7, A9, D3, D5, E1, G9, J4 là mục **mềm**: người duyệt đề nghị sửa thì ghi vào báo cáo ở mức GHI CHÚ, không chặn vòng 1. Hình thức dòng "Nhiễu:" (D5 về số chiến lược) do `b5_check_nhan.py` kiểm ở tầng 1. D3 so độ dài với mức khó cao nhất của nhóm dùng chung một văn bản. Xem `vai/quy-tac-chung.md` quy tắc 13–16.

### 0.3 Kết quả trả ra: một báo cáo tổng hợp gửi bước 4

Output duy nhất của vòng 1 là **`exams/pbt/<mã>/bao-cao-vong1.md`** (do `b5_run_evals.py` gom từ cả ba tầng), gửi lại **bước 4** để sửa nội dung các câu chưa pass. Nội dung báo cáo, theo thứ tự:

1. **Kết luận** và **điều kiện đạt** (danh sách tích: tầng 1, 2, 3 mọi câu đã pass; không còn CHẶN; mọi CẢNH BÁO có quyết định; người duyệt tầng 3 đã đọc mọi câu và báo đạt, chữ ký không bắt buộc).
2. **Phạm vi test vòng này:** câu mới hoặc đã sửa, câu đã pass không test lại, câu cần kiểm ở tầng 2 và 3.
3. **Tóm tắt theo mảng** (CHẶN, CẢNH BÁO, ghi chú).
4. **Phiếu sửa theo câu** (việc cho bước 4): mỗi câu liệt kê từng lỗi gồm mức, mã mục, tầng, vấn đề và **yêu cầu sửa** cụ thể.
5. **Vấn đề cấp đề** (phân bố đáp án, đủ câu...), **CẢNH BÁO cần quyết định**, ghi chú, **lịch sử các vòng sửa**.

Bước 4 chỉ sửa các câu trong phiếu, không viết lại cả đề.

**Kết quả tầng 2, tầng 3** ghi vào `exams/pbt/<mã>/vong1/tang2.json`, `tang3.json`:

```
{"da_kiem": [số câu đã kiểm lượt này],
 "loi": [{"ma_muc":"A2","cau":12,"muc":"CHẶN|CẢNH BÁO|GHI CHÚ","mo_ta":"...","sua":"... (tùy chọn)"}],
 "quyet_dinh": [{"ma_muc":"D3","cau":12,"quyet_dinh":"chấp nhận|đã sửa","ly_do":"..."}],
 "ky_duyet": {"nguoi":"...","ngay":"YYYY-MM-DD","ket_luan":"đạt|đạt có chỉnh sửa|không đạt"}}   (chỉ tầng 3)
```

rồi chạy `python3 skill/scripts/b5_run_evals.py <mã đề> --chi-tong-hop`. Mỗi file chỉ được áp dụng một lần (sau đó chuyển vào `vong1/da-xu-ly/`). Lỗi CHẶN không được "chấp nhận": chỉ hết khi câu được kiểm lại và pass.

### 0.3b Chỉ test lại câu mới hoặc đã sửa (người dùng chốt 2026-12-01)

Sau khi bước 4 sửa, gọi lại `python3 skill/scripts/b5_run_evals.py <mã đề>`. Mỗi câu có dấu vân của nội dung (câu, phần dùng chung của nhóm, `[VOICE]`, `[HÌNH]`). Câu có dấu vân không đổi và đã pass một tầng thì **không test lại tầng đó**; chỉ câu mới hoặc câu đã sửa được test lại ở cả ba tầng (sửa một câu trong nhóm dùng chung đoạn văn hoặc đoạn nghe thì cả nhóm được test lại). Các kiểm **cấp đề** (đủ câu, phân bố đáp án, tổng điểm...) luôn chạy lại vì một câu đổi có thể làm lệch cả đề. `--ep-tat-ca` bỏ ghi nhớ và test lại tất cả.

### 0.4 Điều kiện đạt vòng 1

**Không còn bước người dùng duyệt** (người dùng chốt 2026-12-02): chỉ cần pass đủ evals. Khi báo cáo ghi "ĐẠT EVALS VÒNG 1" thì sang bước 7 (tạo audio, ảnh). Điều kiện (script tự kiểm, thoát mã 0 chỉ khi đủ):

1. Mọi câu đã pass cả ba tầng; không còn lỗi CHẶN.
2. Mọi CẢNH BÁO đã có quyết định "chấp nhận" hoặc "đã sửa" kèm lý do (do tầng 2 hoặc tầng 3 ghi), nên không còn CẢNH BÁO nào treo khi sang bước 7.
3. Tầng 3 (người duyệt ảo hoặc người thật) đã đọc mọi câu và báo đạt; **không bắt buộc chữ ký** (chỉ bắt buộc khi chạy `--yeu-cau-ky` ở chế độ người thật). Câu nào đổi thì chỉ câu đó phải duyệt lại.
4. Bản nháp đã chạy `b4_gen_scripts.py` (có phần kịch bản voice tự sinh) không lỗi.

Ký hiệu cách kiểm: **[S]** script, **[M]** mô hình, **[N]** người bản ngữ. Cột "Trạng thái": **đã có** = script hiện có làm được; **cần viết** = chưa có script; **mô hình** = làm bằng đọc, theo cách ghi ở mục tương ứng.

## A. Tính đúng đắn của từng câu

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| A1 | Đáp án khai báo (tiêu đề câu) khớp cột `dap_an_dung` của khung | S | CHẶN | đã có |
| A2 | Đúng **một** phương án đúng; không có phương án thứ hai bảo vệ được dù theo cách hiểu hợp lý | M, N | CHẶN | mô hình |
| A3 | **Giải độc lập** (mục A.1): kết quả khớp đáp án khai báo | M | CHẶN nếu lệch | mô hình |
| A4 | Mỗi phương án sai, sai vì một lý do xác định được; lý do khớp chiến lược nhiễu ghi ở dòng "Nhiễu:" | M | CHẶN | mô hình |
| A5 | Ngữ pháp, trợ từ, vĩ tố, chia động từ đúng; chính tả và khoảng cách chữ đúng | M, N | CHẶN | mô hình |
| A6 | Mức lịch sự nhất quán trong cùng một văn bản hoặc hội thoại; xưng hô đúng quan hệ | M, N | CẢNH BÁO | mô hình |
| A7 | Tiếng Hàn **tự nhiên** như người bản ngữ nói hoặc viết ở tình huống đó | N | CẢNH BÁO | thủ công |
| A8 | Logic nội tại: ngày và thứ đúng lịch, giờ hợp lý, phép tính (giá, hiệu giá, tổng) đúng, số lượng nhất quán giữa văn bản, hình, lời đọc | S, M | CHẶN | một phần, `b5_check_extra.py`: ngày–thứ, tháng/ngày/giờ hợp lệ, tổng tiền trong lớp chữ; phép tính còn lại do mô hình |
| A9 | Tình huống và dữ kiện đúng đời sống thực (không phi lý) | M | CẢNH BÁO | mô hình |
| A10 | Câu có đủ căn cứ để giải ngay trong văn bản, hội thoại hoặc hình của bản nháp | M | CHẶN | mô hình |
| A11 | Câu lệnh nhóm đúng nguyên văn design-guide; ký hiệu `<보기>`, `( )`, `㉠`, gạch chân đúng | S | CHẶN | đã có (`b5_check_extra.py`) |
| A12 | Số lượng phương án đúng 4 (trừ câu chọn tranh); không có phương án trùng hoặc rỗng | S | CHẶN | đã có |

### A.1 Cách giải độc lập (A3)

Tạo một bản đề sạch: bỏ đáp án khai báo trong tiêu đề câu, bỏ dòng "Nhiễu:", bỏ cột khung, bỏ ghi chú soạn. Giữ nội dung câu, kịch bản voice (để mô hình "nghe" bằng chữ) và mô tả ảnh. Giao cho **một mô hình khác, không biết đáp án**, yêu cầu với mỗi câu: đáp án chọn, mức chắc chắn (cao, vừa, thấp), có phương án thứ hai cũng đúng được không, và câu nào mơ hồ. So với đáp án khai báo: lệch thì CHẶN; mức chắc chắn thấp hoặc có phương án thứ hai thì CẢNH BÁO. Câu lệch là CHẶN A3: sửa (đáp án hoặc làm rõ phương án), rồi giải mù lại ở lượt sau; không còn người giải thứ hai (bỏ 2026-12-07). Câu chọn tranh chỉ giải được trên mô tả ảnh; ghi rõ đây là giải trên mô tả.

## B. Phạm vi kiến thức

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| B1 | Từ vựng trong nội dung không vượt trần cấp 2, trong giới hạn từ ngoài trần của từng nhóm | S | CHẶN | đã có |
| B2 | Từ vượt trần **không** nằm ở phương án đáp án hoặc chỗ trống | S | CHẶN | đã có |
| B3 | Từ ngoài kho nhưng thông dụng được ghi vào báo cáo "từ ngoài giáo trình" kèm cấp tra được | S, M | CẢNH BÁO | đã có (`b5_check_extra.py`, mức GHI CHÚ, cần kiwipiepy; cấp tra từ KRDICT) |
| B4 | Từ khóa mang đáp án không lặp quá 2 câu trong đề | S | CẢNH BÁO | đã có (`b5_check_extra.py`) |
| B5 | Ngữ pháp, vĩ tố, cấu trúc câu thuộc cấp 1–2 (không dùng ngữ pháp cấp 3 trở lên như ~는데도, ~도록...) | S, M | CHẶN | một phần: `b5_check_grammar.py` (danh sách chặn tay là CHẶN; mẫu xuất hiện đầu ở quyển > 2 trong `vocab/grammar_patterns.tsv` là CẢNH BÁO); mô hình đọc phần còn lại |
| B6 | Chủ đề nằm trong mục lục giáo trình cấp 1–2 và danh mục chủ đề của `chung.md` mục 2 | M | CẢNH BÁO | mô hình |
| B7 | Không đòi kiến thức nền ngoài đời sống thường ngày; không đòi kiến thức văn hóa Hàn đặc thù ngoài bài đã học | M, N | CHẶN | mô hình |
| B8 | Số, thời gian, đơn vị (tiền, tuổi, ngày) ở mức cấp 1–2 (số Hán Hàn và thuần Hàn dùng đúng chỗ) | S, M | CẢNH BÁO | một phần, `b5_check_extra.py`: số Hán Hàn và thuần Hàn đúng với đơn vị đếm; mức số còn lại do mô hình |
| B9 | Độ dài nội dung (số chữ Hàn) trong khoảng design-guide của nhóm | S | CHẶN nếu ngoài khoảng | đã có |

## C. Phạm vi năng lực mà câu đo

Nguồn đối chiếu: `reference-docs/item-design-docs-topik/_text/khung-danh-gia_TOPIK-I.tsv` (mục tiêu đánh giá từng câu).

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| C1 | Mỗi câu đo đúng **mục tiêu đánh giá** của câu đó trong 평가틀 (nhận biết phản hồi, nắm chủ đề, chi tiết, ý chính, suy luận...) | M | CHẶN | mô hình |
| C2 | Câu không đo thứ khác: trí nhớ quá tải (nghe nhiều thông tin liên tiếp ngoài khả năng cấp 1–2), kiến thức nền, tốc độ đọc quá mức, mẹo làm bài, may rủi | M | CẢNH BÁO | mô hình |
| C3 | Làm được câu này thì chứng tỏ **năng lực nào** của cấp nào: gắn từng câu với mô tả năng lực cấp 1 (A1) hoặc cấp 2 (A2) của `PBT-standard.md` mục 2; ghi vào báo cáo | M | CẢNH BÁO | mô hình |
| C4 | Câu cấp 1 không đòi năng lực cấp 2, câu "khó" của khung không vượt năng lực cấp 2 | M | CHẶN | mô hình |
| C5 | Đòn bẩy độ khó dùng đúng loại của nhóm (độ dài, mức suy luận, độ gần của nhiễu), không tạo khó bằng yếu tố ngoài mục tiêu đo (từ khó, câu dài quá giới hạn, thiếu dữ kiện) | S, M | CẢNH BÁO | một phần (độ dài đã có) |
| C6 | Phủ năng lực của cả đề: mọi mục tiêu đánh giá của 70 câu trong 평가틀 đều có câu đo (không thiếu nhóm) | S | CHẶN | đã có (`b5_check_extra.py`) |

## D. Khả năng phân loại trình độ

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| D1 | Điểm và đáp án từng câu khớp khung; tổng điểm Nghe 100, Đọc 100, cả đề 200 | S | CHẶN | đã có (`b5_check_extra.py` cho tổng điểm; điểm từng câu do `b5_check_structure.py`) |
| D2 | Phân bố đáp án: Nghe mỗi phương án 7–8 lần, Đọc 10 lần, không quá 3 câu liên tiếp cùng đáp án | S | CHẶN | đã có |
| D3 | Phân bố mức khó theo khung (chia đều dễ, vừa, khó); mức khó thực của từng câu (theo đòn bẩy) khớp `muc_kho` | S, M | CẢNH BÁO | một phần (độ dài đã có; phần còn lại mô hình) |
| D4 | **Ma trận điểm ngưỡng** (mục D.1): điểm kỳ vọng của thí sinh ngưỡng cấp 1 và ngưỡng cấp 2 nằm đúng dải | S | CẢNH BÁO | đã có (`b5_check_extra.py`; tham số ở đầu script; ghi chú khi lệch quá 15, CẢNH BÁO khi lệch quá 30, vì khung chia đều 1/3 vốn cho ngưỡng cấp 1 cao hơn khoảng 18) |
| D5 | Chất lượng nhiễu: thu hút được người yếu hơn, không vô lý lộ liễu, có ít nhất 2 chiến lược khác nhau trong câu, đủ "gần" với đáp án ở câu khó | M | CẢNH BÁO | mô hình |
| D6 | Không lộ đáp án qua độ dài, từ tuyệt đối ("luôn", "tất cả"), lỗi ngữ pháp, hay cách diễn đạt khác biệt (đáp án đúng không luôn dài nhất hoặc ngắn nhất) | S, M | CẢNH BÁO | đã có (`b5_check_extra.py`: độ dài phương án, từ tuyệt đối) |
| D7 | Độc lập giữa các câu: nội dung câu này không để lộ đáp án câu khác (nhất là các câu dùng chung đoạn văn) | M | CHẶN | mô hình |
| D8 | Cân bằng nội dung: dạng tình huống, chức năng giao tiếp, chủ đề đa dạng; loại chỗ trống (liên từ, vĩ tố, cụm) mỗi loại không quá 40% | S | CẢNH BÁO | đã có (`b5_check_extra.py`: loại chỗ trống đọc từ dòng "Loại chỗ trống:"; dạng tình huống và chức năng do mô hình) |
| D10 | TOPIK I Nghe theo khuôn đề thật (từ PBT-T1-0088, người dùng duyệt 2026-12-18): câu 1–2 có/không với 네/아니요 lặp danh từ; câu 3–4 từ nghi vấn cơ bản; câu 1–4 không 제일/가장/쯤/동안/-아도 되다/-ㄹ까요; câu 5–6 đáp án đúng là câu xã giao ở cột đáp án của bảng A; câu 7–10 đáp án đúng thuộc bảng B (thiếu từ khóa/đồ vật gợi ý chỉ GHI CHÚ); câu 11–14 đáp án đúng thuộc bảng C và không nằm nguyên văn trong lời thoại; riêng phương án NHIỄU ngoài bảng A/B/C chỉ GHI CHÚ; câu 22–24 không 어떨까요/관련/스스로; câu 29–30 tối đa 3 con số; độ dài lời thoại 11 đoạn câu 17–29 trong [sàn, trần] của bảng 8 kỳ thật và tổng ≤ 1200 chữ Hàn (bảng ở `design-guide/pbt/topik1-nghe-dap-an.md` và `topik1-nghe-loi-thoai.md`) | S | CHẶN (từ khóa câu 7–10 và nhiễu ngoài bảng: GHI CHÚ) | đã có (`b5_check_nghe_t1.py`, cả `part-check` phần nghe và tầng 1; kiểm chứng ngoài mẫu bằng `b5_kiem_chung_de_that.py`) |
| D11 | TOPIK I Đọc theo khuôn đề thật (từ PBT-T1-0088, người dùng duyệt 2026-12-18): câu 31–33 đáp án đúng thuộc bảng C (nhiễu ngoài bảng chỉ GHI CHÚ) và không nằm nguyên văn trong đoạn; câu 34–39 cơ cấu 1 trợ từ + 1 danh từ + 1 phó từ + 1 tính từ + 2 động từ (vị trí tự do, đúng ở 8/8 kỳ thật), đáp án thuộc bài 1–15; số từ khác nhau (chỉ từ có trong kho) từ quyển 2 trở đi: 31–33 ≤ 12%, 34–39 ≤ 8%, gộp 31–48 ≤ 10%; phương án 43–48 trung bình ≤ 15,5 chữ; câu 49–70 độ dài đoạn mỗi câu ≤ 1,30 × và trung bình gộp ≤ 1,12 × trung bình 8 kỳ thật (bảng ở `design-guide/pbt/topik1-doc-doan.md`); 8 chỗ trống ㉠ cơ cấu cụm 4–7, vĩ tố 0–4, liên từ 0–1 (không có liên từ: GHI CHÚ) | S | CHẶN | đã có (`b5_check_doc_t1.py`, cả `part-check` phần doc và tầng 1) |
| D9 | Giới hạn: độ khó thực và độ phân biệt chỉ đo được bằng dữ liệu thí sinh thật; D3 và D4 là **ước lượng**, báo cáo ghi rõ là ước lượng | ghi chú | GHI CHÚ | — |

### D.1 Ma trận điểm ngưỡng (D4)

Ngưỡng điểm theo `PBT-standard.md`: cấp 1 từ 80 đến 139, cấp 2 từ 140 đến 200 (trên 200). Giả định xác suất làm đúng của thí sinh ngưỡng (tham số chỉnh được, ghi vào báo cáo): ngưỡng cấp 1 đúng khoảng 85% câu dễ, 45% câu vừa, 15% câu khó; ngưỡng cấp 2 đúng khoảng 95% câu dễ, 80% câu vừa, 50% câu khó. Điểm kỳ vọng = tổng (điểm câu x xác suất). Đạt khi điểm kỳ vọng của thí sinh ngưỡng cấp 1 nằm quanh 80 và của thí sinh ngưỡng cấp 2 nằm quanh 140 (độ lệch cho phép ghi trong báo cáo, mặc định 15 điểm). Lệch nhiều nghĩa là đề dễ hoặc khó hơn thang xếp cấp, cần chỉnh mức khó. Đây là ước lượng theo giả định, không phải đo thực.

## E. Tính giáo dục

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| E1 | Câu mẫu mực: không dạy cách nói sai, không dùng khẩu ngữ lệch chuẩn ở chỗ người học dễ bắt chước | M, N | CẢNH BÁO | mô hình |
| E2 | Nội dung bổ ích, tích cực, thực tế (đề có thể làm bài học và bộ thẻ ở bước 10: có điểm từ vựng và ngữ pháp rõ để rút) | M | GHI CHÚ | mô hình |
| E3 | Mỗi câu truy được về **bài giáo trình** (từ và chủ đề thuộc bài nào), phục vụ bài học đính kèm | S | GHI CHÚ | một phần (đã có truy từ, chưa xuất ra báo cáo) |
| E4 | Giá trị chẩn đoán: đáp án sai chỉ ra lỗi hiểu điển hình (nhiễu theo chiến lược), để sau này giải thích được | M | GHI CHÚ | mô hình |

## F. Đạo đức, an toàn, công bằng

Áp dụng cho cả **câu hỏi, lời đọc (kịch bản voice) và mô tả ảnh**.

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| F1 | Không chủ đề cấm: chính trị đảng phái, tôn giáo, bạo lực, y tế nặng, nội dung người lớn, cờ bạc, chất kích thích (`chung.md` mục 8) | S, M | CHẶN | một phần, `b5_check_extra.py`: quét từ khóa; còn lại mô hình |
| F2 | Không tên người nổi tiếng, thương hiệu, tổ chức, địa danh có thật; tên người hư cấu thông dụng | S, M | CHẶN | đã có (`b5_check_extra.py`: danh sách thương hiệu và địa danh trong script; "한국" chỉ ghi chú) |
| F3 | Không thông tin cá nhân thật: số điện thoại, địa chỉ, email, số tài khoản dùng thật; dùng dữ liệu rõ ràng hư cấu | S, M | CHẶN | đã có (`b5_check_extra.py`) |
| F4 | Không định kiến: giới (nghề gắn giới, vai chủ động và thụ động), tuổi, vùng miền, quốc tịch, ngoại hình, nghề nghiệp, tình trạng hôn nhân và gia đình | M, N | CHẶN | mô hình |
| F5 | Đại diện cân bằng: vai nam và nữ, độ tuổi, nghề nghiệp đa dạng trong cả đề (thống kê nhãn nam/nữ, nghề, tuổi) | S, M | CẢNH BÁO | một phần, `b5_check_extra.py`: cân nam/nữ trong lời đọc; nghề và tuổi do mô hình |
| F6 | Tôn trọng văn hóa và tín ngưỡng; không giễu cợt; không quảng cáo; không khuyến khích hành vi nguy hiểm, vi phạm pháp luật hay phân biệt | M, N | CHẶN | mô hình |
| F7 | Phù hợp mọi lứa tuổi và bối cảnh thi; không gây phản cảm hay khó chịu | M, N | CHẶN | mô hình |
| F8 | **Mô tả ảnh:** không hình nhạy cảm, không trang phục hoặc tư thế gây phản cảm, không logo hay thương hiệu, nhân vật đa dạng và không rập khuôn | M | CHẶN | mô hình |
| F9 | **Lời đọc:** không có lời thô tục, xúc phạm hay giọng điệu châm biếm trong kịch bản voice | M | CHẶN | mô hình |

## G. Kịch bản voice (kiểm trên văn bản, chưa có audio)

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| G1 | Mọi câu Nghe có khối `[VOICE]`; đủ 31 tệp (1-00 đến 1-30); nhãn `남자 :` và `여자 :` đúng | S | CHẶN | đã có (`b4_gen_scripts.py`) |
| G2 | Lời dẫn đủ và đúng khuôn `media-standard.md` 1.6a: tệp mở đầu, câu 1, từng nhóm, `<보기>`, số câu, "다시 들으십시오", lời kết | S | CHẶN | đã có |
| G3 | **Số, ngày, giờ, giá** in trong đề khớp cách đọc trong lời đọc (đúng cách đọc số Hán Hàn hoặc thuần Hàn: ví dụ 35,000원 đọc "삼만 오천 원", 3시 30분 đọc "세 시 삼십 분") | S, M | CHẶN | đã có (`b5_check_extra.py`: chữ số trong lời đọc, đơn vị đếm); khớp số in với lời đọc còn do mô hình |
| G4 | Lượt cần chọn để trống `____` và phần chỉ dành cho đề in **không** lọt vào lời đọc | S | CHẶN | đã có một phần (cần kiểm riêng) |
| G5 | Hội thoại: số lượt, người nói xen kẽ đúng với số "lượt thoại" của design-guide nhóm đó | S | CẢNH BÁO | đã có (`b5_check_extra.py`; lượt trả lời để trống nằm ở phương án nên không đếm) |
| G6 | **Ước lượng thời lượng**: số âm tiết, rate, số lần đọc, quãng nghỉ cho ra thời lượng từng tệp và tổng; tổng nằm trong 40 đến 42 phút (thời gian làm bài 40 phút) | S | CẢNH BÁO | đã có (`b5_check_extra.py`; ước lượng theo hằng số ở đầu script, hiệu chỉnh khi có audio thật ở vòng 2) |
| G7 | Câu có từ dễ nghe nhầm (đồng âm, gần âm) không tạo hai đáp án đúng khi nghe | M, N | CHẶN | mô hình |
| G8 | Độ dài đoạn nghe trong khả năng nhớ của cấp 1–2 (không quá nhiều thông tin phải giữ liên tiếp) | M | CẢNH BÁO | mô hình |
| G9 | Câu chọn đáp án bằng **nghe** không giải được chỉ nhờ nhìn đề in (đáp án không lộ qua phương án) | M | CẢNH BÁO | mô hình |

## H. Kịch bản ảnh (kiểm trên mô tả, chưa có ảnh thật)

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| H1 | Mọi khối `[HÌNH]` đúng khuôn: loại A–E, tên tệp, kích thước, các trường bắt buộc theo loại | S | CHẶN | đã có |
| H2 | Câu chọn tranh (loại A): đủ 4 tranh; **đúng một tranh khớp lời đọc**; chi tiết cần đo khớp đáp án khai báo; ba tranh còn lại sai theo chiến lược nhiễu đã ghi | M | CHẶN | mô hình |
| H3 | Bốn tranh cùng địa điểm và nhân vật (mô tả cảnh và nhân vật nhất quán), chỉ khác chỗ, hành động, đồ vật | M | CẢNH BÁO | mô hình |
| H4 | Chi tiết cần đo mô tả đủ rõ để vẽ đúng (vật được chỉ đặt sát tay; không mơ hồ giữa hai vật) | M | CẢNH BÁO | mô hình |
| H5 | Hình có chữ (loại B, C, D): lớp chữ khớp **từng ký tự** với phương án và câu hỏi trong câu; vị trí, cỡ chữ hợp lý | S, M | CHẶN | mô hình (cần hiểu nghĩa); script chỉ kiểm lớp chữ đúng khuôn (H1) |
| H6 | Đồ thị, bảng số liệu (loại E): số liệu đầy đủ, nhất quán, tổng và thứ hạng đúng | S, M | CHẶN | mô hình (chưa có đề dùng loại E để chuẩn hóa mẫu script) |
| H7 | Hình không có yếu tố cấm hay định kiến (mục F8); mô tả không chứa chữ ngoài lớp chữ | M | CHẶN | mô hình |
| H8 | Văn bản dạng hình (câu 40–42, 63–64): nội dung, giá, ngày giờ nhất quán (A8) và khớp phương án | S, M | CHẶN | một phần: `b5_check_extra.py` chạy A8 trên lớp chữ của hình; khớp phương án do mô hình |

## I. Hình thức và nhất quán của bản nháp

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| I1 | Đủ 70 câu, đánh số liên tục, đúng khung; không câu thừa hay thiếu | S | CHẶN | đã có |
| I2 | Điểm từng câu khớp khung; tổng điểm đúng (xem D1) | S | CHẶN | đã có (điểm từng câu: `b5_check_structure.py`; tổng điểm: `b5_check_extra.py`) |
| I3 | Cấu trúc bản nháp đúng khuôn: tiêu đề câu, khối `[VOICE]`, khối `[HÌNH]`, dòng "Nhiễu:", phần tự sinh nằm giữa hai dấu | S | CHẶN | một phần |
| I4 | Không còn ký tự lạ, khoảng trắng lỗi, hoặc chú thích soạn thảo lọt vào văn bản đề | S | CẢNH BÁO | đã có (`b5_check_extra.py`) |

## J. Chống trùng và bản quyền

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| J1 | Câu cùng ý với đề khác trong sổ đề: tối đa 20% số câu so với bất kỳ đề nào (cùng tình huống, thông tin, đáp án) | S, M | CHẶN | đã có (`b5_check_similar.py`; mô hình duyệt cặp nghi ngờ) |
| J2 | Không trùng hoặc chép gần nguyên văn **đề thật** trong `exams/pbt/TOPIK_De_thi/` (so n-gram nội dung và phương án với 8 kỳ đề thật) | S | CHẶN | đã có (`b5_check_extra.py`: so với đề thật TOPIK I trong `standard/pbt/_work/topik1_items.jsonl`) |
| J3 | Không chép nguyên văn giáo trình hoặc nguồn có bản quyền (so với `textbooks/extracted/`) | S | CẢNH BÁO | đã có (`b5_check_extra.py`: so chuỗi 14 chữ Hàn trở lên với `textbooks/extracted/`) |
| J4 | Trùng nội bộ: hai câu trong cùng đề cùng ý hoặc cùng từ khóa mang đáp án | S, M | CẢNH BÁO | một phần |

## K. Quy trình và truy vết

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| K1 | Báo cáo từng tầng, từng vòng sửa; lỗi, câu đã sửa và lý do được ghi; không xóa dấu vết | S | CHẶN | đã có (`bao-cao-vong1.md`, `vong1/lich-su.json`) |
| K2 | Sửa **chỉ các câu lỗi**; sau mỗi lần sửa chạy lại các mục liên quan, không để sửa câu này gây lỗi câu khác (đáp án, phân bố, từ vựng, trùng) | S | CHẶN | một phần |
| K3 | Giới hạn 3 vòng sửa mỗi tầng; quá thì dừng, báo lỗi còn lại, không tự sang bước tiếp | S | CHẶN | quy ước |
| K4 | Người duyệt bản ngữ nhận đủ tài liệu: bản nháp, báo cáo tầng 1 và 2, danh sách CẢNH BÁO cần quyết, bảng ghi A7, E1, F4 để đọc kỹ | N | CHẶN | đã có: `b5_make_review_pack.py` soạn `goi-duyet-ban-ngu.md`; vai `vai/04-duyet-ban-ngu.md`; `b5_merge_native_review.py` gộp kết quả vào `tang3.json` |
| K5 | Người duyệt tầng 3 (ảo hoặc thật) đã báo đạt trên đúng nội dung hiện tại; chữ ký không bắt buộc (chỉ bắt buộc khi chạy `b5_run_evals.py --yeu-cau-ky` ở chế độ người thật) | N | CHẶN | đã có (`b5_run_evals.py`) |

## L. Công cụ và việc còn lại

Đã có (dùng lại cho mọi đề TOPIK I, không dựng lại):

- Tầng 1: `b5_run_evals.py` gọi `b4_gen_scripts.py --chi-kiem`, `b5_check_structure.py`, `b5_check_grammar.py`, `b5_check_similar.py` và `b5_check_extra.py` (A8, A11, B3, B4, B8, C6, D1, D4, D6, D8, F1 đến F3, F5, G3, G5, G6, I4, J2, J3).
- Tầng 2: `b5_make_blind_copy.py`, vai `vai/02-giai-mu.md` và `vai/03-doc-noi-dung.md`, `b5_merge_tang2.py`.
- Tầng 3: `b5_make_review_pack.py`, vai `vai/04-duyet-ban-ngu.md` và `vai/05-phan-xu.md`, `b5_merge_native_review.py`.
- Điều phối một lượt cho mọi vai: `b5_round.py chuan-bi` và `gom`, mô tả ở `vai/00-dieu-phoi.md`; quy tắc chung `vai/quy-tac-chung.md`.
- Sửa lỗi: vai `vai/07-sua-loi.md`.
- Test: `python3 tests/run_tests.py`.

Còn lại:

1. Danh mục ngữ pháp cấp 1–2 chính thức (cho B5): hiện mới có bản rút tự động `vocab/grammar_patterns.tsv` (có nhiễu).
2. H5 (lớp chữ khớp từng ký tự với phương án) và H6 (đồ thị, bảng số liệu loại E) cần hiểu nghĩa nên do tầng 2 kiểm; chưa có script kiểm cấu trúc cho loại E vì chưa có đề nào dùng.
3. TOPIK II: chưa có (xem `skill/evals/evals-topik2.md`).
4. Vòng 2: chưa có đề nào để thử (xem `skill/evals/evals-vong2.md`).
5. Hằng số ước lượng của G6 (tốc độ đọc, nghỉ mỗi dòng) và giả định xác suất của D4 là ước lượng, cần hiệu chỉnh bằng dữ liệu thật.
