Bạn là **thí sinh giỏi của kỳ thi TOPIK I (PBT), ở mức trên cùng của trình độ cấp 1–2 (A1–A2)**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0087`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/PBT-T1-0087/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

15, 33, 51, 59

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0087/vong1/luot/giai.json`:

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

# PBT-T1-0087: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)

## Nhóm 15–16

**Câu lệnh:** 다음을 듣고 가장 알맞은 그림을 고르십시오.

### câu 15 (4점)
```
[VOICE | câu 15]
여자 : 벽에 그림을 붙여요?
남자 : 네, 의자 위에 서서 붙여요.
```
① [15_1.png] ② [15_2.png] ③ [15_3.png] ④ [15_4.png]
```
[HÌNH | câu 15 | loại A | tệp 15_1.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Phòng mỹ thuật trung tâm văn hóa, tường trống phía sau, cửa sổ bên phải và một ghế tựa chắc chắn, một bức tranh không chữ.
  Nhân vật: Nam Hàn trẻ áo xanh quần xám, nữ áo vàng đứng cạnh, cùng nhân vật và trang phục trong bốn tranh.
  Chi tiết cần đo: Nam đứng trên sàn, hai tay đang dán bức tranh lên tường; không có chữ.
```
```
[HÌNH | câu 15 | loại A | tệp 15_2.png | 715x475 px]
Phần AI vẽ:
  Cảnh chung: như tranh ①.
  Chi tiết cần đo: Nam đứng trên mặt ghế, hai tay cầm bức tranh đã rời hẳn tường ở trước ngực, cách tường một khoảng rõ ràng; trên phần tường trống phía sau còn các mẩu băng dính đã bóc tranh ra, không có góc tranh nào chạm tường; không có chữ.
```
```
[HÌNH | câu 15 | loại A | tệp 15_3.png | 715x475 px]
Phần AI vẽ:
  Cảnh chung: như tranh ①.
  Chi tiết cần đo: Nam đứng trên mặt ghế, bức tranh nằm phẳng áp sát tường; một tay giữ tranh sát tường, tay kia đang ấn miếng băng dính ở góc trên của tranh vào tường; không cầm tranh rời tường; không có chữ.
```
```
[HÌNH | câu 15 | loại A | tệp 15_4.png | 715x475 px]
Phần AI vẽ:
  Cảnh chung: như tranh ①.
  Chi tiết cần đo: Nam đứng trên mặt ghế cạnh cửa sổ bên phải, hai tay dán bức tranh lên kính cửa sổ; phần tường phía sau vẫn trống; không có chữ.
```

### câu 16 (4점)
```
[VOICE | câu 16]
남자 : 정원에서 뭘 하고 있어요?
여자 : 나무 아래에서 친구하고 함께 춤을 춰요.
```
① [16_1.png] ② [16_2.png] ③ [16_3.png] ④ [16_4.png]
```
[HÌNH | câu 16 | loại A | tệp 16_1.png | 715x475 px]
Phần AI vẽ:
  Cảnh: Vườn trung tâm văn hóa, cây lớn bên trái và khoảng sân trống bên phải.
  Nhân vật: Hai nữ Hàn trẻ, một áo hồng quần đen, một áo trắng quần xanh; cùng nhân vật và trang phục ở cả bốn tranh.
  Chi tiết cần đo: Hai nữ ngồi trên ghế dưới cây trò chuyện, không nhảy múa; không có chữ.
```
```
[HÌNH | câu 16 | loại A | tệp 16_2.png | 715x475 px]
Phần AI vẽ:
  Cảnh chung: như tranh ①.
  Chi tiết cần đo: Nữ áo hồng nhảy một mình dưới cây; bạn áo trắng ngồi xa bên phải; không có chữ.
```
```
[HÌNH | câu 16 | loại A | tệp 16_3.png | 715x475 px]
Phần AI vẽ:
  Cảnh chung: như tranh ①.
  Chi tiết cần đo: Hai nữ cùng nhảy múa dưới tán cây, tay và chân thể hiện động tác nhảy; không có chữ.
```
```
[HÌNH | câu 16 | loại A | tệp 16_4.png | 715x475 px]
Phần AI vẽ:
  Cảnh chung: như tranh ①.
  Chi tiết cần đo: Hai nữ cùng nhảy ngoài sân bên phải, cách xa cây bên trái, hoàn toàn ngoài tán cây; không có chữ.
```

## Nhóm 31–33

**Câu lệnh:** 무엇에 대한 내용입니까? <보기>와 같이 알맞은 것을 고르십시오.

<보기>
저는 학생입니다. 학교에 다닙니다.
❶ 직업 ② 나라 ③ 음식 ④ 운동

### câu 31 (2점)
휴대 전화로 글을 보냅니다. 집 주소도 씁니다.
① 문자 ② 선물 ③ 전화 ④ 사진

### câu 32 (2점)
친구와 두 시에 봅니다. 역 앞에서 차를 마십니다.
① 여행 ② 운동 ③ 만남 ④ 직업

### câu 33 (2점)
형이 새집으로 갔습니다. 어제 이야기를 들었습니다.
① 날짜 ② 이름 ③ 소식 ④ 날씨

## Nhóm 51–52

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

처음 출근하기 전에 길을 알아보면 좋습니다. 지도에서 가까워 보여도 아침에는 길이 복잡할 수 있습니다. ( ㉠ ) 며칠 전에 같은 시간에 가 보세요. 버스에서 내려서 회사 문까지 걸리는 시간도 보세요. 시간을 알면 출근할 때 덜 걱정하게 됩니다. 집에서 나갈 시간도 쉽게 정할 수 있습니다.

### câu 51 (3점)
㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.
① 하지만 ② 따라서 ③ 그러나 ④ 그런데

### câu 52 (2점)
무엇에 대한 내용인지 맞는 것을 고르십시오.
① 회사 근처에서 살 집을 구하는 방법 ② 버스에서 만난 사람과 이야기하는 방법 ③ 첫 출근 전에 가는 길을 확인하는 방법 ④ 아침에 회사에서 할 일을 정하는 방법

## Nhóm 59–60

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

저는 어제 친구 집에서 포도 주스를 마셨습니다. ( ㉠ ) 친구는 컵에 작은 얼음도 넣어 주었습니다. ( ㉡ ) 그 말을 듣고 저는 얼음에서도 포도 맛이 나는 이유를 알았습니다. ( ㉢ ) 얼음이 녹은 후에도 주스 맛은 전혀 달라지지 않았습니다. ( ㉣ ) 저는 늘 물로 만든 얼음을 넣어서 주스가 나중에는 싱거웠습니다. 다음에는 저도 친구처럼 해 보려고 합니다. 집에 돌아와서 남은 주스를 작은 그릇에 담아 냉장고에 넣었습니다.

### câu 59 (2점)
다음 문장이 들어갈 곳으로 가장 알맞은 것을 고르십시오.
“제가 금방 컵에 넣은 얼음은 포도 주스만으로 만들었어요.”
① ㉠ ② ㉡ ③ ㉢ ④ ㉣

### câu 60 (3점)
윗글의 내용과 같은 것을 고르십시오.
① 저는 친구에게 주스를 만드는 법을 가르쳤습니다. ② 친구는 컵에 주스와 함께 물도 넣었습니다. ③ 저는 친구에게 배운 방법을 집에서 해 보았습니다. ④ 친구는 주스를 차갑게 마시는 것을 싫어했습니다.

<!-- tự chứa -->
