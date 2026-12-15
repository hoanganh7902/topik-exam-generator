# Bước 10b — Thumbnail bộ thẻ TOPIK tự động

Mẫu được người dùng chốt ngày 2026-12-11: bố cục riêng cho bộ thẻ, tên kỹ năng lớn bên trái, thẻ xếp lớp và biểu tượng kỹ năng bên phải, số lượng thẻ trong nhãn, mã đề và số đề ở chân ảnh. Không dùng lại bố cục thumbnail bài học.

| Cấp | Màu | Bộ thẻ | Số thẻ | Biểu tượng |
|---|---|---|---|---|
| TOPIK I | Xanh | Nghe | 30 | Tai nghe |
| TOPIK I | Xanh | Đọc | 40 | Sách |
| TOPIK II | Vàng | Nghe | 50 | Tai nghe |
| TOPIK II | Vàng | Viết | 4 | Bút |
| TOPIK II | Vàng | Đọc | 50 | Sách |

Năm ảnh nền cố định nằm tại `skill/miwiz/assets/thumbnails/decks/`, được lưu cùng mã nguồn. Công cụ `skill/miwiz/api/render_deck_thumbnails.py` chỉ thay mã/số đề ở chân ảnh, giữ nguyên hình, chữ kỹ năng, số thẻ và bố cục. Không gọi AI khi tạo đề mới. Không chọn mẫu T1 Viết (không có phần này).

## Mạch tự động

`pipeline.py` hoặc Scheduled publish → `day-de-len-miwiz.py nap`:

1. Sinh thumbnail bài học (10a) và thumbnail từng bộ thẻ (10b) trong thư mục xuất của mã đề.
2. Tải ảnh lên kho và kiểm kích thước.
3. Tạo bài học với `thumbnail2`; tạo từng bộ thẻ với **`thumbnail`** (bộ thẻ sử dụng trường khác bài học).
4. Kiểm từng thẻ; GET `/api/deck/<id>` để kiểm URL thumbnail bộ thẻ và kích thước ảnh trên kho. Sai/thiếu ảnh thì dừng và dọn phần vừa tạo theo cơ chế upload hiện có.
5. Chỉ sau khi đạt mới ghi `deck_thumbnails`, `deck_thumbnails_verified` vào receipt và cho phép gửi link hoàn tất. Scheduled verify kiểm lại ảnh từng bộ thẻ; thông báo cuối phải có bằng chứng `deck thumbnails`.

Tên ảnh: `<mã>-deck-nghe.png`, `<mã>-deck-doc.png`, `<mã>-deck-viet.png` (chỉ T2). Ảnh chỉ gắn cho bộ thẻ đúng kỹ năng. Các kiểm thử dùng dữ liệu giả, không tạo đề hoặc đăng thử để kiểm cơ chế.

Để xem lại năm mẫu cục bộ, không ghi Miwiz:

```sh
python3 skill/miwiz/api/preview_deck_thumbnails.py
```

Việc tích hợp này áp dụng cho các lượt đăng mới. Không tự cập nhật bộ thẻ của các đề cũ; cập nhật hàng loạt chỉ khi người dùng yêu cầu.

## Gắn ảnh cho bộ thẻ đã đăng

Khi người dùng yêu cầu cập nhật kho cũ, dùng `python3 skill/miwiz/api/backfill_deck_thumbnails.py --apply` với `DOTENV_CONFIG_PATH` trỏ tới tệp tài khoản đã cấu hình. Công cụ chỉ PATCH `thumbnail`, kiểm danh tính, số thẻ và liên kết bài; giữ inventory/receipt tại `ouput/deck-thumbnail-backfill/`. Chạy lại tiếp tục cùng inventory và dùng lại URL đã tải khi hash ảnh khớp. Không tạo lại bộ thẻ hoặc thẻ. Phải xác minh API và xem ảnh trên giao diện trước khi báo xong.

**Đã cập nhật kho cũ theo yêu cầu người dùng ngày 2026-12-11:** 293 bộ thẻ (134 TOPIK I, 159 TOPIK II), đọc lại URL/dung lượng và đối chiếu metadata từng bộ đạt; đã thấy ảnh ở phần Bộ thẻ liên quan trên giao diện bài T1-0001 và T2-0001. Receipt: `ouput/deck-thumbnail-backfill/receipts/`.
