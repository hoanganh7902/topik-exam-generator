# Đề xuất sửa đổi workflow TOPIK (2026-12-09, CHỜ DUYỆT)

Chưa sửa file chuẩn nào. Mọi mục dưới đây chỉ làm sau khi người dùng đồng ý từng giai đoạn. Nguyên tắc bất biến 2026-12-07 giữ nguyên: không hạ độ kiểm, chỉ tiết kiệm bằng máy, cache, bớt làm lại, rút gọn đầu vào.

## Chẩn đoán (tóm tắt)

1. Số hóa Miwiz là nút thắt: không có API, tạo 70 thẻ mất hơn 1 giờ, sandbox giết tiến trình ~10 phút, Mac thiếu `pdftotext`; lô nào cũng dừng nửa chừng (T1 0028–0047, T2 0023–0027 chưa xác nhận Miwiz; 5 bộ thẻ dở; 0028 CHẶN U1).
2. Kho nội dung T1 bão hòa sau ~47 đề: J1 và trùng chủ đề lặp lại, 4–5 lượt sửa cho một đề.
3. Tài liệu và quy tắc phình to, lẫn lịch sử với quy tắc hiện hành, có chỗ mâu thuẫn (giới hạn song song 2 vs 5 đề cùng lúc).
4. Nhiều phiên chen cùng thư mục, mã bị bỏ trống (0022, 0048), thư mục giữ chỗ rỗng.
5. Repo 143 file chưa commit, commit cuối 2026-12-04; ba lỗi script đã biết chưa sửa.

## Giai đoạn 0: ổn định nền (làm ngay, không tốn token agent)

| # | Việc | Ghi chú |
|---|---|---|
| 0.1 | Commit toàn bộ thay đổi hiện có thành vài commit theo chủ đề (script, tài liệu, test); không đưa `ouput/`, audio, ảnh, textbooks, `.env`, `.image.env` | Điểm quay lại. Người dùng tự `git push` |
| 0.2 | Chạy `python3 tests/run_tests.py` ghi kết quả nền | Biết trạng thái trước khi sửa |
| 0.3 | Đóng băng tạo đề mới cho đến khi xong Giai đoạn 2 | Tránh chất thêm tồn kho |
| 0.4 | Chốt quy tắc "một phiên một việc": ghi vào một file `skill/TRANG-THAI.md` (ai đang làm gì, mã nào đang giữ, phiên nào đang thao tác Miwiz); phiên mới đọc đầu tiên và cập nhật khi xong | Thay cho việc suy từ nhiều ghi nhớ rải rác |
| 0.5 | Giải phóng mã bỏ trống: ghi rõ 0022, 0027(dở), 0048 là bỏ hay dùng lại; xóa thư mục giữ chỗ rỗng | `b5_check_similar.py` đang lỗi vì thư mục rỗng |

## Giai đoạn 1: sửa ba lỗi script đã biết (có test)

| # | Lỗi | Sửa |
|---|---|---|
| 1.1 | `b5_check_similar.py` lỗi khi có thư mục đề rỗng | Bỏ qua thư mục không có `de-nhap.md`; thêm test |
| 1.2 | Đọc dòng "Đáp án đúng" trong khối `[HÌNH]` như phương án, báo trùng giả | Bỏ dòng đó khỏi tập phương án khi so; thêm test |
| 1.3 | `b5_check_part.py` ngưỡng 0.58 báo giả ở nhóm 34–39 | Ngưỡng riêng theo nhóm câu (nhóm điền ngắn dùng ngưỡng cao hơn) hoặc so cả đáp án + ngữ cảnh; chỉnh bằng dữ liệu từ các cặp báo giả đã có, thêm test |
| 1.4 | `b4_gop_phan.py` xếp `doc-*` trước `nghe-*` | Sắp theo khóa thứ tự phần cố định, không theo tên tệp; tác nhân soạn vẫn đặt `a1..a4` được |
| 1.5 | Tác nhân soạn hay mất tiêu đề `## Nhóm` | Thêm kiểm cấu trúc vào bước nộp phần (máy từ chối phần thiếu tiêu đề) |

## Giai đoạn 2: hoàn tất số hóa Miwiz các đề đã có (ưu tiên cao nhất)

Mục tiêu: đưa T1 0028–0047 và T2 0023–0027 lên Miwiz, chạy trên máy người dùng, **một phiên, từng đề, bằng script**.

