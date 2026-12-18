Bạn là **thí sinh giỏi của kỳ thi TOPIK II (PBT), ở mức trên cùng của trình độ cấp 3–6 (B1–C2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T2-0082`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T2-0082/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

93, 95

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T2-0082/vong1/luot/giai.json`:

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

# PBT-T2-0082: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 93–95
**Câu lệnh:** 주어진 문장이 들어갈 곳으로 가장 알맞은 것을 고르십시오.

### câu 93 (2점)
> 앞서 설명한 두 경로로 온 소리를 따로 듣는 데 필요한 최소 시간 차를 구별 기준이라고 하자.

빈 강당에서 손뼉을 치면 소리가 벽에 부딪혀 반사된다. ( ㉠ ) 이때 귀에는 손에서 직접 온 소리와 벽을 거쳐 온 소리가 모두 도착한다. ( ㉡ ) 이 구별 기준보다 시간 차가 작으면 두 소리는 겹쳐 들려 되돌아온 소리를 구별하기 어렵다. ( ㉢ ) 벽이 멀리 있을수록 소리가 돌아오는 길도 길어져 차이가 커진다. ( ㉣ ) 그래서 먼 벽을 향해 소리를 내면 소리가 반복해서 들리는 현상을 경험하기 쉽다.

① ㉠ ② ㉡ ③ ㉢ ④ ㉣

### câu 94 (2점)
> 이 갈림길에서 연어는 어린 시절 살던 물의 냄새를 구별해 자신이 갈 방향을 고른다.

바다에서 자란 연어는 알을 낳을 때 자신이 태어난 강으로 돌아온다. ( ㉠ ) 강을 따라 올라가면 물길이 여러 갈래로 나뉘는 지점을 만나게 된다. ( ㉡ ) 이 냄새는 흙과 생물에서 나온 성분들이 섞여 만들어지는 것으로 강마다 다르다. ( ㉢ ) 물길이 겉으로 비슷해 보여도 물속에는 서로 다른 정보가 담겨 있는 셈이다. ( ㉣ ) 연어의 귀환을 이해하려면 겉으로 보이는 강의 모양만 살펴서는 안 되는 이유가 여기에 있다.

① ㉠ ② ㉡ ③ ㉢ ④ ㉣

### câu 95 (2점)
> 이처럼 글과 그림이 함께 이야기를 만든다는 사실을 깨닫고 나서야 다시 펼칠 마음이 들었다.

나는 그림책을 읽을 때 그림은 글의 보조 수단이라고 여겼다. ( ㉠ ) 최근 접한 작품도 처음에는 대사에만 주목했다. ( ㉡ ) 그런데 마지막 장에서 글은 친구들의 재회를 전했지만 그림은 인물 사이의 빈 의자를 강조해 떠난 친구의 부재를 느끼게 했다. ( ㉢ ) 실제로 다시 펼쳐 보니 대사에 없는 감정이 그림 곳곳에서 발견되었다. ( ㉣ ) 이제 나는 그림을 담당한 이의 이름도 작가의 이름과 나란히 찾아본다.

① ㉠ ② ㉡ ③ ㉢ ④ ㉣

<!-- tự chứa -->
