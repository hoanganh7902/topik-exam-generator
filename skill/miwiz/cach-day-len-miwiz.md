# Cách tạo bộ thẻ và đẩy bài học lên Miwiz

Lấy từ project `cowork-miwiz-flashcard` (WF_Tao_the.md, WF_Slide_Tao_the.md bước 5–6, hai file spec Playwright), bỏ phần quy trình slide. Mã nằm ở `skill/miwiz/automation/`. Script điều khiển trình duyệt thật bằng **tài khoản Miwiz của người dùng**, nên **chỉ chạy trên máy người dùng**, không chạy được trong sandbox (không có trình duyệt). Không đọc, in hay ghi lại mật khẩu.

## 1. Cài đặt một lần (trên máy người dùng)

```
cd skill/miwiz/automation
npm install
npx playwright install chromium
cp .env.example .env        # rồi điền MIWIZ_USER, MIWIZ_PASS (giữ BASE_URL_LOGIN=https://miwiz.net)
```

`.env` nằm trong `.gitignore`; không commit.

## 2. Tạo bộ thẻ

Mỗi bộ thẻ là **một file JSON** trong `automation/data/decks/` (tên chữ thường, gạch ngang, không dấu). Không viết script riêng cho từng bộ; `flashcard-create.spec.ts` đã đọc dữ liệu từ biến `DECK_FILE`. JSON thuần, không có chú thích `//`.

```json
{
  "deckName": "Tên bộ thẻ hiển thị trên Miwiz",
  "cards": [ ... ]
}
```

Bảy loại thẻ script hỗ trợ (`type` = số loại):

| type | Loại | Trường bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | Nhớ–Quên | `front`, `back` | `note` tùy chọn |
| 2 | Trắc nghiệm (1 đáp án đúng) | `question`, `answers[{text, correct}]` | đúng 1 `correct: true`; mặc định 4 ô, nhiều hơn sẽ tự thêm |
| 3 | Tự luận | `question`, `answer` | `note` tùy chọn |
| 4 | Đúng/Sai | `statement`, `isTrue` | |
| 5 | Chọn nhiều đáp án | `question`, `answers[{text, correct}]` | ít nhất 1 `correct: true`; mặc định 2 ô |
| 6 | Sắp xếp | `question`, `steps[]` | liệt kê các bước theo thứ tự ĐÚNG |
| 7 | Xếp từ | `question`, `sentence` | nhập câu đầy đủ, hệ thống tự tách từ |

Loại 8 (trắc nghiệm hình ảnh) và thẻ có audio **chưa hỗ trợ** (cần upload tệp). Trường `giai_thich` (mọi loại) hoặc `note` (loại 1, 3) được điền vào "Thêm giải thích". Các trường khác (`bloom`, `sources`...) script bỏ qua.

Chạy (trong `skill/miwiz/automation`):

```
# thử 3 thẻ trên một bộ tạm, xem hiển thị rồi XÓA bộ tạm trên Miwiz
MAX_CARDS=3 DECK_NAME_OVERRIDE="[THỬ] <tên bộ>" DECK_FILE=<ten>.json npm run create-deck
# đẩy cả bộ
DECK_FILE=<ten>.json npm run create-deck
```

Biến tùy chọn: `MAX_CARDS` (chỉ tạo n thẻ đầu), `DECK_NAME_OVERRIDE` (đổi tên bộ không sửa JSON), `DECK_URL=https://miwiz.net/flashcard/deck/<id>` (thêm vào bộ đã có, bỏ bước tạo bộ), `START_CARD=<n>` (bắt đầu từ thẻ số n, đếm từ 1; dùng khi lần chạy bị ngắt giữa chừng, xem bộ trên Miwiz đã có mấy thẻ để khỏi trùng). Tên bộ thẻ trùng sẽ lỗi: đổi `deckName`. Kết thúc in URL bộ thẻ; thành công thì có `✅ HOÀN THÀNH!`.

