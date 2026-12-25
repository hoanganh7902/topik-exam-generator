Bạn là **thí sinh giỏi của kỳ thi TOPIK I (PBT), ở mức trên cùng của trình độ cấp 1–2 (A1–A2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0090`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T1-0090/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

51, 56, 58, 66

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0090/vong1/luot/giai.json`:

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

# PBT-T1-0090: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 51–52

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

비누는 물에 오래 있으면 작아집니다. 그래서 사용한 후에 잘 말려야 합니다. 작은 구멍이 있는 통은 물이 잘 빠져서 좋습니다. ( ㉠ ) 구멍이 없는 통에는 물이 남습니다. 그런 통은 먼저 물을 버리고 쓰세요. 비누가 물에 닿지 않으면 오래 쓸 수 있습니다.

### câu 51 (3점)
㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.
① 그래서 ② 그러면 ③ 그런데 ④ 그러니까

### câu 52 (2점)
무엇에 대한 내용인지 맞는 것을 고르십시오.
① 손을 깨끗하게 씻는 순서 ② 씻을 때 쓰는 물건을 오래 쓰는 방법 ③ 손을 씻을 때 좋은 물을 고르는 방법 ④ 작은 통을 싸게 살 수 있는 곳

## Nhóm 55–56

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

집에서 일하면 가족과 함께 있는 시간이 많습니다. 하지만 가끔 가족이 말을 걸어서 일을 하기 어렵습니다. 그럴 때는 문에 일하는 시간을 써서 붙여 보세요. ( ㉠ ) 가족도 조용히 기다릴 수 있습니다. 일이 끝난 후에는 문을 열고 가족과 이야기합니다. 이렇게 하면 서로 기분이 나쁘지 않습니다.

### câu 55 (2점)
㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.
① 일하는 시간을 알려 주면 ② 문을 계속 닫고 있으면 ③ 일하는 곳을 자주 바꾸면 ④ 가족과 이야기하지 않으면

### câu 56 (3점)
윗글의 내용과 같은 것을 고르십시오.
① 일을 마치면 문을 열고 가족과 이야기합니다. ② 가족과 이야기한 후에 일을 시작합니다. ③ 일이 끝난 후에도 문을 닫고 있습니다. ④ 가족이 말을 걸면 일을 빨리 마쳐야 합니다.

## Nhóm 57–58

**Câu lệnh:** 다음을 순서에 맞게 배열한 것을 고르십시오.

### câu 57 (3점)
(가) 그래서 서류를 다시 뽑으려고 컴퓨터를 켰습니다.
(나) 그 직원이 서류를 뽑아 주어서 회의에 잘 썼습니다.
(다) 회사에서 서류에 커피를 쏟아서 글씨가 안 보였습니다.
(라) 그런데 컴퓨터가 고장 나서 옆자리 직원에게 부탁했습니다.
① (다)–(라)–(가)–(나) ② (가)–(다)–(라)–(나) ③ (다)–(가)–(나)–(라) ④ (다)–(가)–(라)–(나)

### câu 58 (2점)
(가) 오늘 그 방법으로 제 셔츠에 단추를 달았습니다.
(나) 지난주 어머니께 단추를 다는 방법을 배웠습니다.
(다) 그 셔츠에 처음엔 못 달았지만 세 번 해 보니 잘 됐습니다.
(라) 이렇게 연습해서 혼자 단추를 달 수 있습니다.
① (나)–(가)–(다)–(라) ② (나)–(다)–(가)–(라) ③ (가)–(나)–(다)–(라) ④ (나)–(가)–(라)–(다)

## Nhóm 65–66

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

휴대전화에는 전화번호가 많이 있습니다. 이름이 같은 친구도 있지만 생일은 서로 다릅니다. 이름 옆에 ( ㉠ ) 쉽게 구별할 수 있습니다. 예를 들어 '민수, 3월 5일'처럼 쓰는 것입니다. 이렇게 하면 번호를 잘못 누르지 않고 필요한 친구에게 빨리 연락할 수 있습니다. 친구의 생일을 모르면 먼저 물어보세요. 전화를 걸기 전에 한 번 더 보세요.

### câu 65 (2점)
㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.
① 생일도 함께 적으면 ② 모르는 번호로 전화하면 ③ 휴대전화를 빨리 끄면 ④ 제 전화번호만 쓰면

### câu 66 (3점)
윗글의 내용과 같은 것을 고르십시오.
① 이름이 같은 사람은 번호도 같습니다. ② 생일을 모르면 그 친구에게 물어봐야 합니다. ③ 친구의 생일은 물어보지 말아야 합니다. ④ 전화를 건 후에 번호가 맞는지 봅니다.

<!-- tự chứa -->
