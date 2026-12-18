Bạn là **thí sinh giỏi của kỳ thi TOPIK II (PBT), ở mức trên cùng của trình độ cấp 3–6 (B1–C2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T2-0086`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T2-0086/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

98, 99

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T2-0086/vong1/luot/giai.json`:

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

# PBT-T2-0086: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 98–99

**Câu lệnh:** 44. ( )에 들어갈 말로 가장 알맞은 것을 고르십시오. / 45. 윗글의 주제로 가장 알맞은 것을 고르십시오.

선택할 자유를 말할 때 우리는 흔히 가능한 대안의 수를 떠올린다. 그러나 대안이 많다는 사실만으로 선택하는 사람이 자신의 삶을 이끈다고 보기는 어렵다. 누군가가 정해 준 순위에 따라 고른 뒤 결과가 나쁘면 그 순위만 탓하는 경우를 생각해 보자. 이 사람은 선택 버튼을 직접 눌렀지만 무엇을 중요하게 여겼는지 스스로 설명하지 못한다. 반대로 대안이 적어도 자신의 기준을 신중하게 검토하고 결정의 영향을 받아들인다면 선택의 주인이 될 수 있다. 여기서 책임은 ( ). 그것은 결정이 타인에게 미친 영향을 살피고 필요한 수정을 함께 모색하는 태도이다. 따라서 선택의 자유가 실질적인 의미를 얻으려면 결정의 기준과 결과에 대한 응답이 연결되어야 한다. 이 연결이 빠지면 선택의 기회는 늘어나도 삶에 대한 주도권은 커지지 않을 수 있다.

### câu 98 (2점)

① 나쁜 결과를 혼자 견디며 남의 도움을 피하는 태도이다 ② 결과를 함께 살피되 정한 결정은 바꾸지 않는 태도이다 ③ 나쁜 결과를 혼자 견디라는 요구와는 다르다 ④ 결정의 영향보다 남들이 정한 순위를 따지는 태도이다

### câu 99 (2점)

① 선택권은 대안의 수가 많아질수록 반드시 확대된다. ② 선택의 주인이 되려면 자신의 기준과 책임이 필요하다. ③ 결정의 책임은 나쁜 결과를 다른 사람의 도움 없이 감당하는 것이다. ④ 타인의 의견을 듣는 것은 자유를 포기하는 일이다.

<!-- tự chứa -->
