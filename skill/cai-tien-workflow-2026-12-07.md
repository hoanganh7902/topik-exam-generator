# Tổng hợp cải tiến workflow TOPIK (đề xuất, chờ duyệt)

Ngày lập: 2026-12-07. Nguồn: nhật ký hai phiên "10 đề típik 2" (T2 0012–0021) và "Topik 1 đề tài 10" (T1 0017–0026), CLAUDE.md, ghi chú cải tiến tốc độ đợt 1.

**Tiến độ thực hiện (cập nhật cuối 2026-12-07):**
- ĐÃ LÀM: A1–A5 (một phần, cho T1), A8: `skill/miwiz/miwiz-guard.sh` (trạng thái từng đề, khóa từng đề, dọn `MIWIZ_USER/PASS` giả, CLI show/adopt/clear/unlock) nối vào `day-t1-len-miwiz.sh` và `day-lo-t1-len-miwiz.sh`; test `tests/test_guard.py` (133 test của bộ chạy đạt). Quy tắc B1–B5 đã ghi vào `CLAUDE.md`.
- ĐÃ KIỂM: `chuan-bi` đã chỉ giao câu mới/đã sửa cùng cả nhóm (bản trích `de-trich.md`) và luôn chạy tầng 1 trên cả đề; `b5_check_mo_ho.py` và `b5_check_part.py` chạy được trên đề T2 thật (số câu phẳng 1–104; 0012: 0 lỗi chắc chắn, 0 cặp J1). Chưa kiểm sâu `pipeline.py` cho T2.
- ĐÃ LÀM thêm (đợt 1 giảm thời gian, 138 test đạt): (1) `day-lo-t1-len-miwiz.sh` chạy bộ Nghe và bộ Đọc của mỗi đề CÙNG LÚC (`SONG_SONG_BO_THE=0` để lần lượt), ghi giờ từng phase ở `automation/outputs/<mã>-thoi-gian.log`; khóa theo (đề, phase), trạng thái mỗi khóa một tệp nên chạy song song không ghi đè nhau; (2) `b5_check_part.py` so thêm với các đề khác đang soạn song song (mới có `parts/`), ghi chú ở `soan-song-song.md`; (3) `pipeline.py` vốn đã ghi số giây từng bước. Chưa chạy thật trên Miwiz.
- ĐÃ LÀM (đợt 2 và 3c, 2026-12-08, 144+ test đạt): `pipeline.py` lưu hash `de-nhap.md`+`khung.tsv` cho từng bước (đề đổi thì chạy lại bước, trạng thái cũ không hash cũng chạy lại), thêm `--som` (audio, hình chữ, đồ thị khi evals còn chạy, không cần ĐẠT) và `--som-tranh` (tranh chỉ cho câu đã qua cả ba tầng; danh sách rỗng thì bỏ tranh, không tạo cả đề); trạng thái chạy sớm ghi khóa riêng `som-<bước>` nên không bị tính là bước chính thức xong. Phase `the` trong `day-t1-len-miwiz.sh` và `day-lo-t1-len-miwiz.sh`: kiểm TỪNG thẻ (đoạn 20, hai bộ cùng lúc, ghi nhớ đoạn đã đạt, lỗi CHẶN thì dừng). Chưa chạy thật trên Miwiz; test dùng Playwright giả. Audio vốn đã cache theo từng dòng đọc và tự tạo lại khi `de-nhap.md` mới hơn tệp mp3; tranh cache theo hash prompt, nên không cần sửa thêm.
- ĐÃ LÀM (2026-12-08): script T2 mới `day-lo-t2-len-miwiz.sh` + `day-t2-phase.sh` có chống trùng, ba bộ thẻ và hai bài chạy song song, tệp đính kèm từng tệp một, liên kết tự chuyển chủ đề, kiểm từng thẻ, U1; `miwiz-guard.sh adopt-t2`; đã xóa `day-t2-len-miwiz.sh`, `dot2-bo-the-len-miwiz.sh`, `hoan-chinh-dot2.sh`. Test bằng Playwright giả, chưa chạy thật trên Miwiz.
- ĐÃ ÁP (2026-12-08, theo yêu cầu người dùng): diff bỏ giải mù 2 `skill/de-xuat/bo-giai-mu-2.diff`; 155 test đạt; bản cũ của 11 file ở `skill/de-xuat/ban-cu-truoc-khi-bo-giai-mu-2/` (đã xóa 2026-12-08 cùng diff và ba script T2 cũ `dot2-*.sh`; các tên này chỉ còn trong mô tả lịch sử bên dưới).
- CHƯA LÀM: bỏ giải mù 2 (đụng `b5_merge_tang2.py`, `b5_round.py gom`, `test_scripts.py`, `skill/evals/` — chờ duyệt bản diff), script T2 (`dot2-*`, `day-t2-*`) chưa nối guard vì phiên "10 đề típik 2" đang chạy, kiểm từng thẻ nhanh (A9), script xóa tệp đính kèm (A6), C12–C16, rà `evals-topik2.md`, dọn Miwiz.

