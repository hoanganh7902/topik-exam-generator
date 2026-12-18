Bạn là **thí sinh giỏi của kỳ thi TOPIK I (PBT), ở mức trên cùng của trình độ cấp 1–2 (A1–A2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0076`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T1-0076/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

25, 27, 29

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0076/vong1/luot/giai.json`:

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

# PBT-T1-0076: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 25–26

**Câu lệnh:** 다음을 듣고 물음에 답하십시오.

### câu 25 (3점)

```
[VOICE | câu 25-26]
[딩동댕]
여자 : 아파트 주민 여러분께 알려 드립니다. 이번 금요일 아침 아홉 시부터 낮 열두 시까지 건물 안에 물이 나오지 않습니다. 오래된 물 시설을 새것으로 바꾸는 작업을 할 예정입니다. 그동안에는 화장실과 부엌에서 물을 쓸 수 없으니까 필요한 물을 미리 준비해 주십시오. 작업이 끝나면 다시 안내해 드리겠습니다. 이해해 주시기 바랍니다. 감사합니다.
[딩동댕]
```

여자가 왜 이 이야기를 하고 있는지 고르십시오.

① 새 아파트로 이사할 사람을 찾으려고   ② 금요일에 할 청소를 부탁하려고   ③ 물을 쓸 수 없는 시간을 알려 주려고   ④ 화장실을 사용하는 방법을 설명하려고

### câu 26 (4점)

들은 내용과 같은 것을 고르십시오.

① 금요일 오전에는 건물에 물이 안 나옵니다.   ② 토요일 오후까지 물을 쓸 수 없습니다.   ③ 금요일에는 건물 밖으로 나갈 수 없습니다.   ④ 금요일 오후에도 물을 사용할 수 없습니다.

## Nhóm 27–28

**Câu lệnh:** 다음을 듣고 물음에 답하십시오.

### câu 27 (3점)

```
[VOICE | câu 27-28]
남자 : 지난달에 이사한 집은 어때요? 회사에서 더 멀어졌어요?
여자 : 네, 버스로 삼십 분 더 가야 해요. 그래도 집 앞에 강이 있어서 아주 좋아요.
남자 : 강에서 매일 운동도 해요? 저는 집 근처에 걸을 곳이 없어서 아쉬워요.
여자 : 네, 저녁마다 강 옆을 걸어요. 주말에는 사람이 많지만 평일에는 조용해요.
남자 : 주말에 한번 가 보고 싶네요. 강 근처에 자전거를 빌려주는 곳도 있어요?
여자 : 네. 다음 주에 오세요. 같이 자전거를 타고 근처에서 점심도 먹어요.
```

두 사람이 무엇에 대해 이야기를 하고 있는지 고르십시오.

① 회사에 빨리 가는 방법   ② 이사한 집 근처의 좋은 점   ③ 새집을 구할 때 필요한 돈   ④ 버스에서 지켜야 하는 규칙

### câu 28 (4점)

들은 내용과 같은 것을 고르십시오.

① 여자는 새집에서 회사까지 걸어서 갑니다.   ② 여자는 저녁에 집 앞의 강 옆을 걷습니다.   ③ 남자는 지난주에 여자와 자전거를 탔습니다.   ④ 강 근처는 주말보다 평일에 사람이 많습니다.

## Nhóm 29–30

**Câu lệnh:** 다음을 듣고 물음에 답하십시오.

### câu 29 (3점)

```
[VOICE | câu 29-30]
남자 : 어서 오세요. 어떤 일로 오셨습니까? 산 물건에 문제가 있나요?
여자 : 아니요. 지난주에 여기에서 산 책장을 집으로 보내 주셨어요. 그때 그 큰 상자를 더 받고 싶어서요. 다음 달에 이사를 해요.
남자 : 아, 큰 상자가 필요하시군요. 큰 상자가 아직 몇 개 남아 있습니다.
여자 : 잘됐네요. 책이 많아서 큰 상자가 필요해요. 남은 상자를 여섯 개 정도 가져가도 될까요?
남자 : 네, 돈은 안 내셔도 됩니다. 다만 지금은 물건이 쌓여 있어서 꺼내기가 어려워요. 오늘 문을 닫기 전인 일곱 시쯤에 오시면 준비하겠습니다.
여자 : 감사합니다. 지금 차가 없으니까 저녁에 남편과 함께 차를 가지고 다시 올게요.
```

여자가 이곳에 온 이유를 고르십시오.

① 지난주에 산 책장을 다른 것으로 바꾸려고   ② 오래된 책장을 팔려고   ③ 이사할 때 쓸 큰 상자를 구하려고   ④ 가게에서 산 물건의 값을 내려고

### câu 30 (4점)

들은 내용과 같은 것을 고르십시오.

① 여자는 상자를 받으려고 돈을 내야 합니다.   ② 남자는 지금 바로 상자 여섯 개를 줍니다.   ③ 여자는 지난주에 이 가게에서 책을 샀습니다.   ④ 여자는 저녁에 차를 가지고 다시 올 겁니다.

# PHẦN ĐỌC

<!-- tự chứa -->
