# Điều phối một lượt evals vòng 1 (kiểm bản nháp)

Vòng 1 chỉ kiểm **bản nháp** (`exams/pbt/<mã>/de-nhap.md`: văn bản câu hỏi, đáp án, kịch bản voice, mô tả ảnh). Vòng 2 (kiểm media thật và bài trên Miwiz) chạy sau khi mọi thứ đã tạo xong, xem `skill/evals/evals-vong2.md`.

Mọi vai chạy **cùng một đợt**, không nối tiếp từng tầng. Mỗi vai là một file trong thư mục này, có đầu vào, đầu ra và điều cấm riêng. Đặc tả các mục kiểm: `skill/evals/evals-vong1.md`. Quy tắc chung: `quy-tac-chung.md`.

## Các vai

| File | Vai | Ai làm | Chức năng duy nhất |
|---|---|---|---|
| `01-kiem-script.md` | Kiểm script | máy | mọi kiểm đo được (tầng 1) |
| `02-giai-mu.md` | Giải mù | mô hình A | giải đề như thí sinh, chỉ thấy bản mù |
| `03-doc-noi-dung.md` | Đọc nội dung (**đã gộp vào vai 04 từ 2026-12-15**; tệp giữ làm lưu trữ, không còn giao) | không còn | kiểm các mục [M] của evals-vong1.md |
| `04-duyet-ban-ngu.md` | Duyệt bản ngữ kiêm chuyên gia thẩm định đề (**một người, một lần** từ 2026-12-15) | mô hình C | đóng vai giáo viên bản ngữ kiêm chuyên gia thẩm định: đọc mù, làm bảng kiểm [M] và bảng kiểm bản ngữ, rồi đọc gói duyệt; duyệt mọi câu |
| `05-phan-xu.md` | Phân xử (**đã gỡ 2026-12-15**; tệp giữ làm lưu trữ, không còn giao) | không còn | quyết bất đồng, câu lệch đáp án và CẢNH BÁO còn mở |
| `06-tong-hop.md` | Tổng hợp | máy | một báo cáo duy nhất và cổng SẴN SÀNG |
| `07-sua-loi.md` | Sửa lỗi | mô hình soạn đề | sửa đúng các câu trong phiếu sửa (bước 4) |

**Một người duyệt (mặc định từ 2026-12-15):** lượt đầu giao hai agent: giải mù, và một người duyệt bản ngữ kiêm chuyên gia thẩm định (file `duyet-A.md`, duyệt mọi câu; đã gộp vai đọc nội dung). Người duyệt viết `a.json`; máy tự dựng `doc.json` từ `da_kiem` của `a.json` để tầng 2 biết các câu đã được đọc. Không có bản B và không còn phân xử: lỗi người duyệt nêu được nhận thẳng, CẢNH BÁO mục cứng người duyệt cho `sửa` hoặc chưa ai quyết là CHẶN (vào phiếu sửa), mục mềm ghi nhận GHI CHÚ. Lượt sửa: chỉ duyệt lại nhóm câu đã sửa (một người duyệt). 

**Chia việc duyệt (đã bỏ):** trước đây lượt từ 20 câu trở lên, bản A duyệt Nghe và bản B duyệt Đọc (`vong1/luot/chia.json`); lượt nhỏ cả hai cùng duyệt. Người phân xử chỉ xét mục cứng; mục mềm do hai người bất đồng hoặc một người nêu thì tự ghi nhận GHI CHÚ.

Giải mù và duyệt bản ngữ dùng hai model thực khác nhau (kiểm ở preflight). Người giải mù không được thấy kết quả của ai.

## Agent chạy các vai

**Hiện hành 2026-12-11:** model và cách gọi theo `skill/agents/nen-tang.md`.
`vai.json` tách duyệt A/B thành hai vai riêng để ánh xạ đúng model. Định nghĩa
Claude dưới đây là một bản xuất; không bắt ứng dụng khác có Sonnet/Opus/fable.
Chạy preflight trước cấp mã; dùng payload thật, giữ phiên độc lập và receipt.

