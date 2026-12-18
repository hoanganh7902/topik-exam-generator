Bạn là **thí sinh giỏi của kỳ thi TOPIK I (PBT), ở mức trên cùng của trình độ cấp 1–2 (A1–A2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0085`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T1-0085/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

4, 15, 19, 20, 22, 45, 67

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0085/vong1/luot/giai.json`:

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

# PBT-T1-0085: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 1–4

**Câu lệnh:** 다음을 듣고 <보기>와 같이 물음에 맞는 대답을 고르십시오.

<보기>
가 : 학생입니까?
나 : ____
❶ 네, 학생입니다. ② 아니요, 사과입니다. ③ 네, 학교입니다. ④ 아니요, 책입니다.

### câu 1 (4점)
```
[VOICE | câu 1]
남자 : 이 책도 여기서 팔아요?
```
① 책이 아주 커요. ② 책을 어제 읽었어요. ③ 네, 여기서 팔아요. ④ 책상 위에 있어요.

### câu 2 (4점)
```
[VOICE | câu 2]
여자 : 이 공책은 모두 몇 장이에요?
```
① 작은 공책이에요. ② 한 권에 스무 장이에요. ③ 공책이 세 권이에요. ④ 오늘 아침에 샀어요.

### câu 3 (3점)
```
[VOICE | câu 3]
남자 : 이 위에 누구 안경이 있어요?
```
① 안경이 두 개예요. ② 새 안경을 썼어요. ③ 안경이 여기 있어요. ④ 저 손님 안경이에요.

### câu 4 (3점)
```
[VOICE | câu 4]
여자 : 이 지도는 누구 거예요?
```
① 지도가 아주 작아요. ② 제 친구 거예요. ③ 지도는 천 원이에요. ④ 지도를 보고 있어요.

## Nhóm 15–16

**Câu lệnh:** 다음을 듣고 가장 알맞은 그림을 고르십시오.

### câu 15 (4점)
```
[VOICE | câu 15]
남자 : 북을 어디에 놓을까요?
여자 : 제 앞에 놓아 주세요. 제가 칠 거예요.
```
① [15_1.png] ② [15_2.png] ③ [15_3.png] ④ [15_4.png]
```
[HÌNH | câu 15 | loại A | tệp 15_1.png | 715x475 px]
Phần AI vẽ:
  Cảnh chung: phòng câu lạc bộ nhạc cụ, hai ghế, một chiếc trống nhỏ đặt được trên giá thấp. Không chữ.
  Nhân vật: nam Hàn trẻ áo xanh, nữ Hàn trẻ áo vàng ngồi ghế bên phải, cùng người và quần áo trong bốn tranh.
  Chi tiết cần đo: nam đang đặt trống ngay trước ghế của chính mình bên trái; trước nữ trống không.
```
```
[HÌNH | câu 15 | loại A | tệp 15_2.png | 715x475 px]
Phần AI vẽ:
  Cảnh chung: như tranh ①.
  Chi tiết cần đo: nam đặt một cây đàn ghi ta trên giá trước mặt nữ; không có trống trước nữ. Không chữ.
```
```
[HÌNH | câu 15 | loại A | tệp 15_3.png | 715x475 px]
Phần AI vẽ:
  Cảnh chung: như tranh ①.
  Chi tiết cần đo: nam đặt chiếc trống trên giá thấp ngay trước nữ đang ngồi; nữ cầm hai dùi trống, chuẩn bị đánh. Không chữ.
```
```
[HÌNH | câu 15 | loại A | tệp 15_4.png | 715x475 px]
Phần AI vẽ:
  Cảnh chung: như tranh ①.
  Chi tiết cần đo: nam bê trống ra xa nữ, hướng về cửa; nữ ngồi với khoảng trống trước mặt. Không chữ.
```

### câu 16 (4점)
```
[VOICE | câu 16]
여자 : 빵 위에 뭘 바르고 있어요?
남자 : 꿀을 발라요. 더 맛있어요.
```
① [16_1.png] ② [16_2.png] ③ [16_3.png] ④ [16_4.png]
```
[HÌNH | câu 16 | loại A | tệp 16_1.png | 715x475 px]
Phần AI vẽ:
  Cảnh chung: phòng thực hành nấu ăn, bàn bếp, đĩa bánh mì lát, lọ mật ong mở nắp có mật ong vàng nhìn rõ, dao phết đầu tròn. Không chữ.
  Nhân vật: nam Hàn trẻ tạp dề xanh, nữ Hàn trẻ tạp dề vàng quan sát; cùng người và quần áo ở bốn tranh.
  Chi tiết cần đo: nữ đang phết mật ong lên bánh, nam đứng quan sát, hai tay không cầm đồ.
```
```
[HÌNH | câu 16 | loại A | tệp 16_2.png | 715x475 px]
Phần AI vẽ:
  Cảnh chung: như tranh ①.
  Chi tiết cần đo: nam dùng dao cắt bánh mì thành hai phần, chưa có mật ong trên bánh; nữ quan sát. Không chữ.
```
```
[HÌNH | câu 16 | loại A | tệp 16_3.png | 715x475 px]
Phần AI vẽ:
  Cảnh chung: như tranh ①.
  Chi tiết cần đo: nam dùng thìa khuấy mật ong trong lọ; bánh trên đĩa chưa có mật ong, tay không chạm bánh. Không chữ.
```
```
[HÌNH | câu 16 | loại A | tệp 16_4.png | 715x475 px]
Phần AI vẽ:
  Cảnh chung: như tranh ①.
  Chi tiết cần đo: nam cầm lát bánh bằng tay trái, dùng dao đầu tròn phết mật ong vàng từ lọ lên mặt bánh, nữ quan sát. Không chữ.
```

## Nhóm 17–21

**Câu lệnh:** 다음을 듣고 <보기>와 같이 대화 내용과 같은 것을 고르십시오.

<보기>
가 : 오늘 학교에 가요?
나 : 아니요, 집에서 쉬어요.
❶ 오늘 집에서 쉽니다. ② 오늘 학교에 갑니다. ③ 내일 집에서 쉽니다. ④ 내일 학교에 갑니다.

### câu 17 (3점)
```
[VOICE | câu 17]
여자 : 소풍 갈 때 쓸 가방을 먼저 살까요?
남자 : 집에 큰 가방이 있어요. 물만 사면 돼요.
여자 : 그럼 물 두 병을 사고 집에 가요.
남자 : 네, 가방은 집에서 꺼낼게요.
```
① 남자는 큰 가방을 새로 삽니다. ② 여자는 물을 집에서 가져왔습니다. ③ 두 사람은 물 두 병을 사려고 합니다. ④ 두 사람은 소풍에서 돌아왔습니다.

### câu 18 (3점)
```
[VOICE | câu 18]
남자 : 소풍 때 먹을 빵을 지금 살까요?
여자 : 내일 아침에 사요. 오늘 사면 딱딱해져요.
남자 : 네, 그럼 제가 아침에 이 가게에 올게요.
여자 : 좋아요. 저는 과일을 씻을게요.
```
① 두 사람은 오늘 빵을 삽니다. ② 남자는 집에서 과일을 씻습니다. ③ 남자는 내일 아침에 빵을 삽니다. ④ 여자는 빵을 직접 만들 겁니다.

### câu 19 (3점)
```
[VOICE | câu 19]
여자 : 운동장에서 소풍 갈 사람들 이름을 먼저 확인할까요?
남자 : 버스 번호부터 확인해요. 버스가 두 대라서 잘못 타면 안 돼요.
여자 : 네, 번호를 먼저 보고 이름을 부를게요.
남자 : 저는 사람들과 줄을 서서 기다릴게요.
```
① 여자는 사람들 이름부터 부릅니다. ② 여자는 버스 번호를 먼저 봅니다. ③ 소풍 갈 버스는 한 대입니다. ④ 남자는 사람들 이름을 적습니다.

### câu 20 (3점)
```
[VOICE | câu 20]
남자 : 소풍에서 사진을 찍고 싶어요. 카메라를 빌려 주세요.
여자 : 네, 먼저 켜 보세요. 오래 안 썼어요.
남자 : 잘 되네요. 이걸 가방에 넣어도 돼요?
여자 : 네, 월요일에 반납해 주세요.
```
① 남자는 카메라를 새로 샀습니다. ② 여자는 카메라를 켜 보았습니다. ③ 남자는 오늘 카메라를 반납합니다. ④ 남자는 카메라를 빌렸습니다.

### câu 21 (3점)
```
[VOICE | câu 21]
여자 : 소풍에서 쓸 공을 빌리고 싶은데 지금 받을 수 있어요?
남자 : 창고 안에 있어요. 지금은 담당자가 없어서 문을 못 열어요. 한 시간 후에 다시 오세요.
여자 : 그럼 식당에서 점심을 먹고 올게요. 오후에는 사람이 많아서 일찍 받고 싶어요.
남자 : 네, 오시면 제가 공 두 개를 드릴게요.
```
① 여자는 점심을 먹고 공을 받습니다. ② 여자는 공을 지금 가져갈 수 있습니다. ③ 남자는 식당에서 여자를 기다립니다. ④ 남자는 여자에게 공 한 개를 줍니다.

## Nhóm 22–24

**Câu lệnh:** 다음을 듣고 여자의 중심 생각을 고르십시오.

### câu 22 (3점)
```
[VOICE | câu 22]
남자 : 새 수영 수업에 신청했어요? 인터넷으로 하면 편해서 저는 어제 했어요. 같이 다니면 좋겠네요.
여자 : 아직 안 했어요. 물에 들어가는 게 조금 무서워서 먼저 선생님과 이야기하고 싶어요.
남자 : 홈페이지에 선생님 소개를 읽어 보세요. 수업 사진도 있어요.
여자 : 사진만 보면 잘 모르겠어요. 직접 만나서 제 이야기를 하고 알맞은 반을 고를 거예요.
```
① 인터넷으로 빨리 신청하는 게 좋습니다. ② 친구와 같은 반에서 배우고 싶습니다. ③ 사진이 많은 홈페이지가 좋습니다. ④ 선생님과 상담한 후에 신청하고 싶습니다.

### câu 23 (3점)
```
[VOICE | câu 23]
남자 : 손님이 오니까 큰 식탁을 하나 살까요? 작은 식탁에는 다 못 앉아요.
여자 : 일 년에 한두 번 쓰는데 사면 놓을 데가 없어요. 사지 말고 빌려요.
남자 : 빌리면 다시 반납해야 하니까 좀 귀찮지 않을까요?
여자 : 그래도 잠깐 쓰는 물건을 집에 계속 두고 싶지는 않아요. 이번에는 빌려서 써요.
```
① 가끔 쓰는 큰 물건은 빌리는 게 좋습니다. ② 손님을 더 자주 집에 부르고 싶습니다. ③ 작은 식탁을 여러 개 사는 게 좋습니다. ④ 집 안에 있는 큰 식탁을 바꾸고 싶습니다.

### câu 24 (3점)
```
[VOICE | câu 24]
남자 : 우산 손잡이가 고장 났네요. 새 우산을 하나 사세요. 요즘은 가볍고 예쁜 우산이 많아요.
여자 : 할머니에게 받은 선물이라서 버리고 싶지 않아요. 아직 튼튼하고요.
남자 : 그러면 고쳐서 쓰세요. 그런데 새것을 사는 것보다 돈이 더 들 수도 있어요.
여자 : 알아요. 그래도 할머니 생각이 나는 물건이니까 조금 비싸도 손잡이를 다시 붙여서 쓰고 싶어요.
```
① 고치는 비용은 언제나 싸야 합니다. ② 소중한 물건은 고쳐서 쓰고 싶습니다. ③ 우산은 가벼운 것으로 사야 합니다. ④ 오래된 물건은 모두 버리는 게 좋습니다.

## Nhóm 43–45
**Câu lệnh:** 다음을 읽고 내용이 같은 것을 고르십시오.

### câu 43 (3점)
저는 오늘 미술관에 갑니다. 오전 표는 모두 팔려서 오후 두 시 표를 샀습니다. 그림을 본 후에 미술관 안에서 친구를 만납니다.
① 저는 오전에 그림을 볼 것입니다. ② 저는 오후에 미술관에 갈 것입니다. ③ 저는 친구와 함께 표를 샀습니다. ④ 저는 그림을 보고 집에 바로 갑니다.

### câu 44 (2점)
동생은 혼자 동물원에 갔습니다. 입구에서 지도를 받았습니다. 동생은 지도를 보면서 새가 있는 곳을 찾았습니다.
① 동생은 지도를 보고 길을 찾았습니다. ② 동생은 친구와 동물원에 갔습니다. ③ 동생은 집에서 지도를 가져갔습니다. ④ 동생은 동물원 지도를 팔았습니다.

### câu 45 (3점)
아버지는 아침에 라디오를 들으십니다. 오늘은 기계를 켜는 방법이 나왔습니다. 아버지는 그 방법으로 기계를 켜셨습니다.
① 아버지는 라디오에서 켜는 방법을 들으셨습니다. ② 아버지는 저녁에 라디오를 들으십니다. ③ 아버지는 기계 설명을 쓰셨습니다. ④ 아버지는 새 기계를 끄셨습니다.

## Nhóm 67–68
**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

우리 동네에는 비슷한 집이 많아서 오는 사람이 길을 찾기 어렵습니다. 밤에는 문에 쓴 작은 번호도 잘 안 보입니다. 그래서 주민들은 번호를 크게 써서 문보다 높은 곳에 붙였습니다. 번호를 ( ㉠ ) 낮에는 잘 보여도 밤에는 찾기 어려울 수 있습니다. 그래서 번호 위에 작은 등을 달고 같은 시간에 켭니다. 이제 배달하는 사람도 문 앞까지 오기 전에 길에서 집을 찾을 수 있습니다.

### câu 67 (3점)
㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.
① 크게 써도 ② 크게 쓰러 ③ 크게 쓰려고 ④ 크게 쓰거나

### câu 68 (3점)
윗글의 내용과 같은 것을 고르십시오.
① 사람들은 집 번호를 문 아래에 붙였습니다. ② 사람들은 번호 위의 등을 같은 시간에 켭니다. ③ 배달하는 사람은 집마다 번호를 물어야 합니다. ④ 여기의 집들은 모양이 모두 다릅니다.

<!-- tự chứa -->
