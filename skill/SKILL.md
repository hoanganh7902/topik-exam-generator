---
name: topik-exam-generator
description: Tạo một đề thi TOPIK hoàn chỉnh (hiện hỗ trợ PBT, TOPIK I và II; IBT làm sau) đúng cấu trúc chính thức, dùng từ vựng theo giáo trình, có đáp án và bản in được, rồi đưa lên Miwiz. Dùng khi người dùng yêu cầu tạo, soạn hoặc xuất một đề thi TOPIK, hoặc yêu cầu học lại giáo trình / xây lại design-guide.
---

# Skill tạo đề thi TOPIK

**Trước khi tạo đề trên bất kỳ nền tảng nào:** đọc `agents/nen-tang.md`.
Vai giữ chung, model theo `agents/profiles.json`; kiểm model/năng lực phiên
trước cấp mã hoặc Telegram bắt đầu. Dùng payload và ngữ cảnh mới cho từng vai.
Quy định này thay ghi chú cũ bắt buộc mọi tác nhân dùng Sonnet. Không giảm evals.

## Đầu vào và đầu ra

- Đầu vào: yêu cầu tạo một đề. Chỉ cần biết **hình thức** (PBT hoặc IBT) và **loại** (TOPIK I hoặc II). Thiếu thì hỏi lại. Không hỏi cấp độ hay chủ đề: đề là kho đề chuẩn như thi thật, cấp do tổng điểm quyết định.
- Đầu ra: một đề hoàn chỉnh gồm đề in được (Word/PDF), đáp án, script phần Nghe, đáp án mẫu và barem phần Viết, báo cáo kiểm tra, các file audio, và (sau khi upload Miwiz) bài học đính kèm PDF cùng các bộ thẻ tạo từ nội dung bài học. Lưu trong `exams/<pbt|ibt>/` với mã đề dạng `PBT-T1-0001`.

## Nguyên tắc bất biến

1. Cấu trúc đề (số câu, điểm, thời gian) chỉ lấy từ `standard/`. Không tự đặt.
2. Cách soạn nội dung chỉ lấy từ `design-guide/`. Không bịa quy tắc ra đề.
3. Từ vựng tích lũy: mỗi câu chỉ dùng từ có cấp nhỏ hơn hoặc bằng trần cấp của câu đó. Từ ngoài kho chỉ dùng khi tra ra cấp hợp lệ và phải ghi vào báo cáo "từ ngoài giáo trình".
4. Nội dung chưa có nguồn thì ghi "chưa kiểm", không suy ra.
5. Mọi việc máy làm được thì dùng **script**, không dùng mô hình (đếm câu, điểm, từ vượt trần, phân bố đáp án). Lý do: chính xác hơn và gần như không tốn token.
6. Không giao đề khi chưa qua evals vòng 1 và vòng 2 phần máy. Số hóa Miwiz tự đẩy sau khi xuất `ouput/` (CLAUDE.md mục 2, bước 5).
7. **Không ghi mật khẩu, token hay khóa API vào file, lệnh lưu lại hay ghi chú**; không đọc `.env`. Không tự đẩy GitHub (người dùng tự push).
8. **Số hóa lên Miwiz theo quy định đã chốt** (bài học: chỉ đề thi là nội dung, đáp án và script Nghe là tài liệu đính kèm, tiêu đề `Đề luyện thi TOPIK I/II số N - <tiêu đề tiếng Hàn của PDF>`; bộ thẻ: tách Nghe và Đọc, tên theo `skill/miwiz/quy-tac-tieu-de-va-gia.md`, không có mã đề, mỗi câu một thẻ đúng loại như đề, câu hỏi chỉ có đề và đáp án chỉ ở ô đáp án, câu Nghe có audio, câu có hình có ảnh). Tóm tắt ở `CLAUDE.md` mục 3; chi tiết ở `skill/miwiz/`.
9. **Bài đặt "Công khai" ở đúng chủ đề** (từ 2026-12-03); `day-de-len-miwiz.py` tạo thẳng ở chế độ đó rồi đọc lại bài để kiểm (xem CLAUDE.md mục 3 và 3a).
10. **Sau khi tạo bộ thẻ phải kiểm từng thẻ trên Miwiz** (`day-de-len-miwiz.py nap` tự làm bằng API và tự dọn nếu lỗi), và chỉ xóa hoặc sửa mục do mình tạo (bản thử có tiền tố `[THỬ API]`).
11. **File cuối đưa người dùng xem lưu ở `ouput/<mã đề>/`** (`b10_export_output.py`), mỗi mã đề một thư mục.

## Phần A: xây dựng (chỉ chạy khi người dùng yêu cầu, không chạy mỗi lần tạo đề)

| Bước | Việc | Đầu ra lưu thành file | Chi tiết |
|---|---|---|---|
| A1 | Đọc giáo trình trong `textbooks/raw/`, trích kho từ vựng theo cấp và danh sách chủ đề | `vocab/by-level/<book>.tsv`, `vocab/lessons.tsv`, `vocab/topics.md`, `vocab/.textbook-hash.tsv` | **đã làm và đã chốt (v2, 2026-11-26)**: kho từ chính thức là `vocab/vocab_final.tsv` (script `a1b_extract_full.py` rồi `a1c_finalize_vocab.py`, lấy từ cả 12 PDF, bỏ tên riêng, gắn nghĩa KRDICT). Bản v1 cũ: chạy `python3 -I skill/scripts/a1_extract_vocab.py <thư mục project>`. Script lấy bảng "Bảng từ mới" cuối 6 sách chính (không đọc workbook), chuẩn hóa, gắn bài và chủ đề, gộp theo cấp thấp nhất. Việc còn mở: đối chiếu danh sách ngoài (NIKL), bảng từ trong từng bài, từ riêng (địa danh, số) |
| A2 | Đọc **một lần** tài liệu chính thức trong `reference-docs/official-docs-topik-pbt/` (Quy định NIIED số 218, hướng dẫn viết TOPIK II, v.v.), tài liệu thiết kế câu hỏi trong `reference-docs/item-design-docs-topik/` (khung đánh giá, hướng dẫn câu lệnh, tài liệu về độ khó) và các đề thật (`exams/pbt/`, `samples/<loại>/`). Đo từ đề thật để dựng bản chuẩn cấu trúc PBT TOPIK I và II; rồi rút quy tắc đồng nhất, ngưỡng đo được, danh mục cấm nội dung, đòn bẩy độ khó, và viết design-guide gọn, tự chứa đủ | `standard/pbt/PBT-standard.md` (**đã làm và đã chốt 2026-11-26**); `design-guide/<loại>/*.md`, `design-guide/.samples-hash` (PBT: **đã chốt 2026-11-27**, gồm `chung.md` dùng cho TOPIK I và II, `topik1-nghe.md`, `topik1-doc.md`, `topik2-nghe.md`, `topik2-doc.md`, `topik2-viet.md`) | thư mục `reference-docs/` (gồm `official-docs-topik-pbt/` và `item-design-docs-topik/`) chỉ là nơi lưu tài liệu, dùng cho bước này (dựng bản chuẩn và design-guide) và **chỉ gọi, đọc lại khi người dùng yêu cầu**. Mục lục: mục "Tài liệu tham chiếu" trong `README.md` của dự án (trỏ tới đúng thư mục con và file) |

