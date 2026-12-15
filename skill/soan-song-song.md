# Soạn một đề song song bằng nhiều tác nhân (đã dùng cho PBT-T2-0001, 2026-12-03)

Dùng khi đề lớn (TOPIK II có 104 câu). Mỗi tác nhân soạn một phần ra file riêng trong `exams/pbt/<mã>/parts/`, tự kiểm, rồi gộp. Model theo vai `soan` trong profile nền tảng đã kiểm (`skill/agents/nen-tang.md`, chốt 2026-12-11): Claude ưu tiên Sonnet, Codex ưu tiên gpt-6.1-sol. Kiểm model/năng lực trước cấp mã; không bắt host khác phải có Sonnet.

## 1. Chuẩn bị (người điều phối)

1. Cấp mã, dựng khung (`b1_init_exam.py --reserve`, `b2_build_frame.py ... --out exams/pbt/<mã>/khung.tsv`), `b4_vocab_hint.py`.
   **Bảng ĐÃ DÙNG (thêm 2026-12-10, chống trùng ngay từ lúc soạn):** `b1_init_exam.py --reserve` tự ghi `exams/pbt/<mã>/da-dung.md` (đáp án đúng đã dùng ở từng nhóm câu của các đề khác, kèm gợi ý đáp án ÍT dùng nhất). Làm mới bất cứ lúc nào: `python3 skill/scripts/b1_da_dung.py tao <T1|T2> --ma <mã> --ghi exams/pbt/<mã>/da-dung.md` (đề đang soạn song song cũng được tính). Dán phần nhóm câu của từng tác nhân vào lời giao việc.
2. Chia phần và **phân chủ đề trước** để không trùng. TOPIK II (số câu phẳng, xem `t2num.py`):

   | File | Câu phẳng | Nội dung |
   |---|---|---|
   | `nghe-a.md` | 1–30 | đời sống, nhà trường, công sở |
   | `nghe-b.md` | 31–50 | giáo dục, xã hội, khoa học, văn hóa |
   | `viet.md` | 51–54 | thư/thông báo, đoạn giải thích, đồ thị, nghị luận |
   | `doc-a.md` | 55–79 (Đọc 1–25) | đời sống, thông báo, tùy bút |
   | `doc-b.md` | 80–104 (Đọc 26–50) | bài báo, văn học, nghị luận |

   Mỗi tác nhân nhận danh sách chủ đề KHÔNG được dùng (của các phần còn lại). TOPIK I: chia theo nhóm câu tương tự, tên file tùy ý.

   **Giao theo đợt, tối đa 2 tác nhân con cùng lúc (người dùng chốt 2026-12-08, xem mục 5).** T2: đợt 1 `nghe-a` + `nghe-b`, đợt 2 `doc-a` + `doc-b`, đợt 3 `viet`; đợt sau chỉ giao khi đợt trước đã nộp. Việc phân chủ đề trước vẫn làm cho cả năm phần như cũ.

## 2. Lời giao việc cho một phần (điền chỗ trong ngoặc)