## 3. Đẩy bài học

`lesson-create.spec.ts` tạo bài học từ **một file HTML**. Môi trường: `LESSON_HTML` (đường dẫn .html), `LESSON_TITLE`, `LESSON_DESC` (tối đa 255 ký tự), `LESSON_FIELD` (Lĩnh vực), `LESSON_TOPIC` (Chủ đề; do người dùng chọn). Bài mặc định ở chế độ "Chỉ mình tôi" (`LESSON_PUBLIC=1` để công khai).

```
cd skill/miwiz/automation
LESSON_HTML=<đường dẫn>.html LESSON_TITLE="<tên>" LESSON_DESC="<mô tả>" \
LESSON_FIELD="<lĩnh vực>" LESSON_TOPIC="<chủ đề>" LESSON_RAW=1 \
npx playwright test tests/lesson-create.spec.ts --project=chromium
```

- `LESSON_DRY=1`: điền hết nhưng không bấm Hoàn tất (xem `outputs/lesson-before-save.png`).
- `LESSON_RAW=1`: giữ nguyên HTML gốc (trình soạn Miwiz thường xóa nền và viền bảng khi dán).
- Ảnh trong bài (chỉ khi KHÔNG dùng `LESSON_RAW`): đặt dấu `[[ANH:ten.png]]` trong một đoạn `<p>` của HTML và để ảnh ở thư mục `bai-hoc-anh/` cạnh file HTML; script tải ảnh lên đúng chỗ đó.
- **Gắn bộ thẻ** (Miwiz chỉ cho gắn sau khi bài đã lưu): chạy lại với `LESSON_URL=<link bài học> LESSON_DECK_NAME="<đúng tên bộ thẻ>"`.
- Sửa nội dung bài đã có: `LESSON_REPLACE=1 LESSON_URL=<link>/update LESSON_HTML=... LESSON_FIELD=... LESSON_TOPIC=...` (kèm `LESSON_RAW=1` nếu dùng HTML gốc).
- Kiểm tra sau khi lưu: mở trang bài học, xem hết nội dung, thấy bộ thẻ ở "Bộ thẻ liên quan", Lĩnh vực và Chủ đề đúng.

## 4. Chưa có: đẩy PDF vào bài học

Script hiện chỉ nhận **nội dung HTML** (và ảnh qua "Chèn ảnh"). **Không có đoạn mã nào đính kèm hay tải tệp PDF lên bài học**, và mình chưa biết trình soạn bài học của Miwiz có ô tải PDF hay không. Hai hướng:

1. **Bài học là các trang PDF dạng ảnh:** xuất mỗi trang `de-thi.pdf` thành PNG (`pdftoppm -r 110 -png`), đặt vào `bai-hoc-anh/`, tạo HTML chỉ gồm các dòng `<p>[[ANH:trang-01.png]]</p>`... rồi chạy script ở mục 3 **không** dùng `LESSON_RAW`. Dùng được ngay với mã có sẵn, nhưng người học xem ảnh, không tải được PDF.
2. **Đính kèm tệp PDF thật:** cần xem giao diện trang `https://miwiz.net/create-lesson` có chức năng tải tệp hay liên kết không (ví dụ bằng `npx playwright codegen https://miwiz.net/create-lesson` trên máy người dùng), rồi viết thêm một bước vào `lesson-create.spec.ts`. Việc này cần bạn xác nhận Miwiz có hỗ trợ.

## 5. Lưu ý

- Xong mỗi bước nên mở Miwiz kiểm tra bằng mắt (số thẻ khớp JSON, giải thích hiển thị đúng, xuống dòng, thẻ sắp xếp và xếp từ).
- Playwright mở trình duyệt thật (`headless: false`), nên máy phải có màn hình và để yên khi chạy.
- Thư mục tạm của lần chạy (`outputs/`, `test-results/`) không đưa lên git.
