# Gói đọc gộp cho phần viet của PBT-T2-0089 (tạo bằng skill/scripts/b4_goi_doc.py; không sửa tay)

Đọc đủ 2 tệp doc-het-1.md, doc-het-2.md trong MỘT lượt. Dòng cuối của mỗi tệp là dòng kết thúc có chữ HẾT TỆP kèm số thứ tự tệp trên tổng số (đóng khung bằng ba dấu bằng ở hai đầu), và tệp cuối còn thêm dòng kết thúc có chữ HẾT GÓI; thiếu các dòng này là chưa đọc đủ.

## Mục lục nguồn
1. skill/agents/soan.md (593 byte, sha256 15a5c6da5c3b)
2. skill/soan-song-song.md (10735 byte, sha256 17a4b5f79fba)
3. standard/pbt/PBT-standard.md (10846 byte, sha256 f054bfb3fc05)
4. design-guide/pbt/chung.md (19425 byte, sha256 3bcdc929fdc8)
5. design-guide/pbt/topik2-viet.md (6785 byte, sha256 1a0467da2eea)
6. standard/media-standard.md (24567 byte, sha256 9754f31a0525)
7. skill/SKILL.md (mục Định dạng kịch bản) (7789 byte, sha256 56a880fa4d1d)
8. exams/pbt/PBT-T2-0089/goi/viet/khung.tsv (866 byte, sha256 1befe3b797f3)
9. exams/pbt/PBT-T2-0089/goi/viet/tu-goi-y.md (2720 byte, sha256 d82fab092583)
10. exams/pbt/PBT-T2-0089/da-dung.md (3374 byte, sha256 1a47c72aa5e1)

## Mục đã lược khỏi gói (không dành cho phần của bạn; mở tệp gốc nếu thật sự cần)
- skill/soan-song-song.md: ## 1. Chuẩn bị (người điều phối) (1780 byte): việc của người điều phối (cấp mã, gộp và kiểm toàn đề, mức song song và lỗi 429), không phải của tác nhân soạn
- skill/soan-song-song.md: ## 3. Gộp và kiểm toàn đề (3710 byte): việc của người điều phối (cấp mã, gộp và kiểm toàn đề, mức song song và lỗi 429), không phải của tác nhân soạn
- skill/soan-song-song.md: ## 5. Mức song song và lỗi 429 (người dùng chốt 2026-12-08) (1468 byte): việc của người điều phối (cấp mã, gộp và kiểm toàn đề, mức song song và lỗi 429), không phải của tác nhân soạn
- standard/pbt/PBT-standard.md: ## 7. Các điểm đã chốt theo đề xuất (665 byte): ghi chú quản lý dự án (điểm đã chốt theo đề xuất, việc còn lại), không phải quy tắc soạn
- standard/pbt/PBT-standard.md: ## 8. Việc còn lại sau khi bạn duyệt (648 byte): ghi chú quản lý dự án (điểm đã chốt theo đề xuất, việc còn lại), không phải quy tắc soạn

=== NGUỒN: skill/agents/soan.md (sha256 15a5c6da5c3b) ===
# Vai soạn

Đọc lời giao việc đúng phần trong `exams/pbt/<mã>/giao-viec/` và quy trình
`skill/soan-song-song.md`. Chỉ sửa file phần được giao. Model lấy từ profile
đã kiểm, không cố định Sonnet cho mọi ứng dụng. Tự kiểm cấu trúc từng nhóm,
từ vựng, ngữ pháp và trùng nội dung bằng công cụ dự án; không tự ghi kết quả
giải mù hoặc reviewer. Không đọc giáo trình hoặc đề thật khi chưa được yêu cầu.

Không có file lời giao việc thì báo thiếu, không tự suy đoán phạm vi.
=== HẾT NGUỒN: skill/agents/soan.md ===

=== NGUỒN: skill/soan-song-song.md (sha256 17a4b5f79fba) ===
# Soạn một đề song song bằng nhiều tác nhân (đã dùng cho PBT-T2-0001, 2026-12-03)

Dùng khi đề lớn (TOPIK II có 104 câu). Mỗi tác nhân soạn một phần ra file riêng trong `exams/pbt/<mã>/parts/`, tự kiểm, rồi gộp. Model theo vai `soan` trong profile nền tảng đã kiểm (`skill/agents/nen-tang.md`, chốt 2026-12-11): Claude ưu tiên Sonnet, Codex ưu tiên gpt-6.1-sol. Kiểm model/năng lực trước cấp mã; không bắt host khác phải có Sonnet.

## 2. Lời giao việc cho một phần (điền chỗ trong ngoặc)

**Từ 2026-12-17 lời giao việc do script sinh, không viết tay và không chép từ đề trước.** Điều phối chỉ ghi `exams/pbt/<mã>/giao-viec/topic-plan.json` (`{"nghe-a": "<chủ đề>", "nghe-b": ..., "viet": ..., "doc-a": ..., "doc-b": ...}`). Khi gọi `scheduled_runner.py agent-task ... soan --part <phần>`, `skill/scripts/b4_giao_viec.py` sinh `giao-viec/<phần>.md` từ mẫu `skill/giao-viec-mau/<phần>.md` (nhịp ghi 3–4 nhóm rồi kiểm một lần) và cắt `goi/<phần>/khung.tsv`, `goi/<phần>/tu-goi-y.md` đúng phần của tác nhân (tệp gốc không đổi). Cùng lúc `skill/scripts/b4_goi_doc.py` gộp NGUYÊN VĂN mọi tài liệu tác nhân phải đọc (quy trình soạn, chuẩn PBT, design-guide đúng phần, mục Định dạng kịch bản của SKILL.md, media-standard, khung, gợi ý từ vựng, đáp án đã dùng) thành 2–4 tệp `goi/<phần>/doc-het-k.md` để đọc trong MỘT lượt; mỗi tệp kết thúc bằng dòng HẾT TỆP k/n, tệp cuối thêm dòng HẾT GÓI (thiếu là chưa đọc đủ). `agent-task` dựng lại gói khi bất kỳ nguồn nào đổi (so mã băm trong `doc-het.manifest.json`); `python3 skill/scripts/b4_goi_doc.py <mã> <phần> --kiem` kiểm gói còn mới không. Bản đồ mục lược `skill/giao-viec-mau/ban-do-muc.json` (người dùng duyệt 2026-12-18, mức "bản an toàn") chỉ lược khỏi gói các mục KHÔNG dành cho tác nhân soạn: mục 1, 3, 5 của tệp này (việc của điều phối), mục 7, 8 của `standard/pbt/PBT-standard.md` (ghi chú quản lý) và mục 5 của tệp đó cho phần không phải `viet`; đầu gói liệt kê mục đã lược, tệp gốc vẫn nguyên; mục không có trong bản đồ luôn được giữ. Muốn lược thêm (media-standard phần giọng nói, nhóm câu của design-guide T2) phải được người dùng duyệt rồi thêm vào bản đồ và test. Lời giao việc còn nhịp cũ "sau MỖI nhóm" bị thay đúng phần đó, hoặc bị từ chối nếu thiếu `topic-plan.json`. Muốn sinh sớm hoặc xem trước: `python3 skill/scripts/b4_giao_viec.py <mã> --ke-hoach exams/pbt/<mã>/giao-viec/topic-plan.json`. Sửa quy tắc giao việc thì sửa mẫu trong `skill/giao-viec-mau/`, không sửa từng đề. **TOPIK I (bản nháp 2026-12-17, đã thử một phần, chưa dùng trong Scheduled):** hai phần `nghe` (câu 1–30) và `doc` (câu 31–70), mẫu `t1-nghe.md`/`t1-doc.md`, `topic-plan.json` có đúng hai khóa `nghe`, `doc`; mỗi phần ghi `parts/nghe.md` hoặc `parts/doc.md`, bắt đầu bằng `## Nhóm`, rồi gộp bằng `b4_gop_phan.py` (đúng tên hai file này thì có `# PHẦN NGHE/ĐỌC`). Kết quả thử và điểm yếu: `outputs/thu-nghiem-t1-nghe/ket-qua-kiem.md`. `part-check` của MỌI phần (T1 và T2) chạy thêm kiểm định dạng giống `b4_gen_scripts.py --chi-kiem` (`<보기>` có đáp án mẫu ❶, khuôn `[HÌNH | câu N | loại | tệp | WxH px]` không dùng khoảng câu, dòng `Phần AI vẽ:` cho loại A/B/D, khối `[VOICE]` của câu Nghe trong phần), để lỗi định dạng lộ lúc soạn thay vì sau khi gộp (phiên thử 0081/0082 phải sửa tay vì thiếu kiểm này); `part-check` của T1 còn chạy J1 (trùng ý với đề cũ) sau mỗi khoảng câu vừa ghi, và `--final` CHẶN khi còn cảnh báo ngữ pháp "mẫu xuất hiện đầu ở quyển 3 trở lên" hoặc đáp án đúng đã dùng ở ≥ 2 đề cùng nhóm câu, trừ khi có ngoại lệ kèm lý do (≥ 10 ký tự, tối đa 6 mỗi loại) trong `parts/<phần>-report.json`: khóa `ngoai_le_ngu_phap` `[{"cau", "mau", "ly_do"}]` và `ngoai_le_da_dung` `[{"cau", "ly_do"}]`; chủ đề lặp giữa nhóm chỉ là thông tin. Điều phối dùng `b5_vong.py truoc|sau` (gộp các lệnh của một vòng evals; trong phiên Scheduled là lệnh con runner `vong truoc|sau`; `--gop` bị từ chối khi đã có vòng evals để khỏi ghi đè bản vá). Mẫu dưới đây giữ để tham khảo.