| # | Việc | Ghi chú |
|---|---|---|
| 2.1 | Kiểm trạng thái thật: người dùng chạy `bash skill/miwiz/kiem-hien-trang.sh` (hoặc `miwiz-guard.sh show <mã>` từng đề) và dán kết quả | Tôi không tự đoán trạng thái |
| 2.2 | Dọn Miwiz: xóa bộ dở 29695, 29696, 29706, 29707, 29691 (+ bộ/bài trùng đã liệt kê ở bản 12-07 nếu còn), rồi `miwiz-guard.sh clear` | Chỉ mục có tiền tố mã đề; không đụng bài khác của người dùng |
| 2.3 | Cài `pdftotext` trên Mac (tải binary poppler nếu không có brew) **hoặc** bỏ phụ thuộc: lấy tiêu đề PDF từ `de-nhap.md`/`b10_lesson_title.py` thay vì `pdftotext` | Cách 2 bền hơn; script phải tự kiểm công cụ khi khởi động và báo cách cài |
| 2.4 | Sửa nguyên nhân U1 CHẶN ở 0028: script thêm tệp đính kèm phải kiểm dung lượng sau MỖI tệp và tải lại khi sai (đã có cho T2, kiểm đã nối vào script T1 chưa) | Xóa `script-nghe.pdf` sai ở 0028, tải lại |
| 2.5 | Script T1 dừng nếu thiếu `bo-the-*.json` (hiện báo xong dù thiếu); tự gọi `b10_build_deck.py` | Lỗi đã ghi ở lô 0028–0032 |
| 2.6 | Chạy thử **1 đề** (0028), xem `thoi-gian.log`, rồi 2 đề cùng lúc, rồi mới lô | Không ước lượng khi chưa đo |
| 2.7 | Mỗi đề xong ghi vào `TRANG-THAI.md` (id bài, id bộ thẻ, kiểm từng thẻ, U1) | Hết "chưa xác nhận" |

Nếu Miwiz vẫn là nút thắt sau 2.6, mở lại quyết định A11 (hỏi Miwiz có API chính thức không); đó là quyết định của người dùng, không tự dò API.

## Giai đoạn 3: chống trùng nội dung ngay từ lúc soạn (giảm lượt sửa)

| # | Việc | Ghi chú |
|---|---|---|
| 3.1 | Script `b1_da_dung.py` sinh `exams/da-dung.md`/`.json` từ mọi đề đã xong: chủ đề từng câu, đáp án câu cơ bản 1–14, dịch vụ trong thông báo/quảng cáo 59–62, chủ đề đoạn đọc/nghe T2 | Tự động, cập nhật sau mỗi đề đạt vòng 1 |
| 3.2 | Khi cấp mã (`b1_init_exam.py`) tự phát cho mỗi phần một danh sách **chủ đề/đáp án còn trống** (loại những gì đã dùng), thay vì để tác nhân tự chọn rồi bị J1 bắt | Chuyển từ "bắt sau" sang "tránh trước" |
| 3.3 | `b5_check_part.py` chạy trong bước nộp phần của tác nhân soạn, đối chiếu với `da-dung` + các phần đang soạn song song; phần có lỗi chắc chắn bị trả lại ngay | Đã có một phần ở `soan-song-song.md`, kiểm nối đủ chưa |
| 3.4 | Kiểm trùng chủ đề (không chỉ trùng câu chữ): so từ khóa danh từ chính của đoạn đọc/nghe với kho đã dùng (cầu vồng, băng nổi, thuê bao…) | Máy làm, ghi cảnh báo mềm kèm tên đề trùng |
| 3.5 | Mở rộng kho: soạn danh sách chủ đề/ngữ cảnh mới (người dùng duyệt một lần) cho nhóm cơ bản T1 để có chỗ trống | Cần người dùng đồng ý nội dung kho |
| 3.6 | Checklist lỗi lặp (sắp xếp/chèn hai đáp án, khối đồ thị thiếu `Chuỗi:`, trợ từ, "한 시", mẫu Viết 54 chép đề, nhiễu trước-sau) gom vào MỘT mục ngắn trong `soan-song-song.md` | Đã nằm rải trong ghi nhớ |

Ước tính lợi ích chỉ định tính (chưa đo): ít lượt sửa, ít vượt hạn mức 3 lượt. Sau lô đầu tiên dùng cơ chế này, đo số lượt sửa so với 0038–0047.

