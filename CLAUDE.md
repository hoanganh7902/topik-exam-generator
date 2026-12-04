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
4. **Xuất file cuối** `python3 skill/scripts/b10_export_output.py <mã đề>` vào thư mục **`ouput/Topik1/<mã đề>/`** hoặc **`ouput/Topik2/<mã đề>/`** (tên thư mục viết đúng là `ouput`; người dùng tách theo loại đề 2026-12-03): `de-thi.pdf`, `dap-an.pdf`, `script-nghe.pdf`, `anh/`, `voice/` (TOPIK II: `de-thi-nghe-viet.pdf`, `dap-an-nghe-viet.pdf`, `de-thi-doc.pdf`, `dap-an-doc.pdf`, `script-nghe.pdf`). Mỗi mã đề một thư mục. Người dùng xem bản cuối ở đây trước khi số hóa lên Miwiz.
5. Số hóa lên Miwiz (SKILL.md bước 9 bài học, bước 10 bộ thẻ) **chỉ khi người dùng đồng ý**. Playwright điều khiển trình duyệt thật bằng tài khoản của người dùng: chạy được trên máy người dùng; trong sandbox phải cài trình duyệt và thư viện (xem `reference` trong ghi nhớ hoặc `skill/miwiz/`).

## 3. Quy định số hóa lên Miwiz (người dùng chốt 2026-12-02)

**Bài học** (`skill/miwiz/cach-day-bai-hoc-pdf.md`):
- Chỉ `de-thi.pdf` là nội dung bài học (nút "Thay thế nội dung bằng PDF"). `dap-an.pdf` và `script-nghe.pdf` là **Tài liệu đính kèm**. Audio và ảnh không đưa lên bài.
- Tiêu đề: `[Mã đề] Đề tham khảo số N - <tiêu đề trong đề thi PDF> - <kỹ năng>` (kỹ năng ở CUỐI: T1 `Nghe + Đọc`; T2 `Nghe + Viết` và `Đọc`; người dùng chốt 2026-12-04), sinh bằng `python3 skill/scripts/b10_lesson_title.py <mã đề>` (T2 thêm `--phan nghe-viet|doc`). Script đẩy bài từ chối tiêu đề sai cấu trúc.
- **Từ 2026-12-03 (người dùng chốt): đẩy lên Miwiz thì đặt "Công khai"**, ở lĩnh vực **Tiếng Hàn mỗi ngày › Đề thi TOPIK 1** (chủ đề tạo bằng `topic-create.spec.ts`; bài có sẵn đổi bằng `lesson-move.spec.ts`; `LESSON_PUBLIC=1` khi tạo bài). Sau **mọi** lần lưu ở trang sửa (gắn bộ thẻ, thêm tệp) chạy `lesson-visibility.spec.ts` với `VISIBILITY=cong-khai` để đặt lại và đọc chế độ hiển thị (bài từng tự đổi chế độ sau khi lưu). PBT-T1-0002 đã theo quy tắc này; PBT-T1-0001 vẫn riêng tư, Kiến Thức › Inbox (quy tắc cũ), chưa đổi.

