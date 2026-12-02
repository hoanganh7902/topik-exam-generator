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

## Đã kiểm trên Miwiz

Đã kiểm lại cả hai bộ sau khi tạo (Nghe 30/30 đạt, Đọc 39/40 và 1 cảnh báo nhầm ở câu 47; câu hỏi, đáp án, loại thẻ, audio, ảnh khớp `bo-the.json`; đáp án không nằm trong câu hỏi). Bộ thẻ có 70 thẻ (68 "Trắc nghiệm", 2 "Trắc nghiệm hình ảnh"); mở thử câu 1 (có audio), câu 15 (4 ảnh và audio), câu 40 (có ảnh). Bài học hiện ở "Bộ thẻ liên quan" với 70 thẻ. **Chưa kiểm:** nghe thử audio từng thẻ trên Miwiz (chỉ kiểm có tệp đính kèm), giao diện học trên điện thoại.
