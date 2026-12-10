# Giao việc cho phiên khác: 4 đề còn lại (2026-12-10)

Đọc trước: `CLAUDE.md` (đặc biệt mục 1, 2, 3a), `skill/SKILL.md`. Mọi tác nhân con dùng model sonnet. Làm tiếng Việt, nội dung đề tiếng Hàn. Hỏi người dùng (AskUserQuestion) trước khi bắt đầu hướng chưa rõ. Một thời điểm chỉ một phiên thao tác Miwiz: mở phiên thì kiểm `list_sessions`. Không đọc/in `.env`, không ghi khóa vào file, không `git push`.

Tình trạng trên Miwiz (đọc 2026-12-10): 84 đề đạt, 0 vấn đề (`python3 skill/miwiz/api/day-de-len-miwiz.py hien-trang --bai`, chạy với `DOTENV_CONFIG_PATH=$PWD/skill/miwiz/automation/.env`).

**Cổng quyết định trước khi làm (hỏi người dùng):** làm tiếp hay bỏ từng đề dưới đây. Tôi (phiên trước) chưa sửa hay chạy gì cho 4 đề này.

## 1. PBT-T1-0008 (TOPIK I)

Hiện có: `exams/pbt/PBT-T1-0008/de-nhap.md` 70 câu (2026-12-04), báo cáo evals vòng 1 lượt 5. Chưa có audio, tranh, PDF, `ouput/`.
Chưa đạt vì: còn 1 lỗi CHẶN **D7 câu 60**: câu chèn "그 정원은 크지 않습니다." làm lộ phương án ② của câu 60 ("할아버지의 정원은 아주 큽니다.") nên thí sinh loại ② không cần đọc đoạn văn. Tầng 1, 2, 3 của 70 câu đều đã pass, chỉ còn lỗi này.
Việc cần làm:
1. Sửa câu 60 (và nếu cần câu chèn/phương án liên quan) sao cho không lộ đáp án chéo; chỉ sửa đúng câu bị phiếu, không viết lại cả đề.
2. `python3 skill/scripts/b5_round.py chuan-bi PBT-T1-0008`, giao việc cho các vai theo `skill/evals/vai/` (đừng tự soạn prompt), rồi `gom`. Đã hết 3 lượt sửa thường lệ: hỏi người dùng có cho thêm lượt không (các đề trước từng được phép vượt).
3. Khi báo cáo ghi **ĐẠT EVALS VÒNG 1**: `PYTHONPATH=skill/.pylibs python3 skill/scripts/pipeline.py PBT-T1-0008` (audio, tranh, PDF, vòng 2 máy, xuất `ouput/Topik1/`, rồi **tự đẩy Miwiz và báo Telegram**). Cần `IMAGE_API_KEY` (đã có trong `skill/.image.env`).
4. Xem tranh câu 15–16 và các tranh khác (không để chữ lọt vào tranh), xử lý lỗi vòng 2 nếu `b9_check` chặn (ví dụ ghi chú tiếng Việt lọt vào đề in: xóa khỏi `de-nhap.md`).

## 2. PBT-T1-0027 (TOPIK I)

Hiện có: `de-nhap.md` 70 câu (2026-12-08) kèm `parts/` (doc-a, doc-b, nghe-a, nghe-b), báo cáo lượt 5. Chưa có audio, tranh, PDF.
Chưa đạt vì: 2 CẢNH BÁO **J1** (nghi cùng ý câu 11 với PBT-T1-0007 điểm 0,60 và PBT-T1-0010 điểm 0,62), tầng 2 chưa pass câu 12, tầng 3 chưa pass cả 70 câu; 4 CẢNH BÁO hình thức dòng Nhiễu.
Việc cần làm:
1. Đổi nội dung câu 11 (chọn đáp án phạm trù chưa đề nào dùng; xem `exams/da-dung` nếu đã có, hoặc đối chiếu bằng `b5_check_part.py` với các đề đã xong) và sửa câu 12 theo phiếu tầng 2; sửa 4 dòng Nhiễu theo `bao-cao-vong1.md`.
2. `b5_round.py chuan-bi` / `gom` như trên cho tới khi tầng 1, 2, 3 đều pass cả 70 câu và hết CẢNH BÁO.
3. `pipeline.py PBT-T1-0027` (tự đẩy Miwiz), kiểm tranh như đề 1.

Lưu ý lỗi lặp lại ở T1: J1 ở câu phạm trù 11–14, 31–33; kho chủ đề dạng cơ bản gần bão hòa sau ~50 đề, nên chọn chủ đề/đáp án chưa dùng ngay từ lúc soạn.

## 3. PBT-T2-0022 và 4. PBT-T2-0028 (TOPIK II)

Hiện chỉ là **thư mục rỗng** (`exams/pbt/PBT-T2-0022`, `PBT-T2-0028`), không có gì để tiếp tục. Hai lựa chọn (hỏi người dùng):
- **Xóa hai thư mục rỗng** (`rmdir`), mã bỏ trống; hoặc
- **Soạn mới** theo `skill/soan-song-song.md` (T2 soạn song song theo phần, tối đa 2 tác nhân cùng lúc theo quy tắc 2026-12-08, hỏi lại nếu người dùng muốn nhiều hơn), `b1_init_exam.py` để giữ mã, evals vòng 1 như T2 (`skill/evals/evals-topik2.md`), rồi `pipeline.py <mã>` (audio T2 chuẩn 50–62 phút, tự đẩy Miwiz hai bài + ba bộ thẻ).
Lỗi lặp lại ở T2: thông báo/quảng cáo câu 59–62 dễ J1 giữa các đề; câu chèn 93–95 và sắp xếp 67–69 dễ ra hai đáp án; Viết 51–54 cần mẫu trong `giai.json`; đồ thị loại E cần dòng `Chuỗi:` trước `Số liệu:`.

## Kiểm sau khi xong từng đề

- `python3 skill/miwiz/api/day-de-len-miwiz.py hien-trang <mã> --bai` phải báo đề **ĐẠT**.
- Báo người dùng: số thẻ, link bài thật, Telegram đã gửi hay chưa (sandbox không gửi được Telegram, Keychain chỉ có trên Mac), và những gì chưa kiểm (nghe audio bằng tai, xem hết tranh, U2, U3).
- Cập nhật tiến độ ở file ghi nhớ/CLAUDE.md mục 5 nếu có quy tắc mới.