> Bạn soạn <PHẦN, khoảng câu> của đề <mã>, ghi vào `exams/pbt/<mã>/parts/<file>.md`; không đụng file nào khác của đề (không tạo hay sửa de-nhap.md).
> Đọc: `design-guide/pbt/chung.md`, `design-guide/pbt/<topik2-nghe|topik2-doc|topik2-viet>.md` (đúng phần của bạn), `exams/pbt/<mã>/khung.tsv` (điểm, mức khó, đáp án đúng, `do_dai_muc_tieu`: PHẢI đúng), `tu-goi-y.md`, `skill/SKILL.md` mục "Định dạng kịch bản" và một đề mẫu cũ (chỉ xem cách viết).
> Định dạng: chỉ các khối `## Nhóm a–b`, không có dòng `# PHẦN`; số câu là số phẳng; mỗi câu `### câu N (2점; <mức khó>; đáp án ①)`, phương án một dòng, `Nhiễu:`.
> **Đáp án đã dùng (thêm 2026-12-10):** đọc phần nhóm câu của bạn trong `exams/pbt/<mã>/da-dung.md`; KHÔNG dùng lại đáp án đúng đã có ở cùng nhóm câu, ưu tiên mục "ÍT DÙNG NHẤT" hoặc đáp án chưa có trong danh sách. Trước khi nộp chạy `python3 skill/scripts/b1_da_dung.py kiem <mã> <tên phần>` (báo đáp án đã dùng từ 2 đề trở lên ở cùng nhóm câu; có cảnh báo thì đổi).
> Chủ đề của bạn: <...>. Tránh: <chủ đề của các phần khác>. Không tên thật, thương hiệu, chủ đề cấm.
> **Nhịp ghi và kiểm (đổi 2026-12-15 để giảm lượt gọi; mỗi lượt gọi đọc lại toàn bộ ngữ cảnh ~90k token):** đọc mọi tệp cần thiết trong một lượt (gom nhiều tệp một lần đọc, không đọc từng tệp một); soạn rồi ghi **3–4 nhóm liên tiếp mỗi lần ghi** (cùng một lần Write hoặc Edit), rồi chạy `scheduled_runner.py part-check <mã> <phần> --cau a-b` MỘT lần cho cả khoảng vừa ghi; sửa hết CHẶN của khoảng đó rồi mới ghi khoảng tiếp. Không ghi và kiểm riêng từng nhóm. Nhóm có lỗi cấu trúc thường lặp (sắp xếp, chèn, điền) thì kiểm riêng ngay khi vừa ghi. Cuối cùng vẫn `part-check ... --final`.
> Cách kiểm cũ bằng thư mục tạm (không dùng với Scheduled; còn dùng được ngoài Scheduled): kiểm sau MỖI nhóm trong thư mục tạm `/tmp/<tên>/<mã>/` (bản sao khung.tsv và de-nhap.md = dòng `# PHẦN ...` + phần của bạn): `python3 skill/scripts/b5_check_structure.py <mã> --so-de /tmp/<tên> --cau nghe:a-b|doc:a-b|viet:51-54|all`, sửa đến khi 0 lỗi; cuối cùng `b5_check_extra.py` và `b5_check_grammar.py`. Độ dài phải đếm bằng script, không ước lượng.
> **Tự kiểm trước khi nộp (thêm 2026-12-07, để giảm số lượt sửa ở evals):** (1) `python3 skill/scripts/b5_check_part.py <mã> <tên phần>` (J1: câu trùng ý với đề cũ; có cặp nghi ngờ thì viết lại câu đó, đặc biệt thông báo/quảng cáo dạng khung chữ câu 59–62 hay trùng dịch vụ với đề cũ, nên chọn loại dịch vụ chưa đề nào dùng); (2) với phần có câu sắp xếp (67–69) hoặc câu chèn (93–95): `python3 skill/scripts/b5_check_mo_ho.py <mã> --phan <tên phần>`, 0 lỗi CHẶN. Máy không phát hiện được câu có hai đáp án: tự giải lại từng câu sắp xếp/chèn như một thí sinh, thử từng phương án nhiễu xem có hợp lý không, và ghi rõ trong dòng `Nhiễu:` vì sao mỗi phương án sai. Từ 2026-12-07 `b5_check_part.py` cũng so với các đề khác ĐANG SOẠN SONG SONG (mới có `parts/`, chưa gộp), nên khi soạn cả lô, chạy lệnh này sau khi xong từng phần để không trùng ý giữa các đề cùng lô (kiểm này dùng được cho TOPIK I: tên phần tùy ý). Câu lệnh nhóm chép nguyên văn từ design-guide (câu 44 dùng "들은 내용으로 맞는 것을", các nhóm Nghe khác dùng "들은 내용과 같은 것을").
> Báo cáo cuối ngắn: nhóm đã soạn, kết quả script, chủ đề từng câu, việc chưa làm. Không chép lại nội dung đề.

## 4. Bài học