Nội dung vai nằm ở các file trong thư mục này (bản gốc duy nhất, thuần Markdown, dùng được trên nền tảng khác). Cấu hình chạy nằm ở `.claude/agents/` (sinh từ `skill/agents/vai.json` bằng `b5_export_agents.py claude-code`, không sửa tay): `evals-giai-mu`, `evals-doc-noi-dung`, `evals-duyet-a`, `evals-duyet-b` (model riêng theo profile), `evals-phan-xu`, `evals-sua-loi`. Khi giao việc: gọi agent tương ứng và chỉ nói tên file lời giao việc trong `vong1/luot/`. Vai 01 và 06 là script nên không có agent.

## Dùng ở ứng dụng khác

Lõi mang đi được nguyên vẹn là `vai/*.md`, các script Python và dữ liệu. Phần phụ thuộc ứng dụng chỉ là cách giao việc, chia ba mức:

1. **Ứng dụng có agent riêng và đọc/ghi file** (như Claude Code): `python3 skill/scripts/b5_export_agents.py claude-code --model-map nhe=…,manh=…,khac=…` sinh file agent từ `skill/agents/vai.json` (nguồn trung lập; đổi tên mô hình theo ứng dụng bằng `--model-map`). Định dạng khác: thêm một hàm vào `BO_XUAT` của script, hoặc dùng `json` để có dữ liệu thô viết bộ chuyển đổi.
2. **Ứng dụng có agent hoặc cuộc hội thoại riêng nhưng không có định dạng file agent:** `b5_export_agents.py markdown` sinh hướng dẫn hệ thống dạng Markdown thuần cho từng vai; lời giao việc trong `vong1/luot/` là prompt hoàn chỉnh.
3. **Ứng dụng không đọc/ghi được file** (chỉ có khung chat): chạy `b5_round.py chuan-bi <mã> --noi-tuyen` (và `gom <mã> --noi-tuyen`). Mỗi lời giao việc đính sẵn nội dung cần đọc ở phụ lục, và hướng dẫn in JSON trong khối code. Dán lời giao việc vào một cuộc hội thoại mới cho mỗi vai, lưu JSON trả về đúng tên file ở `vong1/luot/` (`giai.json`, `doc.json`, `a.json`, `b.json`, `c.json`), rồi chạy `gom`.

Yêu cầu tối thiểu để giữ đúng chất lượng: mỗi vai chạy trong **ngữ cảnh riêng** (giải mù không thấy gì ngoài bản mù; hai bản duyệt không thấy nhau; phân xử dùng mô hình khác), và máy chạy được Python 3 (tầng 1 cần `kiwipiepy`).

## Mất file agent thì sinh lại

File agent (`.claude/agents/evals-*.md` và mọi bản xuất khác) chỉ là bản sinh, không phải nguồn. Mất, hỏng hoặc đổi ứng dụng thì sinh lại từ hai nguồn còn lại:

| Nguồn gốc (phải giữ, sao lưu) | Vai trò |
|---|---|
| `skill/agents/vai.json` | tên, mô tả, bậc mô hình, công cụ trừu tượng, cô lập, quy tắc ngắn của từng vai |
| `skill/evals/vai/*.md` | nội dung vai đầy đủ và lời giao việc |
| `skill/scripts/b5_export_agents.py`, `b5_round.py` | sinh file agent, điền lời giao việc |

Lệnh sinh lại (chạy ở thư mục gốc dự án, Python 3):

```
python3 skill/scripts/b5_export_agents.py claude-code                          # ghi .claude/agents/ cho Claude Code
python3 skill/scripts/b5_export_agents.py claude-code --model-map nhe=A,manh=B,khac=C   # đổi tên mô hình theo ứng dụng
python3 skill/scripts/b5_export_agents.py markdown --out <thư mục>             # hướng dẫn Markdown thuần cho ứng dụng bất kỳ
python3 skill/scripts/b5_export_agents.py json --out <tệp.json>                # dữ liệu thô để viết bộ chuyển đổi mới
```

