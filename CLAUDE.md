# CLAUDE.md: đọc trước khi làm việc trong project này

Project tạo đề tham khảo TOPIK (PBT) rồi số hóa lên Miwiz. Quy trình đầy đủ: `skill/SKILL.md`. Trạng thái và cấu trúc thư mục: `README.md`. File này chỉ tóm tắt **các quy tắc người dùng đã chốt** để phiên mới làm đúng ngay. Chi tiết từng việc nằm ở file được trỏ tới.

## 1. Cách làm việc với người dùng

- Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. Báo kết quả ngắn gọn, nói rõ cái gì **chưa** làm hoặc chưa kiểm chứng.
- Trước khi bắt đầu một bước mới mà hướng đi chưa rõ thì hỏi bằng AskUserQuestion. Sửa file chuẩn (`standard/`, `design-guide/`, `skill/evals/`) chỉ sau khi đề xuất và được đồng ý.
- Thiết kế để đúng ngay lần đầu, hạn chế tạo rồi sửa lại. Mọi việc máy làm được thì dùng script (đếm, đối chiếu, kiểm), không dùng mô hình.
- **Không bao giờ ghi mật khẩu, token GitHub hay khóa API vào file, lệnh lưu lại hay ghi chú.** Không đọc `.env`. Khóa ảnh AI truyền qua biến môi trường `IMAGE_API_KEY`; tài khoản Miwiz nạp qua `DOTENV_CONFIG_PATH`. Token dán vào chat coi như đã lộ, nhắc người dùng thu hồi.
- **Không tự đẩy lên GitHub**: người dùng tự `git push` (các token đã thử đều bị 403). Commit vào repo cục bộ là được.

## 2. Luồng tạo một đề (TOPIK I đã chạy hết; TOPIK II chỉ có mô tả)

Có 5 giai đoạn dưới đây; số bước 1–10 là số của bảng Phần B trong `skill/SKILL.md` (bước 3 gộp vào bước 4, bước 6 đã bỏ). Khi nói "bước N" luôn hiểu theo `SKILL.md`.

1. Cấp mã, dựng khung, soạn `de-nhap.md` (SKILL.md bước 1–4) theo `standard/` và `design-guide/`.
2. **Evals vòng 1 một lượt cho mọi vai** (SKILL.md bước 5): `python3 skill/scripts/b5_round.py chuan-bi|gom <mã đề>`; vai và lời giao việc ở `skill/evals/vai/`, đừng tự soạn prompt. Báo cáo ghi **ĐẠT EVALS VÒNG 1** thì đi tiếp. **Không còn bước người dùng duyệt giữa chừng.** Mỗi đề tối đa 3 lượt sửa.
   Quy tắc evals đã chốt 2026-12-02: mục **mềm** (A4, A6, A7, A9, D3, D5, E1, G9, J4...; danh sách `SOFT` trong `b5_merge_native_review.py`) chỉ ghi GHI CHÚ, không chặn; lượt từ 20 câu chia việc duyệt (bản A: Nghe, bản B: Đọc); phân xử chỉ cho mục cứng; lượt sửa đọc bản trích `de-trich.md`; `chuan-bi` từ chối khi lượt trước chưa `gom`; sửa script tầng 1 thì chạy `b5_run_evals.py <mã> --lai-tang1`. `b4_gen_scripts.py` in ước lượng thời lượng audio (TOPIK I chuẩn 40–42,5 phút) và tự kiểm cấu trúc; `b7_make_audio.py` chạy từng đợt ≤100 s, chạy lại tới khi hết.
3. Tạo media (SKILL.md bước 7: `b7_*`: audio, tranh AI, hình chữ, đồ thị), ghép PDF (bước 8: `b8_build_pdf.py`), kiểm máy vòng 2 (`b9_check_media.py`).
4. **Xuất file cuối** `python3 skill/scripts/b10_export_output.py <mã đề>` vào thư mục **`ouput/<mã đề>/`** (tên thư mục viết đúng là `ouput`): `de-thi.pdf`, `dap-an.pdf`, `script-nghe.pdf`, `anh/`, `voice/`. Mỗi mã đề một thư mục. Người dùng xem bản cuối ở đây trước khi số hóa lên Miwiz.
5. Số hóa lên Miwiz (SKILL.md bước 9 bài học, bước 10 bộ thẻ) **chỉ khi người dùng đồng ý**. Playwright điều khiển trình duyệt thật bằng tài khoản của người dùng: chạy được trên máy người dùng; trong sandbox phải cài trình duyệt và thư viện (xem `reference` trong ghi nhớ hoặc `skill/miwiz/`).

## 3. Quy định số hóa lên Miwiz (người dùng chốt 2026-12-02)

