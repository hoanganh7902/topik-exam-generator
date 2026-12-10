# CLAUDE.md: đọc trước khi làm việc trong project này

Project tạo đề tham khảo TOPIK (PBT) rồi số hóa lên Miwiz. Quy trình đầy đủ: `skill/SKILL.md`. Trạng thái và cấu trúc thư mục: `README.md`. File này chỉ tóm tắt **các quy tắc người dùng đã chốt** để phiên mới làm đúng ngay. Chi tiết từng việc nằm ở file được trỏ tới.

## 1. Cách làm việc với người dùng

- **Telegram tự thông báo cả phiên thủ công (người dùng chốt 2026-12-10, không muốn chạy lệnh tay; thay quy tắc "chỉ phiên theo lịch" ở dòng dưới cho `pipeline.py`):** `pipeline.py` gửi trực tiếp sau mỗi lần số hóa Miwiz; sandbox không có Keychain thì xếp tin vào `skill/miwiz/automation/outputs/telegram/outbox/` (`telegram_notify.py enqueue`), tiến trình launchd trên Mac (cài một lần: `bash skill/miwiz/cai-dat-thong-bao-mac.sh`) chạy `flush` để gửi. Tin còn trong `outbox/` là CHƯA gửi, trong `outbox/sent/` là đã gửi; không được nói đã gửi khi mới xếp hàng.
- **Telegram chỉ NHẬN thông báo:** bot không nhận lệnh. Theo yêu cầu mới nhất, mặc định chỉ gửi cho phiên theo lịch, không gửi tiến độ từng đề trong lô: đặt `TOPIK_SCHEDULED_RUN=1` và `TOPIK_BATCH_RUN_ID` cho cả lượt. Pipeline có thể báo lỗi, còn phiên Scheduled gửi bắt đầu và một kết quả cuối cả lô; không gửi trùng lỗi đã báo. Gửi không được thì ghi chú, không làm hỏng pipeline, không nói là đã gửi.
- **Thông báo Telegram cho phiên theo lịch (chốt 2026-12-10):** mặc định mọi tác vụ Scheduled trong dự án gửi về bot `miwiz_topik_notify_bot` đã ghép nối, chỉ khi bắt đầu, có kết quả cuối cùng hoặc có lỗi/cần người dùng xử lý. Không gửi tiến độ, cập nhật thường lệ hoặc thông báo cho phiên thủ công nếu chưa được yêu cầu. Mỗi lượt lịch mở phiên chat mới riêng. Dùng `python3 skill/miwiz/telegram_notify.py send --level 1|2 --event start|complete|failed`, nội dung tiếng Việt qua stdin; token chỉ lấy từ Keychain, không đọc/in bí mật. Phiên theo lịch đặt `TOPIK_SCHEDULED_RUN=1` khi gọi script đăng Miwiz để bật báo lỗi trực tiếp. Ghi thời điểm, sự kiện và `message_id` vào nhật ký lượt. Nếu script đã báo cùng một lỗi thì không gửi lại lỗi đó; kết quả cuối cùng vẫn phải nói rõ số lượng hoàn tất/chưa xong và link thật. Chỉ báo hoàn tất sau khi kiểm chứng; gửi thất bại thì ghi lỗi trong chat, không tuyên bố đã gửi.
- Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. Báo kết quả ngắn gọn, nói rõ cái gì **chưa** làm hoặc chưa kiểm chứng.
- Trước khi bắt đầu một bước mới mà hướng đi chưa rõ thì hỏi bằng AskUserQuestion. Sửa file chuẩn (`standard/`, `design-guide/`, `skill/evals/`) chỉ sau khi đề xuất và được đồng ý.
- Thiết kế để đúng ngay lần đầu, hạn chế tạo rồi sửa lại. Mọi việc máy làm được thì dùng script (đếm, đối chiếu, kiểm), không dùng mô hình.
- **Không bao giờ ghi mật khẩu, token GitHub hay khóa API vào file, lệnh lưu lại hay ghi chú.** Không đọc `.env`. Khóa ảnh AI truyền qua biến môi trường `IMAGE_API_KEY`; tài khoản Miwiz nạp qua `DOTENV_CONFIG_PATH`. Token dán vào chat coi như đã lộ, nhắc người dùng thu hồi.
- **Không tự đẩy lên GitHub**: người dùng tự `git push` (các token đã thử đều bị 403). Commit vào repo cục bộ là được.

### Quy tắc vận hành đã chốt 2026-12-07 (sau hai lô T1 0017–0026 và T2 0012–0021 bị trùng bài/thẻ)

