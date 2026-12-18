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

42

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

## Nhóm 40–42

**Câu lệnh:** 다음을 읽고 맞지 <u>않는</u> 것을 고르십시오.

### câu 40 (3점)

① 한 시간 이용하면 삼천 원을 냅니다.   ② 처음 삼십 분은 돈을 안 냅니다.   ③ 한 시간 반 이용하면 사천 원입니다.   ④ 밤 열 시까지 이용할 수 있습니다.

```
[HÌNH | câu 40 | loại C | tệp 40_info.png | 1654x811 px]
Phần AI vẽ: Không có; dựng toàn bộ giao diện bằng code.
Cấu trúc:
  Thông báo bãi xe, ba hàng giờ và phí; chữ rõ, không hình trang trí.
Lớp chữ:
  [1] "주차장 이용 안내" | vị trí: giữa | cỡ: tiêu đề | đậm: có | gạch chân: không
  [2] "이용 시간: 오전 7시~밤 10시" | vị trí: giữa | cỡ: thân | đậm: không | gạch chân: không
  [3] "처음 30분 무료" | vị trí: giữa | cỡ: thân | đậm: không | gạch chân: không
  [4] "그 후 30분마다 2,000원" | vị trí: giữa | cỡ: thân | đậm: không | gạch chân: không
```

### câu 41 (3점)

① 바이올린 수업은 화요일 저녁에 있습니다.   ② 피아노 수업은 금요일에 합니다.   ③ 수업은 모두 저녁 일곱 시에 시작합니다.   ④ 수업은 화요일과 목요일에 합니다.

```
[HÌNH | câu 41 | loại C | tệp 41_info.png | 1654x811 px]
Phần AI vẽ: Không có; dựng toàn bộ giao diện bằng code.
Cấu trúc:
  Lịch hai hàng, tên nhạc cụ, ngày giờ, và chân trang phòng học.
Lớp chữ:
  [1] "저녁 음악 수업" | vị trí: giữa | cỡ: tiêu đề | đậm: có | gạch chân: không
  [2] "바이올린: 화요일 19:00~20:00" | vị trí: giữa | cỡ: thân | đậm: không | gạch chân: không
  [3] "피아노: 금요일 19:00~20:00" | vị trí: giữa | cỡ: thân | đậm: không | gạch chân: không
  [4] "수업 장소: 2층 음악실" | vị trí: giữa | cỡ: thân | đậm: không | gạch chân: không
```

### câu 42 (3점)

① 지연은 옷을 깨끗이 빨았습니다.   ② 민수는 오늘 지연에게 옷을 줄 겁니다.   ③ 옷은 오늘 오후에 받을 수 있습니다.   ④ 민수는 오늘 회사 앞에서 옷을 받을 겁니다.

```
[HÌNH | câu 42 | loại D | tệp 42_info.png | 1654x811 px]
Phần AI vẽ: Không có; dựng toàn bộ giao diện bằng code.
Cấu trúc:
  Tin nhắn bạn bè ba đoạn cảm ơn, trả áo và hẹn đúng chiều.
Lớp chữ:
  [1] "지연 → 민수" | vị trí: giữa | cỡ: tiêu đề | đậm: có | gạch chân: không
  [2] "빌려준 옷 고마워. 덕분에 모임에 잘 다녀왔어." | vị trí: giữa | cỡ: thân | đậm: không | gạch chân: không
  [3] "깨끗이 빨았어. 오늘 오후 네 시에 회사 앞에 갈게." | vị trí: giữa | cỡ: thân | đậm: không | gạch chân: không
  [4] "점심시간에 밖에 나오지 말고, 일 끝날 때 나와 줘." | vị trí: giữa | cỡ: thân | đậm: không | gạch chân: không
```

<!-- tự chứa -->
