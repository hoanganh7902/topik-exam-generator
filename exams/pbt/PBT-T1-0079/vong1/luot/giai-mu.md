Bạn là **thí sinh giỏi của kỳ thi TOPIK I (PBT), ở mức trên cùng của trình độ cấp 1–2 (A1–A2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0079`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T1-0079/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

30, 35, 59, 60

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0079/vong1/luot/giai.json`:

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

# PBT-T1-0079: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 29–30

**Câu lệnh:** 다음을 듣고 물음에 답하십시오.

### câu 29 (3점)

```
[VOICE | câu 29-30]
남자 : 어서 오세요. 사진으로 보내 주신 나무 책상이네요. 어디를 고칠까요?
여자 : 제가 어렸을 때 쓴 책상을 아이에게 주고 싶어요. 그런데 너무 높아서 앉으면 발이 바닥에 안 닿아요. 고칠 수 있을까요?
남자 : 다리를 조금 짧게 자르면 돼요. 아이에게 맞는 크기를 알아야 하는데 같이 왔나요?
여자 : 오늘 학교에 가서 못 왔어요. 집에서 보니까 십 센티미터 정도 짧으면 좋겠어요.
남자 : 아이와 같이 직접 앉아 보면 더 좋아요. 토요일에 데리고 오세요. 월요일에 다 마칠 수 있고 비용은 삼만 원이에요.
여자 : 토요일 아침에 아이와 다시 올게요. 책상은 오늘 놓고 가겠습니다. 월요일에 남편과 차로 찾으러 올게요.
```

여자가 이곳에 온 이유를 고르십시오.

① 아이에게 줄 의자를 새로 사려고   ② 아이에게 맞게 책상을 고치려고   ③ 책상의 값을 더 싸게 하려고   ④ 가게에서 고친 의자를 찾으려고

### câu 30 (4점)

**Câu lệnh:** 들은 내용과 같은 것을 고르십시오.

① 남자는 오늘 바로 책상을 고쳐 줄 겁니다.   ② 아이는 지금 여자와 함께 가게에 있습니다.   ③ 여자는 오늘 책상을 다시 집으로 가져갈 겁니다.   ④ 여자는 토요일에 아이와 함께 올 겁니다.

# PHẦN ĐỌC

## Nhóm 34–39

**Câu lệnh:** <보기>와 같이 ( )에 들어갈 말로 가장 알맞은 것을 고르십시오.

<보기>
아침을 못 먹었습니다. 배가 ( ).
❶ 고픕니다 ② 좁습니다 ③ 예쁩니다 ④ 밝습니다

### câu 34 (2점)

오늘은 숙제가 없습니다. 마음이 ( ).

① 편합니다   ② 차갑습니다   ③ 멀습니다   ④ 짧습니다

### câu 35 (2점)

거울에 물이 있습니다. ( )을 닦습니다.

① 거울   ② 식탁   ③ 공책   ④ 가방

### câu 36 (2점)

불이 났습니다. 사람들이 건물 밖으로 ( ).

① 나갑니다   ② 들어갑니다   ③ 요리합니다   ④ 웃습니다

### câu 37 (3점)

저는 이름을 모릅니다. 선생님께 ( ).

① 달립니다   ② 물어봅니다   ③ 앉습니다   ④ 불어 봅니다

### câu 38 (3점)

가게에서 물건을 삽니다. 값을 ( ).

① 만납니다   ② 사랑합니다   ③ 계산합니다   ④ 받습니다

### câu 39 (2점)

소리가 잘 안 들립니다. 소리를 ( ).

① 길게 잡니다   ② 많이 읽습니다   ③ 자주 만납니다   ④ 크게 합니다

## Nhóm 59–60

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

어제 집 앞에 상자 하나가 와 있었습니다. ( ㉠ ) 저는 지난주에 주문한 물건을 기다리고 있었습니다. ( ㉡ ) 그런데 상자를 들고 집에 들어가기 전에 이상한 것을 보았습니다. ( ㉢ ) 그 이름은 바로 옆집에 사는 사람의 이름이었습니다. ( ㉣ ) 저는 상자를 열지 않고 옆집으로 가져갔습니다. 옆집 사람은 상자를 받고 매우 기뻐했습니다. 앞으로는 상자를 받으면 먼저 이름을 확인하려고 합니다.

### câu 59 (2점)

**Câu lệnh:** 다음 문장이 들어갈 곳으로 가장 알맞은 것을 고르십시오.
그것은 제 이름이 아닌 다른 사람의 이름이었습니다.

① ㉠   ② ㉡   ③ ㉢   ④ ㉣

### câu 60 (3점)

**Câu lệnh:** 윗글의 내용과 같은 것을 고르십시오.

① 저는 그 사람에게 물건을 주문했습니다.   ② 저는 상자 안의 물건을 먼저 봤습니다.   ③ 저는 오늘 상자를 가게로 다시 보냈습니다.   ④ 상자는 다른 사람에게 온 것입니다.

<!-- tự chứa -->