- **Không hạ chuẩn đúng đắn để tiết kiệm.** Chỉ tiết kiệm bằng máy bắt lỗi sớm, cache, bớt làm lại, rút gọn đầu vào agent. Không giảm vai evals, không kiểm mẫu thay kiểm từng thẻ. Các ý đã loại và việc chưa làm của evals: `skill/SKILL.md` mục "Ý đã loại và việc chưa làm của evals".
- **Số hóa lên Miwiz bằng script API `skill/miwiz/api/day-de-len-miwiz.py` (mục 3a), từng đề, không giao tác nhân con; mỗi lần chỉ một phiên thao tác Miwiz.** Mở phiên thì kiểm `list_sessions`; có phiên khác đang chạy cùng thư mục thì không sửa script họ gọi và không đẩy Miwiz.
- **Chống trùng khi số hóa nằm ngay trong `day-de-len-miwiz.py`** (mục 3a): đề đã có bộ thẻ trên Miwiz thì dừng, lỗi thì xóa hết phần lần này tạo, khóa từng đề. Các script cũ `miwiz-guard.sh`, `day-*.sh`, `day-t2-phase.sh`, Playwright (`automation/tests`) đã xóa 2026-12-10 (vẫn xem lại được trong git, commit 176c384). `pipeline.py` lưu hash đề cho từng bước (đề đổi thì chạy lại bước); `--som` làm audio, hình chữ, đồ thị sớm trong lúc evals, `--som-tranh` thêm tranh chỉ cho câu đã qua cả ba tầng.
- **Bỏ giải mù 2 (áp 2026-12-08):** câu giải mù lệch đáp án khai báo là CHẶN A3 ngay (vào phiếu sửa, giải mù lại ở lượt sau); không còn `giai-mu-2.md`, `giai2.json`, `can-giai-lai.json`. Bản cũ và diff đã xóa 2026-12-08 (cùng `can-giai-lai.json`, `giai-mu-2.md`, `giai2.json` còn sót trong `exams/`); ba script T2 cũ `dot2-bo-the-len-miwiz.sh`, `dot2-hoan-tat.sh`, `dot2-chay-0020-0021.sh` cũng đã xóa.
- Lệnh đưa người dùng chạy: không chú thích `#`, không chỗ điền `...`; chỉ đưa script đã chạy thử. Không ước lượng thời gian hay token như số chắc chắn khi chưa đo.
- Không ngắt lệnh số hóa đang chạy: ngắt giữa chừng thì script tự dọn phần đã tạo nếu còn chạy được; nếu tiến trình bị giết đột ngột, chạy `day-de-len-miwiz.py hien-trang <mã>` rồi xóa bộ dở theo mục 3a trước khi nạp lại.

## 2. Luồng tạo một đề (TOPIK I đã chạy hết; TOPIK II chỉ có mô tả)

Có 5 giai đoạn dưới đây; số bước 1–10 là số của bảng Phần B trong `skill/SKILL.md` (bước 3 gộp vào bước 4, bước 6 đã bỏ). Khi nói "bước N" luôn hiểu theo `SKILL.md`.

1. Cấp mã, dựng khung, soạn `de-nhap.md` (SKILL.md bước 1–4) theo `standard/` và `design-guide/`.
2. **Evals vòng 1 một lượt cho mọi vai** (SKILL.md bước 5): `python3 skill/scripts/b5_round.py chuan-bi|gom <mã đề>`; vai và lời giao việc ở `skill/evals/vai/`, đừng tự soạn prompt. Báo cáo ghi **ĐẠT EVALS VÒNG 1** thì đi tiếp. **Không còn bước người dùng duyệt giữa chừng.** Mỗi đề tối đa 3 lượt sửa.
   Quy tắc evals đã chốt 2026-12-02: mục **mềm** (A4, A6, A7, A9, D3, D5, E1, G9, J4...; danh sách `SOFT` trong `b5_merge_native_review.py`) chỉ ghi GHI CHÚ, không chặn; lượt từ 20 câu chia việc duyệt (bản A: Nghe, bản B: Đọc); phân xử chỉ cho mục cứng; lượt sửa đọc bản trích `de-trich.md`; `chuan-bi` từ chối khi lượt trước chưa `gom`; sửa script tầng 1 thì chạy `b5_run_evals.py <mã> --lai-tang1`. `b4_gen_scripts.py` in ước lượng thời lượng audio (TOPIK I không có chuẩn thời lượng bắt buộc từ 2026-12-04, audio T1 thường 36–38 phút là bình thường; TOPIK II chuẩn 50–62) và tự kiểm cấu trúc; `b7_make_audio.py` chạy từng đợt ≤100 s, chạy lại tới khi hết.