**Hướng thiết kế A2 (chốt 2026-11-26):** design-guide chỉ chứa (1) ràng buộc để một câu hợp lệ, danh mục cấm, ngưỡng đo được; (2) "đòn bẩy độ khó" của từng dạng câu, đo được bằng script (cấp từ vựng, độ dài đoạn, số bước suy luận, độ gần nghĩa của đáp án nhiễu), rút từ đề thật. Không viết kiểu "bắt chước đề mẫu". Đa dạng đến từ bảng khung bước 3: mỗi câu có mức khó mục tiêu và chủ đề rút ngẫu nhiên từ `vocab/topics.md`, Nghe T1 và Nghe/Đọc T2 giữ độ khó trong giới hạn từng nhóm dạng, không ép tỷ lệ 1/3 toàn bài (đính chính 2026-12-24). Không gắn nhãn "chưa kiểm" cho độ khó; đặt tên đề thành phẩm kiểu "Đề tham khảo ..." ở bước cuối khi cấu trúc đề đã xong.

## Phần B: mỗi lần tạo đề

| Bước | Việc | Cách làm | Chi tiết |
|---|---|---|---|
| 1 | Nhận yêu cầu (hình thức + loại đề), cấp mã đề tiếp theo, kiểm điều kiện (standard, vocab, design-guide của loại đó đã có chưa). Thiếu thì dừng và nói thiếu gì (IBT hiện thiếu, làm sau) | script | (chốt 2026-11-27) `python3 -I skill/scripts/b1_init_exam.py <thư mục project> pbt <1\|2> [--reserve]`. Chỉ kiểm file có và không rỗng; mã đề lấy bằng quét `exams/pbt/` (lớn nhất + 1); mặc định không tạo gì, thêm `--reserve` mới tạo thư mục giữ chỗ |
| 2 | Đọc `standard/<loại>/` đúng loại đề, dựng bảng khung từng câu (số câu, dạng, điểm, trần từ vựng, nhóm đọc chung) | script + đọc ngắn | (chốt 2026-11-27) `python3 -I skill/scripts/b2_build_frame.py <1\|2> [--out khung.tsv] [--seed N]`. Tầng cố định theo `PBT-standard.md`, tự kiểm số câu, tổng điểm, số liên tục. Tầng ngẫu nhiên thêm 3 cột: `muc_kho` (Nghe T1: câu 1–4 dễ, 5–14 dễ/vừa; từ 15 biến thể tương đối trong cùng nhóm dạng, không chia đều 1/3 toàn bài; xem chung.md mục 5.8. T2 Nghe/Đọc: câu thật 1–12 dễ/vừa, 13–36 dễ/vừa/khó, 37–50 vừa/khó, chỉ xáo trong nhóm dạng. Đọc T1 giữ chia đều 1/3, Viết không có), `huong_dan_chu_de` (CHỈ ghi quy tắc của nhóm, ví dụ "mỗi câu một địa điểm khác nhau" hoặc "cả nhóm một chủ đề", đúng như đề thật; KHÔNG gán chủ đề hay bối cảnh cụ thể, việc chọn do bước 4 làm từ kho ứng viên của `b4_vocab_hint.py`), `dap_an_dung` (đúng phân bố, không quá 3 câu liên tiếp cùng đáp án), `do_dai_muc_tieu` (mục tiêu độ dài nội dung theo mức khó: dễ gắn khoảng "ngắn", vừa gắn "vừa", khó gắn "dài" của design-guide, ví dụ "dài (≥ 131 chữ Hàn)"; để trống nếu nhóm không dùng độ dài làm đòn bẩy; thêm 2026-12-01 để người soạn viết đúng độ dài ngay từ đầu, tránh CẢNH BÁO D3). Cùng `--seed` ra cùng kết quả; `--keep-from <khung cũ>` giữ nguyên `muc_kho` và `dap_an_dung` của khung cũ. Chủ đề và bối cảnh được phép lặp giữa các đề; chống trùng ở cấp câu hỏi và đáp án (design-guide chung.md mục 5, quy tắc 7), kiểm ở bước 5. Khi tạo đề thật, lưu bảng khung thành `exams/pbt/<mã đề>/khung.tsv` |
| 3 | *(Gộp vào đầu bước 4, không phải bước riêng; giữ số để khỏi đánh số lại.)* Đọc **chỉ file design-guide của loại đề đang tạo** và `standard/media-standard.md` (để viết đúng định dạng kịch bản voice và mô tả hình). Chỉ đọc media-standard ở bước này, không đọc lại ở bước 7 | đọc file | **đã chốt (2026-11-27)**: không có script. Định dạng kịch bản voice và mô tả hình ghi ở mục "Định dạng kịch bản trong bản nháp" bên dưới bảng. `standard/media-standard.md` đã chốt ở mức hiện tại (2026-11-27): số đo thật về tệp âm thanh, khoảng nghỉ, tỷ lệ và kích thước hình; các mục chưa đo (giọng, tốc độ, số lần đọc, lời dẫn, tín hiệu) ghi "chưa viết" |
| 4 | **Đề T2 hoặc đề soạn bằng nhiều tác nhân: PHẢI đọc `skill/soan-song-song.md` trước khi giao việc.** Soạn bản nháp `.md` theo khung (viết nội dung đúng cột `do_dai_muc_tieu` của câu khi có), **kèm kịch bản voice và mô tả hình** cho từng câu cần. Truy xuất từ trong kho bằng script. Từ ngoài kho thì tra từ điển, gán cấp, ghi báo cáo. **Kiểm từng nhóm ngay khi soạn (người dùng chốt 2026-12-01; từ 2026-12-15 khi soạn song song/Scheduled: ghi 3–4 nhóm mỗi lần rồi `part-check` MỘT lần cho cả khoảng, xem `soan-song-song.md` mục 2, để giảm số lượt gọi):** sau khi soạn xong MỖI nhóm câu (hoặc mỗi khoảng 3–4 nhóm theo quy định vừa nêu) chạy `python3 skill/scripts/b5_check_structure.py <mã đề> --cau <a>-<b>` (không dùng `-I`; chỉ in ra màn hình, không ghi file, không báo thiếu câu chưa soạn); còn lỗi (từ vượt trần trong phương án, độ dài ngoài khoảng, điểm hoặc đáp án lệch khung) thì sửa ngay rồi mới soạn nhóm sau, để không dồn lỗi đến bước 5. Đầu ra: bản nháp `.md` đúng cấu trúc **Cuối bước 4:** soạn thẳng một file `exams/pbt/<mã>/de-nhap.md` (nội dung câu hỏi, khối `[VOICE]`, khối `[HÌNH]`), rồi chạy `python3 -I skill/scripts/b4_gen_scripts.py <mã đề>` (chạy cho mọi đề, chạy lại nhiều lần được). Script kiểm: đủ câu so với khung, mọi câu Nghe có `[VOICE]`, đủ số tệp voice, khối `[HÌNH]` đúng khuôn (loại A–E, tên tệp, kích thước, lớp chữ); không có lỗi thì tự sinh ở cuối `de-nhap.md` phần **kịch bản voice theo từng tệp** (lời dẫn, số câu, số lần đọc, nghỉ, rate, chuông, nhạc theo `standard/media-standard.md` Phần 1; định dạng `[TỆP 1-07 \| rate -30% \| ...]`). Có lỗi thì không ghi. **Tự động sau mỗi lần ghi (2026-12-02):** `b4_gen_scripts.py` in ước lượng thời lượng audio (TOPIK I không còn chuẩn thời lượng bắt buộc từ 2026-12-04, chỉ tham khảo; TOPIK II chuẩn 50–62 phút; sai số khoảng 1–4%, CẢNH BÁO nếu ngoài chuẩn thì rút gọn hội thoại dài ở Nghe ngay) và tự chạy `b5_check_structure.py` cho cả đề, in lỗi cứng (độ dài, từ vượt trần, điểm, đáp án) để sửa trước khi sang bước 5. **Nhận lại báo cáo từ bước 5:** khi có `bao-cao-vong1.md` thì chỉ sửa các câu trong "Phiếu sửa theo câu" (và vấn đề cấp đề), sửa trực tiếp trong `de-nhap.md`, không viết lại cả đề; khi giao việc sửa cho một phiên khác thì dùng ĐÚNG vai `skill/evals/vai/07-sua-loi.md` (điền danh sách câu, không bỏ bớt ràng buộc); sau khi sửa chạy lại `b4_gen_scripts.py` rồi gọi lại bước 5 (xem "Vòng lặp bước 4 và bước 5") | mô hình, một lượt có cấu trúc | Chuẩn bị: `b1_init_exam.py --reserve` (cấp mã), `b2_build_frame.py --out exams/pbt/<mã>/khung.tsv`, `b4_vocab_hint.py <khung.tsv> <tu-goi-y.md>` (gợi ý từ theo chủ đề, cấp ≤ trần). Khung không gán chủ đề cụ thể, chỉ có cột `huong_dan_chu_de` (quy tắc nhóm); chủ đề do người soạn chọn từ kho ứng viên. Bản nháp là một file `de-nhap.md` soạn cả Nghe và Đọc |
| 5 | **Evals vòng 1 trên bản nháp, một lượt cho mọi vai** (đặc tả các mục kiểm: `skill/evals/evals-vong1.md`; vai trò và lời giao việc dùng lại cho mọi đề: `skill/evals/vai/`, điều phối: `vai/00-dieu-phoi.md`, quy tắc: `vai/quy-tac-chung.md`). Chạy `python3 skill/scripts/b5_round.py chuan-bi <mã đề>` (không dùng `-I`; chạy tầng 1, chọn câu mới hoặc đã sửa cần test, dựng bản mù và gói duyệt, ghi lời giao việc đã điền biến vào `vong1/luot/`), giao bốn agent khác nhau (giải mù, đọc nội dung, duyệt bản ngữ A, duyệt bản ngữ B) thành hai đợt, TỐI ĐA 2 agent cùng lúc (`skill/soan-song-song.md` mục 5), mỗi agent đúng một file lời giao việc, rồi `b5_round.py gom <mã đề>` gộp kết quả; còn bất đồng, câu lệch đáp án hoặc CẢNH BÁO chưa quyết thì ghi lời giao việc đợt 2 (chỉ người phân xử; giải mù lệch đáp án là CHẶN A3, sửa rồi giải lại ở lượt sau), giao cùng lúc rồi gom lại. Output duy nhất là **`bao-cao-vong1.md`** gửi lại bước 4 để sửa (phiếu sửa theo câu); sau khi sửa chạy lại `chuan-bi`, **chỉ câu mới hoặc đã sửa được test lại**. Tối đa 3 lượt sửa; quá thì dừng và báo lỗi còn lại. **Mục cứng và mục mềm (2026-12-02):** mục mềm (A4, A6, A7, A9, D3, D5, E1, G9, J4...; danh sách `SOFT` trong `b5_merge_native_review.py`) chỉ ghi GHI CHÚ, không chặn; hình thức dòng "Nhiễu:" do `b5_check_nhan.py` kiểm ở tầng 1; độ dài mục tiêu của nhóm dùng chung một văn bản theo mức khó cao nhất của nhóm. **Chia việc duyệt (2026-12-02):** lượt từ 20 câu trở lên thì bản A duyệt phần Nghe (câu 1–30), bản B duyệt phần Đọc (31–70), mỗi bản quyết CẢNH BÁO của câu mình duyệt (cấp đề do bản A); lượt sửa nhỏ thì cả hai cùng đọc như trước; thêm `--khong-chia` để cả hai cùng đọc mọi câu. Người phân xử chỉ còn dùng cho mục cứng (một người nêu CHẶN hoặc CẢNH BÁO cứng, hoặc hai người bất đồng ở mục cứng); mục mềm một người nêu hoặc hai người bất đồng thì tự ghi nhận GHI CHÚ. **Một người duyệt bản ngữ kiêm chuyên gia thẩm định, không phân xử (người dùng chốt 2026-12-15; đã gỡ vai duyệt B, phân xử và đọc nội dung khỏi code và cấu hình):** lượt đầu chỉ giao hai agent: giải mù, và MỘT người duyệt bản ngữ kiêm thẩm định duyệt mọi câu (file `duyet-A.md`, kết quả `a.json`, gồm cả bảng kiểm [M] của vai đọc nội dung cũ); không có bản B, không còn vai phân xử và đọc nội dung. Lỗi người duyệt nêu được nhận thẳng; CẢNH BÁO mục cứng người duyệt cho `sửa` hoặc còn mở chưa ai quyết thì tính là CHẶN (vào phiếu sửa), mục mềm chỉ ghi nhận GHI CHÚ. Lượt sửa: chỉ duyệt lại nhóm câu đã sửa. **Chế độ gọn (mặc định từ 2026-12-15, tắt bằng `--khong-gon`):** `chuan-bi` đính sẵn bản mù vào lời giao việc giải mù, và đề (hoặc `de-trich.md` ở lượt sửa) vào lời giao việc đọc nội dung và duyệt A/B, để tác nhân khỏi đọc từng file qua nhiều lượt gọi (mỗi lượt gọi đọc lại cả ngữ cảnh). Gói duyệt KHÔNG được đính: duyệt A/B vẫn phải ghi nhận xét đọc mù trước rồi mới mở gói duyệt. Không đổi vai, nội dung kiểm hay tính độc lập. **Chi phí:** lượt sửa dùng bản trích `vong1/luot/de-trich.md` (chỉ nhóm câu cần test) thay cho cả đề; `chuan-bi` từ chối chạy khi lượt trước còn kết quả chưa `gom` (thêm `--bo-qua-chua-gom` nếu cố ý bỏ); sau khi sửa script tầng 1 phải chạy `b5_run_evals.py <mã> --lai-tang1`. **Đạt evals khi báo cáo ghi ĐẠT EVALS VÒNG 1** (mọi câu pass cả 3 tầng, hết CHẶN, mọi CẢNH BÁO có quyết định); không còn bước người dùng duyệt. Vòng 1 chỉ kiểm bản nháp; **vòng 2** (kiểm audio, ảnh, PDF và bài trên Miwiz) chạy một lần sau khi mọi thứ đã tạo xong (sau bước 10), xem `skill/evals/evals-vong2.md`. Công cụ tầng 1 gồm `b5_check_structure.py`, `b5_check_grammar.py` (cần `kiwipiepy`), `b5_check_similar.py`, `b5_check_extra.py`; TOPIK II xem `skill/evals/evals-topik2.md` | script + mô hình + người bản ngữ | công cụ và vai trò vòng 1 cho TOPIK I đã đủ dùng lại; TOPIK II và vòng 2 mới là mô tả |
| 6 | *(Không còn: pass đủ evals vòng 1 thì sang bước 7, không cần người dùng duyệt; giữ số để khỏi đánh số lại.)* | | |
| 7 | Sau khi đạt evals vòng 1: tạo audio và ảnh theo kịch bản và mô tả trong bản nháp (làm sau evals để khỏi tốn khi đề phải sửa) | script | **Audio:** `python3 skill/scripts/b7_make_audio.py <mã đề>` (mỗi lần chạy tối đa 100 s theo `--gioi-han-giay`, tệp đã có và mới hơn `de-nhap.md` được bỏ qua: gặp "CHƯA XONG" thì chạy lại đúng lệnh đó tới khi hết, hợp với giới hạn ~2 phút của công cụ; đề đầy đủ mất khoảng 5 phút ở lần tổng hợp đầu) đọc phần kịch bản tự sinh, dùng edge-tts (SunHi nữ, InJoon nam, Hyunsu dẫn đề; lời dẫn đổi số sang Hán Hàn, `TOPIK I` thành `토픽 원`), chuông và nhạc từ `b7_make_signals.py`, xuất `exams/pbt/<mã>/audio/<N-NN>.mp3` và `bao-cao-audio.md`; cần edge-tts, ffmpeg, numpy. **Ảnh chữ, bảng, giao diện (loại B, C, D):** `python3 skill/scripts/b7_make_text_images.py <mã đề>` dựng bằng PIL từ lớp chữ trong khối `[HÌNH]`, font Noto Sans CJK KR. **Tranh AI (loại A):** `IMAGE_API_KEY=... python3 skill/scripts/b7_make_scene_images.py <mã đề>` (khóa lấy từ skill `nano-banana`, không ghi vào file) dựng prompt từ khối phong cách của `media-standard.md` 2.3 và khối `[HÌNH]`, size 1536x1024 rồi cắt về 715x475 vào `exams/pbt/<mã>/images/`; **bắt buộc xem từng ảnh sau khi tạo** (AI hay vẽ sai chi tiết cần đo), tạo lại một tranh bằng `--tep`. Loại E (đồ thị): `b7_make_chart_images.py`. **File cuối đưa người dùng xem:** `python3 skill/scripts/b10_export_output.py <mã đề>` chép đề, đáp án, script Nghe, ảnh và voice vào `ouput/<mã đề>/` (`de-thi.pdf`, `dap-an.pdf`, `script-nghe.pdf`, `anh/`, `voice/`; mỗi mã đề một thư mục, chạy sau khi vòng 2 phần máy đạt). Bản gốc ảnh AI ở `images/_raw/` và audio không đưa lên git |
| 8 | Ghép đề đã đạt evals và media thành PDF đề, đáp án, script Nghe | script | `python3 skill/scripts/b8_build_pdf.py <mã đề>` ghi `exams/pbt/<mã>/pdf/de-thi.pdf`, `dap-an.pdf`, `script-nghe.pdf` (A4, Noto Sans CJK KR nhúng, đáp án và điểm kiểm với `khung.tsv`, không lọt ghi chú soạn). Mẫu bố cục nằm trong script, chưa có thư mục template riêng. **TOPIK II (2026-12-03):** `b8_build_pdf.py` đã hỗ trợ T2, HAI tệp đề như đề thật: `de-thi-nghe-viet.pdf` (kèm ô làm bài Viết) và `de-thi-doc.pdf`, mỗi tệp một đáp án (`dap-an-nghe-viet.pdf` có đáp án mẫu + ý chính Viết, `dap-an-doc.pdf`), cùng `script-nghe.pdf`, mới thử bằng đề giả, chưa thử trên đề T2 thật |
| 9 | Upload bài học lên Miwiz | **từ 2026-12-10 `pipeline.py <mã đề>` tự đẩy sau khi xuất `ouput/` (gọi `python3 skill/miwiz/api/day-de-len-miwiz.py nap <mã đề>`, làm luôn bước 9 và 10, rồi báo Telegram; xem CLAUDE.md mục 3a)** | Cấu trúc bài học (người dùng chốt, script API làm đúng như vậy): **chỉ `de-thi.pdf` là nội dung bài học**; `dap-an.pdf` và `script-nghe.pdf` nằm ở **"Tài liệu đính kèm"** của bài; tiêu đề `Đề luyện thi TOPIK I/II số N - <tiêu đề tiếng Hàn của PDF>` (sinh bằng `python3 skill/scripts/b10_lesson_title.py <mã đề>`). Quy định chi tiết: `CLAUDE.md` mục 3 và 3a; công cụ: `skill/miwiz/api/day-de-len-miwiz.py`. Audio và ảnh chỉ đưa vào thẻ, không đưa lên bài (cấu trúc đã chốt) |
| 10 | Tạo bộ thẻ của đề và gắn vào bài học | cùng lệnh `day-de-len-miwiz.py nap` ở bước 9 (API) | `python3 skill/scripts/b10_build_deck.py <mã đề>` sinh `ouput/<mã>/bo-the.json` (**hai bộ: Nghe 1–30 và Đọc 31–70**, tên `Luyện nghe/đọc TOPIK I số N - TOPIK I 듣기/읽기`; mỗi câu một thẻ; trắc nghiệm = loại 2, câu chọn tranh = loại 8; câu Nghe kèm audio; câu có hình kèm ảnh; chỉ phần đề trong câu hỏi, phương án chỉ ở ô đáp án); `day-de-len-miwiz.py nap` tạo từng bộ, gắn vào bài, kiểm từng thẻ. Chi tiết: `CLAUDE.md` mục 3 và 3a. **TOPIK II:** HAI bài (Nghe + Viết; Đọc, xem CLAUDE.md mục 3), ba bộ Nghe, Đọc, Viết (Viết là thẻ loại 1 kèm ý chính), hai bài liên kết nhau |