**Trạng thái gốc khi lập bản này:** CHƯA sửa file nào trong danh sách dưới đây. Theo CLAUDE.md, file chuẩn (`skill/evals/`, `standard/`, `design-guide/`) chỉ sửa sau khi người dùng đồng ý; hai phiên kia có thể còn đang chạy cùng thư mục nên không sửa script họ gọi.

**Mục tiêu:** tạo đề nhanh hơn, ít token hơn, không còn bài/thẻ trùng trên Miwiz.

**NGUYÊN TẮC BẤT BIẾN (người dùng chốt 2026-12-07): không hạ chuẩn đúng đắn.** Tiết kiệm chỉ được lấy từ: (1) bắt lỗi sớm bằng máy, (2) bỏ làm lại và bỏ trùng lặp, (3) cache, (4) rút gọn lời giao việc và đầu vào của agent. KHÔNG được lấy từ việc bỏ hay giảm một lớp kiểm độc lập, bỏ kiểm thẻ, hay chấp nhận rủi ro lọt lỗi. Mục nào ở dưới mà làm giảm độ kiểm thì đã bị loại (đánh dấu LOẠI) hoặc đổi thành bản giữ nguyên độ kiểm. Mức tiết kiệm sau khi áp nguyên tắc này sẽ nhỏ hơn bản đầu; đó là chấp nhận được.

Mỗi mục ghi: vấn đề → việc cần sửa/bỏ → file → mức ưu tiên (P1 làm trước) → ai duyệt.

---

## A. Số hóa lên Miwiz (không tốn token khi chạy, chặn loại lỗi tốn công nhất)

