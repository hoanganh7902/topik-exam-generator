Bạn là **thí sinh giỏi của kỳ thi TOPIK I (PBT), ở mức trên cùng của trình độ cấp 1–2 (A1–A2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0083`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T1-0083/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

52, 63, 67, 68

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0083/vong1/luot/giai.json`:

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

# PBT-T1-0083: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 51–52

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

냉장고에 음식을 많이 넣으면 안에 있는 음식을 잊기 쉽습니다. 그래서 같은 음식을 또 사기도 합니다. 새 음식을 넣을 때는 먼저 산 음식을 문 가까운 곳에 놓습니다. ( ㉠ ) 먼저 산 음식을 쉽게 보고 잊지 않고 먹을 수 있습니다. 같은 종류의 음식도 모으면 찾기 쉽습니다. 음식 이름을 쓰는 것도 도움이 됩니다.

### câu 51 (3점)
㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.
① 그렇지만 ② 그렇게 하면 ③ 그 전에는 ④ 예를 들면

### câu 52 (2점)
무엇에 대한 내용입니까? 알맞은 것을 고르십시오.
① 냉장고에 넣기 전에 음식을 요리하는 순서 ② 냉장고 안의 음식을 찾기 좋게 놓는 방법 ③ 음식의 종류에 따라 냉장고를 고르는 방법 ④ 오래된 냉장고를 버리고 다른 냉장고를 사는 이유

## Nhóm 63–64

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

```
[HÌNH | câu 63 | loại D | tệp 63_info.png | 1654x811 px]
Phần AI vẽ:
  Không có; code dựng tin nhắn và chữ, không ảnh đại diện.
Cấu trúc:
  - Giao diện tin nhắn gia đình: thanh tiêu đề "가족", người gửi "수진", một bong bóng tin nhắn gồm lời chào và nội dung.
Lớp chữ:
  [1] "가족" | vị trí: trên, giữa | cỡ: tiêu đề | đậm: có | gạch chân: không
  [2] "수진" | vị trí: giữa, trái | cỡ: nhỏ | đậm: có | gạch chân: không
  [3] "아빠, 엄마, 동생에게\n이번 주부터 하루에 한 번 가족에게 고마운 일을 이 방에 써 보면 어떨까요?\n저는 오늘 아침에 깨워 준 동생에게 고마웠어요.\n길게 쓰지 않아도 돼요. 자기 전에 한 줄씩 남겨 주세요.\n일요일 저녁에 같이 읽어요." | vị trí: giữa, trái | cỡ: thân | đậm: không | gạch chân: không
```

### câu 63 (2점)
이 글을 쓴 이유로 알맞은 것을 고르십시오.
① 동생을 아침에 깨울 사람을 찾으려고 ② 가족에게 매일 서로 감사하는 글을 부탁하려고 ③ 가족과 일요일에 만날 장소를 바꾸려고 ④ 가족에게 긴 편지를 보내 준 것에 감사하려고

### câu 64 (3점)
윗글의 내용과 같은 것을 고르십시오.
① 가족은 매일 아침에 쓴 글을 함께 읽습니다. ② 수진이는 오늘 아침에 동생을 깨워 주었습니다. ③ 가족은 고마운 일을 꼭 길게 써야 합니다. ④ 가족은 자기 전에 한 줄씩 써도 됩니다.

## Nhóm 67–68

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

마을 지도에는 사람들이 자주 찾는 곳을 넣는 것이 좋습니다. 병원이나 버스 정류장처럼 필요한 장소가 있으면 처음 온 사람도 편하게 다닐 수 있습니다. 길 이름을 모르는 사람도 그림을 보고 찾아갈 수 ( ㉠ ) 가게 모양도 그립니다. 지도는 보기 쉬운 곳에 붙입니다. 또 새로운 길이나 가게가 생기면 지도에도 써야 사람들이 잘못 찾아가지 않습니다.

### câu 67 (3점)
㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.
① 없게 ② 없어서 ③ 없지만 ④ 있게

### câu 68 (3점)
윗글의 내용과 같은 것을 고르십시오.
① 새로운 길이 생기면 마을 지도에도 그 길을 그려야 합니다. ② 마을 지도에는 큰 건물만 그리는 것이 좋습니다. ③ 지도는 사람들이 보기 어려운 곳에 붙여야 합니다. ④ 처음 온 사람은 길 이름을 다 알아야만 다닐 수 있습니다.

<!-- tự chứa -->
