Bạn là **thí sinh giỏi của kỳ thi TOPIK I (PBT), ở mức trên cùng của trình độ cấp 1–2 (A1–A2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0081`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T1-0081/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

39, 58

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0081/vong1/luot/giai.json`:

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

# PBT-T1-0081: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 34–39

**Câu lệnh:** <보기>와 같이 ( )에 들어갈 말로 가장 알맞은 것을 고르십시오.

<보기>
사과가 있습니다. 바나나( ) 있습니다.
① 도 ② 를 ③ 에 ④ 의
정답: ①

### câu 34 (2점)
벽에 못이 있습니다. 옷을 거기에 ( ).
① 팝니다 ② 겁니다 ③ 탑니다 ④ 풉니다

### câu 35 (2점)
신발이 두 켤레 있습니다. 살 것을 ( ).
① 빌립니다 ② 보냅니다 ③ 고릅니다 ④ 줍습니다

### câu 36 (2점)
돈을 찾으러 왔습니다. 여기는 ( )입니다.
① 교실 ② 은행 ③ 공원 ④ 식당

### câu 37 (3점)
걸어서 십 분 걸립니다. 뛰면 ( ) 도착합니다.
① 늦게 ② 넓게 ③ 빨리 ④ 낮게

### câu 38 (3점)
시험 문제가 어렵습니다. 답을 아직 ( ).
① 잡습니다 ② 탑니다 ③ 엽니다 ④ 모릅니다

### câu 39 (2점)
돈이 모두 얼마입니까? 돈을 하나씩 ( ).
① 셉니다 ② 세는 ③ 보냅니다 ④ 찾습니다

## Nhóm 57–58

**Câu lệnh:** 다음을 순서에 맞게 배열한 것을 고르십시오.

### câu 57 (3점)
(가) 그런데 공책 안의 줄이 너무 좁았습니다.
(나) 저는 큰 글씨를 쓰려고 공책을 샀습니다.
(다) 그래서 오늘 그 공책을 가지고 가게에 다시 갔습니다.
(라) 직원은 제가 가져온 공책을 줄이 넓은 것으로 바꿔 주었습니다.
① 가–나–다–라 ② 나–다–가–라 ③ 나–가–라–다 ④ 나–가–다–라

### câu 58 (2점)
(가) 그래서 작은 아이들은 강을 볼 수 없었습니다.
(나) 전에는 마을 다리의 벽이 높고 밖을 볼 수 없었습니다.
(다) 아이들도 그 길에서 강을 보고 걷습니다.
(라) 불편을 고치려고 높은 벽 가운데에 튼튼한 유리를 넣었습니다.
① 나–라–가–다 ② 나–가–라–다 ③ 가–나–라–다 ④ 나–가–다–라

<!-- tự chứa -->
