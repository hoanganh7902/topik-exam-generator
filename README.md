# TOPIK Exam Generator

Skill và bộ công cụ Python hỗ trợ soạn đề tham khảo TOPIK theo cấu trúc PBT, sử dụng kho từ vựng theo cấp và quy trình kiểm tra nhiều tầng. Các script hỗ trợ dựng khung, gợi ý từ và kiểm lỗi; nội dung câu hỏi được soạn và duyệt theo design-guide.

Hướng dẫn vận hành: [skill/SKILL.md](skill/SKILL.md). **Các quy tắc người dùng đã chốt (làm việc, số hóa Miwiz, bảo mật): [CLAUDE.md](CLAUDE.md), đọc trước khi làm.** Căn cứ và nguồn đối chiếu: [SOURCES.md](SOURCES.md).

## Phạm vi và trạng thái (cập nhật 2026-12-02)

| Hạng mục | Trạng thái |
|---|---|
| PBT TOPIK I | Dùng được từ cấp mã đến bài học trên Miwiz (trừ bộ thẻ); đề thử `PBT-T1-0001` đã qua các bước 1 đến 9 |
| PBT TOPIK II | Có bản chuẩn, design-guide và công cụ dựng khung; **chưa có đề T2 nào**; từ 2026-12-03 script kiểm tầng 1, b4, b8 (PDF) và b10 (bộ thẻ Nghe/Đọc/Viết) đã hỗ trợ T2 (thử bằng đề giả); chuỗi evals `b5_round` (chuan-bi) và `b9` đã chỉnh theo số câu phẳng, `b7` chưa thử (xem `skill/evals/evals-topik2.md` mục 3) |
| Kho kiến thức | Từ vựng theo cấp, chủ đề, mẫu ngữ pháp |
| Evals vòng 1 (bản nháp) | Một lượt cho mọi vai: script, giải mù, đọc nội dung, hai người duyệt bản ngữ, phân xử; `PBT-T1-0001` và `PBT-T1-0002` **ĐẠT**. Từ 2026-12-02: mục cứng/mềm (mục mềm như văn phong, nhãn mức khó, chất lượng nhiễu chỉ ghi chú, không chặn), hình thức dòng Nhiễu do `b5_check_nhan.py` kiểm, độ dài của nhóm chung văn bản theo mức khó cao nhất, lượt sửa dùng bản trích `de-trich.md`, `chuan-bi` không chạy khi lượt trước chưa `gom`; lượt từ 20 câu chia việc duyệt (A: Nghe, B: Đọc); phân xử chỉ cho mục cứng |
| Media | Audio (edge-tts), tranh AI, hình chữ, đồ thị loại E (`b7_*`); đã tạo cho `PBT-T1-0001` và `PBT-T1-0002` (31 audio, 12 hình mỗi đề). Audio tạo theo từng đợt ≤100 s và làm tiếp được; `b4_gen_scripts.py` ước lượng thời lượng audio ngay khi ghi kịch bản |
| PDF | Đề, đáp án, script Nghe (`b8_build_pdf.py`) cho TOPIK I |
| Evals vòng 2 | Phần máy đạt (`b9_check_media.py`); chưa nghe lại audio, chưa xem hết tranh, chưa kiểm phần Miwiz |
| File cuối để xem | `ouput/<mã đề>/` (`b10_export_output.py`): `de-thi.pdf`, `dap-an.pdf`, `script-nghe.pdf`, `anh/`, `voice/` |
| Miwiz | `PBT-T1-0001` đã số hóa (riêng tư, Kiến Thức › Inbox): bài học PDF (đề thi là nội dung; đáp án và script Nghe là tài liệu đính kèm) và hai bộ thẻ Nghe (30 thẻ) và Đọc (40 thẻ), có audio và hình, gắn vào bài (`skill/miwiz/`). Chưa nghe lại từng thẻ trên Miwiz |
| Đề thử thứ hai | `PBT-T1-0002` (TOPIK I): qua bước 1–10, evals vòng 1 và vòng 2 phần máy đạt; audio 42,6 phút (đã rút gọn từ 45,3); đã số hóa lên Miwiz (công khai, Tiếng Hàn mỗi ngày › Đề thi TOPIK 1): https://miwiz.net/pbt-t1-0002-de-tham-khao-so-2-hangugeoneungryeogsiheom-topik-i-56189 |
| IBT | Chưa hỗ trợ |

Đề sau khi đạt evals vòng 1 đi thẳng sang tạo media; người dùng xem bản PDF cuối trong `ouput/` trước khi số hóa lên Miwiz.

## Quy trình tiết kiệm token (2026-12-17/18)