3. Tạo media (SKILL.md bước 7: `b7_*`: audio, tranh AI, hình chữ, đồ thị), ghép PDF (bước 8: `b8_build_pdf.py`), kiểm máy vòng 2 (`b9_check_media.py`).
4. **Xuất file cuối** `python3 skill/scripts/b10_export_output.py <mã đề>` vào thư mục **`ouput/Topik1/<mã đề>/`** hoặc **`ouput/Topik2/<mã đề>/`** (tên thư mục viết đúng là `ouput`; người dùng tách theo loại đề 2026-12-03): `de-thi.pdf`, `dap-an.pdf`, `script-nghe.pdf`, `anh/`, `voice/` (TOPIK II: `de-thi-nghe-viet.pdf`, `dap-an-nghe-viet.pdf`, `de-thi-doc.pdf`, `dap-an-doc.pdf`, `script-nghe.pdf`). Mỗi mã đề một thư mục. Người dùng xem bản cuối ở đây trước khi số hóa lên Miwiz.
5. Số hóa lên Miwiz (SKILL.md bước 9 bài học, bước 10 bộ thẻ): **từ 2026-12-10 người dùng chốt TỰ ĐẨY** — `pipeline.py <mã đề>` chạy tiếp b10_deck và b11_miwiz sau khi xuất `ouput/` thành công, rồi gửi thông báo Telegram một chiều (tắt bằng `--khong-len-miwiz`; không chạy khi dùng `--so-de` hoặc `--som`). Đề đã lên Miwiz mà `de-nhap.md` đổi sau đó thì pipeline DỪNG, không nạp lần hai. **Làm bằng API, không dùng Playwright** (mục 3a ngay dưới). Playwright và các `day-*.sh` đã xóa 2026-12-10 (commit 176c384 còn bản cũ); `skill/miwiz/automation/` chỉ còn `.env`, `outputs/state-api`, `outputs/telegram`.

## 3a. Số hóa Miwiz bằng API (người dùng chốt 2026-12-09, đã chạy thật 2026-12-10)

Công cụ: `skill/miwiz/api/day-de-len-miwiz.py` (+ `miwiz_api.py`; tài liệu API ở `skill/miwiz/api/miwiz-api-tai-lieu.md`). Thư viện chuẩn, không agent, không Playwright, chạy được ngay trong sandbox; đăng nhập đọc `MIWIZ_USER`/`MIWIZ_PASS` từ tệp `DOTENV_CONFIG_PATH` (agent không mở/in tệp đó). Mặc định Production, `--dev` cho Dev.

- `python3 skill/miwiz/api/day-de-len-miwiz.py hien-trang [mã] [--bai]`: CHỈ ĐỌC (khoảng 5 giây), đối chiếu Miwiz với `ouput/`: bộ thiếu/trùng/dở/không gắn bài, bài không công khai, thiếu tệp đính kèm, T2 chưa liên kết. **Chạy trước mọi lần số hóa.**
- `... nap <mã đề...> [--thu]`: bài (PDF đề là nội dung, đáp án và script Nghe là đính kèm, Công khai, đúng chủ đề), các bộ thẻ, rồi kiểm TỪNG thẻ (loại, câu hỏi, đáp án, giải thích, thứ tự, tên và dung lượng audio/ảnh), kiểm bài, T2 liên kết hai chiều. `--thu`: bản riêng tư "[THỬ API]", kiểm xong tự xóa (diễn tập bằng tệp thật). Cần `bo-the-*.json` (`b10_build_deck.py`); đề chỉ có HTML (ví dụ PBT-T1-0049) chưa thuộc luồng này.
- Quy tắc cứng trong script: đề đã có bộ thẻ trên Miwiz thì DỪNG; mọi lỗi (upload, tạo thẻ, kiểm thẻ, kiểm bài) thì XÓA hết những gì lần này tạo rồi dừng, không chạy tiếp vào bộ dở; chỉ xóa mục do chính lần chạy tạo; khóa từng đề; gặp 429 tự chờ 30 giây gửi lại (tối đa 5). Dọn bộ dở có sẵn trên Miwiz: xóa bằng API đúng ID của đúng mã đề rồi `hien-trang`, hỏi người dùng trước.
- Đã đo: T1 (70 thẻ) 30–60 giây, T2 (104 thẻ, hai bài) 75 giây (một đề chậm hơn khi gặp 429). Thay cho hơn 1 giờ của Playwright.
- Bẫy kỹ thuật: thiếu `User-Agent` thì 403; DELETE/GET không có body mà gửi `Content-Type: application/json` thì 400 SYS_001; `meta.pagination.total` của thẻ không đáng tin (đếm số phần tử); Miwiz có lần đọc lại bài thấy thiếu một tệp đính kèm (script chờ, ghi lại, kiểm lại); sau lỗi phải kiểm kết quả từng lệnh xóa.
- Test: `tests/test_miwiz_api.py` (không dùng mạng), nằm trong `python3 tests/run_tests.py`.

