Bạn là **thí sinh giỏi của kỳ thi TOPIK I (PBT), ở mức trên cùng của trình độ cấp 1–2 (A1–A2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0092`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T1-0092/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

40, 48

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0092/vong1/luot/giai.json`:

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

# PBT-T1-0092: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 40–42
**Câu lệnh:** 다음을 읽고 맞지 <u>않는</u> 것을 고르십시오.

### câu 40 (3점)
```
[HÌNH | câu 40 | loại C | tệp 40_ticket.png | 1654x591 px]
Cấu trúc: Vé tàu, khung trắng viền xám; tiêu đề trên, hành trình giữa, giờ và giá dưới; không minh họa.
Lớp chữ:
  [1] "기차표" | vị trí: trên giữa | cỡ: tiêu đề | đậm: có | gạch chân: không
  [2] "누리시 → 다솜시" | vị trí: giữa trái | cỡ: thân | đậm: có | gạch chân: không
  [3] "7월 12일 / 출발 오전 8시" | vị trí: giữa phải | cỡ: thân | đậm: không | gạch chân: không
  [4] "어른 1명 / 27,000원" | vị trí: dưới giữa | cỡ: thân | đậm: không | gạch chân: không
```
① 누리시에서 출발합니다. ② 다솜시로 가는 표입니다. ③ 표는 이만 칠천 원입니다. ④ 오후 여덟 시에 출발합니다.

### câu 41 (3점)
```
[HÌNH | câu 41 | loại C | tệp 41_notice.png | 1090x515 px]
Cấu trúc: Bảng giờ hoạt động thư viện, ba dòng thông tin dưới tiêu đề; không minh họa.
Lớp chữ:
  [1] "어린이 도서관" | vị trí: trên giữa | cỡ: tiêu đề | đậm: có | gạch chân: không
  [2] "월요일~토요일 09:00~18:00" | vị trí: giữa giữa | cỡ: thân | đậm: không | gạch chân: không
  [3] "일요일 휴관" | vị trí: dưới trái | cỡ: thân | đậm: có | gạch chân: không
  [4] "어린이 책: 2층" | vị trí: dưới phải | cỡ: thân | đậm: không | gạch chân: không
```
① 오전 아홉 시에 문을 엽니다. ② 오후 여섯 시에 문을 닫습니다. ③ 일요일에도 문을 엽니다. ④ 어린이 책은 이 층에 있습니다.

### câu 42 (3점)
```
[HÌNH | câu 42 | loại C | tệp 42_poster.png | 717x806 px]
Cấu trúc: Áp phích hội thao, tiêu đề lớn và bốn dòng thông tin căn giữa; không minh họa.
Lớp chữ:
  [1] "함께 뛰어요!" | vị trí: trên giữa | cỡ: tiêu đề | đậm: có | gạch chân: không
  [2] "어린이 달리기 대회" | vị trí: giữa giữa | cỡ: thân | đậm: có | gạch chân: không
  [3] "5월 6일 오후 2시" | vị trí: giữa giữa | cỡ: thân | đậm: không | gạch chân: không
  [4] "장소: 우리 학교 운동장" | vị trí: dưới giữa | cỡ: thân | đậm: không | gạch chân: không
  [5] "준비물: 운동화, 물" | vị trí: dưới giữa | cỡ: thân | đậm: không | gạch chân: không
```
① 어른들을 위한 대회입니다. ② 대회는 오후 두 시에 시작합니다. ③ 학교 운동장에서 합니다. ④ 운동화와 물이 필요합니다.

## Nhóm 46–48
**Câu lệnh:** 다음을 읽고 중심 내용을 고르십시오.

### câu 46 (3점)
저는 옛날 친구를 오늘 학교 앞에서 봤습니다. 서로 바빠서 오랫동안 연락을 못하고 지냈습니다. 다시 만나서 같이 이야기하니까 정말 기뻤습니다.
① 저는 친구의 전화를 기다립니다. ② 저는 친구와 다시 만나서 기쁩니다. ③ 저는 친구와 같은 학교에 가고 싶습니다. ④ 저는 친구에게 연락하기 싫습니다.

### câu 47 (3점)
내일 도서관에 책을 쓴 선생님이 옵니다. 저는 그 책을 다 읽었습니다. 꼭 만나서 이야기를 듣고 싶습니다.
① 저는 도서관에서 일하고 싶습니다. ② 저는 책을 빨리 쓰고 싶습니다. ③ 저는 책을 쓴 선생님을 만나고 싶습니다. ④ 저는 도서관에 가기 싫습니다.

### câu 48 (2점)
저는 다음 달에 처음으로 섬에 갑니다. 인터넷에서 바다 사진을 많이 봤습니다. 빨리 그 바다에 가서 직접 보고 싶습니다.
① 저는 그 섬의 바다를 빨리 보고 싶습니다. ② 저는 여행 사진을 팔고 싶습니다. ③ 저는 바다에 다시 가기 싫습니다. ④ 저는 그 섬에서 살고 싶습니다.

<!-- tự chứa -->
