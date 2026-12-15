# Báo cáo tổng hợp evals vòng 1: PBT-T2-0018

Ngày: 2026-12-07 | Lần chạy (vòng sửa): 1

**Gửi cho:** bước 4 (soạn bản nháp) để sửa nội dung các mục dưới đây. Chỉ sửa các câu trong phiếu, không viết lại cả đề. Sau khi sửa, gọi lại evals: chỉ câu mới hoặc câu đã sửa được test lại, câu đã pass không test lại.

## Kết luận: CHƯA ĐẠT EVALS VÒNG 1 (chưa pass hết evals)

- Lỗi CHẶN còn mở: **0**
- CẢNH BÁO còn mở (người duyệt quyết): **35**
- Ghi chú: 47

| Tầng 1 kiểm | Kết quả |
|---|---|
| Đủ câu, voice, khối [HÌNH] | ĐẠT |
| Điểm, đáp án, phân bố, độ dài, từ vượt trần | ĐẠT |
| Ngữ pháp vượt cấp 2 | 0 CHẶN, 9 CẢNH BÁO |
| Câu cùng ý với đề khác | 1 cặp nghi ngờ (tầng 2 kết luận) |
| Kiểm bổ sung (ngày–thứ, tổng điểm, cấm nội dung, voice, trùng đề thật) | 0 CHẶN, 23 CẢNH BÁO, 2 ghi chú |
| Hình thức dòng Nhiễu | 2 CẢNH BÁO, 2 ghi chú |
| Cấu trúc câu sắp xếp, câu chèn | ĐẠT |

## Điều kiện đạt evals vòng 1

Pass đủ evals là sang bước 7, không cần người dùng duyệt. Cần đủ mọi điều kiện:

- [x] Tầng 1: mọi câu đã pass
- [ ] Tầng 2: mọi câu đã pass (còn 104 câu chưa: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104)
- [ ] Tầng 3: mọi câu đã pass (còn 104 câu chưa: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104)
- [x] Không còn lỗi CHẶN mở (0)
- [ ] Mọi CẢNH BÁO đã có quyết định chấp nhận hoặc đã sửa kèm lý do (còn 35 chưa)

## 0. Phạm vi test vòng này

- Câu **mới hoặc đã sửa** (được test lại): 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104
- Câu **đã pass, không test lại**: 0 câu
- Tầng 2 cần kiểm các câu: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104
- Tầng 3: chưa mở (tầng trước còn lỗi CHẶN)

## 1. Tóm tắt theo mảng

| Mảng | CHẶN | CẢNH BÁO | Ghi chú |
|---|---|---|---|
| B. Phạm vi kiến thức | 0 | 15 | 42 |
| D. Phân loại trình độ | 0 | 15 | 3 |
| F. Đạo đức | 0 | 2 | 0 |
| J. Chống trùng | 0 | 1 | 0 |
| Khác | 0 | 2 | 2 |

## 2. Phiếu sửa theo câu (việc cho bước 4)

Với mỗi câu: đọc **Vấn đề**, sửa theo **Yêu cầu sửa**. Câu CHẶN phải sửa; câu CẢNH BÁO sửa hoặc ghi lý do chấp nhận để người duyệt quyết.

### câu 3

- **[CẢNH BÁO] D5** (tầng 1): câu không có dòng "Nhiễu:"
  - Yêu cầu sửa: Thêm dòng Nhiễu: ghi chiến lược của từng phương án sai.

### câu 21

- **[CẢNH BÁO] B5** (tầng 1): câu 21: mẫu 'ᆫ다는데' không thấy trong giáo trình: …팀장님, 다음 달부터 서류를 모두 컴퓨터로 낸다는데 종…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 22

- **[CẢNH BÁO] B5** (tầng 1): câu 22: mẫu 'ᆫ다는데' không thấy trong giáo trình: …팀장님, 다음 달부터 서류를 모두 컴퓨터로 낸다는데 종…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 31

- **[CẢNH BÁO] D6** (tầng 1): [Nghe] từ tuyệt đối '모두' ở phương án ①
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 32

- **[CẢNH BÁO] D6** (tầng 1): [Nghe] từ tuyệt đối '모두' ở phương án ④
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 37

