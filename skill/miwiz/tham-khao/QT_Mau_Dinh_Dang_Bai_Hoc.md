# QT: Mẫu định dạng bài học Miwiz

> Dùng khi chuyển file nội dung `06-noi-dung-bai-hoc.md` thành HTML để đẩy lên Miwiz. File này chỉ lo **hình thức**. Quy tắc viết nội dung nằm ở `ABOUT ME/anti-ai-writing-style.md` (không văn mẫu AI, không câu giới thiệu hay tổng kết thừa, in đậm chỉ cho tên cấu trúc và từ khoá). Mẫu tham khảo: bài "214 Bộ Thủ" của người dùng (khối mở đầu xanh, ô mẹo cam, tiêu đề xanh đậm có đường kẻ).

## 1. Cách đưa HTML lên Miwiz

Trình soạn bài học của Miwiz **xoá** div, nền, viền bảng và độ rộng cột khi dán HTML. Nhưng trang xem bài học hiển thị đầy đủ HTML có style inline nếu nội dung đã nằm trong dữ liệu bài học. Vì vậy script `automation/tests/lesson-create.spec.ts` chạy với `LESSON_RAW=1`: lúc Miwiz gửi lệnh lưu (`PUT /api/lession/<id>`), script thay trường `content` bằng đúng file HTML của mình. Kết quả là bảng có khung, khối có nền, thanh khối, lưới như bài mẫu.

Lưu ý: nếu sau này mở bài trong trình soạn rồi bấm lưu, trình soạn sẽ chuẩn hoá lại nội dung và mất style. Muốn sửa, sửa file HTML rồi chạy lại với `LESSON_REPLACE=1`.

## 2. Bảng màu (lấy từ bài mẫu, chữ đậm đủ tương phản, nền nhạt)

| Vai trò | Chữ | Nền | Viền / vạch |
|---|---|---|---|
| **Tiêu đề (mọi tiêu đề dùng một màu)** | `#0C447C` | | đường kẻ dưới `#3250A3` |
| Xanh dương (khối mở đầu, tiêu đề cột bảng) | `#185FA5` | `#E6F1FB` | `#185FA5` |
| Đỏ (nên tránh, cảnh báo) | `#A32D2D` | `#FCEBEB` | `#E24B4A` |
| Coral | `#993C1D` | `#FAECE7` | `#D85A30` |
| Hổ phách (mẹo, nhấn) | `#854F0B` | `#FAEEDA` | `#BA7517` |
| Xanh lá (nên làm) | `#3B6D11` | `#EAF3DE` | `#639922` |
| Tím (công thức, tên mô hình) | `#534AB7` | `#EEEDFE` | `#7F77DD` |
| Xanh ngọc | `#0F6E56` | `#E1F5EE` | `#1D9E75` |
| Viền bảng và thẻ | | | `#CDD9EF` |

Không dùng xanh nhạt cho tiêu đề (bị bợt). Mỗi công cụ lớn lấy một màu cố định ở bản đồ và các chip.

## 3. Thành phần (HTML mẫu, style inline)

**Khối mở đầu (hero):**
`<div style="background:#E6F1FB;padding:18px 20px;border-radius:10px;margin-bottom:16px;border-left:4px solid #185FA5"><p style="font-size:11px;letter-spacing:1.2px;color:#185FA5;margin:0 0 4px 0;font-weight:600">NHÃN NHỎ VIẾT HOA</p><h2 style="font-size:20px;color:#0C447C;margin:0 0 6px 0">Tên bài học</h2><p style="color:#185FA5;margin:0;font-size:14px"><b>8 công cụ</b> · <b>15 thẻ</b> luyện ở deck đính kèm</p></div>`

**Ô mẹo / ô nhấn:** `<p style="background:#FAEEDA;border-left:3px solid #BA7517;color:#854F0B;padding:10px 14px;border-radius:8px;font-size:14px;margin:10px 0"><b>💡 Cách dùng:</b> …</p>` (đổi cặp màu theo bảng: đỏ cho "Nên tránh", xanh lá cho "Nên dùng", xanh dương cho ví dụ).

**Tiêu đề phần (h3):** `<h3 style="font-size:17px;color:#0C447C;margin:26px 0 12px 0;border-bottom:2px solid #3250A3;padding-bottom:6px">🔻 Tên phần</h3>`. Mọi tiêu đề phần cùng một màu.

**Tiêu đề phụ:** `<p style="font-size:15px;font-weight:700;color:#0C447C;margin:16px 0 8px 0">Tên phụ</p>`

**Chip:** `<span style="display:inline-block;background:#EEEDFE;color:#534AB7;padding:2px 10px;border-radius:6px;font-weight:600;font-size:14px">Nhãn</span>`

**Bảng có khung:** `<table style="width:100%;border-collapse:collapse;margin:10px 0 18px 0;table-layout:fixed">`; ô tiêu đề `<th style="background:#E6F1FB;color:#0C447C;border:1px solid #CDD9EF;padding:9px 12px;text-align:left;font-size:14px" width="30%">`; ô nội dung `<td style="border:1px solid #CDD9EF;padding:9px 12px;vertical-align:top;font-size:14px;line-height:1.55">`. Đặt `width` ở `th` để cột chia đều hoặc theo tỉ lệ, bảng luôn full chiều ngang.

**Thanh khối mức độ** (trong ô bảng): `<div style="display:flex;align-items:center;gap:8px;white-space:nowrap"><div style="background:#378ADD;width:50%;height:14px;border-radius:4px;flex:none"></div><b>80%</b></div>` (độ rộng thanh = phần trăm nhân 0,62 để nhãn không bị xuống dòng).

**Tháp / bậc thang:** các `<div>` căn giữa (`margin:4px auto`) rộng 34% → 62% → 90%, mỗi tầng một cặp màu nền nhạt cộng viền.

**Ba thẻ cạnh nhau:** `<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px">` với mỗi thẻ nền nhạt, viền cùng tông, chữ đậm.

**Nên tránh:** chữ gạch ngang `<s>…</s>` màu đỏ `#A32D2D`. **Ý nghĩa sau mũi tên:** `<b style="color:#3B6D11">→ …</b>`.

## 4. Khung bài học (thứ tự cố định)

1. Khối mở đầu (nhãn nhỏ, tên bài, một dòng thống kê) và một ô mẹo cách dùng ngắn. Không viết thêm câu giới thiệu nào khác.
2. `🧭 Bản đồ bài học`: bảng 2 cột (Công cụ, Công thức). Không có cột số thẻ.
3. Từng phần kiến thức theo thứ tự trong file nội dung: h3, rồi bảng hoặc đoạn tóm tắt, rồi ô ví dụ.
4. Ô cuối `🎯 Bộ thẻ đính kèm` (tên bộ, số thẻ).

## 5. Kiểm tra trước khi đẩy

- Chữ tiêu đề đậm `#0C447C`, không có màu xanh nhạt bợt.
- Mọi bảng có `th` với `width`, tổng 100%.
- Mỗi câu trích trong ví dụ có trong Sổ kiến thức (`02-so-kien-thuc.json`).
- Sau khi đẩy, mở trang xem bài học, chụp toàn bộ và xem hết. Kiểm tra Lĩnh vực/Chủ đề vẫn đúng (trang sửa có lúc nạp lại mặc định, script chọn lại khi có `LESSON_TOPIC`).
