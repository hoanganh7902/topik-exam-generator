# Cách đẩy bài học dạng PDF lên Miwiz

Đã thử thật trên miwiz.net ngày 2026-12-02 bằng tài khoản của người dùng. Bài thử: <https://miwiz.net/thu-de-tham-khao-topik-i-dap-an-pdf-56170> (chế độ "Chỉ mình tôi", nội dung là `dap-an.pdf` của đề PBT-T1-0001).

## 1. Miwiz hỗ trợ gì

Trang tạo bài học (`https://miwiz.net/create-lesson`) có liên kết **"Thay thế nội dung bằng PDF"** ở góc trên bên phải khung soạn. Tải PDF vào đó thì khung soạn văn bản được **thay bằng khung xem PDF**: huy hiệu "PDF", tên tệp, số trang, nút **Tải về**, **Thay**, **Gỡ**; các trang PDF hiện ngay trong bài. Lưu ý:

- Miwiz **đổi tên tệp thành dãy số** (ví dụ `1796201652511.pdf`), tên gốc không giữ.
- Khi bài học dùng PDF thì **không còn nội dung văn bản** trong cùng bài (PDF thay toàn bộ nội dung). Ghi chú thêm hay giải thích phải để ở **Mô tả** (tối đa 255 ký tự) hoặc ở bài khác.
- Trang xem bài vẽ PDF bằng `canvas` (không có nút Tải về); nút **Tải về**, **Thay**, **Gỡ** chỉ có ở trang sửa (`<link bài học>/update`).
- Mục **"Thêm file (0/10)"** là phần đính kèm tối đa 10 tệp, tách khỏi nội dung PDF; chưa dùng và chưa thử trong lần này.
- Trang tạo bài còn có ô **Thumbnail** (khuyến nghị 16:9, ảnh), ô **Giá bán (MiCoin)** (mặc định 0) và **Ôn tập ngắt quãng** (tắt mặc định).

## 2. Chạy bằng script (trên máy người dùng)

Script: `skill/miwiz/automation/tests/lesson-pdf-create.spec.ts`. Cài đặt một lần xem `cach-day-len-miwiz.md` mục 1 (`npm install`, `npx playwright install chromium`, điền `.env`).

```
cd skill/miwiz/automation
LESSON_PDF=../../../exams/pbt/PBT-T1-0001/pdf/de-thi.pdf \
LESSON_TITLE="Đề tham khảo TOPIK I - PBT-T1-0001" \
LESSON_DESC="Đề tham khảo TOPIK I gồm 70 câu Nghe và Đọc." \
LESSON_FIELD="Kiến Thức" LESSON_TOPIC="Inbox" \
npx playwright test tests/lesson-pdf-create.spec.ts --project=chromium
```

| Biến | Bắt buộc | Ý nghĩa |
|---|---|---|
| `LESSON_PDF` | có | đường dẫn file PDF |
| `LESSON_TITLE` | có | tên bài học |
| `LESSON_DESC` | có | mô tả, tối đa 255 ký tự |
| `LESSON_FIELD`, `LESSON_TOPIC` | có | Lĩnh vực và Chủ đề, **gõ đúng chữ trên Miwiz** (xem mục 3) |
| `LESSON_DRY=1` | không | điền và tải PDF nhưng chưa bấm Hoàn tất (ảnh chụp ở `outputs/lesson-pdf-before-save.png`) |
| `LESSON_PUBLIC=1` | không | "Công khai" (mặc định "Chỉ mình tôi") |
| `LESSON_URL=<link>` | không | không tạo mới, chỉ mở bài đã có để kiểm tra |
| `LESSON_URL` + `LESSON_REPLACE=1` + `LESSON_PDF` | không | thay PDF của bài đã có |
| `LESSON_SHOT_DIR` | không | thư mục ghi ảnh chụp (mặc định `outputs/`) |

Script đăng nhập, tạo bài, bấm **Hoàn tất**, in **link bài học**, rồi mở lại trang xem và trang sửa để kiểm tra (có khung vẽ PDF, có nút Tải về). Thành công thì in `✓ Bài học hiển thị PDF ...` và `Link bài học: ...`. Chạy mất khoảng 30 giây. Nên chạy `LESSON_DRY=1` trước.

## 3. Lĩnh vực và Chủ đề có sẵn (tài khoản thử, 2026-12-02)

Lĩnh vực: Kiến Thức, Kiến trúc, SGroup, Bất động sản, Tiếng Hàn mỗi ngày, Kiểm thử phần mềm, Minigame, Siêu trí nhớ, Công nghệ giáo dục, Công nghệ thông tin, Tiếng Anh, Tiếng Trung, Tâm lý học. Lĩnh vực "Kiến Thức" chỉ có Chủ đề **Inbox**. Chủ đề của các lĩnh vực khác chưa liệt kê; bài đề thi nên đặt vào "Tiếng Hàn mỗi ngày" hoặc một chủ đề do người dùng chọn.

## 4. Gắn bộ thẻ vào bài học PDF

Tạo bộ thẻ trước (`cach-day-len-miwiz.md` mục 2), tạo bài PDF theo mục 2, rồi gắn bằng script cũ **không cần HTML**:

```
LESSON_URL=<link bài học> LESSON_DECK_NAME="<đúng tên bộ thẻ>" \
npx playwright test tests/lesson-create.spec.ts --project=chromium
```

Chưa thử bước gắn bộ thẻ trên bài PDF (đã thử tạo bài PDF, chưa tạo bộ thẻ nào).

## 5. Cách làm thủ công (nếu không dùng script)

1. Vào `miwiz.net/create-lesson`, nhập tên bài học.
2. Chọn Lĩnh vực, Chủ đề; nhập Mô tả; chọn "Chỉ mình tôi" hoặc "Công khai".
3. Bấm **Thay thế nội dung bằng PDF**, chọn file PDF, chờ khung xem PDF hiện ra.
4. Bấm **Hoàn tất**, mở bài vừa tạo kiểm tra các trang PDF hiện đủ.

## 6. Việc cần người dùng kiểm hoặc quyết

- Bài thử `[THỬ] Đề tham khảo TOPIK I - Đáp án (PDF)` đang nằm trong Kiến Thức › Inbox (riêng tư). Xóa khi không cần. Hai lần dò giao diện trước khi tạo bài thử có thể đã để lại **bản nháp tự lưu** cùng tên bắt đầu bằng `[THỬ] Đề tham khảo TOPIK I - đáp án (xóa được)` trong cùng chỗ; nếu thấy thì xóa. Mình không có cách liệt kê bài riêng tư trong tài khoản nên chưa xác minh được.
- Chưa thử PDF lớn như `de-thi.pdf` (15 trang, khoảng 6,7 MB) và chưa biết giới hạn dung lượng hay số trang của Miwiz. Nên thử bằng `LESSON_DRY=1` trước.
- Miwiz đổi giao diện thì phải cập nhật selector trong spec (nút "Thay thế nội dung bằng PDF" và ô `input[type=file][accept="application/pdf"]`).
