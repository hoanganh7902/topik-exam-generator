# Đề xuất giảm chi phí cho một lượt 5 đề, 2026-12-15 (v3, dựa trên số liệu thật theo từng tác nhân)

**Trạng thái (cập nhật 2026-12-15):** đã áp dụng G2 (bản nguồn `topik-scheduled.rules`; còn phải chép sang `~/.codex/rules/`) và G4 (nhịp ghi 3–4 nhóm rồi `part-check` một lần, trong `soan-song-song.md` mục 2 và `SKILL.md` bước 4). Người dùng chốt thêm: MỘT người duyệt bản ngữ (duyệt mọi câu một lần, lượt sửa chỉ duyệt lại câu đã sửa), BỎ vai phân xử, CẢNH BÁO mục cứng là CHẶN. Đã làm trong `b5_round.py` (mặc định; chế độ cũ đã gỡ), `b5_merge_native_review.py` (`mot_nguoi`) và tài liệu vai; test trong `tests/test_scripts.py`. Vai đọc nội dung cũng đã gộp vào người duyệt bản ngữ (người duyệt kiêm chuyên gia thẩm định; `b5_round.py gom` dựng `doc.json` từ `a.json`). Vai `duyet-B` và `phan-xu` đã gỡ khỏi `vai.json`, `profiles.json`, `agent_runtime.py`, runner và `.claude/agents/`; preflight giờ chỉ yêu cầu giải mù và duyệt khác model. Đường tự quyết CẢNH BÁO còn mở trong `gom` mới kiểm bằng đơn vị cho phần gộp, chưa chạy trọn trên một đề thật. Đã áp dụng thêm phần G3 "đính sẵn nội dung" (chế độ gọn của `b5_round.py`, mặc định bật, `--khong-gon` để tắt; test `tests/test_b5_gon.py`; không đính gói duyệt để giữ thứ tự đọc mù trước) và tắt đặt giá. **Còn mở:** nguyên nhân 147k khởi đầu của gpt-5.6/gpt-6 (chưa rõ), việc cấm Read/Grep/Glob ở cấp cấu hình tác nhân (hiện chỉ dặn trong lời giao việc), G1 (phiên chính nhỏ), G5 (giảm ngữ cảnh duyệt lại và lượt sửa), và đo lại usage bằng một lượt thật. Bản v1/v2 (ước lượng sai thang đo) đã xóa; không còn dùng. Mục đụng `skill/evals/`, vai, `skill/agents/`, `b5_round.py` cần người dùng duyệt riêng.

**Nguồn số liệu:** `skill/miwiz/automation/outputs/scheduled-runs/t2_20261215T0600VN-usage-audit.json`, lượt 0074–0078, 87 phiên (1 chính, 82 tác nhân nhiệm vụ, 4 phiên kiểm quyền). Lượt này chạy bằng Codex: gpt-6.1-sol 58 phiên, gpt-5.6-sol 23, gpt-6-sol 6. Cấu hình `.claude/agents/` (opus/sonnet) không phải thứ đã chạy.

## 1. Số liệu và chẩn đoán

Tổng 296.970.140 token, 97,5% là cache. Chi phí chính là **số lượt gọi × ngữ cảnh mỗi lượt**; đầu ra chỉ 0,3% số token.

| Bước (cả 5 đề) | Tổng token | % | Lượt gọi | Ngữ cảnh TB mỗi lượt |
|---|---:|---:|---:|---:|
| Điều phối chính (1 phiên) | 143,6M (phiên cuối ghi 156,2M) | 48% | 627 | ~230–246k |
| Soạn (25 tác nhân) | 73,6M | 25% | 35–38/tác nhân | 72–92k |
| Kiểm quyền tự động (4 phiên) | 28,8M | 9,7% | 173 | 163k |
| Duyệt B (gpt-5.6-sol) | 18,3M | 6,2% | 101 | 175k |
| Giải mù (gpt-5.6-sol) | 10,3M | 3,5% | 61 | 162k |
| Đọc nội dung (gpt-6.1-sol) | 7,8M | 2,6% | 100 | 71k |
| Phân xử (gpt-6-sol) | 6,7M | 2,3% | 40 | 160k |
| Duyệt A (gpt-6.1-sol) | 4,5M | 1,5% | 77 | 54k |
| Sửa lỗi | 3,0M | 1,0% | 48 | 59k |

