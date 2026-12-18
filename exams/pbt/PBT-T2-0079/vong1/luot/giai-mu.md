Bạn là **thí sinh giỏi của kỳ thi TOPIK II (PBT), ở mức trên cùng của trình độ cấp 3–6 (B1–C2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T2-0079`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T2-0079/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

92

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T2-0079/vong1/luot/giai.json`:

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

# PBT-T2-0079: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 89–92

**Câu lệnh:** 다음 글의 주제로 가장 알맞은 것을 고르십시오.

### câu 89 (2점)

어려운 일을 맡겠다고 말하면 그 순간에는 좋은 평가를 받을 수 있다. 그러나 약속한 일을 끝내지 않으면 그 좋은 평가는 오래 유지되지 못한다. 반대로 작은 일이라도 끝까지 마무리하는 사람에게는 다음 일을 맡길 수 있다. 자신을 인정받으려면 큰 약속을 거듭하기보다 이미 맡은 일을 완성하는 데 힘을 써야 한다.

① 큰 약속보다 맡은 일을 끝내는 행동이 좋은 평가의 바탕이다. ② 어려운 일을 맡겠다고 자주 말하면 능력이 빨리 발전한다. ③ 다른 사람의 평가를 받으려면 작은 일보다 큰 일을 골라야 한다. ④ 일을 마무리하면 주변 사람에게서 새로운 약속을 받아야 한다.

### câu 90 (2점)

새로운 기술을 배우는 어른은 처음부터 눈에 보이는 성과를 기대하는 경향이 있다. 이미 잘하는 일이 많다 보니 서툰 자기 모습을 견디기 어려운 것이다. 그러나 낯선 손동작이 자연스러워지려면 반복한 경험이 쌓여야 한다. 어제보다 나아진 부분이 당장 보이지 않는다고 방법을 계속 바꾸면 그 경험조차 쌓기 어렵다. 배우는 사람은 성과를 확인하는 일과 함께 아직 익숙하지 않은 시간을 받아들이는 일도 배워야 한다.

① 익숙한 기술을 자주 바꾸면 새 분야에서도 성과가 보장된다. ② 어른은 이미 잘하는 일과 같은 종류의 기술만 배워야 한다. ③ 새 기술을 배울 때는 반복보다 남의 평가를 먼저 받아야 한다. ④ 배움에는 성과가 없는 시기도 견디며 경험을 쌓는 자세가 필요하다.

### câu 91 (2점)

어떤 사건의 수치와 날짜를 정확히 안다고 해서 그 사건을 겪은 사람의 삶까지 이해하는 것은 아니다. 같은 이사라도 누군가에게는 새로운 출발이고 다른 이에게는 소중한 관계를 잃는 경험일 수 있다. 이야기는 이런 차이를 구체적인 목소리와 장면으로 보여 준다. 물론 개인의 이야기가 전체를 대표하는 자료가 될 수는 없다. 그럼에도 이야기를 듣는 일은 사실의 목록만으로 보이지 않던 삶의 의미를 이해하게 한다는 점에서 가치가 있다.

① 이야기는 사실만으로 알기 어려운 경험의 의미를 전한다. ② 개인의 이야기를 충분히 모으면 수치 자료를 대신할 수 있다. ③ 같은 사건을 겪은 사람의 이야기는 비슷해야 가치가 있다. ④ 이야기의 가치는 사건의 날짜를 정확히 기억하는 데 있다.

### câu 92 (2점)

공동 자금을 관리하는 단체는 성과를 알리는 것만으로는 충분하지 않다. 일이 계획과 다를 때 그 원인과 처리 과정을 설명하는 태도도 중요하다. 좋은 결과만 공개하면 구성원들은 불리한 정보가 감추어져 있지는 않은지 의심하게 된다. 반면 잘못된 판단을 인정하고 수정 과정을 확인할 수 있게 하면 실패 자체가 곧 불신으로 이어지지는 않는다. 신뢰는 흠없는 모습을 내세우는 데서가 아니라 판단을 계속 검토할 수 있게 하는 데서 유지된다.

① 단체의 신뢰를 높이려면 실패한 사업의 책임자를 바꿔야 한다. ② 단체의 성과를 자주 알리면 자금 사용에 대한 의문이 사라진다. ③ 신뢰는 단체가 계획한 사업에서 한 번도 실패하지 않아야 유지된다. ④ 불리한 결과와 수정 과정도 확인할 수 있어야 신뢰가 유지된다.

<!-- tự chứa -->
