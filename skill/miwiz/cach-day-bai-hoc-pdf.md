> **Ghi chú 2026-12-10:** cách đẩy bằng Playwright mô tả dưới đây đã được thay bằng script API (`skill/miwiz/api/day-de-len-miwiz.py`, xem CLAUDE.md mục 3a); các tệp `.spec.ts` và `day-*.sh` được nhắc ở đây đã xóa (còn trong git, commit 176c384). Các quy tắc về cấu trúc bài học và bộ thẻ bên dưới vẫn đúng.

# Cách đẩy bài học dạng PDF lên Miwiz

Đã thử thật trên miwiz.net ngày 2026-12-02 bằng tài khoản của người dùng (bài thử đã xóa; bài thật ở mục 6).

## 1. Miwiz hỗ trợ gì

Trang tạo bài học (`https://miwiz.net/create-lesson`) có liên kết **"Thay thế nội dung bằng PDF"** ở góc trên bên phải khung soạn. Tải PDF vào đó thì khung soạn văn bản được **thay bằng khung xem PDF**: huy hiệu "PDF", tên tệp, số trang, nút **Tải về**, **Thay**, **Gỡ**; các trang PDF hiện ngay trong bài. Lưu ý:

- Miwiz **đổi tên tệp thành dãy số** (ví dụ `1796201652511.pdf`), tên gốc không giữ.
- Khi bài học dùng PDF thì **không còn nội dung văn bản** trong cùng bài (PDF thay toàn bộ nội dung). Ghi chú thêm hay giải thích phải để ở **Mô tả** (tối đa 255 ký tự) hoặc ở bài khác.
- Trang xem bài vẽ PDF bằng `canvas` (không có nút Tải về); nút **Tải về**, **Thay**, **Gỡ** chỉ có ở trang sửa (`<link bài học>/update`).
- Mục **"Thêm file (0/10)"** là phần đính kèm tối đa 10 tệp, tách khỏi nội dung PDF; chưa dùng và chưa thử trong lần này.
- Trang tạo bài còn có ô **Thumbnail** (khuyến nghị 16:9, ảnh), ô **Giá bán (MiCoin)** (mặc định 0) và **Ôn tập ngắt quãng** (tắt mặc định).

## 2. Cấu trúc bài học của đề thi (người dùng chốt 2026-12-02)

- **Nội dung bài học = chỉ `de-thi.pdf`** (nút "Thay thế nội dung bằng PDF").
- **`dap-an.pdf` và `script-nghe.pdf` = "Tài liệu đính kèm"** của bài (mục "Thêm file (n/10)", tối đa 10 tệp, nhận mọi loại tệp, thêm được nhiều tệp một lần). Audio và ảnh không đưa lên Miwiz trong cấu trúc này.
- **Tiêu đề:** `[Mã đề] Đề tham khảo số N - <tiêu đề lấy trong đề thi PDF>`, ví dụ `[PBT-T1-0001] Đề tham khảo số 1 - 한국어능력시험 TOPIK I`. Sinh bằng `python3 skill/scripts/b10_lesson_title.py <mã đề>` (N là số thứ tự trong mã đề, tiêu đề là dòng chữ đầu trang 1 của PDF). Cách hiểu "số N" là số thứ tự của mã đề do mình suy ra; nếu bạn muốn đánh số khác thì đổi trong script.
- Mặc định "Chỉ mình tôi". Lĩnh vực và Chủ đề do người dùng chọn.

Các file cần nằm sẵn ở `ouput/<mã đề>/` (xuất bằng `python3 skill/scripts/b10_export_output.py <mã đề>`).

## 2b. Chạy bằng script (trên máy người dùng)

Script: `skill/miwiz/automation/tests/lesson-pdf-create.spec.ts`. Cài đặt một lần xem `cach-day-len-miwiz.md` mục 1 (`npm install`, `npx playwright install chromium`, điền `.env`).

