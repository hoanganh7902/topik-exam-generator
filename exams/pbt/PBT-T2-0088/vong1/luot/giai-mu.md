Bạn là **thí sinh giỏi của kỳ thi TOPIK II (PBT), ở mức trên cùng của trình độ cấp 3–6 (B1–C2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T2-0088`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T2-0088/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

73, 98, 99

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T2-0088/vong1/luot/giai.json`:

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

# PBT-T2-0088: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 73–74
**Câu lệnh:** 19. ( )에 들어갈 말로 가장 알맞은 것을 고르십시오. / 20. 윗글의 주제로 가장 알맞은 것을 고르십시오.

### câu 73 (2점)
종이 반죽으로 모형을 만드는 수업은 완성품보다 만지는 과정이 중요하다. 아이들은 모양이 같으면 두께도 같다고 생각한다. ( ) 눌러 보면 겉으로 비슷해 보여도 부분마다 두께가 다름을 알게 된다. 얇은 곳을 더하고 두꺼운 곳을 덜어 내며 눈으로 알기 어려운 차이를 배운다. 교사는 처음부터 정확한 모양을 요구하지 않는다. 만져서 차이를 찾고 고치는 경험이 쌓여야 재료를 이해하는 힘이 자라기 때문이다.
① 즉 ② 더구나 ③ 왜냐하면 ④ 그렇지만

### câu 74 (2점)
① 완성된 작품을 비교해야 가치를 알 수 있다. ② 재료를 직접 만지며 고치는 과정이 이해를 깊게 한다. ③ 아이가 원하는 모양을 교사가 먼저 정해 주어야 한다. ④ 작품을 만들 때는 눈으로 비슷하게 만드는 것이 가장 중요하다.

## Nhóm 98–99
**Câu lệnh:** 44. ( )에 들어갈 말로 가장 알맞은 것을 고르십시오. / 45. 윗글의 주제로 가장 알맞은 것을 고르십시오.

경험을 공유하면 서로의 생활을 이해하는 데 도움이 되지만 모든 경험을 공개할 의무가 생기는 것은 아니다. 함께 여행한 사진 한 장에도 여러 사람의 사적인 시간이 담겨 있기 때문이다. 사진을 찍은 사람은 자신의 추억을 올리는 것이라 생각해도 다른 사람은 원하지 않는 모습이 알려졌다고 느낄 수 있다. 한 번 공개된 사진은 다른 곳으로 옮겨져 처음 예상한 범위를 넘기도 한다. 이런 상황에서는 게시물을 지우는 것만으로 문제가 해결되기 어렵다. 따라서 함께한 경험을 공개할 때에는 ( ). 상대가 침묵했다는 이유로 동의했다고 여기는 것도 피해야 한다. 공개할 내용과 범위를 먼저 설명하고 상대가 거절할 여지를 주어야 한다. 그렇다고 모든 공유를 멈추자는 뜻은 아니다. 공유의 가치는 공개한 정보의 양보다 서로 선택을 존중하는 관계에서 생긴다.

### câu 98 (2점)
① 기록을 남긴 사람의 판단만 따르면 된다 ② 널리 퍼진 뒤에 상대의 의사를 확인하면 된다 ③ 함께한 시간은 모두의 소유이므로 공개해야 한다 ④ 그 경험에 포함된 사람의 의사를 먼저 확인해야 한다

### câu 99 (2점)
① 공개된 사진은 삭제해도 다른 곳에 남을 수 있다. ② 정보의 양을 늘릴수록 공유의 가치가 높아진다. ③ 사진이 퍼지는 범위에 따라 여행의 가치가 달라진다. ④ 경험 공유의 가치는 서로의 선택을 존중하는 관계에 있다.

<!-- tự chứa -->