| # | Vấn đề đã gặp | Việc cần làm | File | Ưu tiên |
|---|---|---|---|---|
| A1 | Chạy lại script là tạo bài/bộ thẻ trùng (T1 0017, 0021, 0023, 0025) | Mỗi đề có file trạng thái `miwiz-state/<mã>.json` (id bài, id bộ Nghe/Đọc/Viết, phase đã xong, số thẻ). Script đọc trước khi làm; có rồi thì bỏ qua | `day-lo-t1-len-miwiz.sh`, `day-t1-len-miwiz.sh`, `dot2-bo-the-len-miwiz.sh`, `day-t2-len-miwiz.sh` | P1 |
| A2 | Chạy tiếp bộ thẻ bị ngắt giữa chừng sinh thẻ trùng, lệch thứ tự (T2 0012, 0013 Đọc: 12 thẻ sai mỗi bộ) | Quy tắc cứng: bộ thẻ chưa đủ số thẻ thì XÓA và tạo lại, không bao giờ tiếp tục. Script tự làm; chỉ xóa mục có tiền tố mã đề | như A1 + `delete-test-items.spec.ts` | P1 |
| A3 | Hai phiên cùng đẩy Miwiz không biết nhau | Lock file (`miwiz-state/.lock`) khi đang chạy; phiên thứ hai thấy lock thì dừng và báo | như A1 | P1 |
| A4 | Không biết trước trên Miwiz đã có gì | Thêm lệnh chỉ đọc "liệt kê hiện trạng PBT-xxxx" (bài, bộ thẻ, số thẻ, chế độ hiển thị), chạy bắt buộc trước mọi lần số hóa | spec Playwright mới trong `skill/miwiz/automation/` | P1 |
| A5 | Tải hai tệp đính kèm cùng lúc làm Miwiz lưu nhầm nội dung (T2 0012, 0018, 0021) | Tải từng tệp một; sau mỗi tệp so dung lượng, sai thì xóa và tải lại | spec thêm tệp trong `automation/` | P1 |
| A6 | Chưa có script xóa tệp đính kèm | Viết script xóa tệp theo tên, chỉ trong bài của đề đang làm | `automation/` | P2 |
| A7 | Script đưa người dùng chạy mà chưa chạy thử (T1: 9/9 đề lỗi vì thiếu `pdftotext`; `dot2-bo-the-len-miwiz.sh` mới chỉ kiểm cú pháp) | Quy tắc: chỉ đưa script đã chạy thử ít nhất 1 đề (sandbox hoặc `--dry-run`); không phụ thuộc công cụ hệ thống chưa chắc có (kiểm khi khởi động, báo rõ cách cài) | mọi script `day-*`, `dot2-*` | P1 |
| A8 | Lệnh hướng dẫn có `#` và `...` thật, zsh hiểu sai; biến `MIWIZ_USER=...` giả giữ lại làm đăng nhập sai | Lệnh đưa cho người dùng: không chú thích, không chỗ điền. Script tự `unset MIWIZ_USER MIWIZ_PASS` khi có `DOTENV_CONFIG_PATH` | đầu mỗi script `.sh` | P1 |
| A9 | ~~Kiểm mẫu thay kiểm từng thẻ~~ **LOẠI** (hạ độ kiểm). Thay bằng: GIỮ kiểm từng thẻ, nhưng làm nhanh và bớt treo | Kiểm từng thẻ chạy bằng script (không agent, không token), chia đoạn ≤ 20–25 thẻ, tiếp tục từ thẻ đã kiểm khi treo, chạy trên máy người dùng thay vì sandbox. Thêm đối chiếu số thẻ, thứ tự, đáp án với `bo-the-*.json` trước khi kiểm UI | `deck-exam-verify.spec.ts` | P2 |
| A10 | Chạy 3 đề song song trên máy người dùng chưa kiểm chứng | Chạy thử 1 đề, đo thời gian từng phase (ghi vào log), rồi mới nhân lên 2–3 đề | script lô | P2 |
| A11 | Dò API nội bộ Miwiz bị ngắt giữa chừng | Quyết định riêng: hỏi Miwiz có API chính thức không; nếu không, dò request chỉ đọc. Nếu dùng được, mỗi thẻ từ vài chục giây còn dưới 1 giây. Rủi ro: API không công bố có thể đổi | — | P3 (cần người dùng quyết) |

**Dọn tồn đọng (trước khi chạy thêm):** T1 0017, 0021, 0023, 0025 bài trùng; bộ Nghe 0017 (deck 29607) có thể thẻ trùng; 0018, 0019 bộ dở 3 thẻ; 0022 chưa số hóa; 0025 cần gắn hai bộ thẻ. T2: tệp đính kèm sai ở 0012, 0021 (`dap-an-nghe-viet.pdf`), 0018 (`script-nghe.pdf`); đợt 2 (0017–0021) chưa có bộ thẻ.

## B. Quy tắc làm việc giữa các phiên