**TOPIK II (người dùng chốt 2026-12-03): hai tệp đề như đề thật và đẩy lên Miwiz thành HAI bài.** Bài 1 "Nghe + Viết": nội dung `de-thi-nghe-viet.pdf`, đính kèm `dap-an-nghe-viet.pdf` và `script-nghe.pdf`, gắn bộ thẻ Nghe và Viết. Bài 2 "Đọc": nội dung `de-thi-doc.pdf`, đính kèm `dap-an-doc.pdf`, gắn bộ thẻ Đọc. Tiêu đề bài sinh bằng `b10_lesson_title.py <mã đề> --phan nghe-viet|doc`. Bộ thẻ Viết chỉ dùng thẻ loại 1 kèm ý chính gạch đầu dòng. **Hai bài của cùng một đề liên kết với nhau ở "Tài liệu liên quan" (bài học liên quan; người dùng chốt 2026-12-04, làm mẫu ở bài Nghe + Viết)**: `lesson-related.spec.ts` (`LESSON_URL`, `RELATED_TITLE`), chạy cả hai chiều rồi `lesson-visibility.spec.ts`. **Đã số hóa PBT-T2-0001 ngày 2026-12-04** (tài khoản `khodethi@miwiz.net`, lĩnh vực **Tiếng Hàn › TOPIK 2**, hai bài Công khai: Nghe + Viết https://miwiz.net/pbt-t2-0001-de-tham-khao-so-1-hangugeoneungryeogsiheom-topik-ii-deudgi-sseugi-56220 gắn bộ Nghe flashcard/deck/29500 và Viết deck/29502; Đọc https://miwiz.net/pbt-t2-0001-de-tham-khao-so-1-hangugeoneungryeogsiheom-topik-ii-ilggi-56221 gắn bộ Đọc deck/29501; kiểm Nghe 50/50, Đọc 50/50, hai bài đạt; bộ Viết 4 thẻ loại 1 chưa kiểm từng thẻ). Chạy từ sandbox: `skill/miwiz/automation/playwright.headless.config.ts`, thêm `BASE_URL_LOGIN=https://miwiz.net`, thư viện thiếu libatk-1.0, libatspi, libxdamage1, libatk-bridge2.0 tải bằng `apt-get download`/curl rồi `dpkg -x` vào /tmp và đặt `LD_LIBRARY_PATH`; tài khoản truyền bằng biến môi trường trong lệnh, không ghi file. Kịch bản trên máy người dùng: `skill/miwiz/day-t2-len-miwiz.sh`.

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

TOPIK II chưa có đề nào; 2026-12-03 đã làm công cụ T2 (**số câu phẳng** `t2num.py`: Nghe 1–50, Viết 51–54, Đọc 55–104 trong de-nhap.md, khung.tsv và báo cáo, cột `so_cau_de` giữ số thật; `# PHẦN NGHE|VIẾT|ĐỌC` trong de-nhap.md; b4, b5_*, b8, b9, b10 thử bằng đề giả; PBT-T2-0001 đã soạn `de-nhap.md` 104 câu và **ĐẠT EVALS VÒNG 1 (2026-12-03)** sau 3 lượt sửa + 1 lượt thêm cho 4 câu (người dùng cho phép), audio Nghe đã rút gọn, ước 61,8 phút; xem `evals-topik2.md` mục 5); media PBT-T2-0001 đã tạo; tốc độ đọc T2 đã đổi về bình thường rate 0% (người dùng chốt 2026-12-03), audio 51,3 phút (chuẩn 60–62, chờ quyết định cách bù), PDF, vòng 2 phần máy ĐẠT (2 CẢNH BÁO), đã xuất `ouput/PBT-T2-0001/`; chưa làm: nghe lại audio và xem lại hình bằng người, số hóa Miwiz T2 (hai bài, ba bộ thẻ) chưa thử (xem `skill/evals/evals-topik2.md`); Miwiz phần Viết dùng thẻ loại 1 kèm ý chính; chưa nghe lại audio và xem hết tranh bằng tai, mắt; vòng 2: M5 (nghe tai), U2 (người xem bài học và bộ thẻ), U3 (dữ liệu thí sinh) chưa làm, U1 đã kiểm tự động cho PBT-T1-0001 và 0002 (2026-12-03, đạt; bài 0001 hiện đang "Công khai", khác ghi chú cũ ở mục 3), chạy bằng `exam-u1-lesson.spec.ts` và `deck-exam-verify.spec.ts` chia đoạn ≤ 20 thẻ (chi tiết `skill/miwiz/cach-day-bo-the-de-thi.md`); chưa có script upload audio, ảnh lên Miwiz ngoài thẻ.