| 10a | **Tạo và cập nhật thumbnail Miwiz theo mẫu đã chốt (2026-12-11)** | script, sau khi bài học và bộ thẻ đã có trên Miwiz | Giữ nguyên bố cục, nền, hình minh họa và chữ Miwiz; chỉ thay TOPIK I/II, số đề, mã đề, nhãn kỹ năng. Không có tiêu đề tiếng Hàn. T1: tông xanh, một ảnh Nghe + Đọc; T2: tông vàng, hai ảnh Nghe + Viết và Đọc. Ghi/kiểm trường hiển thị `thumbnail2`. Mẫu gốc: `skill/miwiz/assets/thumbnails/miwiz-topik-approved.png`. Quy trình và lệnh: [Tạo thumbnail theo mẫu Miwiz](miwiz/cach-tao-thumbnail.md). Tự chạy trong `day-de-len-miwiz.py nap` qua `pipeline.py` và Scheduled publish; tạo ảnh trước khi tạo bài, kiểm URL và dung lượng trước receipt/thông báo hoàn tất. |

| 10b | **Thumbnail bộ thẻ theo mẫu riêng đã chốt (2026-12-11)** | Tự động trong API `nap` cùng bước 9–10 | T1 xanh: Nghe 30, Đọc 40; T2 vàng: Nghe 50, Viết 4, Đọc 50. Tên kỹ năng lớn, thẻ xếp lớp, mã đề ở chân ảnh. Gắn trường `thumbnail` cho từng bộ, GET kiểm URL/dung lượng trước receipt và link cuối. Mẫu: `skill/miwiz/assets/thumbnails/decks/`; hướng dẫn: [Thumbnail bộ thẻ](miwiz/cach-tao-thumbnail-bo-the.md). |

