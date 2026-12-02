# Vai 06: Tổng hợp (máy)

**Chức năng duy nhất:** gộp kết quả mọi vai thành MỘT báo cáo và quyết định cổng "SẴN SÀNG GIAO NGƯỜI DÙNG DUYỆT". Không phải giao việc cho agent: `b5_round.py gom` và `b5_run_evals.py --chi-tong-hop` làm.

**Đầu vào:** `vong1/luot/*.json` (giai, doc, a, b; giai2, c nếu có), `vong1/tang1.json`, `vong1/trang-thai.json`.
**Đầu ra:** `exams/pbt/<mã>/bao-cao-vong1.md` (output duy nhất của vòng 1), `vong1/lich-su.json`, `vong1/tang2.json`/`tang3.json` đã áp dụng (chuyển vào `vong1/da-xu-ly/`).

## Cách gộp

- **Tầng 2:** `b5_merge_tang2.py` so đáp án giải mù với khung. Khớp thì đạt; chắc chắn thấp, có đáp án thứ hai hoặc mơ hồ thì CẢNH BÁO A3; **lệch** thì cần người giải thứ hai (`giai2.json`): cũng lệch là CHẶN A3, khớp khai báo là CẢNH BÁO.
- **Tầng 3:** `b5_merge_native_review.py` gộp hai người duyệt. Cùng "chấp nhận" thì chấp nhận; cùng "sửa" thì thành lỗi CHẶN gửi bước 4; khác nhau thì bất đồng, vai 05 quyết (đa số 2/3).
- **CẢNH BÁO còn mở** sau khi gộp: do `canh_bao_mo` của vai 05 quyết (chỉ áp cho mục thật sự còn mở).
- Chỉ câu **mới hoặc đã sửa** được test lại; câu có dấu vân nội dung không đổi và đã pass một tầng thì không test lại tầng đó. Các kiểm cấp đề luôn chạy lại.

## Điều kiện SẴN SÀNG (`b5_run_evals.py` tự kiểm)

1. Mọi câu pass cả ba tầng; không còn lỗi CHẶN.
2. Mọi CẢNH BÁO có quyết định "chấp nhận" hoặc "đã sửa" kèm lý do.
3. Người duyệt tầng 3 đã đọc mọi câu và báo đạt (chữ ký không bắt buộc).
4. Bản nháp đã chạy `b4_gen_scripts.py` không lỗi.

SẴN SÀNG thì sang bước 6 (người dùng duyệt). Chưa SẴN SÀNG thì báo cáo là phiếu sửa cho vai 07. Tối đa 3 lượt sửa; quá thì dừng và báo người dùng.