```
MA=PBT-T1-0001
cd skill/miwiz/automation
LESSON_TITLE="$(python3 ../../scripts/b10_lesson_title.py $MA)" \
LESSON_PDF=../../../ouput/$MA/de-thi.pdf \
LESSON_ATTACH=../../../ouput/$MA/dap-an.pdf,../../../ouput/$MA/script-nghe.pdf \
LESSON_DESC="Đề tham khảo TOPIK I gồm 70 câu Nghe và Đọc; đáp án và script Nghe ở Tài liệu đính kèm." \
LESSON_FIELD="<lĩnh vực>" LESSON_TOPIC="<chủ đề>" \
npx playwright test tests/lesson-pdf-create.spec.ts --project=chromium
```

| Biến | Bắt buộc | Ý nghĩa |
|---|---|---|
| `LESSON_PDF` | có | PDF làm nội dung bài (đề thi) |
| `LESSON_ATTACH` | không | các tệp đính kèm, ngăn bằng dấu phẩy (đáp án, script Nghe) |
| `LESSON_TITLE` | có | tên bài học (theo quy tắc ở mục 2) |
| `LESSON_DESC` | có | mô tả, tối đa 255 ký tự |
| `LESSON_FIELD`, `LESSON_TOPIC` | có | Lĩnh vực và Chủ đề, **gõ đúng chữ trên Miwiz** (mục 3) |
| `LESSON_DRY=1` | không | điền, tải PDF và tệp đính kèm nhưng chưa bấm Hoàn tất (ảnh `outputs/lesson-pdf-before-save.png`) |
| `LESSON_PUBLIC=1` | không | "Công khai" (mặc định "Chỉ mình tôi") |
| `LESSON_URL=<link>` | không | không tạo mới, mở bài đã có (kiểm tra, hoặc thêm tệp) |
| `LESSON_URL` + `LESSON_REPLACE=1` + `LESSON_PDF` | không | thay PDF nội dung của bài đã có |
| `LESSON_URL` + `LESSON_ATTACH` | không | thêm tệp đính kèm vào bài đã có (thêm lại tệp đã có sẽ bị trùng) |
| `LESSON_SHOT_DIR` | không | thư mục ghi ảnh chụp (mặc định `outputs/`) |

Script đăng nhập, tạo bài, bấm **Hoàn tất**, mở lại trang xem và trang sửa để kiểm tra, rồi in `✓ Bài học hiển thị PDF`, `Tài liệu đính kèm: Thêm file (2/10)` và **link bài học**. Chạy khoảng 40 giây. Nên chạy `LESSON_DRY=1` trước.

Đã thử thật ngày 2026-12-02: thay nội dung của bài thử bằng `de-thi.pdf` (15 trang, 6,7 MB) và thêm 2 tệp đính kèm (`dap-an.pdf`, `script-nghe.pdf`): đạt, bộ đếm lên 2/10. Nhánh **tạo bài mới kèm tệp đính kèm** dùng cùng hàm `attachFiles` nhưng **chưa chạy trọn** (chỉ nhánh cập nhật bài có sẵn đã thử).

## 3. Lĩnh vực và Chủ đề có sẵn (tài khoản thử, 2026-12-02)

Lĩnh vực: Kiến Thức, Kiến trúc, SGroup, Bất động sản, Tiếng Hàn mỗi ngày, Kiểm thử phần mềm, Minigame, Siêu trí nhớ, Công nghệ giáo dục, Công nghệ thông tin, Tiếng Anh, Tiếng Trung, Tâm lý học. Lĩnh vực "Kiến Thức" chỉ có Chủ đề **Inbox**. Chủ đề của các lĩnh vực khác chưa liệt kê; bài đề thi nên đặt vào "Tiếng Hàn mỗi ngày" hoặc một chủ đề do người dùng chọn.

## 4. Gắn bộ thẻ vào bài học PDF

Tạo bộ thẻ trước (`cach-day-len-miwiz.md` mục 2), tạo bài PDF theo mục 2, rồi gắn bằng script cũ **không cần HTML**:

```
LESSON_URL=<link bài học> LESSON_DECK_NAME="<đúng tên bộ thẻ>" \
npx playwright test tests/lesson-create.spec.ts --project=chromium
```

Đã thử thật 2026-12-02: gắn hai bộ thẻ (Nghe, Đọc) vào bài PDF, mục "Bộ thẻ liên quan" hiện 2 bộ. **Sau khi gắn luôn chạy `lesson-visibility.spec.ts`** (bài từng tự chuyển sang "Công khai" sau lần lưu này); xem `cach-day-bo-the-de-thi.md`.