- **[CẢNH BÁO] B5** (tầng 1): câu 37: mẫu '겠+다는+분' không thấy trong giáo trình: …과자를 살 때 영양 성분표를 보라고들 하는데, 숫자가 …
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] F1** (tầng 1): [Nghe] từ có thể thuộc chủ đề nhạy cảm '총' trong: 여자 : 가장 먼저 볼 것은 총 내용량이 아니라 일회 제공량입니다. 한 봉지를 두 번에 나
  - Yêu cầu sửa: Xem lại có thuộc danh mục cấm không; nếu có thì đổi.

### câu 38

- **[CẢNH BÁO] B5** (tầng 1): câu 38: mẫu '겠+다는+분' không thấy trong giáo trình: …과자를 살 때 영양 성분표를 보라고들 하는데, 숫자가 …
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] F1** (tầng 1): [Nghe] từ có thể thuộc chủ đề nhạy cảm '총' trong: ① 영양 성분표에서는 총 내용량을 가장 먼저 확인해야 한다.　② 식이 섬유는 하루 기준치에
  - Yêu cầu sửa: Xem lại có thuộc danh mục cấm không; nếu có thì đổi.

### câu 41

- **[CẢNH BÁO] D6** (tầng 1): [Nghe] từ tuyệt đối '모두' ở phương án ②
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 42

- **[CẢNH BÁO] D6** (tầng 1): [Nghe] từ tuyệt đối '반드시' ở phương án ②
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 44

- **[CẢNH BÁO] D6** (tầng 1): [Nghe] từ tuyệt đối '모두' ở phương án ③
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 45

- **[CẢNH BÁO] D5** (tầng 1): 3 nhiễu chỉ dùng một chiến lược (C1); quy tắc: ít nhất 2 chiến lược khác nhau
  - Yêu cầu sửa: Đổi một nhiễu sang chiến lược khác trong cùng họ (chung.md mục 4) và sửa nhãn cho đúng.

### câu 58

- **[CẢNH BÁO] J1** (tầng 1): nghi cùng ý với câu 57 của đề PBT-T2-0019 (điểm giống 1.00); chi tiết trong bao-cao-cung-y.md; mô hình kết luận ở tầng 2
  - Yêu cầu sửa: Viết lại câu cùng ý với đề khác (đổi tình huống, thông tin cần tìm và đáp án đúng, không chỉ đổi cách diễn đạt).

### câu 65

- **[CẢNH BÁO] B5** (tầng 1): câu 65 (Đọc 11): mẫu '어다+놓' không thấy trong giáo trình: …주민들은 깨끗한 상자를 가져다 놓고, 이사나 선물 포장…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 77

- **[CẢNH BÁO] B5** (tầng 1): câu 77 (Đọc 23): mẫu '러+오' không thấy trong giáo trình: …</u> 해마다 꽃을 보러 왔지만 정작 꽃을 제대로 본…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 78

- **[CẢNH BÁO] B5** (tầng 1): câu 78 (Đọc 24): mẫu '러+오' không thấy trong giáo trình: …</u> 해마다 꽃을 보러 왔지만 정작 꽃을 제대로 본…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 80

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ②
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 81

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ①
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 83

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ①
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 86

- **[CẢNH BÁO] B5** (tầng 1): câu 86 (Đọc 32): mẫu 'ᆫ+쪽' không thấy trong giáo trình: …책가도의 특징은 눈에 보이는 모습과 달리 책장의 먼 쪽…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] B5** (tầng 1): câu 86 (Đọc 32): mẫu '은+쪽' không thấy trong giáo trình: …책가도의 특징은 눈에 보이는 모습과 달리 책장의 먼 쪽…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 87

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ④
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 88

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '전혀' ở phương án ①
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 91

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ③
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 102

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ②
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 103

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ①
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

## 3. Vấn đề cấp đề (không gắn một câu)

- **[CẢNH BÁO] B4** (tầng 1): [Nghe] từ '그림' là từ khóa đáp án đúng của 3 câu (33, 45, 46); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] B4** (tầng 1): [Nghe] từ '서민들' là từ khóa đáp án đúng của 3 câu (33, 45, 46); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] B4** (tầng 1): [Nghe] từ '필요한' là từ khóa đáp án đúng của 3 câu (31, 39, 48); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] D6** (tầng 1): [Nghe] đáp án đúng là phương án dài nhất ở 27/47 câu (57%)
  - Yêu cầu sửa: Cân lại độ dài các phương án.