- Phân chủ đề trước; nếu không, giấc ngủ lặp ở 4 nhóm, "đồ gốm" lặp giữa Nghe và Đọc.
- Hai tác nhân sửa song song cùng một file dễ ghi đè nhau: giao theo nhóm câu khác nhau và dùng Edit nhỏ, hoặc sửa tuần tự.
- **Lỗi lặp lại ở evals (tổng hợp 2026-12-10):** thông báo/quảng cáo dạng khung chữ T2 câu 59–62 bị J1 vì cùng loại dịch vụ giữa các đề, nên phân loại dịch vụ khác nhau từ đầu; câu chèn (93–95) và sắp xếp (67–69, 57–58 T1) dễ ra hai đáp án; Viết 51–54 cần mẫu và `chon 1, mo_ho true` trong `giai.json`; đồ thị loại E cột cần dòng `Chuỗi:` trước `Số liệu:`; mẫu Viết 54 hay chép đề; nhiễu kiểu "trước–sau" vẫn khớp lời nghe; "한 시" bị nghe thành 1 giờ; trợ từ sai chính tả liền; thứ tự tệp tranh phải khớp đáp án. T1: J1 kẹt ở kho chủ đề dạng cơ bản (liên từ 55/69) gần bão hòa sau ~50 đề nên phải chọn đáp án chưa dùng ngay lúc soạn (xem `da-dung.md`). **Riêng Nghe T1 câu 1–14 và Đọc T1 câu 31–39 từ PBT-T1-0088 (người dùng duyệt 2026-12-18):** việc chọn đáp án hiếm đã làm đề khó hơn đề thật (phản hồi người học), nên đáp án lấy từ danh sách chuẩn `design-guide/pbt/topik1-nghe-dap-an.md` và được dùng lại; `da-dung.md` không liệt kê, J1 chỉ tính khi lời thoại hoặc đoạn văn gần như y hệt; khuôn kiểm bằng `b5_check_nghe_t1.py` (D10) và `b5_check_doc_t1.py` (D11). Tác nhân soạn hay mất tiêu đề `## Nhóm` (đã có kiểm trong `b4_gop_phan.py`).
- Tác nhân tự thêm quy ước khi gặp tình huống mới (ví dụ dòng `**Câu giới thiệu:**`): đọc báo cáo của từng phần trước khi gộp.

=== HẾT NGUỒN: skill/soan-song-song.md ===

=== NGUỒN: standard/pbt/PBT-standard.md (sha256 f054bfb3fc05) ===
# Bản chuẩn đề TOPIK PBT (TOPIK I và TOPIK II)

Trạng thái: **ĐÃ CHỐT (người dùng duyệt ngày 2026-11-26).** Muốn đổi phải được người dùng đồng ý. Phạm vi: đề thi trên giấy (PBT). IBT làm riêng, sau.

File này gom mọi quy tắc cấu trúc đã xác minh thành một bản chuẩn duy nhất. Khi tạo đề, chỉ cần đọc file này; không đọc lại tài liệu gốc (tài liệu gốc ở `reference-docs/official-docs-topik-pbt/`, chỉ gọi và đọc lại khi người dùng yêu cầu).

## Nhãn nguồn

| Nhãn | Nguồn | Hạng |
|---|---|---|
| **[Q218]** | Quy định vận hành TOPIK số 218 (24/9/2025), NIIED, Điều 3 và Phụ lục 1. Số 209 (22/1/2025) giống hệt ở hai mục này nhưng đã bị 218 thay | A |
| **[W24]** | Hướng dẫn viết đáp án TOPIK II, exam.topik.go.kr (PDF 6 trang) | A |
| **[NIIED]** | Trang giới thiệu TOPIK của NIIED, cập nhật 17/9/2025 | A |
| **[ĐỀ]** | Đo trực tiếp từ đề thật PBT trong `exams/pbt/TOPIK_De_thi/`, kèm số kỳ xác nhận. Kỳ có chữ sạch: 41, 47, 52, 60. Kỳ 64, 83, 91, 96 là bản scan, đã OCR nên chỉ dùng để đối chiếu thêm | A (đề chính thức) |
| **[IIG]** | Trang TOPIK của IIG Việt Nam, đơn vị được NIIED ủy quyền | B |

## 1. Cấu trúc tổng thể

| | TOPIK I | TOPIK II |
|---|---|---|
| Phần thi | Nghe, Đọc | Nghe, Viết, Đọc |
| Số câu | Nghe 30, Đọc 40 (tổng 70) | Nghe 50, Viết 4, Đọc 50 (tổng 104) |
| Thời gian | Nghe 40 phút, Đọc 60 phút (tổng 100) | Nghe 60, Viết 50, Đọc 70 (tổng 180) |
| Điểm tối đa | Nghe 100, Đọc 100 (tổng 200) | Nghe 100, Viết 100, Đọc 100 (tổng 300) |
| Đánh số câu trong đề | Nghe 1–30, Đọc 31–70 (số liên tục) | Nghe 1–50, Viết 51–54, Đọc 1–50 (Đọc đánh số lại từ 1) |
| Dạng trả lời | Trắc nghiệm 4 phương án ①②③④, một đáp án đúng | Nghe và Đọc như TOPIK I; Viết tự luận |

Nguồn: [Q218] Điều 3 khoản 2 và 3 (số câu, thời gian); [NIIED] (điểm); [ĐỀ] (cách đánh số câu, kỳ 41, 47, 52, 60). Thời gian là thời gian làm bài, chưa gồm nghỉ và thủ tục.

Hình thức tổ chức theo đề thật: TOPIK I là một đề liền Nghe rồi Đọc. TOPIK II tách thành hai tệp đề, một tệp Nghe và Viết, một tệp Đọc [ĐỀ: kỳ 41, 47, 52, 60, 83, 96].

## 2. Xếp cấp

| Bài thi | Cấp | Điểm (PBT) |
|---|---|---|
| TOPIK I | 1 | 80–139 / 200 |
| TOPIK I | 2 | 140–200 / 200 |
| TOPIK II | 3 | 120–149 / 300 |
| TOPIK II | 4 | 150–189 / 300 |
| TOPIK II | 5 | 190–229 / 300 |
| TOPIK II | 6 | 230–300 / 300 |

Dưới 80 điểm (TOPIK I) hoặc dưới 120 điểm (TOPIK II) không được xếp cấp. Nguồn: [Q218] Phụ lục 1, khớp [NIIED].

Mốc năng lực tham khảo [IIG, hạng B]: cấp 1 tương đương A1 (khoảng 800 từ vựng cơ bản), cấp 2 A2 (khoảng 1.500–2.000 từ), cấp 3 B1, cấp 4 B2, cấp 5 C1, cấp 6 C2.

## 3. Điểm từng câu

Đã đối chiếu từng câu giữa các kỳ: không có câu nào lệch điểm [ĐỀ: TOPIK I kỳ 41, 52, 60; TOPIK II kỳ 41, 52, 60].

**TOPIK I, Nghe (câu 1–30), tổng 100 điểm**

| Điểm | Số câu | Các câu |
|---|---|---|
| 4 | 10 | 1, 2, 5, 10, 13, 15, 16, 26, 28, 30 |
| 3 | 20 | 3, 4, 6, 7, 8, 9, 11, 12, 14, 17, 18, 19, 20, 21, 22, 23, 24, 25, 27, 29 |

**TOPIK I, Đọc (câu 31–70), tổng 100 điểm**

| Điểm | Số câu | Các câu |
|---|---|---|
| 3 | 20 | 37, 38, 40, 41, 42, 43, 45, 46, 47, 51, 54, 56, 57, 60, 64, 66, 67, 68, 69, 70 |
| 2 | 20 | 31, 32, 33, 34, 35, 36, 39, 44, 48, 49, 50, 52, 53, 55, 58, 59, 61, 62, 63, 65 |

**TOPIK II**

| Phần | Cách tính | Tổng |
|---|---|---|
| Nghe, 50 câu | mỗi câu 2 điểm | 100 |
| Đọc, 50 câu | mỗi câu 2 điểm | 100 |
| Viết, 4 câu | câu 51: 10, câu 52: 10, câu 53: 30, câu 54: 50 | 100 |

## 4. Bản đồ dạng câu (mô tả theo chỉ dẫn in trên đề)

Các nhóm câu dưới đây giống hệt nhau ở cả bốn kỳ có chữ sạch (41, 47, 52, 60) [ĐỀ]. Ở kỳ 83 và 96 (phần Đọc TOPIK II) cũng khớp; các chỗ lệch ở kỳ scan là lỗi nhận dạng chữ.

**TOPIK I, Nghe**