| # | Việc | Nơi ghi |
|---|---|---|
| B1 | Một thời điểm chỉ một phiên được thao tác Miwiz (kết hợp lock A3) | `CLAUDE.md` mục 1 hoặc 3 |
| B2 | Số hóa chạy bằng script từng đề, không giao cho agent; agent chỉ đọc log khi lỗi (agent không nhanh hơn script, chỉ tốn token và dễ treo) | `CLAUDE.md` mục 2 giai đoạn 5 |
| B3 | Không ngắt lệnh số hóa giữa chừng; muốn dừng thì đóng cửa sổ Terminal rồi chạy lệnh kiểm tiến trình, sau đó mới chạy lại | `skill/miwiz/` README |
| B4 | Không đưa ước lượng thời gian nếu chưa đo; báo "chưa đo" và đo lần đầu | `CLAUDE.md` mục 1 |
| B5 | Phiên mở đầu phải kiểm `list_sessions`; có phiên khác đang chạy cùng thư mục thì không sửa script họ gọi | `CLAUDE.md` mục 1 |

## C. Giảm evals (đụng `skill/evals/`, cần người dùng duyệt từng mục)

Cơ sở: phần lớn lượt sửa đến từ J1 (trùng ý giữa các đề), câu sắp xếp/chèn ra hai đáp án, và lỗi định dạng lặp lại. Hai lỗi đầu bắt được bằng máy ở giai đoạn soạn.

### C-1. Chuyển sang máy (rẻ nhất, không giảm chất lượng)

| # | Việc | File | Ghi chú |
|---|---|---|---|
| C1 | Agent soạn từng phần chạy `b5_check_part.py` (J1) và `b5_check_mo_ho.py --phan` TRƯỚC khi nộp | `skill/soan-song-song.md` | Kết quả tìm kiếm cho thấy `soan-song-song.md` và `b5_run_evals.py` đã nhắc tới hai script này; cần kiểm đã nối đủ chưa (có thể phiên khác đã làm một phần của "đợt 2") |
| C2 | Tạo file "đã dùng" chung: chủ đề, đáp án câu 1–14, dịch vụ trong thông báo/quảng cáo câu 59–62; cập nhật sau mỗi đề; tác nhân soạn đối chiếu bằng script thay vì tự grep | script mới + `soan-song-song.md` | Nguyên nhân đề 0022 câu 7 sửa tới lần 5 (grep chỉ dòng phương án nên bỏ sót đề 0011) |
| C3 | Checklist lỗi lặp trong lời giao việc soạn: J1 ở thông báo/quảng cáo, câu sắp xếp (67–69) và chèn (93–95) dễ hai đáp án, khối đồ thị thiếu `Chuỗi:`, chính tả trợ từ (như "소리을") | `soan-song-song.md` | |
| C4 | `b4` và `chuan-bi` chặn khi ước lượng audio thiếu quá 3 phút (chỉ áp T2; T1 không có chuẩn) | `b4_gen_scripts.py`, `b5_round.py` | từ ghi chú đợt 2 |
| C5 | `b7_make_scene_images.py` bản có cache theo hash và tự chờ khi 429: copy từ `skill/dot2/` vào `skill/scripts/` (cần kiểm xem đã copy chưa) | `skill/scripts/` | giảm tạo lại tranh |
| C6 | Chạy tối đa 2–3 đề cùng lúc khi tạo tranh để tránh 429 | `pipeline.py`, hướng dẫn | |

### C-2. Evals: KHÔNG giảm vai, KHÔNG giảm độ phủ (đã sửa theo nguyên tắc bất biến)

Bản đầu đề xuất giảm vai ở lượt sửa và lượt đầu. Đã LOẠI vì làm giảm độ kiểm.

