Bạn là **thí sinh giỏi của kỳ thi TOPIK II (PBT), ở mức trên cùng của trình độ cấp 3–6 (B1–C2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T2-0081`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T2-0081/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

47, 48, 90

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T2-0081/vong1/luot/giai.json`:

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

# PBT-T2-0081: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 47–48

**Câu lệnh:** 다음을 듣고 물음에 답하십시오. (47. 들은 내용과 같은 것을 고르십시오. / 48. 남자의 태도로 알맞은 것을 고르십시오.)

**Câu giới thiệu:** 다음은 대담입니다. 잘 듣고 물음에 답하십시오.

```
[VOICE | câu 47–48]
여자 : 마을 배 축제의 보존 방식에 대한 논의가 활발합니다. 관광객을 유치하기 위해 경주 전 의식을 축소하고 경주 중심으로 구성하자는 제안인데요. 준비 부담을 줄이고 행사의 효율도 높일 수 있지 않을까요?
남자 : 준비 부담을 줄이려는 취지에는 동의합니다. 다만 그 의식은 단순한 대기 시간이 아닙니다. 강에서 일하다 돌아오지 못한 이웃을 기억하고 안전을 바라는 공동체의 상징이죠. 의식을 폐지하면 속도 경쟁만 남고 축제의 본질이 훼손될 수 있습니다. 관광객의 관심만을 기준으로 전통을 재구성하는 방식은 신중히 검토해야 합니다. 의식에 필요한 물건을 제작할 지원자를 모집하고 준비 역할을 분담하는 대안을 제안합니다. 전통의 의미를 계승하면서 부담도 줄이는 전략이 우선되어야 합니다.
```

### câu 47 (2점)
① 경주 전 의식에는 이웃을 기억하는 의미가 담겨 있다. ② 남자는 의식을 없애고 경주만 보여 주는 데 동의한다. ③ 관광객이 늘면 주민 모두 준비 일을 그만두기로 했다. ④ 의식에 쓰는 물건은 경주가 끝난 뒤에 함께 만든다.

### câu 48 (2점)
① 상대의 주장을 받아들여 의식을 없애는 데 찬성한다. ② 준비를 맡은 주민들을 비판하며 책임을 묻고 있다. ③ 축제 보존이 불가능하다며 논의 자체를 거부한다. ④ 제안의 취지를 이해하나 축제 의미의 약화를 우려한다.

## Nhóm 89–92
**Câu lệnh:** 다음 글의 주제로 가장 알맞은 것을 고르십시오.

### câu 89 (2점)
어려운 일이 쌓여 있을 때 책상 위에 있던 빈 봉투 하나를 버리고도 마음이 가벼워질 수 있다. 주변 전체가 달라진 것은 아니지만 끝나지 않은 일 하나가 사라졌기 때문이다. 머릿속에 남아 있던 부담도 그만큼 줄어든다. 당장 큰일을 해결할 수 없을 때 작은 일을 끝내는 것은 마음의 여유를 되찾는 한 방법이다.

① 마음의 부담을 없애려면 모든 일을 한꺼번에 끝내야 한다. ② 작은 일을 처리하는 시간보다 큰일을 계획하는 시간이 중요하다. ③ 작은 일 하나를 마치는 것도 마음의 부담을 줄이는 데 도움이 된다. ④ 주변을 깨끗하게 정리하면 어려운 일의 해결책이 저절로 나타난다.

### câu 90 (2점)
학생의 답이 틀렸을 때 정답만 알려 주면 비슷한 문제에서 같은 잘못을 반복할 수 있다. 어디에서 생각이 어긋났는지 스스로 찾지 못했기 때문이다. 교사는 해결의 각 단계를 되짚게 하고 잘못된 부분을 바꾸어 다시 풀게 할 필요가 있다. 이 과정에서 학생은 정답 하나보다 다른 문제에도 쓸 수 있는 수정 방법을 배운다.

① 정답을 빨리 외우게 하면 학생의 잘못된 생각을 쉽게 고칠 수 있다. ② 같은 문제를 여러 번 제시하면 해결 과정을 확인할 필요가 없다. ③ 틀린 답을 고치는 과정을 배우는 것이 다른 문제를 풀 때도 유익하다. ④ 교사가 학생의 해결 과정을 대신 작성해야 문제를 반복해서 틀리지 않는다.

### câu 91 (2점)
서로 다른 두 물건을 비교하다 보면 각각을 따로 볼 때 지나쳤던 특징이 보인다. 어느 쪽이 더 좋은지 결정하는 일만이 비교의 목적은 아니다. 쓰는 상황에 따라 장점이 달라지는 이유를 이해할 수도 있다. 그러므로 차이를 곧바로 순위로 바꾸기보다 그 차이가 생긴 배경을 살피면 대상을 더 깊이 이해할 수 있다.

① 비교에서 대상을 정확하게 이해하려면 하나의 기준으로 순위를 정해야 한다. ② 비교는 순위를 정하는 데 그치지 않고 대상의 특성을 이해하는 데도 쓰인다. ③ 비슷한 물건은 차이가 적으므로 비교할 대상으로 선택하지 않는 것이 좋다. ④ 두 물건을 함께 보는 것보다 하나씩 따로 살피는 것이 언제나 효과적이다.

### câu 92 (2점)
익숙한 풍경을 볼 때 우리는 이미 안다고 생각하며 그냥 지나친다. 그러나 매일 보는 담장에도 어제와 다른 그림자가 생긴다. 그 차이가 왜 생겼는지 잠시 생각하면 평범한 길도 새롭게 보인다. 호기심은 멀리 낯선 곳에 가야만 생기는 것이 아니라 익숙한 것에도 아직 모르는 면이 있다고 여기는 태도에서 자란다.

① 호기심을 오래 유지하려면 익숙한 장소를 떠나 새로운 곳에 살아야 한다. ② 익숙한 대상에서도 모르는 면을 찾는 태도가 호기심을 기르는 데 중요하다. ③ 매일 같은 장소에서 변하지 않는 특징을 외우는 것이 관찰의 목적이다. ④ 새로운 경험을 많이 쌓은 사람은 주변의 작은 변화에 관심을 둘 필요가 없다.

<!-- tự chứa -->