## 5. Cách làm thủ công (nếu không dùng script)

1. Vào `miwiz.net/create-lesson`, nhập tên bài học.
2. Chọn Lĩnh vực, Chủ đề; nhập Mô tả; chọn "Chỉ mình tôi" hoặc "Công khai".
3. Bấm **Thay thế nội dung bằng PDF**, chọn `de-thi.pdf`, chờ khung xem PDF hiện ra.
4. Ở mục **Tài liệu đính kèm**, bấm **Thêm file**, chọn `dap-an.pdf` và `script-nghe.pdf`; bộ đếm phải thành 2/10.
5. Bấm **Hoàn tất**, mở bài vừa tạo kiểm tra các trang PDF hiện đủ.

## 6. Bài đã đẩy thật và việc còn mở

- Đã đẩy thật: `[PBT-T1-0001] Đề tham khảo số 1 - 한국어능력시험 TOPIK I` (Kiến Thức › Inbox, "Chỉ mình tôi"): https://miwiz.net/pbt-t1-0001-de-tham-khao-so-1-hangugeoneungryeogsiheom-topik-i-56173 , nội dung `de-thi.pdf` (15 trang, 6,7 MB), tài liệu đính kèm `dap-an.pdf` và `script-nghe.pdf`, hai bộ thẻ Nghe và Đọc. Các bài và bộ thẻ thử đã xóa.
- Chưa biết giới hạn dung lượng và số trang của PDF trên Miwiz (đã đạt với 6,7 MB, 15 trang).
- Xóa bản thử: `delete-test-items.spec.ts` (chỉ xóa mục có tiền tố "[THỬ"; kiểm tên trên chính trang mục đó). Chỉnh chế độ hiển thị: `lesson-visibility.spec.ts`.
- Miwiz đổi giao diện thì phải sửa selector trong spec: liên kết "Thay thế nội dung bằng PDF", ô `input[type=file][accept="application/pdf"]`, ô tải nhiều tệp `input[type=file][multiple]`, bộ đếm "Thêm file (n/10)".
- Đã đẩy thật 2026-12-03: `[PBT-T1-0002] Đề tham khảo số 2 - 한국어능력시험 TOPIK I` (Kiến Thức › Inbox, "Chỉ mình tôi"): https://miwiz.net/pbt-t1-0002-de-tham-khao-so-2-hangugeoneungryeogsiheom-topik-i-56189 , tài liệu đính kèm 2/10, hai bộ thẻ Nghe (30 thẻ, flashcard/deck/29475) và Đọc (40 thẻ, flashcard/deck/29476), kiểm 70/70 thẻ đạt. Giá trị đặt chế độ hiển thị là `VISIBILITY=rieng-tu`. Chạy từ sandbox (cần `DOTENV_CONFIG_PATH`, cấu hình headless, thư viện hệ thống): xem memory dự án.
- **Quy tắc từ 2026-12-03: đẩy lên là đặt "Công khai"** (`LESSON_PUBLIC=1`, rồi `VISIBILITY=cong-khai` với `lesson-visibility.spec.ts` sau mỗi lần lưu). Các mục "mặc định Chỉ mình tôi" ở trên là quy tắc cũ.
- **2026-12-03:** bài đề thi đặt ở lĩnh vực **Tiếng Hàn mỗi ngày**, chủ đề **Đề thi TOPIK 1** (tạo bằng `topic-create.spec.ts` với `FIELD_URL=https://miwiz.net/study/field/tieng-han-moi-ngay-31735`, `TOPIC_NAME`; nút "Tạo chủ đề mới" nằm ở trang lĩnh vực, không có trong ô chọn chủ đề của trang soạn bài). Đổi bài có sẵn sang chủ đề này và công khai bằng `lesson-move.spec.ts` (`LESSON_URL`, `LESSON_FIELD`, `LESSON_TOPIC`, `VISIBILITY=cong-khai`). PBT-T1-0002 đã chuyển và công khai: https://miwiz.net/pbt-t1-0002-de-tham-khao-so-2-hangugeoneungryeogsiheom-topik-i-56189
