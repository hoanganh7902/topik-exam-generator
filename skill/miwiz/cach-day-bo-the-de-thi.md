> **Ghi chú 2026-12-10:** cách đẩy bằng Playwright mô tả dưới đây đã được thay bằng script API (`skill/miwiz/api/day-de-len-miwiz.py`, xem CLAUDE.md mục 3a); các tệp `.spec.ts` và `day-*.sh` được nhắc ở đây đã xóa (còn trong git, commit 176c384). Các quy tắc về cấu trúc bài học và bộ thẻ bên dưới vẫn đúng.

# Cách tạo bộ thẻ cho đề thi trên Miwiz

Đã chạy thật ngày 2026-12-02 cho `PBT-T1-0001`: **hai bộ thẻ**, Nghe (30 thẻ) và Đọc (40 thẻ), cùng gắn vào một bài học. Quy định số hóa (người dùng chốt):

- **Tách hai bộ, mỗi kỹ năng một bộ** (như hai phần thi riêng của đề thật; học viên xem điểm Nghe và Đọc riêng). **Tên bộ thẻ = tiêu đề bài học có chèn Nghe hoặc Đọc ngay sau số đề, trước tiêu đề PDF**: `[Mã đề] Đề tham khảo số N - Nghe - <tiêu đề trong PDF>` và `... - Đọc - ...`. Tiêu đề bài học giữ nguyên `[Mã đề] Đề tham khảo số N - <tiêu đề trong PDF>` (sinh bằng `b10_lesson_title.py`).
- **Mỗi câu của đề là một thẻ.** Phần câu hỏi chỉ có đề: câu lệnh nhóm, `<보기>` (chỉ phần tình huống, **bỏ dòng phương án mẫu ❶②③④** vì đó là đáp án), đoạn văn dùng chung và câu hỏi. **Phương án chỉ nằm ở các ô đáp án**, không lặp trong câu hỏi.
- **Loại thẻ đúng như đề:** câu 4 phương án chữ là **"2. Trắc nghiệm"**; câu chọn tranh (Nghe 15, 16) là **"8. Trắc nghiệm hình ảnh"** với 4 ảnh làm 4 đáp án đúng thứ tự ①②③④.
- **Câu Nghe có audio** đính kèm vào câu hỏi (`voice/1-NN.mp3`; câu thứ hai của nhóm dùng chung đoạn nghe, như 26, 28, 30, dùng audio của câu đầu nhóm vì tệp riêng chỉ có số câu và quãng nghỉ). **Câu có hình** (40, 41, 42, 63, 64) đính kèm ảnh vào câu hỏi; ảnh dùng chung câu 63–64 gắn cho cả hai.
- Giải thích mỗi thẻ: đáp án đúng; câu Nghe kèm lời đọc (script).

## Các bước

1. Cần có `ouput/<mã đề>/` (`b10_export_output.py`).
2. Sinh dữ liệu: `python3 skill/scripts/b10_build_deck.py <mã đề>` ghi `ouput/<mã đề>/bo-the-nghe.json` (câu 1–30) và `bo-the-doc.json` (câu 31–70), kiểm đáp án khớp khung, đủ tệp ảnh và audio.
3. Tạo bộ thẻ (chạy trên máy người dùng, trong `skill/miwiz/automation`):
   ```
   DECK_JSON=../../../ouput/<mã đề>/bo-the-nghe.json npx playwright test tests/deck-exam-create.spec.ts --project=chromium
   DECK_JSON=../../../ouput/<mã đề>/bo-the-doc.json npx playwright test tests/deck-exam-create.spec.ts --project=chromium
   ```
   Thử trước: `ONLY_CARDS=1,15,40 DECK_NAME_OVERRIDE="[THỬ] ..."` rồi xóa bằng `delete-test-items.spec.ts`. Bộ Nghe khoảng 4–5 phút, bộ Đọc khoảng 2–3 phút. Lần chạy bị ngắt: `DECK_URL=<link bộ thẻ>` và `START_CAU=<số câu>` để làm tiếp. Mỗi lệnh trong sandbox bị giới hạn thời gian 10 phút, nên bộ dài có thể phải chia lô.