| # | Đề xuất cũ | Quyết định | Thay bằng |
|---|---|---|---|
| C7 | Lượt sửa chỉ chạy máy + 1 giải mù | **LOẠI** | Giữ đủ vai cho lượt sửa. Tiết kiệm bằng cách thu hẹp ĐẦU VÀO (C8) chứ không bớt người kiểm: mỗi vai vẫn kiểm đúng nhóm câu đã đổi cộng nhóm kề/dùng chung đoạn và câu có thể lộ đáp án chéo (D7) |
| C8 | Tầng 3 chỉ đọc nhóm câu đã đổi | **GIỮ nhưng thêm điều kiện an toàn** | Nhóm đổi + toàn bộ nhóm dùng chung đoạn/hình/audio + câu liên quan theo kiểm máy (J1, D7). Máy luôn chạy lại toàn đề. Nếu máy phát hiện thay đổi ngoài nhóm thì mở rộng phạm vi tự động |
| C9 | Bỏ bản B và vai đọc nội dung ở lượt đầu | **LOẠI** | Giữ đủ bốn vai ở lượt đầu mọi đề. Lượt sau chỉ giữ độ phủ như C8 |
| C10 | Tóm tắt ngắn cho từng vai | **GIỮ** (không giảm kiểm) | Chỉ rút gọn phần ngữ cảnh lặp lại; mọi bảng kiểm, mã mục, tiêu chí của vai giữ nguyên nguyên văn. So sánh bản tóm tắt với bản gốc trước khi dùng |
| C11 | Phân xử mục mềm | Giữ nguyên | — |

**Lớp kiểm MỚI, tăng đúng đắn (đề xuất thêm, không tốn token agent):**

| # | Việc | Lý do |
|---|---|---|
| C12 | Máy thử "giải đề": với câu sắp xếp, chèn câu, điền chỗ trống, máy liệt kê các phương án sắp xếp/vị trí khả dĩ về cấu trúc (liên từ, đại từ chỉ định, trợ từ) và báo khi có hơn một phương án hợp lệ. Chỉ báo cảnh báo để người giải mù xem kỹ, không thay giải mù | `b5_check_mo_ho.py` hiện KHÔNG phát hiện hai đáp án; đây là lỗi lọt nhiều nhất |
| C13 | Giải mù thêm một lượt cho nhóm câu dễ sai (sắp xếp 67–69, chèn 93–95, điền chỗ trống) bằng mô hình thứ hai ở lượt cuối trước khi xuất | Hai người độc lập cho nhóm rủi ro cao; đề 0011 câu 94 qua 3 lượt vẫn lỗi |
| C14 | Kiểm toàn vẹn trước khi xuất: đáp án trong `dap-an.pdf` khớp `de-nhap.md`, khớp `bo-the-*.json`, khớp bộ thẻ trên Miwiz (từ A9) | Đáp án sai ở một nơi là lỗi đúng-đắn nặng nhất đối với người học |
| C15 | Sau mỗi lượt sửa, máy chạy lại J1, D7, cấu trúc cho toàn đề (không chỉ nhóm đổi) và so diff: chỉ các câu được phép đổi mới được đổi | Ngăn lượt sửa gây lỗi mới ở chỗ không ai xem lại |
| C16 | Ghi nhận mọi CẢNH BÁO "chấp nhận" vào báo cáo cuối kèm lý do; mọi mục mềm bị bỏ qua phải liệt kê | Người dùng thấy cái gì chưa được sửa, không bị ẩn |

**Giữ nguyên toàn bộ:** giải mù, đọc nội dung, duyệt bản ngữ A và B (chia Nghe/Đọc như hiện tại với lượt từ 20 câu), phân xử mục cứng, kiểm máy J1/cấu trúc/độ dài/từ vượt trần/A11, quy tắc hiệu chỉnh 2026-12-02.

### C-3. Vì sao lỗi vẫn lọt (để đặt đúng chỗ kiểm)

Chưa kiểm từng lỗi cụ thể; suy ra từ tài liệu: (1) máy không bắt hai đáp án; (2) quy tắc hiệu chỉnh 2026-12-02 cố ý cho mục mềm chỉ ghi chú; (3) lượt sửa chỉ đọc bản trích nên lỗi do tương tác giữa các câu có thể lọt; (4) người duyệt đều là mô hình, chưa có người nghe audio/xem bài (M5, U2, U3); (5) đợt T2 2 (0018, 0021) bị giảm evals theo yêu cầu. **Việc đề xuất:** đọc báo cáo evals từng đề để xác định lỗi lọt ở lớp nào trước khi quyết C9.