Chi phí chủ yếu là ngữ cảnh bị đọc lại ở mỗi lượt gọi, nên quy trình soạn, sửa và điều phối được rút lượt gọi và đầu vào, giữ nguyên các tầng kiểm. Chi tiết: [skill/soan-song-song.md](skill/soan-song-song.md), [skill/agents/dieu-phoi.md](skill/agents/dieu-phoi.md).

| Công cụ | Việc |
|---|---|
| `skill/scripts/b4_giao_viec.py` + `skill/giao-viec-mau/` | Sinh lời giao việc soạn (T2 5 phần, T1 `nghe`/`doc`) từ `giao-viec/topic-plan.json`; cắt khung và gợi ý từ vựng theo phần |
| `skill/scripts/b4_goi_doc.py` + `ban-do-muc.json` | Gộp tài liệu cần đọc thành `goi/<phần>/doc-het-*.md`, lược các mục không dành cho agent soạn |
| `skill/scripts/b4_ap_dung_sua.py` (lệnh con runner `ap-dung-sua`) | Áp bản vá JSON vào `de-nhap.md`, chặn câu ngoài phiếu sửa, khôi phục khi lỗi |
| `skill/scripts/b5_vong.py` (lệnh con runner `vong`) | Gộp các lệnh điều phối của một vòng evals |
| `scheduled_runner.py quota`, `agent-task --tat-ca-phan` | Đếm KPI trong ngày (5 đề mỗi loại, mỗi phiên tối đa 2 đề); giao và kiểm cả lô agent một lệnh |

Kết quả thử một phần (30 câu nghe T1) và tiêu chí chấp nhận: `outputs/thu-nghiem-t1-nghe/`, `outputs/tieu-chi-chap-nhan-giam-chi-phi.md`. Mức tiết kiệm token thật chưa đo (cần log gateway và bảng giá).

## Cấu trúc dự án

| Đường dẫn | Nội dung |
|---|---|
| `skill/SKILL.md` | Quy trình tạo đề (Phần A xây dựng, Phần B mỗi lần tạo đề) và nguyên tắc vận hành |
| `skill/scripts/` | `a*` xây kho dữ liệu và design-guide; `b1` đến `b4` cấp mã, khung, bản nháp; `b5_*` evals; `b7_*` audio và hình; `b8_build_pdf.py`; `b9_check_media.py`; `b10_*` xuất file cuối và tiêu đề bài học |
| `skill/evals/` | Đặc tả evals vòng 1, vòng 2, TOPIK II; `vai/` là hướng dẫn từng vai (dùng lại cho mọi đề) |
| `AGENTS.md`, `skill/agents/` | Hướng dẫn chung, nguồn vai trung lập, profile model Claude/Codex/generic và cách tích hợp host |
| `.claude/agents/` | Bản sinh từ vai/profile; A/B riêng, model phân xử chưa khai báo ghi `.unconfigured` |
| `skill/miwiz/` | Số hóa lên Miwiz: **`api/` (cách chính từ 2026-12-10: script API, tài liệu API, xem CLAUDE.md mục 3a)**; quy tắc tiêu đề/giá và thumbnail; `automation/outputs/` lưu trạng thái chạy; tài liệu tham khảo |
| `standard/` | Bản chuẩn cấu trúc PBT và quy chuẩn media |
| `design-guide/pbt/` | Hướng dẫn thiết kế câu hỏi chung và từng phần |
| `vocab/` | Kho từ vựng, ngữ pháp, chủ đề |
| `exams/pbt/<mã đề>/` | Dữ liệu làm việc của từng đề: khung, bản nháp, báo cáo evals, `audio/`, `images/`, `pdf/` |
| `ouput/<mã đề>/` | **File cuối để xem** của từng mã đề (không đưa lên git) |
| `tests/` | Kiểm thử các script (`python3 tests/run_tests.py`) |

## Tiêu đề và giá Miwiz

Quy tắc hiện hành: [Tiêu đề và giá TOPIK](skill/miwiz/quy-tac-tieu-de-va-gia.md). Không có mã đề trong tiêu đề công khai; bài giữ tiêu đề tiếng Hàn PDF, bộ thẻ có số đề và kỹ năng Việt–Hàn. Đề 1–20 miễn phí, từ 21 giá 5 MiCoin/bài.

## Bắt đầu sử dụng

Cần Python 3. Công cụ kiểm ngữ pháp cần thêm `kiwipiepy`. Các bước dưới đây chạy từ thư mục gốc dự án:

```bash
git clone https://github.com/hoanganh7902/topik-exam-generator.git
cd topik-exam-generator
python3 -m pip install kiwipiepy
```

Các script trích tài liệu hoặc tạo media có thể cần thêm thư viện và công cụ riêng; xem hướng dẫn đầu từng script trước khi chạy.

### 1. Kiểm tra điều kiện và cấp mã đề