### Vòng lặp bước 4 và bước 5 (một lượt cho mọi vai)

1. **Bước 4 soạn** `de-nhap.md`, chạy `b4_gen_scripts.py` đến khi không lỗi.
2. **Bước 5, đợt 1:** `python3 skill/scripts/b5_round.py chuan-bi <mã đề>`, giao hai vai theo `vong1/luot/*.md` (giải mù và người duyệt bản ngữ kiêm thẩm định, độc lập nên chạy cùng lúc; mức song song và xử lý 429 ở `skill/soan-song-song.md` mục 5), rồi `python3 skill/scripts/b5_round.py gom <mã đề>`.
3. **Đợt 2 (chỉ khi cần):** giao `phan-xu.md`, rồi `gom` lại.
4. Báo cáo chưa SẴN SÀNG thì quay lại bước 4: giao vai `07-sua-loi.md` sửa đúng các câu trong phiếu, chạy lại `b4_gen_scripts.py`, rồi lặp lại từ mục 2; chỉ câu mới hoặc đã sửa được test lại, các kiểm cấp đề luôn chạy lại.
5. Tối đa 3 lượt sửa; quá thì dừng và báo lỗi còn lại cho người dùng.
6. Báo cáo ghi **ĐẠT EVALS VÒNG 1** thì sang bước 7; không cần người dùng duyệt.
Quy tắc giữ trạng thái: `exams/pbt/<mã>/vong1/` (trang-thai.json, lich-su.json, tang1.json, luot/, da-xu-ly/) do script quản lý, không sửa tay.