Các phát hiện:

- **F1. Phiên chính chạy 627 lượt với ngữ cảnh ~240k mỗi lượt, mỗi lượt chỉ ghi ~283 token.** Nó chủ yếu gọi công cụ, chờ và đọc kết quả, nhưng mỗi lượt đọc lại toàn bộ lịch sử gồm cả 5 đề.
- **F2. Ba vai chạy trên model khác (giải mù, duyệt B: gpt-5.6-sol; phân xử: gpt-6-sol) khởi đầu ở ~147,5k token ngữ cảnh**, trong khi duyệt A và đọc nội dung (gpt-6.1-sol) khởi đầu ở ~36,7k. Chênh ~111k token bị đọc lại mỗi lượt: 202 lượt × ~111k ≈ 22M token. Hệ số này theo model, không theo vai; nguyên nhân (lời hệ thống, công cụ của model) chưa rõ.
- **F3. Kiểm quyền tự động tốn 28,8M** cho 173 lượt, ngữ cảnh 163k mỗi lượt. Toàn bộ 173 kết quả cuối ghi `allow` (số được xem trong bản ghi; lý do không có trong dữ liệu).
- **F4. Soạn: 35–38 lượt mỗi tác nhân** với ~600 token đầu ra mỗi lượt, tức soạn theo từng nhóm kèm kiểm.
- **F5. Chi phí tăng theo số lượt sửa:** đề 0074 (không sửa) 18,1M riêng tác nhân; đề 0077 (sửa nhiều) 30,7M (duyệt 12,7M, phân xử + sửa 4,1M). Duyệt lại chiếm 17,8M trong 41M của vai duyệt.

## 2. Đề xuất, xếp theo mức giảm dự kiến (kịch bản, chưa đo)

### G1. Giữ phiên chính nhỏ (dự kiến −80 đến −93M, ~27–31%)

- Chia lượt 5 đề thành các phiên ngắn theo đề hoặc theo giai đoạn (soạn, evals, media + xuất, đăng), nối nhau bằng trạng thái đã có trong tệp; mục tiêu ngữ cảnh TB ≤ 80–100k.
- Phiên chính không đọc nội dung đề hay báo cáo dài; chỉ nhận một dòng tóm tắt. Việc **xem ảnh và trang PDF** giao cho tác nhân ngắn hạn mỗi đề (trả danh sách đạt/lỗi), để ảnh không nằm lại trong ngữ cảnh mọi lượt sau (giả thuyết: ảnh đang làm phình ngữ cảnh; chưa đo).
- Gom các lệnh nhỏ liên tiếp thành một lệnh; lệnh dài (audio, `pipeline.py`) chạy một lần thay vì chạy lại nhiều đợt.
- Cần thiết kế cách chia phiên trong Scheduled (quy tắc hiện tại: mỗi lượt lịch là một phiên chat mới).

### G2. Giảm số lần phải xin duyệt quyền (dự kiến −15 đến −21M, 5–7%)

- Cần xem lệnh nào kích hoạt 173 lượt kiểm quyền, rồi thêm vào bộ quy tắc có phạm vi hẹp (`topik-scheduled.rules`) những lệnh cố định đã dùng; gom lệnh để ít yêu cầu hơn.
- Không mở quyền rộng; vẫn theo nguyên tắc "không đổi cách gọi để lách từ chối".

### G3. Ba vai chạy model khác: bớt lượt gọi, bớt ngữ cảnh khởi đầu (dự kiến −22 đến −31M, 7–10%)