```bash
python3 -I skill/scripts/b1_init_exam.py . pbt 1
```

`1` là TOPIK I, `2` là TOPIK II. Lệnh trên chỉ kiểm tra và in mã đề tiếp theo; thêm `--reserve` để tạo thư mục giữ chỗ:

```bash
python3 -I skill/scripts/b1_init_exam.py . pbt 1 --reserve
```

### 2. Dựng khung và lấy gợi ý từ vựng

Thay `PBT-T1-XXXX` bằng mã vừa được cấp, sau khi đã tạo thư mục giữ chỗ:

```bash
python3 -I skill/scripts/b2_build_frame.py 1 --out exams/pbt/PBT-T1-XXXX/khung.tsv --seed 42
python3 -I skill/scripts/b4_vocab_hint.py exams/pbt/PBT-T1-XXXX/khung.tsv exams/pbt/PBT-T1-XXXX/tu-goi-y.md
```

Đọc design-guide tương ứng và quy chuẩn media, rồi soạn `de-nhap.md` theo khung. Bản nháp chứa cả nội dung câu hỏi, khối `[VOICE]` và khối `[HÌNH]`. Các lệnh này tạo dữ liệu hỗ trợ, chưa tạo nội dung đề hoàn chỉnh.

### 3. Kiểm tra và duyệt bản nháp

```bash
python3 -I skill/scripts/b4_gen_scripts.py PBT-T1-XXXX
python3 skill/scripts/b5_round.py chuan-bi PBT-T1-XXXX
```

Lệnh `chuan-bi` chạy kiểm tra tầng 1 và chuẩn bị gói giao việc cho các vai duyệt. Thực hiện duyệt theo [hướng dẫn điều phối](skill/evals/vai/00-dieu-phoi.md), lưu kết quả rồi gom báo cáo:

```bash
python3 skill/scripts/b5_round.py gom PBT-T1-XXXX
```

Sửa các câu trong phiếu sửa rồi kiểm tra lại câu mới hoặc đã thay đổi. Chỉ chuyển sang tạo media khi báo cáo ghi **ĐẠT EVALS VÒNG 1**. Không dùng tùy chọn `-I` với `b5_round.py` và bộ kiểm thử.

## Kiểm thử

Trên macOS, dùng runtime native của dự án (Python 3.9, thư viện trong `.runtime/topik-macos-py39/lib`):

```bash
/usr/bin/python3 skill/miwiz/scheduled_runner.py doctor
/usr/bin/python3 skill/miwiz/scheduled_runner.py test all
```

Không đặt `PYTHONPATH=skill/.pylibs` trên macOS: bộ thư viện này có binary Linux, không tương thích Mach-O. Runner tự thiết lập thư viện, font và công cụ media đúng cho máy. Trên môi trường khác đã cài đủ thư viện tương thích, dùng `python3 tests/run_tests.py`.

Đây là kiểm thử công cụ; chất lượng nội dung đề vẫn cần được kiểm qua quy trình evals.

## Nguyên tắc soạn đề

- Lấy số câu, điểm và thời gian từ `standard/`; lấy quy tắc thiết kế câu hỏi từ `design-guide/`.
- Dùng từ vựng tích lũy theo trần cấp của từng câu. Từ ngoài kho phải được tra cấp và ghi vào báo cáo.
- Dùng script cho việc đếm, cộng điểm và đối chiếu dữ liệu; dùng các vai duyệt để đánh giá nội dung và độ tự nhiên tiếng Hàn.
- Chỉ sửa các câu có vấn đề, lưu báo cáo và kết quả trung gian để tiếp tục ở phiên sau.
- Không giao đề khi chưa qua kiểm; người dùng xem bản cuối trong `ouput/` và xác nhận trước khi upload Miwiz.

## Tài liệu tham chiếu

Các nguồn được mô tả trong [SOURCES.md](SOURCES.md). Tài liệu gốc dùng để xây bản chuẩn và design-guide được lưu cục bộ:

- `reference-docs/official-docs-topik-pbt/`: quy định và hướng dẫn chính thức.
- `reference-docs/item-design-docs-topik/`: khung đánh giá và tài liệu thiết kế câu hỏi.
- `textbooks/`: giáo trình gốc.
- `exams/pbt/TOPIK_De_thi/`: đề thật dùng để đối chiếu.

Những thư mục này, văn bản trích từ đề thật, dữ liệu KRDICT dung lượng lớn và dữ liệu OCR được loại khỏi Git theo [.gitignore](.gitignore). Bản clone vì vậy không chứa toàn bộ tài liệu nguồn để chạy lại các bước trích xuất. Chỉ đọc lại tài liệu tham chiếu hoặc xây lại kho dữ liệu khi người dùng yêu cầu.