> Bạn soạn <PHẦN, khoảng câu> của đề <mã>, ghi vào `exams/pbt/<mã>/parts/<file>.md`; không đụng file nào khác của đề (không tạo hay sửa de-nhap.md).
> Đọc: `design-guide/pbt/chung.md`, `design-guide/pbt/<topik2-nghe|topik2-doc|topik2-viet>.md` (đúng phần của bạn), `exams/pbt/<mã>/khung.tsv` (điểm, mức khó, đáp án đúng, `do_dai_muc_tieu`: PHẢI đúng), `tu-goi-y.md`, `skill/SKILL.md` mục "Định dạng kịch bản" và một đề mẫu cũ (chỉ xem cách viết).
> Định dạng: chỉ các khối `## Nhóm a–b`, không có dòng `# PHẦN`; số câu là số phẳng; mỗi câu `### câu N (2점; <mức khó>; đáp án ①)`, phương án một dòng, `Nhiễu:`.
> **Đáp án đã dùng (thêm 2026-12-10):** đọc phần nhóm câu của bạn trong `exams/pbt/<mã>/da-dung.md`; KHÔNG dùng lại đáp án đúng đã có ở cùng nhóm câu, ưu tiên mục "ÍT DÙNG NHẤT" hoặc đáp án chưa có trong danh sách. Trước khi nộp chạy `python3 skill/scripts/b1_da_dung.py kiem <mã> <tên phần>` (báo đáp án đã dùng từ 2 đề trở lên ở cùng nhóm câu; có cảnh báo thì đổi).
> Chủ đề của bạn: <...>. Tránh: <chủ đề của các phần khác>. Không tên thật, thương hiệu, chủ đề cấm.
> **Nhịp ghi và kiểm (đổi 2026-12-15 để giảm lượt gọi; mỗi lượt gọi đọc lại toàn bộ ngữ cảnh ~90k token):** đọc mọi tệp cần thiết trong một lượt (gom nhiều tệp một lần đọc, không đọc từng tệp một); soạn rồi ghi **3–4 nhóm liên tiếp mỗi lần ghi** (cùng một lần Write hoặc Edit), rồi chạy `scheduled_runner.py part-check <mã> <phần> --cau a-b` MỘT lần cho cả khoảng vừa ghi; sửa hết CHẶN của khoảng đó rồi mới ghi khoảng tiếp. Không ghi và kiểm riêng từng nhóm. Nhóm có lỗi cấu trúc thường lặp (sắp xếp, chèn, điền) thì kiểm riêng ngay khi vừa ghi. Cuối cùng vẫn `part-check ... --final`.
> Cách kiểm cũ bằng thư mục tạm (không dùng với Scheduled; còn dùng được ngoài Scheduled): kiểm sau MỖI nhóm trong thư mục tạm `/tmp/<tên>/<mã>/` (bản sao khung.tsv và de-nhap.md = dòng `# PHẦN ...` + phần của bạn): `python3 skill/scripts/b5_check_structure.py <mã> --so-de /tmp/<tên> --cau nghe:a-b|doc:a-b|viet:51-54|all`, sửa đến khi 0 lỗi; cuối cùng `b5_check_extra.py` và `b5_check_grammar.py`. Độ dài phải đếm bằng script, không ước lượng.
> **Tự kiểm trước khi nộp (thêm 2026-12-07, để giảm số lượt sửa ở evals):** (1) `python3 skill/scripts/b5_check_part.py <mã> <tên phần>` (J1: câu trùng ý với đề cũ; có cặp nghi ngờ thì viết lại câu đó, đặc biệt thông báo/quảng cáo dạng khung chữ câu 59–62 hay trùng dịch vụ với đề cũ, nên chọn loại dịch vụ chưa đề nào dùng); (2) với phần có câu sắp xếp (67–69) hoặc câu chèn (93–95): `python3 skill/scripts/b5_check_mo_ho.py <mã> --phan <tên phần>`, 0 lỗi CHẶN. Máy không phát hiện được câu có hai đáp án: tự giải lại từng câu sắp xếp/chèn như một thí sinh, thử từng phương án nhiễu xem có hợp lý không, và ghi rõ trong dòng `Nhiễu:` vì sao mỗi phương án sai. Từ 2026-12-07 `b5_check_part.py` cũng so với các đề khác ĐANG SOẠN SONG SONG (mới có `parts/`, chưa gộp), nên khi soạn cả lô, chạy lệnh này sau khi xong từng phần để không trùng ý giữa các đề cùng lô (kiểm này dùng được cho TOPIK I: tên phần tùy ý). Câu lệnh nhóm chép nguyên văn từ design-guide (câu 44 dùng "들은 내용으로 맞는 것을", các nhóm Nghe khác dùng "들은 내용과 같은 것을").
> Báo cáo cuối ngắn: nhóm đã soạn, kết quả script, chủ đề từng câu, việc chưa làm. Không chép lại nội dung đề.

## 3. Gộp và kiểm toàn đề

1. `python3 skill/scripts/b4_gop_phan.py <mã>` ghi `de-nhap.gop.md` (báo trùng số câu, số câu ngoài khoảng phần; nối nhóm bị chia đôi giữa hai file, ví dụ `## Nhóm 79–81` rồi `## Nhóm 80–81`). Kiểm kỹ rồi `--ghi-de` để ghi thẳng `de-nhap.md`.
2. `python3 skill/scripts/b4_gen_scripts.py <mã>` (kịch bản voice, ước lượng audio), `b5_check_structure.py <mã> --cau all`, `b5_check_extra.py`, `b5_check_grammar.py`.
3. `python3 skill/scripts/b5_check_chu_de.py <mã>`: kiểm trùng chủ đề giữa các nhóm (hai nhóm dùng chung từ 3 danh từ đặc trưng, hoặc một danh từ ở từ 5 nhóm).
4. Sang evals vòng 1 (`b5_round.py`). `gom` tự dựng `vong1/luot/sua-loi.md` khi đã có lỗi CHẶN mà đợt 2 chỉ còn phân xử.