- **[CẢNH BÁO] B4** (tầng 1): [Đọc] từ '마음' là từ khóa đáp án đúng của 4 câu (74, 96, 98, 99); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] B4** (tầng 1): [Đọc] từ '이웃' là từ khóa đáp án đúng của 3 câu (65, 89, 101); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] B4** (tầng 1): [Đọc] từ '제도' là từ khóa đáp án đúng của 3 câu (102, 103, 104); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] D6** (tầng 1): [Đọc] đáp án đúng là phương án dài nhất ở 23/41 câu (56%)
  - Yêu cầu sửa: Cân lại độ dài các phương án.

## 4. CẢNH BÁO cần người duyệt quyết định

| Câu | Mã mục | Vấn đề | Quyết định (sửa / chấp nhận kèm lý do) |
|---|---|---|---|
| đề | B4 | [Nghe] từ '그림' là từ khóa đáp án đúng của 3 câu (33, 45, 46); tối đa 2 | |
| đề | B4 | [Nghe] từ '서민들' là từ khóa đáp án đúng của 3 câu (33, 45, 46); tối đa 2 | |
| đề | B4 | [Nghe] từ '필요한' là từ khóa đáp án đúng của 3 câu (31, 39, 48); tối đa 2 | |
| đề | D6 | [Nghe] đáp án đúng là phương án dài nhất ở 27/47 câu (57%) | |
| đề | B4 | [Đọc] từ '마음' là từ khóa đáp án đúng của 4 câu (74, 96, 98, 99); tối đa 2 | |
| đề | B4 | [Đọc] từ '이웃' là từ khóa đáp án đúng của 3 câu (65, 89, 101); tối đa 2 | |
| đề | B4 | [Đọc] từ '제도' là từ khóa đáp án đúng của 3 câu (102, 103, 104); tối đa 2 | |
| đề | D6 | [Đọc] đáp án đúng là phương án dài nhất ở 23/41 câu (56%) | |
| 21 | B5 | câu 21: mẫu 'ᆫ다는데' không thấy trong giáo trình: …팀장님, 다음 달부터 서류를 모두 컴퓨터로 낸다는데 종… | |
| 22 | B5 | câu 22: mẫu 'ᆫ다는데' không thấy trong giáo trình: …팀장님, 다음 달부터 서류를 모두 컴퓨터로 낸다는데 종… | |
| 37 | B5 | câu 37: mẫu '겠+다는+분' không thấy trong giáo trình: …과자를 살 때 영양 성분표를 보라고들 하는데, 숫자가 … | |
| 38 | B5 | câu 38: mẫu '겠+다는+분' không thấy trong giáo trình: …과자를 살 때 영양 성분표를 보라고들 하는데, 숫자가 … | |
| 65 | B5 | câu 65 (Đọc 11): mẫu '어다+놓' không thấy trong giáo trình: …주민들은 깨끗한 상자를 가져다 놓고, 이사나 선물 포장… | |
| 77 | B5 | câu 77 (Đọc 23): mẫu '러+오' không thấy trong giáo trình: …</u> 해마다 꽃을 보러 왔지만 정작 꽃을 제대로 본… | |
| 78 | B5 | câu 78 (Đọc 24): mẫu '러+오' không thấy trong giáo trình: …</u> 해마다 꽃을 보러 왔지만 정작 꽃을 제대로 본… | |
| 86 | B5 | câu 86 (Đọc 32): mẫu 'ᆫ+쪽' không thấy trong giáo trình: …책가도의 특징은 눈에 보이는 모습과 달리 책장의 먼 쪽… | |
| 86 | B5 | câu 86 (Đọc 32): mẫu '은+쪽' không thấy trong giáo trình: …책가도의 특징은 눈에 보이는 모습과 달리 책장의 먼 쪽… | |
| 58 | J1 | nghi cùng ý với câu 57 của đề PBT-T2-0019 (điểm giống 1.00); chi tiết trong bao-cao-cung-y.md; mô hình kết luận ở tầng 2 | |
| 37 | F1 | [Nghe] từ có thể thuộc chủ đề nhạy cảm '총' trong: 여자 : 가장 먼저 볼 것은 총 내용량이 아니라 일회 제공량입니다. 한 봉지를 두 번에 나 | |
| 38 | F1 | [Nghe] từ có thể thuộc chủ đề nhạy cảm '총' trong: ① 영양 성분표에서는 총 내용량을 가장 먼저 확인해야 한다.　② 식이 섬유는 하루 기준치에 | |
| 31 | D6 | [Nghe] từ tuyệt đối '모두' ở phương án ① | |
| 32 | D6 | [Nghe] từ tuyệt đối '모두' ở phương án ④ | |
| 41 | D6 | [Nghe] từ tuyệt đối '모두' ở phương án ② | |
| 42 | D6 | [Nghe] từ tuyệt đối '반드시' ở phương án ② | |
| 44 | D6 | [Nghe] từ tuyệt đối '모두' ở phương án ③ | |
| 80 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ② | |
| 81 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ① | |
| 83 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ① | |
| 87 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ④ | |
| 88 | D6 | [Đọc] từ tuyệt đối '전혀' ở phương án ① | |
| 91 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ③ | |
| 102 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ② | |
| 103 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ① | |
| 3 | D5 | câu không có dòng "Nhiễu:" | |
| 45 | D5 | 3 nhiễu chỉ dùng một chiến lược (C1); quy tắc: ít nhất 2 chiến lược khác nhau | |