### Định dạng kịch bản trong bản nháp (dùng ở bước 3–4; đã chốt 2026-11-27)

Bản nháp ghi kịch bản ngay cạnh từng câu cần voice hoặc hình, để bước tạo media đọc và làm theo, không tự đoán. Quy định kỹ thuật chung (tỷ lệ, kích thước, tốc độ, phong cách) nằm ở `standard/media-standard.md`, đọc ở bước 3.

**Voice** (theo định dạng đề thật và dòng quy ước ở design-guide Nghe):

```
[VOICE | câu 7]
남자 : 여기 얼마예요?
여자 : 오천 원이에요.
```
Mỗi câu hoặc đoạn nghe dùng chung một khối, tiêu đề ghi số câu. Mỗi lượt thoại một dòng, nhãn `남자 :` hoặc `여자 :`; độc thoại chỉ một nhãn. Tín hiệu âm thanh ghi dòng riêng (`[딩동댕]`). Lượt cần chọn để trống `____` chỉ nằm ở đề in, không đưa vào kịch bản đọc.

**Quy tắc bắt buộc (người dùng chốt 2026-11-30):** trước khi tạo voice, bản nháp phải chứa **toàn bộ kịch bản đọc**, gồm cả lời dẫn (tệp mở đầu, lời mở đầu câu 1, lời dẫn từng nhóm, đọc <보기>, "N번", "다시 들으십시오", lời kết), viết đầy đủ theo từng tệp âm thanh. Bước tạo voice chỉ đọc đúng văn bản trong bản nháp, không tự thêm hay sửa lời. Lời dẫn mẫu để soạn nằm ở `standard/media-standard.md` mục 1.6a.

