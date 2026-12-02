# TOPIK Exam Generator

Skill và bộ công cụ Python hỗ trợ soạn đề tham khảo TOPIK theo cấu trúc PBT, sử dụng kho từ vựng theo cấp và quy trình kiểm tra nhiều tầng. Các script hỗ trợ dựng khung, gợi ý từ và kiểm lỗi; nội dung câu hỏi được soạn và duyệt theo design-guide.

Hướng dẫn vận hành: [skill/SKILL.md](skill/SKILL.md). Căn cứ và nguồn đối chiếu: [SOURCES.md](SOURCES.md).

## Phạm vi và trạng thái

- **PBT TOPIK I và II:** đã có bản chuẩn cấu trúc, hướng dẫn thiết kế câu hỏi và công cụ dựng khung.
- **Kho kiến thức:** đã có từ vựng theo cấp, danh sách chủ đề và mẫu ngữ pháp.
- **Evals TOPIK I:** đã có kiểm tra tự động, giải mù, duyệt nội dung, duyệt bản ngữ và phân xử.
- **Đề thử `PBT-T1-0001`:** báo cáo hiện tại ghi **ĐẠT EVALS VÒNG 1** cho 70 câu. Xem [báo cáo](exams/pbt/PBT-T1-0001/bao-cao-vong1.md).
- **Đang hoàn thiện:** tạo media, xuất Word/PDF, đưa lên Miwiz và kiểm tra thành phẩm vòng 2. Evals TOPIK II và vòng 2 hiện có đặc tả, chưa hoàn thiện toàn bộ công cụ.
- **IBT:** chưa hỗ trợ.

Đầu ra hướng tới gồm đề in được, đáp án, kịch bản và audio phần Nghe, hình minh họa, đáp án mẫu và barem phần Viết cho TOPIK II, cùng báo cáo kiểm tra. Quy trình xuất bản hoàn chỉnh vẫn đang được phát triển.

## Cấu trúc dự án

| Đường dẫn | Nội dung |
|---|---|
| `skill/SKILL.md` | Quy trình tạo đề và nguyên tắc vận hành |
| `skill/scripts/` | Script trích dữ liệu, dựng khung, gợi ý từ và kiểm tra đề |
| `skill/agents/vai.json` | Cấu hình các vai agent |
| `skill/evals/` | Đặc tả evals và hướng dẫn cho từng vai duyệt |
| `.claude/agents/` | Định nghĩa agent dùng trong Claude |
| `standard/pbt/PBT-standard.md` | Bản chuẩn cấu trúc PBT |
| `standard/media-standard.md` | Quy chuẩn audio và hình ảnh |
| `design-guide/pbt/` | Hướng dẫn chung và từng phần Nghe, Đọc, Viết |
| `vocab/` | Kho từ vựng, ngữ pháp, bài học và chủ đề |
| `exams/pbt/` | Khung đề, bản nháp, kết quả duyệt và tệp đầu ra |
| `tests/` | Kiểm thử các script |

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

```bash
python3 tests/run_tests.py
```

Đây là kiểm thử công cụ; chất lượng nội dung đề vẫn cần được kiểm qua quy trình evals.

## Nguyên tắc soạn đề

- Lấy số câu, điểm và thời gian từ `standard/`; lấy quy tắc thiết kế câu hỏi từ `design-guide/`.
- Dùng từ vựng tích lũy theo trần cấp của từng câu. Từ ngoài kho phải được tra cấp và ghi vào báo cáo.
- Dùng script cho việc đếm, cộng điểm và đối chiếu dữ liệu; dùng các vai duyệt để đánh giá nội dung và độ tự nhiên tiếng Hàn.
- Chỉ sửa các câu có vấn đề, lưu báo cáo và kết quả trung gian để tiếp tục ở phiên sau.
- Không giao đề khi chưa qua kiểm; xác nhận với người dùng trước khi upload Miwiz.

## Tài liệu tham chiếu

Các nguồn được mô tả trong [SOURCES.md](SOURCES.md). Tài liệu gốc dùng để xây bản chuẩn và design-guide được lưu cục bộ:

- `reference-docs/official-docs-topik-pbt/`: quy định và hướng dẫn chính thức.
- `reference-docs/item-design-docs-topik/`: khung đánh giá và tài liệu thiết kế câu hỏi.
- `textbooks/`: giáo trình gốc.
- `exams/pbt/TOPIK_De_thi/`: đề thật dùng để đối chiếu.

Những thư mục này, văn bản trích từ đề thật, dữ liệu KRDICT dung lượng lớn và dữ liệu OCR được loại khỏi Git theo [.gitignore](.gitignore). Bản clone vì vậy không chứa toàn bộ tài liệu nguồn để chạy lại các bước trích xuất. Chỉ đọc lại tài liệu tham chiếu hoặc xây lại kho dữ liệu khi người dùng yêu cầu.
