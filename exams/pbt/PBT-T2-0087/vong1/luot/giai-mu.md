Bạn là **thí sinh giỏi của kỳ thi TOPIK II (PBT), ở mức trên cùng của trình độ cấp 3–6 (B1–C2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T2-0087`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T2-0087/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

40, 94

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T2-0087/vong1/luot/giai.json`:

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

# PBT-T2-0087: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 39–40

**Câu lệnh:** 다음을 듣고 물음에 답하십시오.
**Câu giới thiệu:** 다음은 대담입니다. 잘 듣고 물음에 답하십시오.

```
[VOICE | câu 39–40]
여자 : 나무 악기 공연은 연주자의 손을 가까이서 볼 수 있게 무대를 꾸몄다고 들었습니다. 관객들이 음악뿐 아니라 소리를 만드는 과정도 느끼게 할 계획이군요. 그런데 모두 나무로 만들었다고 해도 소리는 다를 것 같은데, 공연을 볼 때 어떤 점에 주목하면 좋을까요?
남자 : 우선 같은 길이의 나무라도 속이 비어 있는지에 따라 울림이 달라집니다. 이번에는 그런 차이가 잘 드러나는 악기들을 골랐어요. 악기를 만드는 과정은 공연장 밖에 전시하고, 무대에서는 연주에 집중합니다. 객석 앞자리의 높이를 낮춰 손의 움직임을 가리지 않도록 했고요. 제가 악기를 두 개 가져왔는데, 말로만 설명하는 것보다 차례로 두드려 드리는 게 좋겠네요. 길이가 같은 두 악기의 소리를 직접 들으시면 지금 말씀드린 차이가 더 분명해질 겁니다.
```

### câu 39 (2점)
이 대화 뒤에 이어질 내용으로 가장 알맞은 것을 고르십시오.
① 공연장 밖에 전시된 악기의 제작 과정 ② 관객이 손을 보기 쉽게 바꾼 관객 자리의 구조 ③ 이번 공연에 사용할 악기를 고른 이유 ④ 내부 구조가 다른 두 악기의 소리 비교

### câu 40 (2점)
들은 내용과 같은 것을 고르십시오.
① 앞쪽 관객 자리는 연주자의 손을 가리지 않도록 낮췄다. ② 무대에서 연주와 악기 제작을 함께 보여 준다. ③ 같은 길이의 나무 악기는 내부와 관계없이 소리가 같다. ④ 남자는 전시할 악기를 관객과 함께 만들 예정이다.

## Nhóm 93–95

**Câu lệnh:** 주어진 문장이 들어갈 곳으로 가장 알맞은 것을 고르십시오.

### câu 93 (2점)
<보기> 이 과정에서 소리 에너지의 일부가 열로 바뀌어 되돌아오는 소리가 약해진다.

빈 방에서 손뼉을 치면 소리가 한동안 이어진다. (㉠) 매끄러운 벽에 부딪친 소리가 방 안으로 다시 돌아오기 때문이다. (㉡) 같은 방이라도 두꺼운 천으로 벽을 덮으면 이런 울림이 줄어드는데 천은 벽과 구조가 다르다. (㉢) 천의 섬유 사이에는 작은 틈이 많아서 소리가 그 안으로 들어가면 공기가 움직이며 섬유와 마찰을 일으킨다. (㉣) 따라서 밖으로 새는 소리를 막는 것과 별개로 방 안의 울림을 줄이려면 벽면 재료가 소리를 어떻게 받아들이는지도 살펴야 한다.

① ㉠ ② ㉡ ③ ㉢ ④ ㉣

### câu 94 (2점)
<보기> 이처럼 같은 시간에 더 많은 개미가 지나는 그 길에는 같은 물질이 더 많이 쌓여 냄새가 한층 강해진다.

개미는 먹이를 발견한 뒤 집으로 돌아가면서 땅에 냄새를 내는 물질을 남긴다. (㉠) 다른 개미는 그 냄새를 따라 먹이가 있는 곳까지 갈 수 있다. (㉡) 처음에는 개미들이 조금씩 다른 길을 이용하므로 먹이와 집 사이에 냄새가 나는 길이 여러 개 생긴다. (㉢) 그중 짧은 길은 한 번 오가는 데 걸리는 시간이 적어 같은 시간 동안 더 많은 개미가 지나간다. (㉣) 이렇게 냄새가 짙어진 짧은 길로 개미가 모이면서 여러 길 중 하나가 점차 주된 이동 경로로 자리 잡는다.

① ㉠ ② ㉡ ③ ㉢ ④ ㉣

### câu 95 (2점)
<보기> 그러나 내게 더 오래 남은 것은 주인공이 홀로 빈 의자를 정리하는 모습이었다.

영화의 주인공은 마을 축제를 준비하며 공연자를 찾느라 바쁘다. (㉠) 많은 관객은 마지막 공연이 성공하자 함께 웃는 장면을 가장 인상적인 순간으로 꼽는다. (㉡) 화려한 성공과 달리 그 조용한 뒷모습에는 남들의 즐거움을 위해 끝까지 자리를 지키는 사람의 무게가 담겨 있었다. (㉢) 감독은 남들이 돌아간 뒤 남은 일을 맡는 손길을 오래 보여 준다. (㉣) 나는 이 영화가 성과보다 그 성과를 떠받치는 보이지 않는 책임을 묻는 작품이라고 느꼈다.

① ㉠ ② ㉡ ③ ㉢ ④ ㉣

<!-- tự chứa -->