**Cùng nguyên tắc cho ảnh:** bản nháp phải chứa **kịch bản tạo ảnh hoàn chỉnh** cho từng hình (prompt đầy đủ gồm cảnh chung, nhân vật, chi tiết từng tranh, quy tắc phong cách và tham chiếu ở `standard/media-standard.md` mục 2, kích thước, tên tệp đầu ra), đủ để bước tạo ảnh chạy ngay mà không phải soạn thêm. **Bước 7 chỉ thực hiện đúng kịch bản trong bản nháp, không tự thêm.** (Kiểm từng ảnh sau khi tạo để bắt lỗi AI vẽ sai chi tiết vẫn bắt buộc, nhưng đó là kiểm tra kết quả, không phải duyệt lại nội dung.)
**Vị trí (người dùng chốt 2026-11-30):** kịch bản voice đầy đủ và kịch bản ảnh nằm **trong chính bản nháp tổng của đề** (`de-nhap.md`, MỘT file duy nhất soạn trực tiếp cả Nghe và Đọc; không tách file khối, người dùng chốt bỏ việc tách 2026-12-01), để evals vòng 1 kiểm cả nội dung câu hỏi lẫn kịch bản media trong cùng một file. Không tách file kịch bản riêng.

**Hình: một khung chung cho 5 loại A–E** (phân loại ở `standard/media-standard.md` mục 2.2; người dùng duyệt khung 2026-11-30). Mỗi hình một khối `[HÌNH]`; bước 7 tự ghép NO TEXT + khối phong cách (media-standard 2.3) + phần cảnh ghi ở đây + dòng cấm, nên **bản nháp không lặp lại khối phong cách**. Chữ trong hình do code ghép, AI chỉ vẽ phần không chữ.

```
[HÌNH | câu {N} | loại {A|B|C|D|E} | tệp {số câu}_{tên}.png | {rộng}x{cao} px]
Phần AI vẽ (loại A, B, D; loại C chỉ khi có nền bản đồ hoặc cảnh):
  Cảnh: <địa điểm tổng thể và đồ vật chính, nêu vị trí tương đối>
  Nhân vật: <số người, nam/nữ, tuổi gần đúng, trang phục, hành động>
  Chi tiết cần đo: <vật, số lượng, vị trí; vật được chỉ đặt sát tay nhân vật>
  Vùng để trống cho chữ: <vị trí, nếu có>
Lớp chữ (loại B, C, D, E; code ghép, ghi đúng từng ký tự):
  [1] "<nội dung>" | vị trí: <trên/giữa/dưới, trái/phải> | cỡ: <tiêu đề/thân/nhỏ> | đậm: <có/không> | gạch chân: <có/không>
  [2] ...
Cấu trúc (loại C, D, E):
  - Bảng, lịch: số hàng, số cột, nội dung từng ô
  - Giao diện (email, bài đăng, tin nhắn): thanh tiêu đề, các trường, nút
  - Đồ thị: loại, tiêu đề, đơn vị, số liệu đầy đủ từng đối tượng
Đáp án đúng: <số> (khớp cột dap_an_dung trong bảng khung)
Chiến lược nhiễu: <J? hoặc I? trong design-guide/pbt/chung.md>
```

Quy ước theo loại:

- **A (tranh chọn đáp án; TOPIK I Nghe 15–16, TOPIK II Nghe 1–2):** mỗi câu 4 khối `[HÌNH]` (tranh ①–④) dùng chung một **cảnh chung** (địa điểm tổng thể, nhân vật cùng người cùng quần áo); mỗi tranh chỉ khác chỗ trong địa điểm, hành động, đồ vật hoặc góc nhìn (chi tiết cần đo). Không có chữ. Số chi tiết phân biệt theo mức khó của câu. Đặt cảnh chung ở khối tranh ①, các khối sau ghi "Cảnh chung: như tranh ①" rồi chỉ ghi phần khác.
- **B (vật có chữ):** phần AI vẽ vật hoặc nền với mặt chữ để trống; chữ ghi ở "Lớp chữ" kèm vị trí trên vật.
- **C (hình thông tin: thực đơn, bảng giá, lịch, thời khóa biểu, bản đồ thời tiết):** thường không cần AI; ghi "Cấu trúc" và "Lớp chữ"; nếu có nền bản đồ hoặc cảnh thì ghi phần AI vẽ không chữ.
- **D (giao diện màn hình: email, bài đăng, tin nhắn):** ghi "Cấu trúc" giao diện và "Lớp chữ"; ảnh người hoặc cảnh trong bài đăng (nếu có) ghi ở phần AI vẽ, không chữ.
- **E (đồ thị, bảng số liệu; TOPIK II Nghe 3, Đọc 10, Viết 53):** không cần AI; code vẽ từ số liệu (`b7_make_chart_images.py`). Khuôn khối: `[HÌNH | câu N | loại E | tệp ten.png | WxH px]` rồi các dòng `Loại đồ thị:` (cột, đường, tròn, bảng), `Tiêu đề:`, `Đơn vị:` (tùy chọn), `Trục ngang:`, `Trục dọc:` (tùy chọn), `Chuỗi:` (tên các cột giá trị, ngăn bằng `|`; bỏ với đồ thị tròn), `Số liệu:` kèm các dòng thụt vào dạng `nhãn | giá trị 1 | giá trị 2`, và `Đáp án đúng:` khi câu có 4 đồ thị. Với 4 phương án đồ thị (TOPIK II Nghe 3) ghi đủ số liệu của cả bốn khối. Đồ thị tròn đơn vị % phải có tổng 100.
**Phần Viết TOPIK II (câu 51–54; khuôn chốt 2026-12-03):** không có phương án nên không có khối `[VOICE]` hay `Nhiễu:`; mỗi câu một khối `[VIẾT]`. Barem A–F dùng nguyên `PBT-standard.md` mục 5, không lặp vào từng câu.