## 5. Ghi chú (chỉ để biết)

- câu đề B3: [Nghe] 37 từ ngoài kho giáo trình: 가도 (câu 45,46; KRDICT 고급); 검사실 (câu 11,14; KRDICT không có); 결혼기념일 (câu 2; KRDICT 중급); 결혼식장 (câu 29,30; KRDICT 중급); 교무실 (câu 10; KRDICT 고급); 나들이 (câu 3; KRDICT 고급); 대기실 (câu 11; KRDICT 중급); 두드리다 (câu 39,40; KRDICT 중급); 몸체 (câu 41,42; KRDICT 고급); 민원실 (câu 31,32; KRDICT 고급); 바깥쪽 (câu 45,46; KRDICT 초급); 배송비 (câu 15,23,24; KRDICT 중급); 배움터 (câu 35,36; KRDICT 고급); 버티다 (câu 35,36; KRDICT 중급); 벼루 (câu 45,46; KRDICT 고급); 보완책 (câu 32; KRDICT không có); 비스듬히 (câu 29,30; KRDICT 고급); 빨리다 (câu 23,24; KRDICT 고급); 센서 (câu 41,42; KRDICT 고급); 시들다 (câu 29,30; KRDICT 중급); 쓸모없다 (câu 43,44; KRDICT 중급); 안장 (câu 16; KRDICT 고급); 애벌레 (câu 43,44; KRDICT 고급); 우울감 (câu 49,50; KRDICT 고급); 우편함 (câu 39,40; KRDICT 중급); 원근법 (câu 45,46; KRDICT 고급); 이곳 (câu 35,36; KRDICT 초급); 이끼 (câu 43,44; KRDICT 고급); 작업자 (câu 41,42; KRDICT 고급); 장보기 (câu 3; KRDICT 고급); 저희 (câu 39,40; KRDICT 초급); 주전자 (câu 9; KRDICT 중급); 줄기 (câu 29,30; KRDICT 중급); 책가도 (câu 45,46; KRDICT không có); 초록 (câu 49,50; KRDICT 고급); 행정실 (câu 10; KRDICT không có); 휠체어 (câu 14; KRDICT 중급)
- câu đề B3: [Đọc] 37 từ ngoài kho giáo trình: 가도 (câu 86; KRDICT 고급); 가벼워지다 (câu 90; KRDICT 초급); 거창 (câu 89; KRDICT không có); 계산대 (câu 62; KRDICT 중급); 과학관 (câu 63; KRDICT 중급); 꼬깃꼬깃 (câu 96,97; KRDICT 고급); 낙엽 (câu 88; KRDICT 중급); 눈금 (câu 93; KRDICT 고급); 되풀이 (câu 91; KRDICT 중급); 두드리다 (câu 89; KRDICT 중급); 땅속 (câu 88; KRDICT 중급); 머금다 (câu 88; KRDICT 고급); 메우다 (câu 80; KRDICT 중급); 버티다 (câu 90; KRDICT 중급); 벚꽃 (câu 77,78; KRDICT 고급); 빈터 (câu 81; KRDICT không có); 선명 (câu 84; KRDICT không có); 성장기 (câu 82; KRDICT 고급); 수확물 (câu 100,101; KRDICT không có); 스펀지 (câu 88; KRDICT 중급); 쓸리다 (câu 88; KRDICT 중급); 아랫마을 (câu 88; KRDICT không có); 얽매이다 (câu 84; KRDICT 고급); 오이지 (câu 69; KRDICT 없음); 옥상 (câu 100,101; KRDICT 고급); 우체통 (câu 70; KRDICT 중급); 이거 (câu 96,97; KRDICT 초급); 절임 (câu 69; KRDICT 고급); 줄기 (câu 87; KRDICT 중급); 지난날 (câu 77; KRDICT 중급); 채다 (câu 96,97; KRDICT 고급); 캠핑 (câu 64; KRDICT 중급); 퉁명 (câu 96,97; KRDICT 고급); 포장재 (câu 85; KRDICT 고급); 포장지 (câu 96,97; KRDICT 중급); 하인 (câu 94; KRDICT 고급); 흘러내리다 (câu 88; KRDICT 중급)
- câu 64 D3: câu 64 (Đọc 10): mức khó khung 'vừa', độ dài 19 chữ thuộc khoảng 'dễ' (kiểm các đòn bẩy khác ở vòng 2)
- câu 77 D3: câu 77 (Đọc 23): mức khó khung 'khó', độ dài 278 chữ thuộc khoảng 'dễ' (kiểm các đòn bẩy khác ở vòng 2)
- câu 98 D3: câu 98 (Đọc 44): mức khó khung 'vừa', độ dài 273 chữ thuộc khoảng 'dễ' (kiểm các đòn bẩy khác ở vòng 2)
- câu 3 B1: câu 3: 1/1 từ vượt trần cho phép: 나들이(ngoài kho)
- câu 10 B1: câu 10: 1/2 từ vượt trần cho phép: 교무실(ngoài kho)
- câu 14 B1: câu 14: 1/4 từ vượt trần cho phép: 휠체어(ngoài kho)
- câu 16 B1: câu 16: 1/4 từ vượt trần cho phép: 안장(ngoài kho)
- câu 23 B1: câu 23: 1/2 từ vượt trần cho phép: 빨리다(ngoài kho)
- câu 24 B1: câu 24: 1/2 từ vượt trần cho phép: 빨리다(ngoài kho)
- câu 29 B1: câu 29: 3/4 từ vượt trần cho phép: 비스듬히(ngoài kho), 시들다(ngoài kho), 줄기(ngoài kho)
- câu 30 B1: câu 30: 3/4 từ vượt trần cho phép: 비스듬히(ngoài kho), 시들다(ngoài kho), 줄기(ngoài kho)
- câu 35 B1: câu 35: 3/7 từ vượt trần cho phép: 배움터(ngoài kho), 버티다(ngoài kho), 이곳(ngoài kho)
- câu 36 B1: câu 36: 3/7 từ vượt trần cho phép: 배움터(ngoài kho), 버티다(ngoài kho), 이곳(ngoài kho)
- câu 39 B1: câu 39: 2/7 từ vượt trần cho phép: 두드리다(ngoài kho), 저희(ngoài kho)
- câu 40 B1: câu 40: 2/7 từ vượt trần cho phép: 두드리다(ngoài kho), 저희(ngoài kho)
- câu 41 B1: câu 41: 2/5 từ vượt trần cho phép: 몸체(ngoài kho), 센서(ngoài kho)
- câu 42 B1: câu 42: 2/5 từ vượt trần cho phép: 몸체(ngoài kho), 센서(ngoài kho)
- câu 43 B1: câu 43: 2/8 từ vượt trần cho phép: 쓸모없다(ngoài kho), 이끼(ngoài kho)
- câu 44 B1: câu 44: 2/8 từ vượt trần cho phép: 쓸모없다(ngoài kho), 이끼(ngoài kho)
- câu 45 B1: câu 45: 4/5 từ vượt trần cho phép: 가도(ngoài kho), 벼루(ngoài kho), 원근법(ngoài kho), 책가도(ngoài kho)
- câu 46 B1: câu 46: 4/5 từ vượt trần cho phép: 가도(ngoài kho), 벼루(ngoài kho), 원근법(ngoài kho), 책가도(ngoài kho)
- câu 49 B1: câu 49: 1/10 từ vượt trần cho phép: 초록(ngoài kho)
- câu 50 B1: câu 50: 1/10 từ vượt trần cho phép: 초록(ngoài kho)
- câu 64 B1: câu 64 (Đọc 10): 1/2 từ vượt trần cho phép: 캠핑(ngoài kho)
- câu 69 B1: câu 69 (Đọc 15): 1/4 từ vượt trần cho phép: 절임(ngoài kho)
- câu 70 B1: câu 70 (Đọc 16): 1/4 từ vượt trần cho phép: 우체통(ngoài kho)
- câu 77 B1: câu 77 (Đọc 23): 1/6 từ vượt trần cho phép: 벚꽃(ngoài kho)
- câu 78 B1: câu 78 (Đọc 24): 1/6 từ vượt trần cho phép: 벚꽃(ngoài kho)
- câu 80 B1: câu 80 (Đọc 26): 1/3 từ vượt trần cho phép: 메우다(ngoài kho)
- câu 81 B1: câu 81 (Đọc 27): 1/3 từ vượt trần cho phép: 빈터(ngoài kho)
- câu 84 B1: câu 84 (Đọc 30): 2/6 từ vượt trần cho phép: 선명(ngoài kho), 얽매이다(ngoài kho)
- câu 86 B1: câu 86 (Đọc 32): 1/8 từ vượt trần cho phép: 가도(ngoài kho)
- câu 87 B1: câu 87 (Đọc 33): 1/8 từ vượt trần cho phép: 줄기(ngoài kho)
- câu 88 B1: câu 88 (Đọc 34): 7/8 từ vượt trần cho phép: 낙엽(ngoài kho), 땅속(ngoài kho), 머금다(ngoài kho), 스펀지(ngoài kho), 쓸리다(ngoài kho), 아랫마을(ngoài kho), 흘러내리다(ngoài kho)
- câu 89 B1: câu 89 (Đọc 35): 2/5 từ vượt trần cho phép: 거창(ngoài kho), 두드리다(ngoài kho)
- câu 90 B1: câu 90 (Đọc 36): 2/5 từ vượt trần cho phép: 가벼워지다(ngoài kho), 버티다(ngoài kho)
- câu 91 B1: câu 91 (Đọc 37): 1/5 từ vượt trần cho phép: 되풀이(ngoài kho)
- câu 93 B1: câu 93 (Đọc 39): 1/6 từ vượt trần cho phép: 눈금(ngoài kho)
- câu 94 B1: câu 94 (Đọc 40): 1/6 từ vượt trần cho phép: 하인(ngoài kho)
- câu 96 B1: câu 96 (Đọc 42): 4/24 từ vượt trần cho phép: 꼬깃꼬깃(ngoài kho), 이거(ngoài kho), 채다(ngoài kho), 퉁명(ngoài kho)
- câu 97 B1: câu 97 (Đọc 43): 4/24 từ vượt trần cho phép: 꼬깃꼬깃(ngoài kho), 이거(ngoài kho), 채다(ngoài kho), 퉁명(ngoài kho)
- câu 100 B1: câu 100 (Đọc 46): 1/12 từ vượt trần cho phép: 옥상(ngoài kho)
- câu 101 B1: câu 101 (Đọc 47): 1/12 từ vượt trần cho phép: 옥상(ngoài kho)
- câu 55 D5: 3 nhiễu chỉ dùng một chiến lược (F2); quy tắc: ít nhất 2 chiến lược khác nhau
- câu 56 D5: 3 nhiễu chỉ dùng một chiến lược (F3); quy tắc: ít nhất 2 chiến lược khác nhau

## 6. Lịch sử các vòng sửa

| Vòng | Ngày | Câu được test | CHẶN | CẢNH BÁO | Ghi chú |
|---|---|---|---|---|---|
| 1 | 2026-12-07 | 104 | 0 | 35 | 47 |

## 7. Chạy lại sau khi sửa

`python3 skill/scripts/b5_run_evals.py PBT-T2-0018` (không dùng -I). Chỉ câu mới hoặc đã sửa được test lại. Tối đa 3 vòng sửa mỗi tầng; quá thì dừng và báo lỗi còn lại.