Mất cả `vai.json`: dựng lại từ bảng "Các vai" ở đầu file này và từng file `vai/0X-*.md` (mỗi file ghi đầu vào, đầu ra, điều cấm; chọn bậc mô hình: giải mù = nhe, đọc nội dung và duyệt bản ngữ và sửa lỗi = manh, phân xử = khac). Mất cả `skill/evals/vai/*.md` thì không sinh lại được nội dung vai: phải khôi phục từ bản sao lưu của dự án. Sau khi sinh lại, chạy `python3 tests/run_tests.py` để xác nhận.

Ứng dụng mới cần định dạng riêng: thêm một hàm xuất vào `BO_XUAT` trong `b5_export_agents.py` (đọc `vai.json`, ghi theo định dạng đích; xem hàm `xuat_claude_code` làm mẫu), rồi thêm một test trong `tests/test_scripts.py` (lớp `TestAgentsExport`).

## Một lượt

**Bước 1. Chuẩn bị** (máy, vài chục giây):

```
python3 skill/scripts/b5_round.py chuan-bi <mã đề>
```

Script chạy tầng 1, xác định câu **mới hoặc đã sửa** cần test (câu đã pass và không đổi nội dung thì không test lại), dựng bản mù, gói duyệt, và ghi sẵn lời giao việc đã điền vào `exams/pbt/<mã>/vong1/luot/`: `giai-mu.md`, `doc.md`, `duyet-A.md`, `duyet-B.md`. Nó in bảng việc cần giao.

**Bước 2. Đợt 1: giao bốn vai thành hai đợt, mỗi đợt 2 agent cùng lúc** (mỗi agent nhận đúng một file lời giao việc trong `vong1/luot/`, không thêm bớt; đợt sau chỉ giao khi đợt trước đã nộp; từ 2026-12-08 để không vượt hạn mức yêu cầu mỗi phút, xem `skill/soan-song-song.md` mục 5): đợt A giải mù + đọc nội dung, đợt B duyệt bản ngữ A + duyệt bản ngữ B. Vẫn đủ bốn vai, không bỏ hay gộp vai nào. Mỗi vai ghi file JSON kết quả vào `vong1/luot/` như lời giao việc ghi. Gặp 429 thì chờ 60 giây rồi chạy lại đúng lệnh, tối đa 3 lần, không giao lại cho agent khác.

**Bước 3. Gom kết quả** (máy):

```
python3 skill/scripts/b5_round.py gom <mã đề>
```

Script gộp tầng 2 và tầng 3, cập nhật báo cáo `bao-cao-vong1.md`, và nếu còn việc cần quyết thì ghi sẵn lời giao việc đợt 2 (`phan-xu.md` khi hai người duyệt bất đồng hoặc còn CẢNH BÁO chưa có quyết định).

**Bước 4. Đợt 2 (chỉ khi cần):** giao `phan-xu.md`, rồi chạy lại `b5_round.py gom <mã đề>`.

**Bước 5. Kết quả:** `bao-cao-vong1.md` ghi ĐẠT EVALS VÒNG 1 thì sang bước 7 (tạo audio, ảnh), không cần người dùng duyệt. Chưa đạt thì báo cáo là phiếu sửa: giao vai `07-sua-loi.md` sửa đúng các câu trong phiếu, rồi lặp lại từ bước 1; chỉ câu đã sửa được test lại.

Tối đa 3 lượt sửa; quá thì dừng và báo người dùng lỗi còn lại.

## Quy ước

- Mọi kết quả của một lượt nằm trong `vong1/luot/` (lượt cũ được chuyển vào `vong1/da-xu-ly/luot-<giờ>/`). Không sửa tay `vong1/*.json` khác.
- Lỗi CHẶN của tầng 1 vẫn được ghi vào báo cáo dù các vai mô hình đã chạy; đừng bỏ lỗi CHẶN vì các vai khác không thấy.
- Đường dẫn trong lời giao việc dùng thư mục dự án `/Users/jessikaa/MIWIZ/topik-exam-generator`; đổi bằng `--thu-muc` nếu cần.