4. Gắn từng bộ vào bài học: `LESSON_URL=<link bài> LESSON_DECK_NAME="<tên bộ thẻ>" npx playwright test tests/lesson-create.spec.ts` (chạy hai lần, mỗi bộ một lần). **Sau khi gắn, luôn chạy `lesson-visibility.spec.ts` với `VISIBILITY=rieng-tu`** (hoặc `cong-khai` nếu muốn công khai): các lần lưu ở trang sửa đã từng làm bài tự chuyển sang "Công khai" (xảy ra 2026-12-02), và script này đặt lại rồi in chế độ hiện tại.
5. `lesson-pdf-create.spec.ts` kiểm tiêu đề đúng cấu trúc, tệp thuộc đúng mã đề, và (khi có `DECK_JSON`) tên bộ thẻ là tiêu đề bài hoặc tiêu đề có chèn Nghe/Đọc sau số đề.
6. Đổi tên bộ thẻ đã có: `deck-rename.spec.ts` (`DECK_URL`, `NEW_NAME`, `OLD_PREFIX`). Kiểm từng thẻ so với JSON: `deck-exam-verify.spec.ts` (`DECK_URL`, `DECK_JSON`).

## Sửa câu hỏi của thẻ đã tạo

Khi `bo-the-nghe.json` hoặc `bo-the-doc.json` được sinh lại và câu hỏi đổi (đã xảy ra 2026-12-02: bỏ dòng phương án mẫu ❶②③④ khỏi `<보기>`), sửa thẻ có sẵn bằng `deck-exam-fix-questions.spec.ts` (cần `DECK_URL`, `DECK_JSON` mới, `OLD_JSON` bản cũ để đối chiếu, giữ bản cũ trước khi sinh lại; chỉ đổi ô câu hỏi, giữ đáp án, audio, ảnh; dừng nếu thẻ ở vị trí N không phải câu N). Nút lưu của form sửa là "Cập nhật".

## Vòng 2 mục U1 (kiểm tự động trên Miwiz, chỉ đọc)

1. Bài học: `exam-u1-lesson.spec.ts` (`LESSON_URL`, `EXPECT_TITLE`, `EXPECT_VIS`, `LOCAL_DIR`, `DECK_JSONS`, `RESULT_FILE=exams/pbt/<mã>/vong2/u1-bai.json`). Không mở trang sửa (trang sửa có tự lưu).
2. Từng bộ thẻ: `deck-exam-verify.spec.ts` (`DECK_URL`, `DECK_JSON`, `FROM`, `TO`, `RESULT_FILE=vong2/u1-<nghe|doc>-<đoạn>.json`, `MEDIA_DUMP=vong2/miwiz-anh/<nghe|doc>`). **Chia đoạn ≤ 20 thẻ**: chạy cả 40 thẻ một lệnh từng bị treo trong sandbox (lệnh tối đa 10 phút; chạy nền không giữ được qua các lệnh).
3. `python3 skill/scripts/b9_check_media.py <mã đề>` gộp kết quả vào `bao-cao-vong2.md` và so **nội dung hình** (băm thị giác) của ảnh trên Miwiz với ảnh gốc: Miwiz nén lại ảnh nên không so dung lượng; audio thì so đúng từng byte.

## Đã kiểm trên Miwiz

Đã kiểm lại cả hai bộ sau khi tạo (Nghe 30/30 đạt, Đọc 39/40 và 1 cảnh báo nhầm ở câu 47; câu hỏi, đáp án, loại thẻ, audio, ảnh khớp `bo-the.json`; đáp án không nằm trong câu hỏi). Bộ thẻ có 70 thẻ (68 "Trắc nghiệm", 2 "Trắc nghiệm hình ảnh"); mở thử câu 1 (có audio), câu 15 (4 ảnh và audio), câu 40 (có ảnh). Bài học hiện ở "Bộ thẻ liên quan" với 70 thẻ. **Chưa kiểm:** nghe thử audio từng thẻ trên Miwiz (chỉ kiểm có tệp đính kèm), giao diện học trên điện thoại.