**Bài học** (`skill/miwiz/cach-day-bai-hoc-pdf.md`):
- Chỉ `de-thi.pdf` là nội dung bài học (nút "Thay thế nội dung bằng PDF"). `dap-an.pdf` và `script-nghe.pdf` là **Tài liệu đính kèm**. Audio và ảnh không đưa lên bài.
- Tiêu đề: `[Mã đề] Đề tham khảo số N - <tiêu đề trong đề thi PDF>`, sinh bằng `python3 skill/scripts/b10_lesson_title.py <mã đề>`. Script đẩy bài từ chối tiêu đề sai cấu trúc.
- **Từ 2026-12-03 (người dùng chốt): đẩy lên Miwiz thì đặt "Công khai"**, ở lĩnh vực **Tiếng Hàn mỗi ngày › Đề thi TOPIK 1** (chủ đề tạo bằng `topic-create.spec.ts`; bài có sẵn đổi bằng `lesson-move.spec.ts`; `LESSON_PUBLIC=1` khi tạo bài). Sau **mọi** lần lưu ở trang sửa (gắn bộ thẻ, thêm tệp) chạy `lesson-visibility.spec.ts` với `VISIBILITY=cong-khai` để đặt lại và đọc chế độ hiển thị (bài từng tự đổi chế độ sau khi lưu). PBT-T1-0002 đã theo quy tắc này; PBT-T1-0001 vẫn riêng tư, Kiến Thức › Inbox (quy tắc cũ), chưa đổi.

**Bộ thẻ** (`skill/miwiz/cach-day-bo-the-de-thi.md`):
- **Tách hai bộ: Nghe (câu 1–30) và Đọc (31–70)**, cùng gắn vào bài. Tên: `[Mã đề] Đề tham khảo số N - Nghe - <tiêu đề PDF>` và `... - Đọc - ...` (Nghe/Đọc đặt ngay sau số đề, trước tiêu đề PDF).
- Mỗi câu một thẻ. Câu 4 phương án chữ = loại **"Trắc nghiệm"**; câu chọn tranh (khối `[HÌNH]` loại A, 4 tranh) = loại **"Trắc nghiệm hình ảnh"**. **Luôn giữ đúng loại câu như đề thi.**
- **Phần câu hỏi chỉ có đề** (câu lệnh nhóm, `<보기>`, đoạn văn, câu hỏi). **Đáp án chỉ nằm ở ô đáp án**: bỏ dòng phương án mẫu ❶②③④ của `<보기>` khỏi câu hỏi.
- Câu Nghe có audio của câu (câu thứ hai của nhóm dùng chung đoạn nghe thì dùng audio câu đầu nhóm); câu có hình đính kèm đúng ảnh của đề.
- Sinh dữ liệu bằng `python3 skill/scripts/b10_build_deck.py <mã đề>`, sau khi tạo phải kiểm từng thẻ bằng `deck-exam-verify.spec.ts` (câu 47 của PBT-T1-0001 báo nhầm là bình thường).

**Dọn bản thử:** đặt tên bản thử bắt đầu bằng `[THỬ`, xóa sau khi xong bằng `delete-test-items.spec.ts` (chốt an toàn theo tiền tố). **Không bao giờ xóa hoặc sửa bài, bộ thẻ khác của người dùng** (ví dụ bài "Giao tiếp hiệu quả và thuyết trình tự tin" trong Inbox).

## 4. Chạy test và dữ liệu

- `python3 tests/run_tests.py` (không dùng `-I`; một số test cần `kiwipiepy`). Sửa script thì thêm test.
- Không đưa lên git: `textbooks/`, đề thật, `reference-docs/`, KRDICT, `ouput/`, audio, ảnh gốc, `.env`.
- Tài liệu tham chiếu (`reference-docs/`, `textbooks/`, đề thật) chỉ đọc lại khi người dùng yêu cầu.

## 5. Việc còn mở (cập nhật 2026-12-03)

Đề `PBT-T1-0002`: đã rút gọn hội thoại Nghe 17–30 (audio 42,6 phút, ngang `PBT-T1-0001`, hơi vượt chuẩn 42,5), đạt evals vòng 1, vòng 2 phần máy và đã số hóa lên Miwiz 2026-12-03 (bài học + hai bộ thẻ, kiểm 70/70 thẻ đạt): https://miwiz.net/pbt-t1-0002-de-tham-khao-so-2-hangugeoneungryeogsiheom-topik-i-56189 (bộ thẻ Nghe flashcard/deck/29475, Đọc flashcard/deck/29476).

TOPIK II chưa có đề nào (chỉ có `skill/evals/evals-topik2.md`; PDF và bộ thẻ T2 cần mở rộng); chưa nghe lại audio và xem hết tranh bằng tai, mắt; vòng 2: M5 (nghe tai), U2 (người xem bài học và bộ thẻ), U3 (dữ liệu thí sinh) chưa làm, U1 đã kiểm bằng `deck-exam-verify.spec.ts`; chưa có script upload audio, ảnh lên Miwiz ngoài thẻ.