| Câu | Dạng câu |
|---|---|
| 1–4 | Nghe câu hỏi, chọn câu trả lời phù hợp (có câu ví dụ <보기>) |
| 5–6 | Nghe, chọn câu nói tiếp theo (có <보기>) |
| 7–10 | "Đây là đâu?" chọn đáp án phù hợp (có <보기>) |
| 11–14 | "Nói về điều gì?" chọn đáp án phù hợp (có <보기>) |
| 15–16 | Nghe hội thoại, chọn tranh phù hợp |
| 17–21 | Nghe, chọn nội dung giống hội thoại (có <보기>) |
| 22–24 | Nghe, chọn ý chính của người nữ |
| 25–26, 27–28, 29–30 | Ba nhóm: nghe một đoạn rồi trả lời hai câu hỏi |

**TOPIK I, Đọc**

| Câu | Dạng câu |
|---|---|
| 31–33 | Đọc, "nói về điều gì?" |
| 34–39 | Điền từ phù hợp vào chỗ trống ( ) (có <보기>) |
| 40–42 | Đọc, chọn nội dung **không** đúng |
| 43–45 | Chọn nội dung giống văn bản |
| 46–48 | Đọc, chọn ý chính |
| 49–50, 51–52, 53–54, 55–56, 59–60, 61–62, 63–64, 65–66, 67–68, 69–70 | Mười nhóm: đọc một văn bản rồi trả lời hai câu hỏi |
| 57–58 | Sắp xếp các câu theo thứ tự đúng |

**TOPIK II, Nghe**

| Câu | Dạng câu |
|---|---|
| 1–2 | Nghe, chọn tranh phù hợp |
| 3 | Nghe bản tin, chọn đồ thị hoặc bảng phù hợp (câu lệnh chung của nhóm 1–3 ghi "tranh hoặc đồ thị") |
| 4–8 | Nghe đối thoại, chọn câu nói tiếp theo |
| 9–12 | Nghe đối thoại, chọn hành động người nữ sẽ làm tiếp |
| 13–16 | Nghe, chọn nội dung giống |
| 17–20 | Nghe, chọn ý chính của người nam |
| 21–36 | Tám nhóm hai câu (21–22, 23–24, 25–26, 27–28, 29–30, 31–32, 33–34, 35–36): nghe rồi trả lời |
| 37–38 | Chương trình giáo dưỡng (교양 프로그램) |
| 39–40 | Đối thoại chuyên đề (대담) |
| 41–42 | Bài giảng (강연) |
| 43–44 | Phim tài liệu (다큐멘터리) |
| 45–46 | Bài giảng |
| 47–48 | Đối thoại chuyên đề |
| 49–50 | Bài giảng |

**TOPIK II, Đọc**

| Câu | Dạng câu |
|---|---|
| 1–2 | Điền từ phù hợp vào ( ) |
| 3–4 | Chọn từ có nghĩa gần với phần gạch chân |
| 5–8 | Bài viết nói về điều gì |
| 9–12 | Chọn nội dung giống văn bản hoặc biểu đồ |
| 13–15 | Sắp xếp các câu theo thứ tự đúng |
| 16–18 | Điền nội dung phù hợp nhất vào ( ) |
| 19–20, 21–22, 23–24 | Ba nhóm: đọc rồi trả lời hai câu hỏi |
| 25–27 | Chọn câu giải thích đúng nhất tiêu đề bài báo |
| 28–31 | Điền nội dung phù hợp vào ( ) (đoạn dài) |
| 32–34 | Chọn nội dung giống |
| 35–38 | Chọn chủ đề phù hợp nhất của bài |
| 39–41 | Chọn vị trí thích hợp để chèn câu <보기> |
| 42–43, 44–45, 46–47, 48–50 | Đọc đoạn dài rồi trả lời hai hoặc ba câu hỏi |

**TOPIK II, Viết (câu 51–54)**: xem mục 5.

## 5. Phần Viết TOPIK II [W24]

| Câu | Yêu cầu | Độ dài | Điểm |
|---|---|---|---|
| 51 | Đọc văn bản thực dụng (thư mời, thông báo, quảng cáo...), điền hai chỗ trống ㉠ ㉡, mỗi chỗ **một câu** | một câu mỗi chỗ | 10 (mỗi chỗ 5) |
| 52 | Đọc đoạn văn, điền hai chỗ trống ㉠ ㉡, mỗi chỗ **một câu** | một câu mỗi chỗ | 10 (mỗi chỗ 5) |
| 53 | Viết bài dựa trên thông tin, bảng, sơ đồ cho sẵn; không viết tiêu đề | **200–300 ký tự (자)** | 30 |
| 54 | Trình bày suy nghĩ về chủ đề cho trước; không chép lại đề | **600–700 ký tự (자)** | 50 |

Đơn vị độ dài là ký tự, không phải từ.

**Barem câu 53 và 54**

| Tiêu chí | Câu 53 | Câu 54 |
|---|---:|---:|
| Nội dung và hoàn thành nhiệm vụ | 7 | 12 |
| Cách tổ chức, triển khai bài viết | 7 | 12 |
| Sử dụng ngôn ngữ (tính nhân 2) | 16 (8×2) | 26 (13×2) |
| Tổng | 30 | 50 |

**Mức điểm A đến F cho từng tiêu chí**

| Mức | 53: nội dung | 53: triển khai | 53: ngôn ngữ | 54: nội dung | 54: triển khai | 54: ngôn ngữ |
|---|---|---|---|---|---|---|
| A | 7 | 7 | 8×2 | 11–12 | 11–12 | 12–13×2 |
| B | 6 | 6 | 7×2 | 9–10 | 9–10 | 10–11×2 |
| C | 4–5 | 4–5 | 5–6×2 | 7–8 | 7–8 | 8–9×2 |
| D | 3 | 3 | 4×2 | 5–6 | 5–6 | 6–7×2 |
| E | 2 | 2 | 3×2 | 3–4 | 3–4 | 4–5×2 |
| F | 0–1 | 0–1 | 0–2×2 | 0–2 | 0–2 | 0–3×2 |

**Quy tắc đáp án mẫu và chấm**

- Câu 51 và 52: mỗi chỗ trống chỉ một câu, không chép phần trước hoặc sau chỗ trống. Sai ngữ cảnh, thừa nội dung làm hỏng nghĩa, sai chính tả hoặc sai độ trang trọng thì bị trừ điểm.
- Câu 53 và 54: phải có mở bài, thân bài, kết bài; chuyển nội dung thì xuống đoạn; không viết gạch đầu dòng (개조식).
- Câu 53 và 54: dùng văn viết trang trọng. Đuôi câu `-ㅂ/습니다` và `-아/어요` bị trừ điểm.
- Câu 53: chỉ dựa vào tài liệu cho sẵn, không thêm ý kiến cá nhân.
- Câu 53 và 54: nên dùng từ vựng và ngữ pháp từ trung cấp trở lên.

## 6. Quy tắc chung của một đề

1. **Một đáp án đúng** trong bốn phương án ①②③④ cho mọi câu trắc nghiệm [ĐỀ: bảng đáp án kỳ 41, 52, 60 ghi đúng một đáp án mỗi câu].
2. **Đáp án đúng phân bố gần đều** cả bốn phương án. TOPIK I, 70 câu: kỳ 41 và 60 đều ra ①17 ②17 ③18 ④18; Nghe kỳ 52 ra ①8 ②7 ③8 ④7. TOPIK II, mỗi phần 50 câu: mỗi phương án từ 11 đến 14 lần [ĐỀ: TOPIK I kỳ 41, 52, 60; TOPIK II kỳ 41, 52, 60].
3. **Điểm mỗi phần đúng 100**, theo bảng điểm từng câu ở mục 3.
4. **Các nhóm đầu của TOPIK I Nghe và Đọc có câu ví dụ <보기>**, in kèm chỉ dẫn [ĐỀ: kỳ 41, 47, 52, 60].
5. **Nghe**: lời thoại là văn bản viết sẵn rồi mới thu âm [Q218 Điều 24]. Đề PBT dùng tệp âm thanh riêng. Skill này xuất đề và script lời thoại, chưa tạo âm thanh.
6. **Cấp xếp theo tổng điểm thí sinh đạt được**, không gắn nhãn cấp cho từng câu hay từng đề (xem mục 2).