## TOPIK II (làm 2026-12-03, chưa thử trên Miwiz)

`python3 skill/scripts/b10_build_deck.py PBT-T2-xxxx` ghi **ba bộ**: `bo-the-nghe.json` (Nghe 1–50, thẻ loại 2 hoặc 8, audio `voice/2-NN.mp3`), `bo-the-doc.json` (Đọc 1–50) và `bo-the-viet.json` (Viết 51–54). Tên bộ: `[Mã đề] Đề tham khảo số N - Nghe|Đọc|Viết - <tiêu đề PDF>`. Trong JSON, `cau` là số câu thật trên đề (Nghe và Đọc đều 1–50); khóa nội bộ chỉ dùng trong script (`t2num.py`).

**Bộ Viết (người dùng chốt 2026-12-03):** chỉ thẻ **loại 1 "Nhớ–Quên"**: mặt trước `front` là đề (câu lệnh, văn bản hoặc đề bài; có hình thì ghi "xem hình trong đề PDF"), mặt sau `back` là đáp án mẫu kèm "Ý chính" gạch đầu dòng. Loại 1 không đính kèm ảnh. Tạo bằng `flashcard-create.spec.ts` (không dùng `deck-exam-create.spec.ts`, vốn chỉ làm loại 2 và 8): chép JSON sang `automation/data/decks/` rồi `DECK_FILE=<tên>.json npm run create-deck` (xem `cach-day-len-miwiz.md`; trường `front`, `back`, `note`). Cần đổi tên trường nếu spec đọc `deckName` khác; chạy thử 3 thẻ trước.

**Chưa kiểm:** `deck-exam-create.spec.ts` và `deck-exam-verify.spec.ts` chưa chạy với bộ T2 (đề T2 đầu tiên chưa có); TOPIK II đẩy thành HAI bài như đề thật (người dùng chốt 2026-12-03): bài "Nghe + Viết" (nội dung `de-thi-nghe-viet.pdf`; đính kèm `dap-an-nghe-viet.pdf`, `script-nghe.pdf`; gắn bộ Nghe và bộ Viết) và bài "Đọc" (nội dung `de-thi-doc.pdf`; đính kèm `dap-an-doc.pdf`; gắn bộ Đọc). Tiêu đề bài: `b10_lesson_title.py <mã đề> --phan nghe-viet|doc`; tên bộ thẻ lấy theo tiêu đề của bài chứa nó. Chưa chạy các spec lesson-*.ts với T2.

**Thư mục file cuối (người dùng tách 2026-12-03):** `ouput/Topik1/<mã đề>/` và `ouput/Topik2/<mã đề>/` (b10_export_output, b10_build_deck, b9 dùng sẵn; đường dẫn trong lệnh Playwright ở trên đổi `ouput/<mã đề>` thành `ouput/Topik2/<mã đề>`).

**Chạy trọn bộ T2:** `bash skill/miwiz/day-lo-t2-len-miwiz.sh PBT-T2-0001` (từ 2026-12-08; script cũ day-t2-len-miwiz.sh đã bỏ) trên máy người dùng (chủ đề "Đề thi TOPIK 2" trong Tiếng Hàn mỗi ngày, ba bộ thẻ, hai bài Công khai, gắn thẻ, đặt lại chế độ hiển thị). Chưa chạy; bộ Viết dùng `flashcard-create.spec.ts` (thẻ loại 1, mặt trước có nội dung chữ/số liệu của hình vì loại 1 không đính kèm ảnh). Nghe câu 3 (4 đồ thị loại E) là thẻ loại 8 như câu chọn tranh.