```
[VIẾT | câu {51-54} | điểm {10|10|30|50}]
Câu lệnh: <nguyên văn design-guide topik2-viet.md>
Văn bản / Tài liệu / Đề: <câu 51: văn bản thực dụng có ㉠(   ) ㉡(   ), kèm khối [HÌNH] loại D;
  câu 52: đoạn chữ có ㉠ ㉡; câu 53: kèm khối [HÌNH] loại E (đồ thị, bảng, sơ đồ; số liệu đủ);
  câu 54: đoạn dẫn nêu chủ đề + ba gợi ý gạch đầu dòng>
Đáp án mẫu:
  <câu 51, 52> ㉠ <một câu chuẩn> | Chấp nhận: <biến thể 1> ; <biến thể 2>   (và ㉡ tương tự)
  <câu 53, 54> một bài văn xuôi trang trọng (-ㄴ/는다), mở, thân, kết, không gạch đầu dòng, không tiêu đề
Lỗi thường gặp: <sai ngữ cảnh / thừa nội dung / sai độ trang trọng / bỏ sót ý ...>
Ý chính (cho thẻ Miwiz):
  - <ý 1>
  - <ý 2>
```

Số ký tự tính **cả dấu cách và dấu câu**; script kiểm đáp án mẫu câu 53 trong 200–300 và câu 54 trong 600–700. "Ý chính" gạch đầu dòng chỉ dùng cho thẻ Miwiz của phần Viết, không đưa vào đáp án mẫu (đáp án mẫu vẫn là văn xuôi).

- Chữ gạch chân hoặc in đậm trong câu lệnh (ví dụ "않는" ở TOPIK I Đọc 40–42) ghi ở phần câu hỏi, không ghi ở khối hình.

## Lưu ý vận hành tối ưu (bắt buộc theo khi làm từng bước)

> **Cập nhật 2026-12-17/18:** soạn T1 và T2 theo phần với lời giao việc sinh bằng `b4_giao_viec.py` và gói đọc gộp `b4_goi_doc.py`; sửa lỗi bằng vá JSON (`b4_ap_dung_sua.py`); điều phối vòng evals bằng `b5_vong.py`. Xem `skill/soan-song-song.md` mục 2–3 và `README.md` mục "Quy trình tiết kiệm token".

Chi phí chủ yếu nằm ở **token output** (soạn nháp, sửa lỗi) và việc **gửi lại ngữ cảnh dài** ở mỗi lượt. Output đắt gấp khoảng 5 lần input. Mục tiêu: ít lượt, ngữ cảnh ngắn, ít output thừa, mà vẫn đủ mọi bước ở Phần B.

**Phải làm**

1. **Việc máy làm được thì viết script, không nhờ mô hình.** Gồm: đếm câu và điểm, tổng thời gian, phân bố đáp án ①②③④, quét từ vượt trần, kiểm mã đề trùng, ghép template. Script đặt trong `skill/scripts/`, in kết quả ngắn (đạt/lỗi kèm số câu).
2. **Chỉ đọc đúng file cần.** Tạo TOPIK I PBT thì chỉ đọc standard và design-guide của TOPIK I PBT. Không đọc loại khác, không đọc `samples/`, `textbooks/raw/`.
3. **Đặt phần cố định ở đầu prompt** (standard, design-guide) để dùng cache; phần thay đổi (khung câu, bản nháp) đặt sau.
4. **Soạn bản nháp một lượt có cấu trúc**, theo khung từng câu ở bước 2 (bước 4). Không soạn từng câu qua nhiều lượt trò chuyện.
5. **Tra từ vựng bằng script** theo từng câu với trần của câu đó. Không đưa cả kho từ vào prompt. Chỉ đưa vào prompt danh sách từ gợi ý ngắn cho nhóm câu đang soạn.
6. **Sửa theo câu, test lại theo câu.** Khi evals báo lỗi, bước 4 chỉ sửa các câu trong phiếu sửa của `bao-cao-vong1.md`, không viết lại cả đề; gọi lại evals thì chỉ câu mới hoặc đã sửa được test lại, câu đã pass không test lại.
7. **Vòng 2 chia hai tầng.** Script lọc lỗi đo được trước. Mô hình chỉ đọc các mục còn lại và trả về danh sách lỗi ngắn (số câu, lỗi, gợi ý sửa), không chép lại đề.
8. **Tạo hình và giọng nói chỉ sau khi bản nháp đạt evals vòng 1**, vì đề còn sửa thì làm sớm là uổng.
9. **Ghi kết quả trung gian ra file** (bản nháp, báo cáo evals), để lượt sau đọc đúng phần cần, không phụ thuộc ngữ cảnh hội thoại dài.

**Không làm**

- Không đọc lại giáo trình hoặc đề mẫu khi tạo đề. Chỉ Phần A mới đọc, và chỉ khi người dùng yêu cầu.
- Không dùng mô hình để đếm, cộng điểm, hay đối chiếu danh sách từ.
- Không chép lại toàn bộ đề trong phần giải thích hay báo cáo. Báo cáo chỉ nêu số câu và lỗi.
- Không lặp vòng sửa quá **3 lần**. Quá thì dừng và báo các lỗi còn lại cho người dùng.
- Không in cả bảng từ vựng, cả bản nháp, hay cả design-guide ra màn hình trong lúc làm.

**Không được đánh đổi chất lượng lấy token**

Các tiết kiệm trên chỉ áp dụng khi không làm mất bước nào của Phần B. Không bỏ tầng nào của evals vòng 1 (nhất là tầng 3 người bản ngữ), không bỏ bước kiểm từ vượt trần.

**Khi viết chi tiết từng bước:** mỗi bước phải ghi rõ (a) việc nào do script, việc nào do mô hình, (b) file đọc vào và file ghi ra, (c) đầu ra mẫu ngắn của script. Cập nhật cột "Chi tiết" trong bảng khi xong.

**Chi phí thật (đo lượt T2 0074–0078, 2026-12-15, 296,97M token, 97,5% là cache đọc lại):** chi phí tỷ lệ với **số lượt gọi × ngữ cảnh mỗi lượt**, đầu ra chỉ ~0,3% số token. Phiên chính 48% (627 lượt, ngữ cảnh ~240k), soạn 25% (35–38 lượt mỗi tác nhân), kiểm quyền tự động 9,7%, ba vai chạy model khác (giải mù, duyệt B, phân xử) khởi đầu ở ~147k ngữ cảnh so với ~37k của duyệt A và đọc nội dung. Hệ quả cho cách làm: gộp nhiều việc vào một lượt gọi, không thêm lượt kiểm lẻ, giữ phiên chính ngắn, không đọc nội dung đề hay xem ảnh trong phiên điều phối khi có thể giao tác nhân ngắn hạn. Việc còn mở và số liệu: `skill/de-xuat/ban-toi-uu-chi-phi-lo-5-de-2026-12-15.md`.

