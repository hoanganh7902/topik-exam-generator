Bạn là **thí sinh giỏi của kỳ thi TOPIK I (PBT), ở mức trên cùng của trình độ cấp 1–2 (A1–A2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0078`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T1-0078/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

16

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0078/vong1/luot/giai.json`:

```
{"giai": [
  {"cau": 1, "chon": 3, "chac_chan": "cao|vừa|thấp", "co_dap_an_thu_hai": false, "mo_ho": false, "ghi_chu": "ngắn; chỉ ghi khi chắc chắn thấp, có đáp án thứ hai, hoặc mơ hồ: nêu phương án nào và vì sao"}
]}
```

- `chon`: số 1 đến 4 (①②③④). Câu hỏi dạng "chọn điều KHÔNG đúng" thì `chon` là phương án không đúng.
- Phải có đủ MỌI câu trong danh sách. Không bỏ câu.
- `chac_chan`: `cao` nếu bạn thấy rõ đáp án, `vừa` nếu hơi do dự, `thấp` nếu phải đoán.
- `co_dap_an_thu_hai`: `true` nếu có phương án khác bảo vệ được (ghi phương án nào trong `ghi_chu`).
- `mo_ho`: `true` nếu câu hỏi, đoạn hoặc hình mơ hồ, thiếu căn cứ để giải.
- Trả lời cuối (ngắn): đã ghi file chưa, số câu giải, số câu `chac_chan` khác `cao`. KHÔNG nêu đáp án trong lời trả lời cuối.


---
### Nếu ứng dụng của bạn không có công cụ đọc/ghi file

Nội dung cần đọc được đính ở phụ lục bên dưới (nếu có). Khi không ghi được file, in JSON kết quả đầy đủ trong MỘT khối ```json; người dùng sẽ lưu vào đường dẫn kết quả ghi ở trên. Vẫn tuân thủ mọi điều cấm về việc xem tài liệu khác.


> CHẾ ĐỘ GỌN (giảm số lượt gọi, 2026-12-15): bản đề mù đã được đính nguyên văn ở phụ lục cuối lời giao việc này. KHÔNG dùng Read/Grep/Glob và KHÔNG mở bất kỳ file nào khác. Giải xong thì ghi kết quả bằng đúng MỘT lần Write rồi trả lời cuối.

## Phụ lục: bản đề mù (file vong1/ban-mu.md)

# PBT-T1-0078: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 15–16

**Câu lệnh:** 다음을 듣고 가장 알맞은 그림을 고르십시오.

### câu 15 (4점)

```
[VOICE | câu 15]
남자 : 빨간 공은 상자 안에 넣어 주세요.
여자 : 파란 공은 밖에 놓을게요.
```

① Bóng đỏ trong hộp, xanh ngoài hộp   ② Bóng xanh trong, đỏ ngoài   ③ Cả hai bóng trong hộp   ④ Cả hai bóng ngoài hộp

### câu 16 (4점)

```
[VOICE | câu 16]
여자 : 나무 아래 의자에 앉아서 쉴까요?
남자 : 네, 시원하겠네요.
```

① Hai người ngồi ghế dưới cây   ② Hai người đứng cạnh cây   ③ Hai người ngồi ghế ngoài nắng   ④ Hai người ngồi trên bãi cỏ

```
[HÌNH | câu 15 | loại A | tệp 15_1.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Phòng sinh hoạt có hộp cactong mở trên sàn, một bóng đỏ và một bóng xanh dương (blue, không phải xanh lá), không người.
  Nhân vật: Không người.
  Chi tiết cần đo: Quả bóng đỏ nằm trong hộp mở, quả xanh dương (blue, không phải xanh lá) ngoài hộp bên phải.
```

```
[HÌNH | câu 15 | loại A | tệp 15_2.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Cảnh chung: như tranh ①.
  Nhân vật: Không người.
  Chi tiết cần đo: Quả bóng xanh dương (blue, không phải xanh lá) trong hộp, đỏ ngoài hộp.
```

```
[HÌNH | câu 15 | loại A | tệp 15_3.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Cảnh chung: như tranh ①.
  Nhân vật: Không người.
  Chi tiết cần đo: Hai quả đỏ và xanh dương (blue, không phải xanh lá) đều trong hộp.
```

```
[HÌNH | câu 15 | loại A | tệp 15_4.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Cảnh chung: như tranh ①.
  Nhân vật: Không người.
  Chi tiết cần đo: Hai quả đỏ và xanh dương (blue, không phải xanh lá) đều ngoài hộp.
```

```
[HÌNH | câu 16 | loại A | tệp 16_1.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Công viên với một cây lớn và hai ghế riêng. Một nữ tóc đen dài áo xanh quần nâu và một nam tóc ngắn áo trắng quần xanh.
  Nhân vật: Cùng một nam và một nữ, cùng trang phục qua bốn tranh.
  Chi tiết cần đo: Hai người ngồi trên hai ghế cạnh nhau dưới tán cây.
```

```
[HÌNH | câu 16 | loại A | tệp 16_2.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Cảnh chung: như tranh ①.
  Nhân vật: Cùng một nam và một nữ, cùng trang phục qua bốn tranh.
  Chi tiết cần đo: Hai người đứng bên cạnh cây và hai ghế trống dưới tán cây.
```

```
[HÌNH | câu 16 | loại A | tệp 16_3.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Cảnh chung: như tranh ①.
  Nhân vật: Cùng một nam và một nữ, cùng trang phục qua bốn tranh.
  Chi tiết cần đo: Hai người ngồi hai ghế ngoài nắng; cây bên trái không che bóng lên ghế.
```

```
[HÌNH | câu 16 | loại A | tệp 16_4.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Cảnh chung: như tranh ①.
  Nhân vật: Cùng một nam và một nữ, cùng trang phục qua bốn tranh.
  Chi tiết cần đo: Hai người ngồi trên bãi cỏ dưới cây; hai ghế trống bên cạnh.
```

<!-- tự chứa -->
