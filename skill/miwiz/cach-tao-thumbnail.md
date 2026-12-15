# Bước 10a — Tạo và cập nhật thumbnail Miwiz

Người dùng chốt ngày 2026-12-11: dùng đúng mẫu bên dưới, thay chữ bằng mã để đồng bộ mọi đề; không tạo lại từng ảnh bằng AI. Thực hiện sau bước 10, khi bài học và bộ thẻ đã có trên Miwiz. **Đã tự động trong mạch đăng bài:** `pipeline.py` → `day-de-len-miwiz.py nap` (Scheduled publish cũng gọi cùng lệnh). Ảnh được sinh trong thư mục xuất của từng đề, tải và gắn ngay lúc tạo bài. Phải kiểm URL và dung lượng thumbnail thành công mới ghi receipt hoàn tất/gửi link. Lỗi ảnh đi qua cơ chế dọn phần vừa tạo như lỗi upload khác. Luồng Scheduled verify kiểm lại thumbnail và chặn thông báo cuối nếu chưa đạt. Các lệnh riêng bên dưới dành cho cập nhật ảnh của bài đã có.

![Mẫu đã chốt](assets/thumbnails/miwiz-topik-approved.png)

## Mẫu và nội dung

- Mẫu gốc được lưu cùng mã nguồn: `skill/miwiz/assets/thumbnails/miwiz-topik-approved.png` (PNG 1672 × 941, xấp xỉ 16:9). Không phụ thuộc thư mục ảnh của Codex hoặc `ouput/` để lấy mẫu.
- Giữ nguyên nền xanh trắng, chữ miwiz, nhãn PBT, hình sách/tai nghe, bố cục và dòng ĐỀ THAM KHẢO. Giữ cách dàn chữ xuống khoảng trắng như mẫu.
- Chỉ thay bốn vùng: TOPIK I/II, số đề ba chữ số (001, 070...), mã đầy đủ bốn chữ số (`PBT-T1-0070`), và nhãn kỹ năng.
- Không thêm dòng tiêu đề tiếng Hàn; tên bài học trên Miwiz vẫn theo quy định đặt tên bài hiện có.

| Bài | Nhãn cấp | Nhãn kỹ năng | Tên ảnh |
|---|---|---|---|
| TOPIK I | TOPIK I | NGHE + ĐỌC | `<mã>-t1.png` |
| TOPIK II Nghe + Viết | TOPIK II | NGHE + VIẾT | `<mã>-nv.png` |
| TOPIK II Đọc | TOPIK II | ĐỌC | `<mã>-doc.png` |

Một mã T1 có một thumbnail bài học; một mã T2 có hai thumbnail bài học. Thumbnail bộ thẻ có bố cục riêng, tự động ở [bước 10b](cach-tao-thumbnail-bo-the.md); các công cụ cập nhật bài học dưới đây không sửa ảnh bộ thẻ.

## Chạy cho đề mới hoặc một lô

Chạy từ thư mục gốc project. Cần Python có Pillow; font mặc định là Arial Bold trên macOS. Host khác đặt `TOPIK_THUMBNAIL_FONT` trỏ tới tệp font đậm hỗ trợ tiếng Việt, rồi kiểm lại ảnh.

Mỗi lượt dùng thư mục đầu ra mới để giữ nguyên inventory và receipt của lượt trước:

```sh
export TOPIK_THUMBNAIL_RUN_DIR="$PWD/ouput/thumbnails-miwiz/luot-$(date +%Y%m%d-%H%M%S)"
export DOTENV_CONFIG_PATH="$PWD/skill/miwiz/automation/.env"

# Chỉ đọc Miwiz: lấy đúng mã, ID bài và hiện trạng trước cập nhật.
python3 skill/miwiz/api/thumbnail_inventory.py PBT-T1-0070 PBT-T2-0063

# Sinh ảnh và preview.png, không có thao tác ghi Miwiz.
python3 skill/miwiz/api/render_exam_thumbnails.py
python3 skill/miwiz/api/update_exam_thumbnails.py
```

Thay các mã ví dụ bằng mã cần làm. Bỏ danh sách mã ở lệnh inventory chỉ khi có yêu cầu cập nhật toàn bộ kho TOPIK. Inventory từ chối ghi đè ảnh chụp hiện trạng đã tồn tại.

Xem `preview.png` và kiểm mã, số đề, dấu tiếng Việt, nhãn kỹ năng, khoảng cách chữ và nét chữ không còn sót từ mẫu. Sau đó:

```sh
python3 skill/miwiz/api/update_exam_thumbnails.py --apply
```

Lệnh chỉ PATCH hai trường `thumbnail2` (giao diện hiện tại) và `thumbnail` (tương thích cũ) vào bài có ID và tiền tố mã đã đối chiếu, không tạo bài/bộ thẻ mới. Nó khóa upload chung, đọc lại từng bài, đối chiếu thumbnail, kích thước tệp upload và các trường nội dung quan trọng. Nếu lỗi thì dừng; không tự xóa bài học. Mỗi bài có receipt trong `receipts/<lesson-id>.json`, gồm URL ảnh, hash ảnh, trạng thái và bản trước cập nhật để có thể khôi phục có chủ đích.

Tiếp tục lượt bị ngắt: giữ nguyên `TOPIK_THUMBNAIL_RUN_DIR`, kiểm receipt và hiện trạng rồi chạy lại updater; không lấy lại inventory hoặc đổi ảnh giữa lượt. Với receipt `pending`, đối chiếu URL hiện tại trước khi quyết định tiếp tục. Chỉ báo hoàn tất khi tất cả receipt `verified` và hash khớp ảnh cuối.

## Lô đầu đã kiểm chứng

Ngày 2026-12-11 đã cập nhật và đọc lại thành công 171 bài: 65 TOPIK I, 53 TOPIK II Nghe + Viết, 53 TOPIK II Đọc (118 mã đề). Ảnh, inventory, receipt và summary của lô nằm tại `ouput/thumbnails-miwiz/` (không đưa dữ liệu chạy lên Git). Mẫu gốc và ba script trong `skill/miwiz/api/` là phần tái sử dụng của project.

**Đính chính hiển thị:** Miwiz web đọc `thumbnail2`, không fallback `thumbnail`. Ghi và đọc lại `thumbnail2` (có thể được API trả dạng chuỗi hoặc mảng); không coi riêng `thumbnail` có URL là ảnh đã hiển thị. TOPIK I giữ tông xanh; **TOPIK II dùng tông vàng** theo yêu cầu mới, giữ nguyên hình và bố cục. Renderer tự đổi màu theo cấp.

Mẫu TOPIK II tông vàng:

![TOPIK II vàng](assets/thumbnails/miwiz-topik-ii-yellow-preview.png)