=== HẾT NGUỒN: standard/pbt/PBT-standard.md ===

=== NGUỒN: design-guide/pbt/chung.md (sha256 3bcdc929fdc8) ===
# Design-guide TOPIK PBT: quy tắc chung (TOPIK I và TOPIK II)

Cấu trúc đề (số câu, điểm, thời gian) xem `standard/pbt/PBT-standard.md`. Câu lệnh theo hướng dẫn câu lệnh NIIED hiện hành. Quy tắc riêng từng nhóm câu: TOPIK I ở `topik1-nghe.md`, `topik1-doc.md`; TOPIK II ở `topik2-nghe.md`, `topik2-doc.md`, `topik2-viet.md`.

## 1. Cố định và linh hoạt

Mỗi đề soạn ra phải **đúng cấu trúc chuẩn** và mỗi đề phải **khác các đề khác**. Vì vậy chỉ cố định những thứ sau, mọi thứ còn lại linh hoạt:

**Cố định (không được đổi):**
- Cấu trúc đề theo `PBT-standard.md`: số câu, thứ tự các nhóm câu, điểm từng câu.
- **Câu lệnh chuẩn** của từng nhóm câu, giữ nguyên văn.
- Mục tiêu đo và dạng câu của từng câu (dòng "Đo (cố định)" ở các file Nghe, Đọc, Viết), kể cả loại văn bản hoặc loại nguồn của từng câu.
- Với TOPIK I và TOPIK II Nghe, Đọc: 4 phương án ①②③④, đúng một đáp án. Với TOPIK II Viết: độ dài, điểm, barem (xem `PBT-standard.md`, mục 5).
- Các điều kiện hợp lệ ở mục 7 và danh mục cấm ở mục 8.

**Linh hoạt (phải đa dạng hóa, chọn ngẫu nhiên cho mỗi đề):** chủ đề và bối cảnh, từ vựng cụ thể, nhân vật, kiểu phương án nhiễu, loại chỗ trống, hình thức câu trả lời, vị trí đáp án đúng, độ khó trong giới hạn từng dạng câu, độ dài trong giới hạn; ở phần Viết là chủ đề, loại tài liệu và dạng câu hỏi gợi ý. **Không gán các thứ này theo số câu.** Ví dụ không được quy định "câu 28 luôn đảo chủ thể" hay "câu 29 luôn là lý do của nhân vật khác".

## 2. Chủ đề và bối cảnh

- Mỗi nhóm câu rút **ngẫu nhiên** chủ đề riêng từ mục lục giáo trình; hai nhóm trong cùng một đề không dùng cùng chủ đề (trừ hai câu dùng chung một đoạn). TOPIK I rút chủ đề cấp 1–2; TOPIK II rút chủ đề cấp 3–6 và các lĩnh vực xã hội, khoa học, kinh tế, giáo dục, văn hóa, lịch sử, sức khỏe, tâm lý, môi trường.
- Cấp 1: 소개, 학교, 일상생활, 날짜와 요일, 하루 일과, 주말, 물건 사기 (1), 음식, 집, 가족, 날씨, 전화 (1), 생일, 취미, 교통 (1).
- Cấp 2: 만남, 약속, 물건 사기 (2), 병원, 편지, 교통 (2), 전화 (2), 영화, 휴일, 외모, 여행, 공공장소, 도시, 계획, 한국 생활.
- Cấp 3: 학교생활, 대인 관계, 건강, 쇼핑, 요리, 은행, 성격, 실수, 이사, 여행, 고민, 인터넷, 희망, 영화와 드라마, 예절과 규칙.
- Cấp 4: 유행, 집안일, 감정, 생활 정보, 취직, 고장, 명절, 여가 생활, 직장, 절약, 결혼, 사건과 사고, 교육제도, 생활과 환경, 옛날이야기.
- Cấp 5: 만남과 교류, 서울, 현대인의 건강, 사회와 봉사, 뉴스와 신문, 역사 속의 인물, 속담과 관용표현, 광고, 생활의 변화와 주거, 대중문화, 관광과 안내, 산업과 경제, 한국인의 사고방식, 한국인의 일생, 한국 유학.
- Cấp 6: 가족제도, 과학과 미래, 한국어와 사회, 한국문학, 한국의 문화유산, 국제사회, 현대사회와 스포츠, 정치제도, 생활과 경제, 한국의 역사, 현대의 의학, 인간과 자연, 정보와 통신, 현대사회의 문제, 취업과 직장 생활.
- Bối cảnh Nghe rút từ các nơi và tình huống đời sống: cửa hàng, nhà, trường, bệnh viện, nhà hàng, điện thoại, đường phố, công ty, ngân hàng, bưu điện, thông báo cộng đồng...
- Chủ đề và bối cảnh được phép lặp lại giữa các đề; không có ràng buộc trùng ở cấp chủ đề. Chống trùng nằm ở cấp câu hỏi và đáp án (mục 5, quy tắc 7).

## 3. Từ vựng

- **Trần từ vựng của câu là cấp đích của câu** (kho cộng dồn trong `vocab/vocab_final.tsv`). **TOPIK I: trần cấp 2** (kho cấp 1–2). **TOPIK II: trần cấp 6** (kho cấp 1–6); các nhóm đầu của mỗi phần (Nghe 1–20, Đọc 1–18) chủ yếu dùng từ cấp thấp, các nhóm sau dùng nhiều từ cấp 5–6 (giới hạn từng nhóm ở file Nghe và Đọc).
- Đo trên đề thật TOPIK II: 65% từ nội dung cấp 1–2, 23% cấp 3–4, 8% cấp 5–6, 5% ngoài kho.
- Từ rút theo chủ đề đã chọn (từ của các bài học cùng chủ đề), không dùng một bộ từ cố định cho mọi đề. Từ khóa mang đáp án không lặp lại ở quá 2 câu trong cùng một đề.
- Từ ngoài trần hoặc ngoài kho chỉ được dùng trong giới hạn "từ ngoài trần/ngoài kho tối đa" của nhóm; đó phải là từ thông dụng, không nằm ở chỗ trống hay phương án đáp án, và phải ghi vào báo cáo "từ ngoài giáo trình".
- Tên riêng hư cấu thông dụng (민수, 수미, 마이클, 김준호), số và tín hiệu âm thanh (딩동댕) không tính vào trần.

## 4. Phương án nhiễu: thư viện chiến lược

Mỗi họ dạng câu có một thư viện chiến lược. Với mỗi câu trắc nghiệm, soạn đáp án đúng trước, rồi **rút ngẫu nhiên** chiến lược cho từng phương án nhiễu từ họ tương ứng. Bản nháp ghi chiến lược đã dùng cho từng nhiễu để kiểm tra, nhưng việc gán là ngẫu nhiên, không theo số câu. Câu có hai họ (ví dụ D+C) áp dụng họ tương ứng cho từng câu hỏi trong nhóm.

**Họ A: Phản hồi hội thoại, câu nói tiếp theo** (áp dụng: TOPIK I Nghe 1–6; TOPIK II Nghe 4–8)

- A1: Lặp từ khóa của câu trước nhưng đổi vị ngữ cho sai nghĩa (hỏi "사람이 많아요?" → "아니요, 사람이 좋아요").
- A2: Sai loại thông tin (hỏi thời gian, đáp bằng nơi chốn hoặc người).
- A3: Sai chiều khẳng định/phủ định ("네," đi với nội dung phủ định).
- A4: Sai chức năng giao tiếp (đáp lời an ủi bằng lời cảm ơn; đáp lời đề nghị bằng lời chào).
- A5: Sai thì hoặc ngôi (hỏi quá khứ, đáp hiện tại).
- A6: Đúng ngữ pháp nhưng không liên quan tình huống.
- A7: Lặp lại một ý đã nói trong hội thoại thay vì nối tiếp (chỉ dùng cho TOPIK II).

