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

32, 42, 46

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

## Nhóm 31–33

**Câu lệnh:** 무엇에 대한 내용입니까? <보기>와 같이 알맞은 것을 고르십시오.

<보기>
아버지와 어머니가 있습니다. 동생도 있습니다.
❶ 가족 ② 값 ③ 날씨 ④ 교통

### câu 31 (2점)

잊지 않으려고 씁니다. 짧게 써서 나중에 봅니다.

① 주소   ② 온도   ③ 메모   ④ 노래

### câu 32 (2점)

바지가 더럽습니다. 물에 넣고 깨끗하게 빱니다.

① 수영   ② 방학   ③ 빨래   ④ 운동

### câu 33 (2점)

앞으로 갑니다. 왼쪽으로 돌아갑니다.

① 생일   ② 동물   ③ 방향   ④ 이름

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

① 지연은 옷을 깨끗이 빨았습니다.   ② 민수는 지연에게 옷을 줍니다.   ③ 옷은 오늘 오후에 받을 수 있습니다.   ④ 민수는 일하는 곳에서 옷을 받습니다.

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

## Nhóm 46–48

**Câu lệnh:** 다음을 읽고 중심 내용을 고르십시오.

### câu 46 (3점)

저는 하루에 한 번 하늘을 봅니다. 파란 하늘을 보면 복잡한 생각이 없어집니다. 잠깐 봐도 마음이 편합니다.

① 저는 달을 보러 밤에 나갑니다.   ② 저는 하늘 사진을 많이 찍고 싶습니다.   ③ 저는 매일 다른 곳에 가고 싶습니다.   ④ 저는 하늘을 보면서 편하게 쉽니다.

### câu 47 (3점)

저는 물건을 사기 전에 집에 있는 것을 생각합니다. 같은 것이 있으면 사지 않습니다. 돈도 아끼고 집에 물건도 많아지지 않습니다.

① 저는 집에 물건을 많이 놓는 것이 좋습니다.   ② 저는 물건을 산 후에 값을 봅니다.   ③ 저는 같은 물건을 여러 개 삽니다.   ④ 저는 필요한 물건만 사려고 합니다.

### câu 48 (2점)

저는 짧은 글을 읽어도 모르는 말을 찾아봅니다. 내용만 알면 부족합니다. 새 말을 찾아야 다음에 다른 글을 더 쉽게 읽을 수 있습니다.

① 저는 글을 읽을 때 새 말도 공부합니다.   ② 저는 모르는 말은 공부하지 않습니다.   ③ 저는 짧은 글만 읽는 것이 좋습니다.   ④ 저는 글을 읽기 전에 내용을 다 알아야 합니다.

<!-- tự chứa -->
