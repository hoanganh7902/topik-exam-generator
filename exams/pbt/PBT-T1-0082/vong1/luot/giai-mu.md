Bạn là **thí sinh giỏi của kỳ thi TOPIK I (PBT), ở mức trên cùng của trình độ cấp 1–2 (A1–A2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0082`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T1-0082/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

39, 62, 65

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0082/vong1/luot/giai.json`:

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

# PBT-T1-0082: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 34–39

**Câu lệnh:** <보기>와 같이 ( )에 들어갈 말로 가장 알맞은 것을 고르십시오.

<보기>
날씨가 좋습니다. 하늘이 ( ).
① 맑습니다 ② 비쌉니다 ③ 좁습니다 ④ 많습니다
정답: ①

### câu 34 (2점)
국이 뜨겁습니다. ( )에 조금 덜어 먹습니다.
① 거울 ② 지갑 ③ 그릇 ④ 신발

### câu 35 (2점)
친구도 과일을 원합니다. 반씩 ( ).
① 잊습니다 ② 부릅니다 ③ 떠납니다 ④ 나눕니다

### câu 36 (2점)
길에 눈이 많습니다. 미끄러워서 ( ) 걷습니다.
① 달게 ② 짧게 ③ 천천히 ④ 둥글게

### câu 37 (3점)
전기 요금을 줄이고 싶습니다. 전기를 ( ).
① 아낍니다 ② 초대합니다 ③ 입습니다 ④ 탑니다

### câu 38 (3점)
새 집은 길에서 멉니다. 차 소리가 ( ).
① 빠릅니다 ② 작습니다 ③ 맵습니다 ④ 깊습니다

### câu 39 (2점)
책상 위가 어둡습니다. ( ) 하나를 샀습니다.
① 냄비 ② 인형 ③ 수박 ④ 전등

## Nhóm 61–62

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

저는 일을 할 때 늘 연필을 씁니다. 지난달에는 연필이 짧아져서 글씨를 쓰기 불편했습니다. 버리고 새것을 사려고 했는데 친구가 작은 도구를 주었습니다. 그 도구에 짧은 연필을 넣으니 길어져서 손으로 잡기 편했습니다. 저는 이제 짧은 연필도 ( ㉠ ). 친구는 “제 아버지도 이 방법을 쓰셨어요.”라고 말했습니다. 저는 집에 있는 짧은 연필도 모아서 이 도구와 함께 쓰고 있습니다.

### câu 61 (2점)
㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.
① 끝까지 쓸 수 있습니다 ② 모두 버리고 있습니다 ③ 새것으로 바꾸고 있습니다 ④ 너무 길어서 못 씁니다

### câu 62 (2점)
윗글의 내용과 같은 것을 고르십시오.
① 친구는 짧은 연필을 쓰는 방법을 알려 주었습니다. ② 저는 연필이 짧아져도 늘 그냥 버렸습니다. ③ 저는 친구에게 새 연필을 사 주었습니다. ④ 도구에 넣은 연필은 손으로 잡기 어렵습니다.

## Nhóm 65–66

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

수건에는 사용한 후에도 물기가 많이 남아 있습니다. 젖은 수건을 바로 상자에 넣으면 냄새가 날 수 있습니다. ( ㉠ ) 얼굴을 막 닦은 수건은 넣으면 안 됩니다. 먼저 바람이 잘 통하는 곳에 넓게 펴서 물기가 없어질 때까지 기다리세요. 그 후에 마른 수건만 상자에 넣는 것이 좋습니다. 가족이 많으면 수건을 여러 개 준비해서 하루에 하나씩 쓰는 것도 좋은 방법입니다.

### câu 65 (2점)
㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.
① 그러나 ② 그렇지만 ③ 예를 들어 ④ 예가 들어

### câu 66 (3점)
윗글의 내용과 같은 것을 고르십시오.
① 수건은 물이 다 없어진 후에 상자에 넣습니다. ② 수건은 쓴 후 바로 상자에 넣어야 합니다. ③ 수건은 바람이 없는 곳에 놓는 것이 좋습니다. ④ 가족이 많아도 수건 한 개만 준비하면 됩니다.

<!-- tự chứa -->