**Họ B: Địa điểm, chủ đề, phạm trù, tình huống, vai** (áp dụng: TOPIK I Nghe 7–14, 27; Đọc 31–33, 52; TOPIK II Nghe 23, 29, 33, 35, 43; Đọc 5–8)

- B1: Cùng nhóm nghĩa nhưng không khớp từ khóa (đáp án là bưu điện, nhiễu là hiệu thuốc, hiệu sách, chợ).
- B2: Lấy một từ phụ trong nội dung làm phương án.
- B3: Phạm trù quá rộng hoặc quá hẹp so với nội dung.
- B4: Phạm trù của chi tiết khác trong nội dung (nói về tên nhưng chọn "gia đình").
- B5: Gần âm hoặc gần nghĩa dễ nhầm (chỉ dùng cho Nghe).
- B6: Vai hoặc hành động của nhân vật khác trong nội dung (chỉ dùng cho câu hỏi về tình huống, vai (TOPIK II)).

**Họ C: Nội dung khớp, chi tiết** (áp dụng: TOPIK I Nghe 17–21, 26, 28, 30; Đọc 43–45, 50, 54, 56, 60, 62, 64, 66, 68, 70; TOPIK II mọi câu "chọn nội dung khớp" (Nghe 13–16, 22, 24, 26, 28, 30, 34, 36, 38, 40, 42, 44, 45, 47, 49; Đọc 9–12, 22, 24, 32–34, 43, 47, 50))

- C1: Đảo chủ thể (nam ↔ nữ; người này ↔ người kia).
- C2: Chi tiết có thật nhưng gán sai nhân vật hoặc sự kiện.
- C3: Trái với nội dung (phủ định hoặc ngược lại).
- C4: Thông tin không được nhắc tới.
- C5: Đổi số liệu, thời gian, địa điểm hoặc đối tượng.
- C6: Khái quát quá mức hoặc tuyệt đối hóa ("luôn", "tất cả").
- C7: Suy diễn sai từ một chi tiết.
- C8: Đảo quan hệ nguyên nhân – kết quả hoặc thứ tự (chỉ dùng cho TOPIK II).

**Họ D: Ý chính, chủ đề** (áp dụng: TOPIK I Nghe 22–24; Đọc 46–48; TOPIK II Nghe 17–21, 25, 31, 37, 41; Đọc 20, 35–38, 45)

- D1: Chi tiết đúng nhưng không phải ý chính.
- D2: Ý của nhân vật hoặc người nói khác.
- D3: Trái với quan điểm của người nói hoặc người viết.
- D4: Quá hẹp hoặc quá rộng so với ý chính.
- D5: Dùng từ khóa của nội dung nhưng suy ra ý sai.
- D6: Ý chính của đoạn trước hoặc của một ví dụ minh họa (chỉ dùng cho TOPIK II).

**Họ E: Mục đích, lý do, ý đồ** (áp dụng: TOPIK I Nghe 25, 29; Đọc 63; TOPIK II Nghe 27, 35; Đọc 48)

- E1: Mục đích hoặc lý do cùng chủ đề nhưng khác nội dung.
- E2: Mục đích hoặc lý do của nhân vật khác.
- E3: Hệ quả hoặc kết quả thay vì mục đích, lý do.
- E4: Mục đích gần nghĩa nhưng khác loại văn bản (알려 주려고 / 안내하려고 / 확인하려고).
- E5: Ý có trong nội dung nhưng chỉ là chi tiết phụ.

**Họ F: Điền chỗ trống** (áp dụng: TOPIK I Đọc 34–39 và câu đầu của các nhóm 49–56, 61–62, 65–70; TOPIK II Đọc 1–2, 16–19, 21, 28–31, 44, 49)

- F1: Cùng từ loại, đúng ngữ pháp, sai nghĩa theo văn cảnh (듭니다 / 납니다 / 옵니다 / 잡니다).
- F2: Đúng nghĩa nhưng sai hình thức (trợ từ, vĩ tố hoặc dạng chia sai chức năng).
- F3: Sai quan hệ logic với câu trước và sau (liên từ hoặc vĩ tố nối ngược nghĩa).
- F4: Gần nghĩa nhưng khác phạm vi hoặc sắc thái.
- F5: Từ có trong đoạn nhưng không hợp vị trí.
- F6: Đối nghĩa.
- F7: Đúng một vế nhưng mâu thuẫn với phần còn lại của câu hoặc của đoạn (chỉ dùng cho chỗ trống là cụm hoặc mệnh đề).

**Họ G: Sắp xếp câu** (áp dụng: TOPIK I Đọc 57–58; TOPIK II Đọc 13–15)

- G1: Đảo một cặp câu liền kề.
- G2: Đặt câu có liên từ hoặc đại từ chỉ định ở đầu.
- G3: Đảo quan hệ nguyên nhân – kết quả.
- G4: Đảo mạch thời gian.

**Họ H: Chèn câu** (áp dụng: TOPIK I Đọc 59; TOPIK II Đọc 39–41)

- H1: Vị trí đứng trước câu có liên từ hoặc đại từ đối chiếu.
- H2: Vị trí cắt giữa cặp nguyên nhân – kết quả.
- H3: Vị trí chấp nhận được về nghĩa chung nhưng đứt tiền ngữ của đại từ.

**Họ I: Chọn nội dung KHÔNG khớp** (áp dụng: TOPIK I Đọc 40–42 (ba phương án khớp, một phương án sai))

- I1: Phương án sai đổi giờ hoặc ngày.
- I2: Phương án sai đổi địa điểm.
- I3: Phương án sai đổi giá hoặc số lượng.
- I4: Phương án sai đổi đối tượng hoặc điều kiện.
- I5: Phương án sai nêu mục không có trong văn bản.

**Họ J: Chọn tranh, đồ thị** (áp dụng: TOPIK I Nghe 15–16; TOPIK II Nghe 1–3)

- J1: Tranh sai hành động.
- J2: Tranh sai địa điểm hoặc bối cảnh.
- J3: Tranh sai đối tượng hoặc số người.
- J4: Tranh sai đồ vật.
- J5: Đồ thị hoặc bảng sai số liệu, thứ hạng hoặc xu hướng (chỉ dùng cho đồ thị).

**Họ K: Thái độ, tâm trạng, cách nói** (áp dụng: TOPIK II Nghe 32, 46, 48, 50; Đọc 23, 42, 46)

- K1: Thái độ hoặc tâm trạng trái ngược.
- K2: Cảm xúc đúng hướng nhưng sai mức độ (quá mạnh hoặc quá nhẹ).
- K3: Thái độ của nhân vật hoặc người nói khác.
- K4: Cảm xúc chung chung hợp với tình huống nhưng không khớp ngữ cảnh cụ thể.
- K5: Cách nói sai (chỉ trích ↔ giải thích ↔ so sánh ↔ đề xuất) (dùng cho câu hỏi về cách nói).

**Họ L: Tiêu đề bài báo** (áp dụng: TOPIK II Đọc 25–27)

- L1: Chỉ nêu một phần nội dung của tiêu đề.
- L2: Suy diễn vượt quá tiêu đề.
- L3: Hiểu sai từ then chốt hoặc nghĩa bóng của tiêu đề.
- L4: Đảo quan hệ hoặc chiều biến đổi (tăng ↔ giảm, nguyên nhân ↔ kết quả).

**Họ M: Từ hoặc cấu trúc gần nghĩa** (áp dụng: TOPIK II Đọc 3–4)

- M1: Gần nghĩa nhưng khác sắc thái hoặc mức độ.
- M2: Nghĩa khác của một từ đa nghĩa.
- M3: Phản nghĩa hoặc nghĩa đối lập một phần.
- M4: Cùng từ gốc nhưng khác nghĩa ngữ pháp.