## D. Media và đóng gói

| # | Việc | Ghi chú |
|---|---|---|
| D1 | Dùng `pipeline.py` (audio → ảnh → PDF → vòng 2 máy → xuất) một lệnh cho cả lô | Kiểm đã chạy thử chưa: phiên T1 từng nói chưa chạy lần nào, sau đó dùng cho 0022 |
| D2 | Tài liệu còn ghi chuẩn thời lượng audio T1 cũ (40–42,5 phút) | Sửa cho đúng quy định hiện hành (T1 không có chuẩn bắt buộc từ 2026-12-04) | 
| D3 | OCR báo chữ trong tranh (15_2, 16 của 0020, 0022, 0025) nhưng xem bằng mắt không thấy | Giảm báo giả: ngưỡng hoặc ghi "đã xem, bỏ qua" vào báo cáo |
| D4 | Hình chữ T1 0017–0021, 0024, 0026 do agent xem, chưa ai xem lại | Việc của người dùng hoặc 1 lượt xem ghép |

## E. Việc chưa làm của vòng 2 (không đổi, ghi để khỏi quên)

M5 nghe audio bằng tai; U2 người xem bài học và bộ thẻ; U3 dữ liệu thí sinh; kiểm từng thẻ bộ Viết T2; nhắc người dùng thu hồi khóa ảnh AI đã dán vào chat.

## F. Thứ tự đề xuất

1. **Ngay (không cần duyệt file chuẩn):** dọn trùng T1 và xác nhận trạng thái (A4 chỉ đọc); sửa tệp đính kèm T2.
2. **Gói script Miwiz:** A1–A5, A7, A8 (script trong `skill/miwiz/`, không đụng file chuẩn). Chạy thử 1 đề, đo thời gian (A10).
3. **Ghi quy tắc B1–B5** vào `CLAUDE.md` (sửa CLAUDE.md nên cần duyệt) và memory.
4. **Hoàn tất đợt 2 của cải tiến tốc độ:** C1–C6 (kiểm trạng thái hiện tại trước, tránh làm trùng việc phiên khác).
5. **Duyệt riêng C8, C10, C12–C16** (đụng `skill/evals/`), kèm bản diff. C7, C9 đã loại.
6. **Quyết định A11** (API Miwiz). A9 đã đổi thành giữ kiểm từng thẻ nhưng làm nhanh hơn.
7. **Đối chứng:** ở lô thử đầu, chạy bản mới và so với quy trình cũ trên cùng đề; bản mới phải bắt được mọi lỗi mà bản cũ bắt được thì mới dùng cho lô lớn.

## G. Rủi ro và điều chưa kiểm chứng

- Mức tiết kiệm token/thời gian đều là ước lượng, chưa đo. Cần đo lần chạy đầu sau cải tiến (ghi thời gian từng phase).
- Chưa biết hai phiên kia đã dừng chưa, và phiên nào đã nối `b5_check_*` vào quy trình.
- Sau khi loại C7, C9 và A9 kiểm mẫu, mức tiết kiệm token còn lại chủ yếu đến từ bắt lỗi sớm bằng máy, bớt lượt sửa, cache, rút gọn đầu vào và không làm lại do trùng Miwiz. Mức tiết kiệm thấp hơn bản đầu; chưa đo.
- C12 (máy thử giải) có thể báo giả nhiều; chỉ dùng như cảnh báo cho người giải mù, không chặn.
- C13 và C15 làm tăng một ít token ở lượt cuối để đổi lấy đúng đắn.
- Tôi không điều khiển được máy người dùng; script trên máy người dùng cần người dùng chạy.
