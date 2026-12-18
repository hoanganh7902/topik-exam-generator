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

22, 65, 66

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

## Nhóm 22–24

**Câu lệnh:** 다음을 듣고 여자의 중심 생각을 고르십시오.

### câu 22 (3점)

```
[VOICE | câu 22]
남자 : 주말마다 차가 못 들어오는 길이 생겼어요. 차로 다니기 불편해졌어요.
여자 : 저는 좋아요. 아이들이 자전거를 타도 위험하지 않고 이웃들과 걸으면서 이야기할 수 있어요.
남자 : 하지만 가게에 물건을 가져오는 차도 못 오면 어떻게 해요?
여자 : 그런 차는 아침 일찍 올 수 있어요. 한 주에 이틀 정도는 사람들이 안전하게 걷는 길이 있으면 좋겠어요.
```

① 주말에도 차가 빨리 다니면 좋겠습니다.   ② 주말에는 사람들이 편하게 걷는 길이 있으면 좋습니다.   ③ 집 앞 가게는 주말에 쉬는 것이 좋습니다.   ④ 아이들은 길에서 자전거를 타면 안 됩니다.

### câu 23 (3점)

```
[VOICE | câu 23]
남자 : 친구가 이사하는데 새 냄비를 사 줄까요? 비싼 것이 더 오래가겠지요?
여자 : 먼저 친구에게 필요한 것을 물어보세요. 저도 이사할 때 같은 그릇을 여러 개 받았어요.
남자 : 깜짝 선물을 하고 싶어서 물어보지 않았는데요.
여자 : 그래도 쓰지 않는 물건을 받으면 놓을 곳이 없어요. 비싸고 멋진 것보다 친구가 자주 쓸 수 있는 물건을 주는 게 좋겠어요.
```

① 친구에게는 가장 비싼 물건을 선물해야 합니다.   ② 이사할 때는 선물을 받지 않는 게 좋습니다.   ③ 친구에게 필요한 것을 물어본 후 선물을 골라야 합니다.   ④ 같은 그릇을 여러 개 사 주면 좋습니다.

### câu 24 (3점)

```
[VOICE | câu 24]
남자 : 아이가 만화책만 읽어서 걱정이에요.
여자 : 어려운 책을 주면 책을 싫어할 수 있어요. 만화에 있는 내용과 관련된 쉬운 책을 같이 보여 주면 어떨까요?
남자 : 아이가 우주 만화를 좋아하는데 우주에 대한 얇은 책을 골라 볼까요?
여자 : 네, 처음에는 그림이 많고 글이 짧은 책부터 주세요. 좋아하는 내용이면 아이가 스스로 읽을 거예요. 
```

① 아이가 읽는 만화책을 지금 모두 버려야 합니다.   ② 아이에게 글이 많은 어려운 책을 주어야 합니다.   ③ 아이에게는 좋아하는 내용의 쉬운 책이 좋습니다.   ④ 아이에게는 책을 주지 않아야 합니다.

## Nhóm 65–66

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

새 신발을 사면 오래 신고 나가지 마세요. 새 신발은 아직 딱딱해서 발이 아플 수 있기 때문입니다. 먼저 집에서 조금씩 신고 걸어 보세요. 이때 발가락이 너무 아프거나 신발이 자꾸 벗겨지면 ( ㉠ ). 작은 신발을 계속 신으면 걷기가 힘들고 큰 신발은 발에서 빠져서 다칠 수 있습니다. 그래서 모양만 보고 고르지 말고 가게에서 꼭 걸어 보는 것이 좋습니다. 편한 신발을 신으면 오래 걸어도 즐겁습니다.

### câu 65 (2점)

**Câu lệnh:** ㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.

① 다른 크기로 바꾸는 것이 좋습니다   ② 더 오래 신고 뛰어야 합니다   ③ 같은 크기를 또 사야 합니다   ④ 바로 여행 갈 때 신어야 합니다

### câu 66 (3점)

**Câu lệnh:** 윗글의 내용과 같은 것을 고르십시오.

① 새 신발은 처음부터 오래 신어야 합니다.   ② 큰 신발을 신으면 누구나 편하게 걷습니다.   ③ 가게에서는 신발을 신지 않고 사는 게 좋습니다.   ④ 신발은 모양만 보고 고르지 않는 게 좋습니다.

<!-- tự chứa -->