**Họ N: Hành động tiếp theo, nội dung trước hoặc sau** (áp dụng: TOPIK II Nghe 9–12, 39)

- N1: Hành động đã làm xong hoặc đã được nhắc ở trước.
- N2: Hành động của người khác.
- N3: Hành động đã bị từ chối hoặc thay đổi trong hội thoại.
- N4: Hành động không liên quan đến kết luận cuối.
- N5: Nội dung đã được nói trong chính đoạn hội thoại thay vì nội dung trước hoặc sau.

## 5. Quy tắc đa dạng (kiểm được bằng script)

Các ngưỡng dưới đây là **tham số mặc định**, chỉnh được khi cần:

1. Mỗi câu có 3 nhiễu dùng **ít nhất 2 chiến lược khác nhau**.
2. Trong một đề, mỗi chiến lược chiếm tối đa 35% số nhiễu của họ (khi họ có từ 9 nhiễu trở lên). Hai câu liền kề cùng họ không dùng cùng tổ hợp chiến lược.
3. **Vị trí đáp án đúng** ngẫu nhiên, đạt phân bố ở mục 7; không gắn một kiểu nhiễu với một vị trí.
4. Độ dài và khung ngữ pháp của đáp án đúng không khác hệ thống với nhiễu; đáp án đúng không luôn là phương án dài nhất hoặc ngắn nhất.
5. **Loại chỗ trống** (liên từ, vĩ tố, cụm) chọn ngẫu nhiên; trong các nhóm điền chỗ trống của một phần Đọc có ít nhất 2 loại khác nhau và mỗi loại không quá 40% số chỗ trống. **Ngoại lệ TOPIK I từ PBT-T1-0088 (2026-12-23):** 8 chỗ ㉠ của phần Đọc theo cơ cấu đề thật 8 kỳ (cụm 4–7, vĩ tố 0–4, liên từ 0–1), xem `topik1-doc-doan.md`.
6. **Chủ đề và bối cảnh** không trùng giữa các nhóm trong đề (mục 2); được phép lặp với các đề khác. Nghe TOPIK I dùng ít nhất 6 bối cảnh khác nhau; Nghe TOPIK II dùng ít nhất 8 chủ đề khác nhau.
7. **Độ giống giữa hai đề:** tỉ lệ câu cùng ý với một câu của đề khác (cùng tình huống, cùng thông tin cần nghe hoặc đọc và cùng đáp án đúng, dù diễn đạt khác) không quá 20% so với bất kỳ đề nào trong sổ đề. Lặp chủ đề hoặc bối cảnh không tính là giống; nội dung câu hỏi và đáp án phải khác. **Ngoại lệ TOPIK I Nghe câu 1–14 và Đọc câu 31–39 (từ PBT-T1-0088, người dùng duyệt 2026-12-18):** đề thật lặp đáp án qua các kỳ (은행, 서점, 고향, 나라, 아주...), nên được dùng lại đáp án (Nghe 5–14 và Đọc 31–33 lấy từ danh sách `topik1-nghe-dap-an.md`); chỉ tính trùng khi lời thoại hoặc đoạn văn gần như y hệt.
8. **Độ khó (Nghe T1, đính chính 2026-12-24):** không chia đều 1/3 rồi xáo toàn bài. Câu 1–4 giữ cơ bản (nhãn dễ); 5–14 chỉ dễ/vừa; từ 15 nhãn dễ/vừa/khó chỉ so tương đối trong cùng nhóm dạng. Xáo trong nhóm, không ép đủ 10 câu khó toàn phần Nghe. Đây là chính sách soạn để giữ khuôn đề thật, không phải tỷ lệ độ khó thống kê do NIIED công bố. Dạng câu, từ vựng, ngữ pháp và độ dài theo guide luôn ưu tiên hơn nhãn. TOPIK II Nghe/Đọc: câu thật 1–12 dễ/vừa, 13–36 dễ/vừa/khó, 37–50 vừa/khó; chỉ xáo trong nhóm dạng (xem `topik2-phan-bo-do-kho.md`). Đọc T1 giữ quy tắc hiện hành.
9. **TOPIK II Viết:** chủ đề câu 52, tài liệu câu 53 và chủ đề câu 54 chọn ngẫu nhiên; hai đề liên tiếp không dùng cùng loại tài liệu câu 53 và cùng dạng ba câu hỏi gợi ý của câu 54.

## 6. Độ khó

- **TOPIK I:** không dùng điểm của câu làm bậc độ khó (kiểm trên 12 nhóm có điểm khác nhau: câu điểm cao không nhất quán dài hơn hay khó từ hơn câu điểm thấp).
- **TOPIK II:** mọi câu Nghe và Đọc cùng 2 điểm nên điểm không phân biệt độ khó.
- Bậc dễ, vừa, khó của một câu đặt bằng các đòn bẩy; mỗi nhóm câu ghi đòn bẩy riêng ở file Nghe, Đọc, Viết:

1. **Độ dài nội dung** trong giới hạn của nhóm (khoảng chia ngắn, vừa, dài). Nhóm có giới hạn quá hẹp (chênh dưới 10 chữ) không dùng đòn bẩy này.
2. **Mức suy luận:** chi tiết nói trực tiếp dễ hơn chi tiết phải diễn đạt lại hoặc suy ra.
3. **Độ gần của phương án nhiễu:** nhiễu khác rõ nội dung là dễ; nhiễu cùng từ khóa với đáp án, chỉ khác chủ thể hoặc điều kiện là khó.
4. **Số lượt thoại và số thông tin phải giữ** (Nghe).
5. **Cấp từ vựng và mức trừu tượng của chủ đề** (TOPIK II): tỉ lệ từ cấp 5–6 và từ chuyên môn càng cao càng khó.

## 7. Điều kiện hợp lệ của mọi câu trắc nghiệm

- 4 phương án, **đúng một đáp án**; câu lệnh giữ nguyên văn.
- Đáp án đúng phân bố gần đều ①–④. TOPIK I: Nghe 30 câu mỗi phương án 7–8 lần; Đọc 40 câu mỗi phương án đúng 10 lần. TOPIK II: mỗi phần 50 câu, mỗi phương án 11–14 lần.
- Điểm từng câu theo `PBT-standard.md`, không đổi theo độ khó của câu soạn.
- Đủ căn cứ: giải được từ đoạn văn, hội thoại hoặc hình trong chính bản nháp.
- Phương án sai phải sai **xác định được lý do**; không tạo phương án thứ hai bảo vệ được; đáp án đúng không lộ qua độ dài, lỗi ngữ pháp hay cách diễn đạt khác biệt.

## 8. Danh mục cấm nội dung

- Không dùng tên người nổi tiếng, thương hiệu, tổ chức hoặc địa danh có thật; dùng tên hư cấu thông dụng.
- Không dùng chủ đề gây tranh cãi chính trị đảng phái, tôn giáo, bạo lực, y tế nặng, nội dung người lớn. Chủ đề xã hội, kinh tế, lịch sử trung lập được dùng ở TOPIK II.
- Không đòi hỏi kiến thức chuyên môn ngoài đời sống thường ngày (TOPIK I) hoặc ngoài kiến thức phổ thông (TOPIK II).
- Không đòi hỏi kiến thức văn hóa Hàn đặc thù ngoài những gì đã học ở cấp tương ứng.
- Không tạo độ khó bằng yếu tố ngoài mục tiêu đo: từ ngoài trần, câu dài hơn giới hạn, âm thanh khó nghe, hay thiếu dữ kiện để giải.
- Không để hai phương án cùng đúng, và không để đáp án đúng phụ thuộc vào cách hiểu riêng của người giải.
=== HẾT NGUỒN: design-guide/pbt/chung.md ===

