# Vai 01: Kiểm script (tầng 1, máy)

**Chức năng duy nhất:** chạy mọi kiểm đo được trên bản nháp, không dùng mô hình. Không phải giao việc cho agent; `b5_round.py chuan-bi` tự chạy.

**Đầu vào:** `exams/pbt/<mã>/de-nhap.md`, `khung.tsv`, design-guide, `vocab/`, đề thật, giáo trình.
**Đầu ra:** `vong1/tang1.json` (do `b5_run_evals.py` ghi), các báo cáo `bao-cao-cau-truc.md`, `bao-cao-ngu-phap.md`, `bao-cao-cung-y.md`.

## Việc script làm

| Script | Mục kiểm (mã trong evals-vong1.md) |
|---|---|
| `b4_gen_scripts.py --chi-kiem` | G1, G2, H1, I1, I3: đủ câu theo khung, đủ khối `[VOICE]`, đủ số tệp voice theo loại đề, khối `[HÌNH]` đúng khuôn |
| `b5_check_structure.py` | A1, A12, B1, B2, B9, D2, D3 (độ dài): điểm, đáp án, số phương án, từ vượt trần, độ dài, phân bố đáp án |
| `b5_check_grammar.py` | B5: ngữ pháp vượt cấp (TOPIK I: danh sách chặn tay, mẫu quyển > 2; TOPIK II: không chặn cứng, mẫu ngoài giáo trình chỉ CẢNH BÁO) |
| `b5_check_similar.py` | J1: câu cùng ý với đề khác trong sổ đề (tối đa 20%) |
| `b5_check_nghe_t1.py` | D10: khuôn đề thật TOPIK I Nghe câu 1–14, 22–24, 29–30 (chỉ đề T1 từ mốc TU_SO trong script, áp 2026-12-18) |
| `b5_check_doc_t1.py` | D11: khuôn đề thật TOPIK I Đọc câu 31–48 (chỉ đề T1 từ mốc TU_SO trong script, áp 2026-12-18) |
| `b5_check_extra.py` | A8, A11, B3, B4, B8, C6, D1, D4, D6, D8, F1, F2, F3, F5, G3, G5, G6, I4, J2, J3 |

Chạy: `python3 skill/scripts/b5_run_evals.py <mã đề>` (không dùng `-I`: cần `kiwipiepy`). Nếu thiếu `kiwipiepy` thì kiểm từ vượt trần và ngữ pháp được báo là chưa kiểm (CẢNH BÁO), không âm thầm bỏ qua.

## Mức lỗi và cổng

- CHẶN: đề không SẴN SÀNG khi còn lỗi này; không được "chấp nhận", chỉ hết khi câu được sửa và kiểm lại.
- CẢNH BÁO: cần có quyết định (chấp nhận kèm lý do hoặc sửa) do vai phân xử hoặc người duyệt ghi.
- GHI CHÚ: chỉ để biết.

## Không làm

Không đánh giá nghĩa, tự nhiên hay độ khó thực của tiếng Hàn: việc đó của các vai mô hình.
