Bạn là **thí sinh giỏi của kỳ thi TOPIK I (PBT), ở mức trên cùng của trình độ cấp 1–2 (A1–A2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0080`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T1-0080/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

16

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0080/vong1/luot/giai.json`:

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

# PBT-T1-0080: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 15–16

**Câu lệnh:** 다음을 듣고 가장 알맞은 그림을 고르십시오.

### câu 15 (4점)

```
[VOICE | câu 15]
여자 : 의자를 창문 앞에 놓아 주세요.
남자 : 네, 지금 놓을게요.
```

① Ghế cạnh cửa ra vào   ② Ghế ngay trước cửa sổ   ③ Ghế dưới gầm bàn   ④ Ghế ở giữa phòng

### câu 16 (4점)

```
[VOICE | câu 16]
남자 : 동생이 그림을 그려요?
여자 : 아니요, 방에 있는 벽에 사진을 붙여요.
```

① Em gái vẽ tranh trên giấy   ② Em gái lau tường bằng khăn   ③ Em gái đặt ảnh trên bàn   ④ Em gái dán ảnh lên tường

```
[HÌNH | câu 15 | loại A | tệp 15_1.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Phòng khách, cửa ra vào bên trái, cửa sổ ở tường sau, bàn cao bên phải. Một ghế gỗ đỏ duy nhất. Không có ghế khác.
  Nhân vật: Không có người ở bất kỳ tranh nào. Phòng trống chỉ có cửa ra vào bên trái, cửa sổ ở tường sau, bàn cao bên phải và một chiếc ghế gỗ đỏ duy nhất. Không sofa, không đồ trang trí. Chỉ đo vị trí ghế, không thêm người.
  Chi tiết cần đo: Chiếc ghế đặt sát cạnh cửa ra vào bên trái, cách xa cửa sổ.
```

```
[HÌNH | câu 15 | loại A | tệp 15_2.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Cảnh chung: như tranh ①.
  Nhân vật: Không có người ở bất kỳ tranh nào. Phòng trống chỉ có cửa ra vào bên trái, cửa sổ ở tường sau, bàn cao bên phải và một chiếc ghế gỗ đỏ duy nhất. Không sofa, không đồ trang trí. Chỉ đo vị trí ghế, không thêm người.
  Chi tiết cần đo: Chiếc ghế đặt ngay trước cửa sổ ở tường sau, không che bàn.
```

```
[HÌNH | câu 15 | loại A | tệp 15_3.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Cảnh chung: như tranh ①.
  Nhân vật: Không có người ở bất kỳ tranh nào. Phòng trống chỉ có cửa ra vào bên trái, cửa sổ ở tường sau, bàn cao bên phải và một chiếc ghế gỗ đỏ duy nhất. Không sofa, không đồ trang trí. Chỉ đo vị trí ghế, không thêm người.
  Chi tiết cần đo: Chiếc ghế đặt dưới gầm chiếc bàn cao, phần tựa ghế vẫn nhìn thấy.
```

```
[HÌNH | câu 15 | loại A | tệp 15_4.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Cảnh chung: như tranh ①.
  Nhân vật: Không có người ở bất kỳ tranh nào. Phòng trống chỉ có cửa ra vào bên trái, cửa sổ ở tường sau, bàn cao bên phải và một chiếc ghế gỗ đỏ duy nhất. Không sofa, không đồ trang trí. Chỉ đo vị trí ghế, không thêm người.
  Chi tiết cần đo: Chiếc ghế đặt một mình ở chính giữa phòng, xa cửa sổ và cửa ra vào.
```

```
[HÌNH | câu 16 | loại A | tệp 16_1.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Phòng học có bàn trái, bức tường sau trống. Em gái tóc ngắn áo vàng quần đen, một tấm ảnh chụp cây, giấy vẽ, bút và khăn.
  Nhân vật: Cùng nhân vật và trang phục ở cả bốn tranh.
  Chi tiết cần đo: Em gái ngồi vẽ tranh trên giấy ở bàn, không chạm tường.
```

```
[HÌNH | câu 16 | loại A | tệp 16_2.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Cảnh chung: như tranh ①.
  Nhân vật: Cùng nhân vật và trang phục ở cả bốn tranh.
  Chi tiết cần đo: Em gái dùng khăn lau bức tường trống, không cầm ảnh.
```

```
[HÌNH | câu 16 | loại A | tệp 16_3.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Cảnh chung: như tranh ①.
  Nhân vật: Cùng nhân vật và trang phục ở cả bốn tranh.
  Chi tiết cần đo: Em gái đặt tấm ảnh trên bàn, tường trống.
```

```
[HÌNH | câu 16 | loại A | tệp 16_4.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Cảnh chung: như tranh ①.
  Nhân vật: Cùng nhân vật và trang phục ở cả bốn tranh.
  Chi tiết cần đo: Em gái đứng trước tường dán tấm ảnh lên tường bằng hai tay.
```

<!-- tự chứa -->