5. Từ 2026-12-07 tầng 1 của evals (`b5_run_evals.py`) tự chạy `b5_check_mo_ho.py` cho đề T2 (lỗi cấu trúc câu sắp xếp/chèn thành CHẶN). Sau khi đề ĐẠT EVALS VÒNG 1, `python3 skill/scripts/pipeline.py <mã>` chạy liền audio, ảnh, PDF, kiểm vòng 2 phần máy và xuất `ouput/` (ghi trạng thái từng bước, chạy lại thì tiếp tục; không số hóa Miwiz). **Làm media sớm (2026-12-07):** ngay sau `b4_gen_scripts.py`, trong lúc evals đang chạy, có thể chạy `python3 skill/scripts/pipeline.py <mã> --som` (audio, hình chữ, đồ thị; không tốn tiền API). Sau lượt evals đầu có thể thêm `--som-tranh` (tranh chỉ cho câu đã qua cả ba tầng). Khi đề ĐẠT thì chạy `pipeline.py <mã>` như thường: bước nào đề đã đổi sẽ tự chạy lại (cache), PDF luôn dựng sau cùng. `pipeline.py` lưu hash `de-nhap.md` + `khung.tsv` cho từng bước nên không bao giờ bỏ qua bước khi đề đã đổi. `b7_make_scene_images.py` có cache theo hash (`images/_hash.json`): chạy lại bỏ qua tranh không đổi, `--tep`/`--cau` vẫn ép tạo lại, `--lam-lai` tạo lại tất cả.

6. **Đo thời gian (2026-12-08):** `b5_round.py` tự ghi `evals-chuan-bi` và `evals-gom` vào `exams/pbt/<mã>/thoi-gian-giai-doan.log`. Điều phối ghi thêm mốc soạn và sửa: `python3 skill/scripts/ghi_gio.py <mã> soan-bat-dau|soan-xong|sua-bat-dau|sua-xong`; xem tóm tắt: `ghi_gio.py <mã> --tom-tat`. Dùng để so số lượt sửa và thời gian giữa các đề bằng số thật.

## 4. Bài học

- Phân chủ đề trước; nếu không, giấc ngủ lặp ở 4 nhóm, "đồ gốm" lặp giữa Nghe và Đọc.
- Hai tác nhân sửa song song cùng một file dễ ghi đè nhau: giao theo nhóm câu khác nhau và dùng Edit nhỏ, hoặc sửa tuần tự.
- **Lỗi lặp lại ở evals (tổng hợp 2026-12-10):** thông báo/quảng cáo dạng khung chữ T2 câu 59–62 bị J1 vì cùng loại dịch vụ giữa các đề, nên phân loại dịch vụ khác nhau từ đầu; câu chèn (93–95) và sắp xếp (67–69, 57–58 T1) dễ ra hai đáp án; Viết 51–54 cần mẫu và `chon 1, mo_ho true` trong `giai.json`; đồ thị loại E cột cần dòng `Chuỗi:` trước `Số liệu:`; mẫu Viết 54 hay chép đề; nhiễu kiểu "trước–sau" vẫn khớp lời nghe; "한 시" bị nghe thành 1 giờ; trợ từ sai chính tả liền; thứ tự tệp tranh phải khớp đáp án. T1: J1 kẹt ở câu phạm trù 11–14, 31–33, kho chủ đề dạng cơ bản (địa điểm 7–10, phạm trù 11–14, điền 34–39, liên từ 55/69) gần bão hòa sau ~50 đề nên phải chọn đáp án chưa dùng ngay lúc soạn (xem `da-dung.md`). Tác nhân soạn hay mất tiêu đề `## Nhóm` (đã có kiểm trong `b4_gop_phan.py`).
- Tác nhân tự thêm quy ước khi gặp tình huống mới (ví dụ dòng `**Câu giới thiệu:**`): đọc báo cáo của từng phần trước khi gộp.

## 5. Mức song song và lỗi 429 (người dùng chốt 2026-12-08)

Lý do: ngày 2026-12-08 hai phiên tự động gửi khoảng 20 yêu cầu mỗi phút, bằng đúng hạn mức của tài khoản (nhóm dev-anthropic có hạn mức chung 30), và bị từ chối 341 yêu cầu bằng 429 trong 20 phút. Chia đợt chỉ đổi thời điểm chạy, không đổi nội dung việc, số vai evals hay các script kiểm.

- **Tổng cộng tối đa 2 tác nhân con cùng lúc trên cả máy**, không phải 2 cho mỗi phiên. Chỉ MỘT phiên tạo đề chạy tại một thời điểm: không chạy tay trong lúc tác vụ 06:01 đang chạy, kiểm bằng `list_sessions` trước khi bắt đầu. Làm T1 và T2 của cùng một ngày thì làm lần lượt, không song song.
- Gặp lỗi 429 (hoặc "requests-per-minute limit exceeded"): chờ 60 giây rồi chạy lại ĐÚNG lệnh đó, tối đa 3 lần. Không giao lại việc đó cho tác nhân khác (dễ trùng việc hoặc ghi đè file). Quá 3 lần thì dừng và ghi vào báo cáo.
- Sau mỗi đề, báo số lỗi 429 gặp phải (xem ở trang quản trị sub2api hoặc log). 0 lỗi thì đề sau có thể thử nâng lên 3 tác nhân; có lỗi thì giữ 2. Nâng mức thì ghi lại ở đây kèm ngày.
- Trạng thái hiện tại: mức 2, chưa chạy thử trên đề thật, chưa đo thời gian chênh so với song song 5 phần.