- Giải mù, duyệt B, phân xử chỉ nhận một lời giao việc có đính sẵn nội dung (`b5_round.py chuan-bi --noi-tuyen`), chỉ ghi một tệp kết quả rồi dừng; mục tiêu 2–3 lượt thay vì 6–10 (cùng cách làm áp cho duyệt A và đọc nội dung).
- Tìm nguyên nhân 147k khởi đầu (xem lời hệ thống, công cụ, tài liệu dự án nạp cho model đó) và giảm xuống mức ~37k như model gpt-6.1-sol, nếu có thể mà không bỏ yêu cầu "model khác nhau" của evals.
- Không đổi quy tắc độc lập: giải mù không thấy gì ngoài bản mù; hai bản duyệt không thấy nhau.

### G4. Soạn bớt lượt gọi (dự kiến −20 đến −29M, 7–10%)

- Giữ quy tắc "kiểm từng nhóm khi soạn" nhưng gộp ghi nhóm và kiểm máy thành **một lệnh** (script nhận nội dung nhóm, thêm vào tệp phần và chạy `b5_check_structure` cho nhóm đó, in lỗi ngắn); đọc cả bộ tài liệu cần thiết bằng một lệnh.
- Mục tiêu 35 → ~22 lượt mỗi tác nhân.
- Không thêm lượt kiểm riêng cho mỗi nhóm: mỗi lượt thêm tốn ~90k token đọc lại.

### G5. Giảm lượt sửa và duyệt lại (dự kiến −8 đến −13M, 3–4%)

- Cổng máy tầng 1 trước khi giao tác nhân; thu hẹp đầu vào duyệt lại theo nhóm đã đổi; so diff sau lượt sửa (v1 TĐ1, TĐ2, TĐ6).

## 3. Đã bỏ khỏi đề xuất

- Gộp vai đọc nội dung vào duyệt (v1 TĐ3): vai này chỉ 7,8M (2,6%); mất một lớp kiểm độc lập để tiết kiệm chưa đến 2%.
- Rút gọn dòng `Nhiễu:` (v1 TĐ4): đầu ra chỉ 0,3% số token.
- Giải mù theo từng nhóm ở bước 4: giải mù khởi đầu 147k nên mỗi lượt cực đắt.
- Đổi opus/sonnet theo vai (v2 G5): không áp dụng cho lượt Codex này.

## 4. Tổng hợp (kịch bản, chưa đo)

G1–G5 cộng khoảng 145–187M, trừ chồng lấn ~10%: tổng có thể từ ~297M xuống ~125–160M (giảm khoảng 45–57%); mỗi đề từ ~59M xuống ~25–32M. Đây là kịch bản dựa trên số liệu thật nhưng giả định mức giảm lượt gọi và ngữ cảnh; chưa phải cam kết. Tiền thật chưa xác định (không có đơn giá).

## 5. Thứ tự làm

1. G3 (tìm nguyên nhân 147k khởi đầu) và G2 (liệt kê lệnh kích hoạt kiểm quyền): chỉ cần đọc cấu hình và bản ghi, ít rủi ro.
2. G4 (script ghi + kiểm một lệnh) và G3 phần `--noi-tuyen`: thử trên một đề T1 cũ, so token và kết quả CHẶN/CẢNH BÁO.
3. G1: thiết kế chia phiên, thử trên lượt nhỏ (1–2 đề).
4. G5 sau cùng.
5. Sau mỗi bước: chạy lại báo cáo usage theo từng tác nhân để so với bảng mục 1.

## 6. Cần duyệt

`skill/agents/` (cách tạo tác nhân, model, công cụ), `b5_round.py`, `skill/miwiz/topik-scheduled.rules` và `~/.codex/rules/`, `skill/soan-song-song.md`, `CLAUDE.md` mục 1–2 (quy trình theo phiên).

## 7. Giới hạn

- Phiên chính trong bản ghi cuối là 156,2M, bảng của người dùng ghi 143,6M; chênh ~12M chưa đối chiếu.
- Không biết tỷ lệ ảnh/PDF trong ngữ cảnh phiên chính, số lệnh kích hoạt kiểm quyền, nguyên nhân 147k khởi đầu của ba vai.
- Chưa có tiền thật: không thể nhân token với giá.
