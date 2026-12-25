Bạn là **thí sinh giỏi của kỳ thi TOPIK II (PBT), ở mức trên cùng của trình độ cấp 3–6 (B1–C2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T2-0089`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T2-0089/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

22

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T2-0089/vong1/luot/giai.json`:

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

# PBT-T2-0089: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 21–22

**Câu lệnh:** 다음을 듣고 물음에 답하십시오.

```
[VOICE | câu 21–22]
여자 : 다음 주 금요일 저녁에 부서 모임을 하려고요. 지난번 식당은 음식이 좋았지만 방이 좁아서 이야기하기가 불편했어요.
남자 : 큰 방도 좋지만 모임 시간을 먼저 물어봐야 해요. 지난번에는 뒤에 예약한 손님이 있어서 두 시간 만에 나왔잖아요. 이번에는 새로 온 직원 소개도 해야 하고요.
여자 : 그럼 지난 식당에 다시 전화해 볼게요. 큰 방은 열두 명 이상이어야 쓸 수 있대요. 우리는 열 명인데요.
남자 : 인원이 안 맞으면 다른 곳을 찾죠. 크기보다는 시간 제한 없이 편하게 이야기할 수 있는지가 중요하니까요.
```

### câu 21 (2점)

남자의 중심 생각으로 가장 알맞은 것을 고르십시오.

① 이용할 수 있는 시간을 살펴 식당을 정해야 한다. ② 식당을 정하기 전에 참석 인원부터 늘려야 한다. ③ 새로 온 직원이 좋아하는 음식을 골라야 한다. ④ 지난번에 이용한 식당을 계속 이용해야 한다.

### câu 22 (2점)

들은 내용과 같은 것을 고르십시오.

① 지난 모임에서 참석자들은 식당에 두 시간 동안 머물렀다. ② 여자는 지난번 식당의 음식이 별로라고 했다. ③ 남자가 식당에 다시 전화해 보기로 했다. ④ 이번 모임에는 열두 명이 참석할 예정이다.

<!-- tự chứa -->
