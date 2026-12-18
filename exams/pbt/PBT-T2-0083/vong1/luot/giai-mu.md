Bạn là **thí sinh giỏi của kỳ thi TOPIK II (PBT), ở mức trên cùng của trình độ cấp 3–6 (B1–C2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T2-0083`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T2-0083/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

26

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T2-0083/vong1/luot/giai.json`:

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

# PBT-T2-0083: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 25–26

**Câu lệnh:** 다음을 듣고 물음에 답하십시오.

```
[VOICE | câu 25–26]
여자 : 나무가 얼마나 튼튼한지 검사하시는군요. 같은 종류의 나무라면 검사 결과도 비슷하게 나오나요?
남자 : 검사 결과가 일치하지는 않습니다. 같은 종류라도 자란 환경과 건조 과정에 따라 강도가 달라지거든요. 저희는 목재 일부를 잘라 기계로 누르면서 변화가 발생하는 순간의 압력을 측정합니다. 크기가 다른 조각을 비교하면 재료의 특성 때문인지 크기 때문인지 구별하기 어렵습니다. 그래서 검사할 부분의 크기를 일정하게 맞추고 습도도 동일한 조건으로 유지합니다. 지난달에는 한 업체가 보내온 조각마다 두께가 달라 검사를 다시 했습니다. 두께를 맞춘 뒤에야 정확하게 비교할 수 있었지요. 비교 기준을 통일하는 것이 중요합니다. 실험 과정의 검증 기준과 조건을 설정해야 합니다.
```

### câu 25 (2점)
남자의 중심 생각으로 가장 알맞은 것을 고르십시오.
① 나무의 종류를 늘려야 검사 결과가 정확해진다. ② 검사 시간을 줄이려면 기계를 도입해야 한다. ③ 나무를 건조하는 과정은 검사 결과와 관련이 없다. ④ 나무를 비교하려면 검사 조건을 일정하게 맞춰야 한다.

### câu 26 (2점)
들은 내용과 같은 것을 고르십시오.
① 같은 종류의 나무는 건조 환경과 관계없이 강하다. ② 남자는 나무에 물을 부어 색의 변화를 기록한다. ③ 지난달 업체가 보낸 나무는 모두 같은 크기였다. ④ 남자는 나무에 변화가 생길 때 누르는 힘을 잰다.

<!-- tự chứa -->