=== NGUỒN: design-guide/pbt/topik2-viet.md (sha256 1a0467da2eea) ===
# Design-guide TOPIK II PBT: Viết (câu 51–54)

**Phân bổ độ khó TOPIK II (2026-12-24):** Nghe và Đọc dùng số câu thật 1–50: câu 1–12 dễ/vừa, 13–36 dễ/vừa/khó, 37–50 vừa/khó. Chỉ xáo trong cùng nhóm dạng, không chia đều 1/3 rồi xáo toàn phần. Nhãn là mục tiêu biên soạn, không phải độ khó thống kê của NIIED; dạng câu, tỷ lệ từ và giới hạn độ dài trong guide luôn ưu tiên. Không bắt từng câu khó hơn câu đứng trước. Viết giữ khuôn 51–54, không gán nhãn ngẫu nhiên. Căn cứ và giới hạn: `topik2-phan-bo-do-kho.md`.

Cấu trúc đề (số câu, điểm, thời gian) xem `standard/pbt/PBT-standard.md`. Phần Viết là câu tự luận: thay phương án nhiễu bằng **đáp án mẫu và barem**. Quy tắc chung ở `chung.md`.

## Câu 51–52: hoàn thành câu theo văn cảnh

- **Câu lệnh chuẩn (giữ nguyên):** 다음 글의 ㉠과 ㉡에 알맞은 말을 각각 쓰시오.
- **Đo (cố định):** câu 51: hoàn thành câu theo văn cảnh của văn bản thực dụng; câu 52: hoàn thành câu theo văn cảnh của văn giải thích. Dạng câu: viết câu điền chỗ trống.
- **Điểm (cố định):** 10, 10 (mỗi chỗ trống 5 điểm). Barem, mức A–F và lỗi bị trừ điểm xem `standard/pbt/PBT-standard.md`, mục 5.
- **Bắt buộc của dạng câu:** mỗi câu có **hai chỗ trống ㉠ và ㉡**, mỗi chỗ trống điền **một câu** (không chép phần trước hay sau chỗ trống). Câu 51 là văn bản thực dụng (thư mời, thông báo, quảng cáo, thư điện tử, tin nhắn...) dạng hình; câu 52 là đoạn văn giải thích bằng chữ. Có đáp án mẫu kèm các biến thể chấp nhận được.
- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**
  - Loại văn bản thực dụng của câu 51 (thư mời, thông báo, quảng cáo, thư điện tử, nội quy...) và mục đích; chủ đề đoạn giải thích của câu 52 (tâm lý, sức khỏe, khoa học đời sống, xã hội).
  - Chức năng của hai chỗ trống: ㉠ thường điền nội dung đề nghị hoặc nguyên nhân, ㉡ thường điền câu hỏi hoặc kết luận hoặc lời khuyên; chọn ngẫu nhiên và không cố định theo kỳ.
  - Cấu trúc ngữ pháp mà đáp án mẫu cần dùng (-(으)ㄹ까 하다, -(으)ㄹ 생각이다, -(으)시겠습니까?, -(으)면 -(으)ㄹ 것이다, -는 것이 좋다...).
- **Họ phương án nhiễu:** không áp dụng (câu tự luận). Thay bằng **đáp án mẫu** (một đáp án chuẩn và ít nhất hai biến thể chấp nhận được) và danh sách lỗi thường gặp bị trừ điểm (sai ngữ cảnh, thừa nội dung, sai chính tả, sai độ trang trọng, viết quá một câu).
- **Đòn bẩy độ khó:** số quan hệ logic cần xử lý ở chỗ trống (một liên kết hay hai); chỗ trống cần cấu trúc ngữ pháp trung–cao cấp; chỗ trống đòi hỏi lập luận từ đoạn (khó) hay từ câu liền kề (dễ).

## Câu 53: viết bài từ tài liệu cho sẵn

- **Câu lệnh chuẩn (giữ nguyên):** 다음은 ~~에 대한 자료이다. 이 내용을 200~300자의 글로 쓰시오. 단, 글의 제목은 쓰지 마시오.
- **Đo (cố định):** sử dụng tài liệu cho sẵn để viết bài 200–300 ký tự; dạng câu: viết bài mô tả tài liệu.
- **Điểm (cố định):** 30. Barem: nội dung và hoàn thành nhiệm vụ 7, tổ chức triển khai 7, sử dụng ngôn ngữ 16 (8×2).
- **Bắt buộc của dạng câu:** tài liệu dạng hình (bảng khảo sát, đồ thị, sơ đồ), **đủ và nhất quán** để viết trong 200–300 ký tự; câu lệnh nêu chủ đề của tài liệu; không có phần ý kiến cá nhân. Kèm đáp án mẫu 200–300 ký tự, văn viết trang trọng (đuôi -ㄴ/는다), không gạch đầu dòng, có mở bài, thân bài, kết bài.
- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**
  - Chủ đề của tài liệu (dân số, giáo dục, giao thông, môi trường, tiêu dùng, thể thao, văn hóa...) và loại tài liệu (đồ thị cột, đường, tròn, bảng khảo sát, sơ đồ nguyên nhân – kết quả, so sánh hai nhóm).
  - Số nhóm dữ liệu, có xu hướng thay đổi theo thời gian hay chỉ so sánh nhóm; có phần nguyên nhân hoặc dự báo đi kèm hay không.
- **Họ phương án nhiễu:** không áp dụng; thay bằng đáp án mẫu và lỗi thường gặp (bỏ sót nhiệm vụ, thêm ý kiến cá nhân, chép số liệu rời rạc, sai độ trang trọng).
- **Đòn bẩy độ khó:** số nhóm dữ liệu và số quan hệ so sánh cần chọn lọc; có yêu cầu giải thích nguyên nhân từ sơ đồ hay không; mức trừu tượng của chủ đề.

## Câu 54: viết bài nghị luận

- **Câu lệnh chuẩn (giữ nguyên):** 다음을 참고하여 600~700자로 글을 쓰시오. 단, 문제를 그대로 옮겨 쓰지 마시오.
- **Đo (cố định):** viết bài nghị luận 600–700 ký tự theo chủ đề cho sẵn; dạng câu: viết bài theo chủ đề.
- **Điểm (cố định):** 50. Barem: nội dung và hoàn thành nhiệm vụ 12, tổ chức triển khai 12, sử dụng ngôn ngữ 26 (13×2).
- **Bắt buộc của dạng câu:** đề gồm **một đoạn dẫn nêu chủ đề** và **ba câu hỏi gợi ý dạng gạch đầu dòng** (ví dụ ý nghĩa hoặc ưu điểm, nguyên nhân hoặc nhược điểm, phương pháp hoặc ý kiến có căn cứ). Kèm đáp án mẫu 600–700 ký tự, văn viết trang trọng, mở bài, thân bài, kết bài, mỗi gợi ý được trả lời.
- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**
  - Chủ đề xã hội gần gũi (giao tiếp, khen ngợi, giáo dục sớm, môi trường, công nghệ, việc làm, đô thị...).
  - Dạng ba câu hỏi gợi ý: (ý nghĩa, nguyên nhân, phương pháp), (ưu điểm, nhược điểm, ý kiến), (hiện trạng, vấn đề, giải pháp); chọn ngẫu nhiên.
  - Chủ đề có tính hai mặt (ưu và nhược) hay đơn tuyến.
- **Họ phương án nhiễu:** không áp dụng; thay bằng đáp án mẫu và lỗi thường gặp (lạc đề, bỏ sót một gợi ý, chép lại đề, dùng văn nói, gạch đầu dòng).
- **Đòn bẩy độ khó:** mức trừu tượng của chủ đề; số khía cạnh phải cân nhắc; yêu cầu nêu ý kiến có căn cứ (khó hơn mô tả).
=== HẾT NGUỒN: design-guide/pbt/topik2-viet.md ===

=== HẾT TỆP 1/2 ===