## Lưu ý khi chạy trong sandbox

- Dùng `PYTHONPATH=skill/.pylibs` (đã cài sẵn edge-tts, kiwipiepy; thiếu thì `pip install edge-tts kiwipiepy --break-system-packages`); script dùng kiwipiepy chạy KHÔNG có `-I`.
- Ghi đè `bao-cao-*.md` có thể báo `Operation not permitted`: gọi công cụ cho phép xóa tệp ở thư mục dự án rồi `rm` tệp cũ.
- Khóa tạo ảnh: `IMAGE_API_KEY` trong môi trường hoặc `skill/.image.env` (ngoại lệ người dùng cho phép, CLAUDE.md mục 5); không in ra, không đưa vào lệnh lưu lại.
- Lệnh chạy dài cần chia nhỏ hoặc dùng cơ chế tiếp tục của host. Agent evals gọi theo profile/adapter trong `agents/nen-tang.md`; Claude sinh agent riêng, Codex dùng payload `collaboration.spawn_agent`, host khác dùng gói chuyển giao khi thiếu công cụ.

## Ý đã loại và việc chưa làm của evals (ghi lại từ bản đề xuất cải tiến 2026-12-07, đã xóa 2026-12-10)

Nguyên tắc: không hạ chuẩn đúng đắn để tiết kiệm; chỉ tiết kiệm bằng máy bắt lỗi sớm, cache, bớt làm lại, rút gọn đầu vào của tác nhân.

- **Đã loại (đừng đề xuất lại):** giảm vai ở lượt sửa (chỉ máy + 1 giải mù); bỏ bản B và vai đọc nội dung ở lượt đầu (**đã đảo lại 2026-12-15 theo quyết định của người dùng: bản B, đọc nội dung và phân xử đã gỡ, xem bước 5**); kiểm mẫu thay kiểm từng thẻ trên Miwiz. Lý do: đều giảm một lớp kiểm độc lập, lỗi lọt sẽ nặng hơn phần token tiết kiệm.
- **Đã giữ, có điều kiện:** lượt sửa thu hẹp đầu vào theo nhóm đã đổi cộng nhóm dùng chung đoạn/hình/audio và câu liên quan theo kiểm máy; máy luôn chạy lại toàn đề, thấy đổi ngoài nhóm thì mở rộng phạm vi. Tóm tắt ngắn cho từng vai chỉ được bỏ ngữ cảnh lặp, bảng kiểm và mã mục giữ nguyên văn.
- **Chưa làm (đề xuất, đụng `skill/evals/` nên cần duyệt từng mục):** (1) máy liệt kê các cách sắp xếp/vị trí chèn/đáp án điền khả dĩ về cấu trúc để bắt câu có hai đáp án; (2) giải mù thêm một lượt cho nhóm dễ sai (sắp xếp 67–69, chèn 93–95, điền chỗ trống) bằng mô hình thứ hai trước khi xuất; (3) kiểm toàn vẹn đáp án trước khi xuất: `dap-an.pdf` khớp `de-nhap.md`, khớp `bo-the-*.json`, khớp Miwiz; (4) sau mỗi lượt sửa máy chạy lại J1, D7, cấu trúc cho toàn đề và so diff để chỉ câu được phép đổi mới đổi; (5) ghi mọi CẢNH BÁO "chấp nhận" và mọi mục mềm bị bỏ qua vào báo cáo cuối kèm lý do.

## Việc skill không làm

Chưa chấm bài viết của thí sinh. IBT chưa hỗ trợ (làm sau PBT, theo từng bước riêng).

## Ghi chú riêng cho TOPIK II (cập nhật 2026-12-03)

- **Số câu phẳng** trong `de-nhap.md`, `khung.tsv` và báo cáo: Nghe 1–50, Viết 51–54, Đọc 55–104 (số thật + 54); cột `so_cau_de` của khung giữ số thật; đề in (PDF) và bộ thẻ hiện số thật. `skill/scripts/t2num.py` là nơi duy nhất định nghĩa quy ước này.
- `de-nhap.md` T2 chia ba phần bằng dòng `# PHẦN NGHE`, `# PHẦN VIẾT`, `# PHẦN ĐỌC`; nhóm đơn lẻ ghi `## Nhóm 53`.
- Nhóm Nghe 37–48 có dòng `**Câu giới thiệu:** 다음은 … 입니다. 잘 듣고 물음에 답하십시오.` (b4 đọc vào kịch bản voice).
- T2 xuất hai tệp đề (Nghe + Viết, Đọc) và đẩy Miwiz thành hai bài (CLAUDE.md mục 3). Chi tiết bài học khi làm đề đầu tiên: `skill/evals/evals-topik2.md` mục 5.
- **Soạn song song (TOPIK II và đề lớn):** quy trình, lời giao việc mẫu, `b4_gop_phan.py` (gộp `parts/`) và `b5_check_chu_de.py` (trùng chủ đề) ở `skill/soan-song-song.md`. **Thêm 2026-12-07 (cải tiến tốc độ):** `b5_check_part.py` (J1 theo từng phần soạn), `b5_check_mo_ho.py` (lỗi cấu trúc câu sắp xếp/chèn, tầng 1 tự chạy cho T2; không phát hiện được hai đáp án), `pipeline.py <mã đề>` (audio, ảnh, PDF, vòng 2 phần máy, xuất `ouput/` sau khi ĐẠT EVALS VÒNG 1; không số hóa Miwiz), cache tranh AI trong `b7_make_scene_images.py`.
- **Tên bài học, bộ thẻ và giá (chốt 2026-12-12):** nguồn hiện hành: `skill/miwiz/quy-tac-tieu-de-va-gia.md`. Không có mã đề trong tiêu đề; bài giữ tiêu đề tiếng Hàn PDF, bộ thẻ dùng TOPIK I/II + kỹ năng tiếng Hàn. Đề 1–20 miễn phí, từ 21 giá 5 MiCoin/bài (**đặt giá TẠM TẮT từ 2026-12-15**: bài mới miễn phí, xem `quy-tac-tieu-de-va-gia.md`). Không dùng lại cấu trúc tên cũ.