## Giai đoạn 4: gọn tài liệu, hết mâu thuẫn

| # | Việc | Ghi chú |
|---|---|---|
| 4.1 | Tách CLAUDE.md: giữ **quy tắc đang áp dụng** (khoảng 1/3 độ dài hiện tại); chuyển nhật ký lô (đã làm rồi xóa 2026-12-10, còn trong git; T1 0016, T2 0002–0011…, id deck, URL) sang `skill/nhat-ky/` | Sửa CLAUDE.md cần người dùng duyệt từng đoạn bị chuyển |
| 4.2 | Rà `SKILL.md` (38 KB): gộp phần lặp, tách "tham chiếu" khỏi "quy trình"; mỗi bước ghi rõ vào/ra/lệnh | |
| 4.3 | Chốt giới hạn song song một con số duy nhất và ghi một nơi (hiện: 2 theo 12-08, 5 đề theo 12-09). Đề xuất: tối đa 3 tác nhân cùng lúc, tăng nếu sub2api báo 0 lỗi 429 sau một lô | Người dùng chọn |
| 4.4 | Cập nhật `cai-tien-workflow-2026-12-07.md` (đã xóa 2026-12-10, nội dung còn giá trị chuyển vào SKILL.md): đánh dấu từng mục ĐÃ LÀM/CHƯA/LOẠI theo thực tế, bỏ phần mô tả đã lỗi thời | |
| 4.5 | Dọn bộ nhớ: gộp các ghi nhớ lô cũ đã xong thành một dòng, xóa thông tin sai (ví dụ "đợt 2 chờ phiên khác") | skill `consolidate-memory` |

## Giai đoạn 5: giảm công việc mỗi đề (không hạ độ kiểm)

| # | Việc | Ghi chú |
|---|---|---|
| 5.1 | `pipeline.py --som --som-tranh` thành mặc định khi evals chạy | Đã làm xong, chỉ đổi mặc định sau khi chạy thật 1 đề |
| 5.2 | Giữ đủ 4 vai ở lượt đầu; lượt sửa thu hẹp đầu vào theo C8 (nhóm đổi + nhóm chung đoạn + câu liên quan theo máy) | Đã chốt, kiểm đã làm tới đâu |
| 5.3 | Ghi số liệu thật vào `outputs/<mã>-thoi-gian.log` cho CẢ khâu soạn/evals (giờ bắt đầu/kết thúc từng bước, số lượt sửa, số 429) | Hiện chỉ có log Miwiz; không có số liệu thì mọi tối ưu khác là phỏng đoán |
| 5.4 | Một lệnh duy nhất `python3 skill/scripts/trang-thai.py` in bảng: đề nào đang ở bước nào (soạn, evals, media, ouput, Miwiz đã xác nhận) | Thay việc đọc nhiều ghi nhớ |

## Thứ tự và cổng duyệt

1. Giai đoạn 0 và 1 (nền, lỗi script): làm ngay sau khi duyệt, không đụng file chuẩn.
2. Giai đoạn 2 (Miwiz): cần người dùng chạy lệnh trên máy; **cổng duyệt** sau 2.6.
3. Giai đoạn 3 (chống trùng): sửa `soan-song-song.md` và `skill/evals/` cần duyệt từng đoạn.
4. Giai đoạn 4 (gọn tài liệu): duyệt từng đoạn bị chuyển.
5. Giai đoạn 5: sau khi 2 và 3 chạy ổn; chỉ tạo đề mới trở lại sau khi Giai đoạn 2 xong.

## Tiêu chí đánh giá sau khi áp dụng (đo, không phỏng đoán)

- Số đề đã "xong tới Miwiz đã xác nhận" tăng thế nào sau mỗi phiên.
- Số lượt sửa trung bình mỗi đề (mục tiêu: không còn đề vượt 3 lượt).
- Số bài/thẻ trùng trên Miwiz mới phát sinh (mục tiêu 0).
- Số dòng CLAUDE.md + SKILL.md mà phiên mới phải đọc.
- Số 429 mỗi lô (người dùng báo từ sub2api).

## Việc chưa biết (cần người dùng cung cấp)

- Trạng thái thật trên Miwiz (kết quả `kiem-hien-trang.sh`).
- Mức 429 hiện tại ở sub2api.
- Hạn mức người dùng chấp nhận cho số tác nhân song song.
- Có muốn hỏi Miwiz về API chính thức không.