## 3. Quy định số hóa lên Miwiz (người dùng chốt 2026-12-02)

**Bài học** (`skill/miwiz/cach-day-bai-hoc-pdf.md`):
- Chỉ `de-thi.pdf` là nội dung bài học (nút "Thay thế nội dung bằng PDF"). `dap-an.pdf` và `script-nghe.pdf` là **Tài liệu đính kèm**. Audio và ảnh không đưa lên bài.
- Tiêu đề: T1 `[Mã đề] Đề tham khảo số N - <tiêu đề trong đề thi PDF>` (**TOPIK I KHÔNG có hậu tố**, người dùng nhắc lại 2026-12-04); T2 thêm kỹ năng ở CUỐI: `... - Nghe + Viết` và `... - Đọc`, sinh bằng `python3 skill/scripts/b10_lesson_title.py <mã đề>` (T2 thêm `--phan nghe-viet|doc`). Script đẩy bài từ chối tiêu đề sai cấu trúc.
- **Từ 2026-12-03 (người dùng chốt): đẩy lên Miwiz thì đặt "Công khai"**, ở lĩnh vực **Tiếng Hàn mỗi ngày › Đề thi TOPIK 1** (chủ đề do script API tự chọn theo tên; bài tạo thẳng ở chế độ Công khai, script đọc lại bài để kiểm chế độ và cờ `audience_downgraded`).

**TOPIK II (người dùng chốt 2026-12-03): hai tệp đề như đề thật và đẩy lên Miwiz thành HAI bài.** Bài 1 "Nghe + Viết": nội dung `de-thi-nghe-viet.pdf`, đính kèm `dap-an-nghe-viet.pdf` và `script-nghe.pdf`, gắn bộ thẻ Nghe và Viết. Bài 2 "Đọc": nội dung `de-thi-doc.pdf`, đính kèm `dap-an-doc.pdf`, gắn bộ thẻ Đọc. Tiêu đề bài sinh bằng `b10_lesson_title.py <mã đề> --phan nghe-viet|doc`. Bộ thẻ Viết chỉ dùng thẻ loại 1 kèm ý chính gạch đầu dòng. **Hai bài của cùng một đề liên kết với nhau ở "Tài liệu liên quan" (người dùng chốt 2026-12-04)**: script API đặt `relates` cả hai chiều rồi đọc lại.  Từ 2026-12-10 làm bằng `day-de-len-miwiz.py` (mục 3a).

**Bộ thẻ** (`skill/miwiz/cach-day-bo-the-de-thi.md`):
- **Tách hai bộ: Nghe (câu 1–30) và Đọc (31–70)**, cùng gắn vào bài. Tên: `[Mã đề] Đề tham khảo số N - Nghe - <tiêu đề PDF>` và `... - Đọc - ...` (Nghe/Đọc đặt ngay sau số đề, trước tiêu đề PDF).
- Mỗi câu một thẻ. Câu 4 phương án chữ = loại **"Trắc nghiệm"**; câu chọn tranh (khối `[HÌNH]` loại A, 4 tranh) = loại **"Trắc nghiệm hình ảnh"**. **Luôn giữ đúng loại câu như đề thi.**
- **Phần câu hỏi chỉ có đề** (câu lệnh nhóm, `<보기>`, đoạn văn, câu hỏi). **Đáp án chỉ nằm ở ô đáp án**: bỏ dòng phương án mẫu ❶②③④ của `<보기>` khỏi câu hỏi.
- Câu Nghe có audio của câu (câu thứ hai của nhóm dùng chung đoạn nghe thì dùng audio câu đầu nhóm); câu có hình đính kèm đúng ảnh của đề.
- Sinh dữ liệu bằng `python3 skill/scripts/b10_build_deck.py <mã đề>`, `day-de-len-miwiz.py nap` tự kiểm từng thẻ sau khi tạo (loại, câu hỏi, đáp án, giải thích, thứ tự, tệp).

**Dọn bản thử:** đặt tên bản thử bắt đầu bằng `[THỬ`, `day-de-len-miwiz.py nap <mã> --thu` tự đặt tiền tố `[THỬ API]` và tự xóa; xóa tay chỉ bằng API đúng ID đã đối chiếu mã đề. **Không bao giờ xóa hoặc sửa bài, bộ thẻ khác của người dùng** (ví dụ bài "Giao tiếp hiệu quả và thuyết trình tự tin" trong Inbox).

