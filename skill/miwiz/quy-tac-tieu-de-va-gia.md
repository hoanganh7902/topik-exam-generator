# Quy tắc tiêu đề và giá TOPIK — chốt 2026-12-12

Đây là quy tắc hiện hành, thay quy tắc cũ yêu cầu tiền tố `[Mã đề] Đề tham khảo số ...`. Không đưa mã đề vào tiêu đề bài học hoặc bộ thẻ. Mã đề vẫn nằm trong tên thư mục, JSON (`ma_de`), receipt, và trên thumbnail theo mẫu đã chốt.

## Bài học

- TOPIK I: `Đề luyện thi TOPIK I số {N} - {Tiêu đề tiếng Hàn hiện tại trong PDF}`.
- TOPIK II Nghe + Viết: `Đề luyện thi TOPIK II số {N} - {Tiêu đề tiếng Hàn hiện tại của PDF Nghe + Viết} - Nghe + Viết`.
- TOPIK II Đọc: `Đề luyện thi TOPIK II số {N} - {Tiêu đề tiếng Hàn hiện tại của PDF Đọc} - Đọc`.

N là số thứ tự đề, bỏ số 0 đầu. Giữ nguyên tiêu đề tiếng Hàn riêng của từng PDF, không thay bằng tên kỹ năng chung.

Ví dụ:

- `Đề luyện thi TOPIK I số 30 - 한국어능력시험 TOPIK I`
- `Đề luyện thi TOPIK II số 30 - 한국어능력시험 TOPIK II 듣기 · 쓰기 - Nghe + Viết`
- `Đề luyện thi TOPIK II số 30 - 한국어능력시험 TOPIK II 읽기 - Đọc`

## Bộ thẻ

Không đưa số lượng câu vào tên. Phần tiếng Hàn phải đúng cấp TOPIK và kỹ năng của bộ thẻ:

| Bộ | Tiêu đề mẫu |
|---|---|
| T1 Nghe | Luyện nghe TOPIK I số 30 - TOPIK I 듣기 |
| T1 Đọc | Luyện đọc TOPIK I số 30 - TOPIK I 읽기 |
| T2 Nghe | Luyện nghe TOPIK II số 30 - TOPIK II 듣기 |
| T2 Viết | Luyện viết TOPIK II số 30 - TOPIK II 쓰기 |
| T2 Đọc | Luyện đọc TOPIK II số 30 - TOPIK II 읽기 |

T1 không có bộ Viết. `b10_build_deck.py` lưu riêng `pdf_title` để giữ tiêu đề PDF; không lấy tiêu đề bài học từ phần tiếng Hàn trong tên bộ thẻ mới (đó chỉ là nhãn kỹ năng).

## Giá

**TẠM TẮT từ 2026-12-15 (người dùng yêu cầu):** `exam_naming.PRICING_ENABLED = False`. Bài mới đăng ở mức miễn phí (0); kiểm bài (`day-de-len-miwiz.py`, `scheduled_runner.py verify`) và `audit_exam_catalog.py` không đối chiếu giá; `scheduled_runner.py lesson-prices` và `set_exam_lesson_prices.py` không đổi giá bài nào. Bài đã đặt 5 MiCoin trước đó giữ nguyên. Bật lại: đặt `PRICING_ENABLED = True` (quy tắc dưới đây có hiệu lực trở lại; lượt đã đăng ở mức 0 cần chạy `lesson-prices` hoặc `set_exam_lesson_prices.py` riêng nếu muốn đặt giá).

Quy tắc giá khi bật:

- Đề 1–20: bài học miễn phí (0 MiCoin).
- Từ đề 21 trở đi: 5 MiCoin **mỗi bài học**, áp dụng T1 và T2.
- T2 có hai bài: mỗi bài Nghe + Viết / Đọc giá 5 MiCoin nếu thuộc đề số 21 trở đi.
- Quy tắc này không tự đặt phí riêng cho bộ thẻ. Bản thử API luôn riêng tư và miễn phí.

`exam_naming.py` là nguồn hàm sinh tên, giá và nhận diện. `set_exam_lesson_prices.py` mặc định chọn các bài từ số 21, hỗ trợ khoảng số đề; chỉ PATCH giá, kiểm lại danh tính và các trường nội dung. Lượt thay giá phải lưu inventory/receipt mới, không ghi đè nhật ký trước.

## Nhận diện và chống trùng

Đọc được cả tên cũ và tên mới để không đăng trùng đề đã có. Tên mới xác định bằng cấp TOPIK + số đề + kỹ năng, đối chiếu phần tiếng Hàn; thao tác sửa còn kiểm ID và liên kết bài. Không sinh thêm tên theo mẫu cũ. Không tự đổi tên các bài/bộ thẻ đang có chỉ vì cập nhật quy tắc project; việc đổi tên trên Miwiz là một lượt cập nhật riêng khi người dùng yêu cầu.

**Đã đổi trên Miwiz ngày 2026-12-12 theo yêu cầu:** 180 bài học và 305 bộ thẻ đã đọc lại đạt. Chỉ đổi tên, giữ giá/ảnh/tệp/liên kết; inventory, tên cũ và receipt tại `ouput/rename-titles-20261212/`.