## 4. Chạy test và dữ liệu

- `python3 tests/run_tests.py` (không dùng `-I`; một số test cần `kiwipiepy`). Sửa script thì thêm test.
- Không đưa lên git: `textbooks/`, đề thật, `reference-docs/`, KRDICT, `ouput/`, audio, ảnh gốc, `.env`.
- Tài liệu tham chiếu (`reference-docs/`, `textbooks/`, đề thật) chỉ đọc lại khi người dùng yêu cầu.

## 5. Môi trường, khóa và trạng thái (cập nhật 2026-12-10)

- **Sandbox:** `PYTHONPATH=skill/.pylibs` (edge-tts, kiwipiepy cài sẵn, trong .gitignore). Số hóa Miwiz chạy thẳng bằng API (mục 3a), không cần trình duyệt: `DOTENV_CONFIG_PATH=$PWD/skill/miwiz/automation/.env python3 skill/miwiz/api/day-de-len-miwiz.py ...`. Telegram chỉ gửi được từ Mac (Keychain).
- **Khóa ảnh AI (người dùng cho lưu 2026-12-05, ngoại lệ của quy tắc mục 1):** `skill/.image.env` (dòng `IMAGE_API_KEY=...`, trong .gitignore, không đọc/in/commit); `b7_make_scene_images.py` tự đọc khi biến môi trường chưa có. Khóa này từng dán vào chat: nhắc người dùng thu hồi khi không dùng nữa.
- **Mức song song:** mặc định tối đa 2 tác nhân con cùng lúc trên cả máy (xem `skill/soan-song-song.md` mục 5). Người dùng có thể nêu rõ mức cao hơn cho một lần làm (2026-12-09: 5 đề cùng lúc, 0 lỗi 429).
- **Chống trùng từ lúc soạn:** `b1_init_exam.py --reserve` ghi `da-dung.md`; tác nhân soạn chạy `b1_da_dung.py kiem` (xem `skill/soan-song-song.md`). Các lỗi script đã sửa 2026-12-10: `b5_check_similar` (đoạn chung nhóm, đoạn nghe chung, đáp án 1 âm tiết, `<보기>`), `b4_gop_phan` (thứ tự T1, tiêu đề `## Nhóm`).
- **Trạng thái:** đề nào đã lên Miwiz thì hỏi `day-de-len-miwiz.py hien-trang` (84 đề đạt ngày 2026-12-10). Việc còn mở và việc giao cho phiên khác: `skill/de-xuat/giao-viec-4-de-con-lai-2026-12-10.md` (T1-0008, T1-0027, T2-0022, T2-0028). Mã đề kế tiếp: `b1_init_exam.py`, không đoán.
- **Chưa làm bằng người** (mọi đề): nghe lại audio bằng tai, xem hết tranh, vòng 2 mục U2 (người xem bài học và bộ thẻ), U3 (dữ liệu thí sinh).

**Hoàn tất 2026-12-10 (T1-0008, T1-0027; T2-0022 và T2-0028 là thư mục rỗng, đã xóa):** cả hai đề T1 ĐẠT EVALS VÒNG 1, đã xuất `ouput/Topik1/`, đã lên Miwiz (T1-0008 bài 56513, bộ Nghe 29830/Đọc 29831; T1-0027 bài 56516, bộ 29835/29836; 30+40 thẻ mỗi đề; `hien-trang --bai` ĐẠT); Telegram chưa gửi từ sandbox. Bẫy gặp: (1) báo cáo vòng 1 giữ nguyên CHẶN tầng 3 của lượt cũ cho tới khi câu đó được kiểm lại; câu đã sửa mà hash không đổi thì đặt `cau.<n>.hash` trong `vong1/trang-thai.json` về một chuỗi bất kỳ rồi `chuan-bi` để buộc kiểm lại. (2) Sau khi kho đề lớn lên, `b5_run_evals.py <mã> --lai-tang1` trong sandbox cần `PYTHONPATH=skill/.pylibs` (thiếu thì báo B1/B5 vì không có kiwipiepy). (3) Hai người duyệt không thấy đề cũ nên thấy J1 là cùng bỏ phiếu `sửa` (thành CHẶN): sửa câu nghe 7–10 phải chọn địa điểm đáp án hiếm (đếm theo đáp án ở các đề đã có) và lời thoại khác hẳn; 미용실, 주유소, 경찰서, 동물병원 đều đã bị J1.
