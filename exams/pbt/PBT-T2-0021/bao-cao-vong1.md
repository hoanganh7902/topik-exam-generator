# Báo cáo tổng hợp evals vòng 1: PBT-T2-0021

Ngày: 2026-12-07 | Lần chạy (vòng sửa): 1

**Gửi cho:** bước 4 (soạn bản nháp) để sửa nội dung các mục dưới đây. Chỉ sửa các câu trong phiếu, không viết lại cả đề. Sau khi sửa, gọi lại evals: chỉ câu mới hoặc câu đã sửa được test lại, câu đã pass không test lại.

## Kết luận: CHƯA ĐẠT EVALS VÒNG 1 (chưa pass hết evals)

- Lỗi CHẶN còn mở: **0**
- CẢNH BÁO còn mở (người duyệt quyết): **31**
- Ghi chú: 26

| Tầng 1 kiểm | Kết quả |
|---|---|
| Đủ câu, voice, khối [HÌNH] | ĐẠT |
| Điểm, đáp án, phân bố, độ dài, từ vượt trần | ĐẠT |
| Ngữ pháp vượt cấp 2 | 0 CHẶN, 12 CẢNH BÁO |
| Câu cùng ý với đề khác | 0 cặp nghi ngờ (tầng 2 kết luận) |
| Kiểm bổ sung (ngày–thứ, tổng điểm, cấm nội dung, voice, trùng đề thật) | 0 CHẶN, 14 CẢNH BÁO, 2 ghi chú |
| Hình thức dòng Nhiễu | 5 CẢNH BÁO, 1 ghi chú |
| Cấu trúc câu sắp xếp, câu chèn | ĐẠT |

## Điều kiện đạt evals vòng 1

Pass đủ evals là sang bước 7, không cần người dùng duyệt. Cần đủ mọi điều kiện:

- [x] Tầng 1: mọi câu đã pass
- [ ] Tầng 2: mọi câu đã pass (còn 104 câu chưa: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104)
- [ ] Tầng 3: mọi câu đã pass (còn 104 câu chưa: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104)
- [x] Không còn lỗi CHẶN mở (0)
- [ ] Mọi CẢNH BÁO đã có quyết định chấp nhận hoặc đã sửa kèm lý do (còn 31 chưa)

## 0. Phạm vi test vòng này

- Câu **mới hoặc đã sửa** (được test lại): 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104
- Câu **đã pass, không test lại**: 0 câu
- Tầng 2 cần kiểm các câu: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104
- Tầng 3: chưa mở (tầng trước còn lỗi CHẶN)

## 1. Tóm tắt theo mảng

| Mảng | CHẶN | CẢNH BÁO | Ghi chú |
|---|---|---|---|
| B. Phạm vi kiến thức | 0 | 14 | 24 |
| D. Phân loại trình độ | 0 | 9 | 1 |
| G. Kịch bản voice | 0 | 3 | 0 |
| Khác | 0 | 5 | 1 |

## 2. Phiếu sửa theo câu (việc cho bước 4)

Với mỗi câu: đọc **Vấn đề**, sửa theo **Yêu cầu sửa**. Câu CHẶN phải sửa; câu CẢNH BÁO sửa hoặc ghi lý do chấp nhận để người duyệt quyết.

### câu 1

- **[CẢNH BÁO] G5** (tầng 1): [Nghe] câu 1 có 5 lượt thoại, design-guide nhóm 1–3 quy định 1–3
  - Yêu cầu sửa: Chỉnh số lượt thoại cho đúng nhóm.

### câu 2

- **[CẢNH BÁO] G5** (tầng 1): [Nghe] câu 2 có 4 lượt thoại, design-guide nhóm 1–3 quy định 1–3
  - Yêu cầu sửa: Chỉnh số lượt thoại cho đúng nhóm.

### câu 3

- **[CẢNH BÁO] D5** (tầng 1): câu không có dòng "Nhiễu:"
  - Yêu cầu sửa: Thêm dòng Nhiễu: ghi chiến lược của từng phương án sai.

### câu 18

- **[CẢNH BÁO] B5** (tầng 1): câu 18: mẫu '어서+하' không thấy trong giáo trình: …이번 조별 과제는 각자 잘하는 일을 맡아서 하면 어때?…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 22

- **[CẢNH BÁO] B5** (tầng 1): câu 22: mẫu '게+두' không thấy trong giáo trình: …선배는 처음부터 혼자 일하게 둔다.…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 35

- **[CẢNH BÁO] B5** (tầng 1): câu 35: mẫu '시+었+던+분' không thấy trong giáo trình: …오늘 이 자리에는 그때 이 철도에서 일하셨던 분들도 함…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] G3** (tầng 1): [Nghe] số thuần Hàn '세' đi với đơn vị Hán Hàn '월' trong '세월'
  - Yêu cầu sửa: Đơn vị 월, 원, 층, 년, 호, 학년 đi với số Hán Hàn (일, 이, 삼...).

### câu 36

- **[CẢNH BÁO] B5** (tầng 1): câu 36: mẫu '시+었+던+분' không thấy trong giáo trình: …오늘 이 자리에는 그때 이 철도에서 일하셨던 분들도 함…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] B5** (tầng 1): câu 36: mẫu '었+던+분' không thấy trong giáo trình: …기념식에는 이 철도에서 일했던 분들이 참석하지 못했다.…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 37

- **[CẢNH BÁO] B5** (tầng 1): câu 37: mẫu '는+데+들' không thấy trong giáo trình: …옷을 만드는 데 드는 에너지를 줄이려면 세탁을 자주 해…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 44

- **[CẢNH BÁO] D5** (tầng 1): 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau
  - Yêu cầu sửa: Đổi một nhiễu sang chiến lược khác trong cùng họ (chung.md mục 4) và sửa nhãn cho đúng.

### câu 49

- **[CẢNH BÁO] B5** (tầng 1): câu 49: mẫu '는+채' không thấy trong giáo trình: …규칙이 없는 채로 기술만 앞서가면 가장 큰 피해는 환자…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 50

- **[CẢNH BÁO] B5** (tầng 1): câu 50: mẫu '는+채' không thấy trong giáo trình: …규칙이 없는 채로 기술만 앞서가면 가장 큰 피해는 환자…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 64

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ④
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 79

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ①
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 80

- **[CẢNH BÁO] B5** (tầng 1): câu 80 (Đọc 26): mẫu '는+데+들' không thấy trong giáo trình: …의사가 인공지능을 사용하는 방법을 배우는 데 드는 시간…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 84

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ②
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 85

- **[CẢNH BÁO] B5** (tầng 1): câu 85 (Đọc 31): mẫu '러+가' không thấy trong giáo trình: …캠핑을 하러 가면 불을 피우는 일이 가장 먼저 하는 일…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 87

- **[CẢNH BÁO] D5** (tầng 1): 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau
  - Yêu cầu sửa: Đổi một nhiễu sang chiến lược khác trong cùng họ (chung.md mục 4) và sửa nhãn cho đúng.

### câu 92

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ④
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 96

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '아무도' ở phương án ③
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 98

- **[CẢNH BÁO] B5** (tầng 1): câu 98 (Đọc 44): mẫu '도록+두' không thấy trong giáo trình: …기계를 쓰지 못하는 사람이 스스로 포기하도록 두어야 한…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ①
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 99

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ③
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 100

- **[CẢNH BÁO] B5** (tầng 1): câu 100 (Đọc 46): mẫu '는+쪽' không thấy trong giáo trình: …반대하는 쪽의 걱정을 인정하면서도 제도를 시작해야 한다…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 101

- **[CẢNH BÁO] D5** (tầng 1): 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau
  - Yêu cầu sửa: Đổi một nhiễu sang chiến lược khác trong cùng họ (chung.md mục 4) và sửa nhãn cho đúng.

### câu 104

- **[CẢNH BÁO] D5** (tầng 1): 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau
  - Yêu cầu sửa: Đổi một nhiễu sang chiến lược khác trong cùng họ (chung.md mục 4) và sửa nhãn cho đúng.

## 3. Vấn đề cấp đề (không gắn một câu)

- **[CẢNH BÁO] B4** (tầng 1): [Nghe] từ '시간' là từ khóa đáp án đúng của 4 câu (23, 27, 41, 47); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] B4** (tầng 1): [Nghe] từ '직접' là từ khóa đáp án đúng của 3 câu (16, 17, 31); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] D6** (tầng 1): [Nghe] đáp án đúng là phương án dài nhất ở 26/47 câu (55%)
  - Yêu cầu sửa: Cân lại độ dài các phương án.
- **[CẢNH BÁO] D8** (tầng 1): [Đọc] loại chỗ trống 'khác' chiếm 6/13 câu (46%), tối đa 40%
  - Yêu cầu sửa: Đổi loại chỗ trống ở một số câu.

## 4. CẢNH BÁO cần người duyệt quyết định

| Câu | Mã mục | Vấn đề | Quyết định (sửa / chấp nhận kèm lý do) |
|---|---|---|---|
| đề | B4 | [Nghe] từ '시간' là từ khóa đáp án đúng của 4 câu (23, 27, 41, 47); tối đa 2 | |
| đề | B4 | [Nghe] từ '직접' là từ khóa đáp án đúng của 3 câu (16, 17, 31); tối đa 2 | |
| đề | D6 | [Nghe] đáp án đúng là phương án dài nhất ở 26/47 câu (55%) | |
| đề | D8 | [Đọc] loại chỗ trống 'khác' chiếm 6/13 câu (46%), tối đa 40% | |
| 18 | B5 | câu 18: mẫu '어서+하' không thấy trong giáo trình: …이번 조별 과제는 각자 잘하는 일을 맡아서 하면 어때?… | |
| 22 | B5 | câu 22: mẫu '게+두' không thấy trong giáo trình: …선배는 처음부터 혼자 일하게 둔다.… | |
| 35 | B5 | câu 35: mẫu '시+었+던+분' không thấy trong giáo trình: …오늘 이 자리에는 그때 이 철도에서 일하셨던 분들도 함… | |
| 36 | B5 | câu 36: mẫu '시+었+던+분' không thấy trong giáo trình: …오늘 이 자리에는 그때 이 철도에서 일하셨던 분들도 함… | |
| 36 | B5 | câu 36: mẫu '었+던+분' không thấy trong giáo trình: …기념식에는 이 철도에서 일했던 분들이 참석하지 못했다.… | |
| 37 | B5 | câu 37: mẫu '는+데+들' không thấy trong giáo trình: …옷을 만드는 데 드는 에너지를 줄이려면 세탁을 자주 해… | |
| 49 | B5 | câu 49: mẫu '는+채' không thấy trong giáo trình: …규칙이 없는 채로 기술만 앞서가면 가장 큰 피해는 환자… | |
| 50 | B5 | câu 50: mẫu '는+채' không thấy trong giáo trình: …규칙이 없는 채로 기술만 앞서가면 가장 큰 피해는 환자… | |
| 80 | B5 | câu 80 (Đọc 26): mẫu '는+데+들' không thấy trong giáo trình: …의사가 인공지능을 사용하는 방법을 배우는 데 드는 시간… | |
| 85 | B5 | câu 85 (Đọc 31): mẫu '러+가' không thấy trong giáo trình: …캠핑을 하러 가면 불을 피우는 일이 가장 먼저 하는 일… | |
| 98 | B5 | câu 98 (Đọc 44): mẫu '도록+두' không thấy trong giáo trình: …기계를 쓰지 못하는 사람이 스스로 포기하도록 두어야 한… | |
| 100 | B5 | câu 100 (Đọc 46): mẫu '는+쪽' không thấy trong giáo trình: …반대하는 쪽의 걱정을 인정하면서도 제도를 시작해야 한다… | |
| 35 | G3 | [Nghe] số thuần Hàn '세' đi với đơn vị Hán Hàn '월' trong '세월' | |
| 1 | G5 | [Nghe] câu 1 có 5 lượt thoại, design-guide nhóm 1–3 quy định 1–3 | |
| 2 | G5 | [Nghe] câu 2 có 4 lượt thoại, design-guide nhóm 1–3 quy định 1–3 | |
| 64 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ④ | |
| 79 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ① | |
| 84 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ② | |
| 92 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ④ | |
| 96 | D6 | [Đọc] từ tuyệt đối '아무도' ở phương án ③ | |
| 98 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ① | |
| 99 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ③ | |
| 3 | D5 | câu không có dòng "Nhiễu:" | |
| 44 | D5 | 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau | |
| 87 | D5 | 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau | |
| 101 | D5 | 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau | |
| 104 | D5 | 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau | |

## 5. Ghi chú (chỉ để biết)

- câu đề B3: [Nghe] 11 từ ngoài kho giáo trình: 덮다 (câu 12; KRDICT 중급); 몸속 (câu 39,40; KRDICT 중급); 사진관 (câu 11; KRDICT 중급); 센서 (câu 33,34; KRDICT 고급); 시험장 (câu 15; KRDICT 중급); 영양분 (câu 43,44; KRDICT 중급); 영양사 (câu 25,26; KRDICT 고급); 저희 (câu 8; KRDICT 초급); 전등 (câu 43,44; KRDICT 고급); 페인트 (câu 14; KRDICT 고급); 흐릿 (câu 4; KRDICT không có)
- câu đề B3: [Đọc] 30 từ ngoài kho giáo trình: 개찰구 (câu 96,97; KRDICT 고급); 구급 (câu 84; KRDICT 고급); 내뿜다 (câu 102,103,104; KRDICT 고급); 눈여겨보다 (câu 96,97; KRDICT 고급); 달려오다 (câu 93; KRDICT 중급); 당기다 (câu 95; KRDICT 중급); 되돌아가다 (câu 93; KRDICT 중급); 머금다 (câu 102,103,104; KRDICT 고급); 머뭇거리다 (câu 96,97; KRDICT 중급); 목공 (câu 95; KRDICT 고급); 반듯 (câu 95; KRDICT không có); 삐뚤어지다 (câu 95; KRDICT 고급); 산골 (câu 96,97; KRDICT 고급); 스케이트장 (câu 75,76; KRDICT 중급); 승강장 (câu 96,97; KRDICT 고급); 쓸모 (câu 70; KRDICT 고급); 쓸쓸 (câu 96,97; KRDICT không có); 아스팔트 (câu 102,103,104; KRDICT 중급); 얼음판 (câu 76; KRDICT 중급); 역장 (câu 96,97; KRDICT không có); 옥상 (câu 102,103,104; KRDICT 고급); 이곳 (câu 96,97; KRDICT 초급); 잰 (câu 83; KRDICT không có); 첫날 (câu 95; KRDICT 초급); 캠핑 (câu 85,94; KRDICT 중급); 큰불 (câu 84; KRDICT không có); 텐트 (câu 94; KRDICT 중급); 톱 (câu 95; KRDICT 고급); 한동안 (câu 96,97; KRDICT 중급); 합성 (câu 94; KRDICT 고급)
- câu 93 D3: câu 93 (Đọc 39): mức khó khung 'vừa', độ dài 200 chữ thuộc khoảng 'khó' (kiểm các đòn bẩy khác ở vòng 2)
- câu 4 B1: câu 4: 1/1 từ vượt trần cho phép: 흐릿(ngoài kho)
- câu 8 B1: câu 8: 1/1 từ vượt trần cho phép: 저희(ngoài kho)
- câu 12 B1: câu 12: 1/2 từ vượt trần cho phép: 덮다(ngoài kho)
- câu 14 B1: câu 14: 1/4 từ vượt trần cho phép: 페인트(ngoài kho)
- câu 33 B1: câu 33: 1/5 từ vượt trần cho phép: 센서(ngoài kho)
- câu 34 B1: câu 34: 1/5 từ vượt trần cho phép: 센서(ngoài kho)
- câu 39 B1: câu 39: 1/7 từ vượt trần cho phép: 몸속(ngoài kho)
- câu 40 B1: câu 40: 1/7 từ vượt trần cho phép: 몸속(ngoài kho)
- câu 43 B1: câu 43: 1/8 từ vượt trần cho phép: 전등(ngoài kho)
- câu 44 B1: câu 44: 1/8 từ vượt trần cho phép: 전등(ngoài kho)
- câu 70 B1: câu 70 (Đọc 16): 1/4 từ vượt trần cho phép: 쓸모(ngoài kho)
- câu 83 B1: câu 83 (Đọc 29): 1/6 từ vượt trần cho phép: 잰(ngoài kho)
- câu 84 B1: câu 84 (Đọc 30): 2/6 từ vượt trần cho phép: 구급(ngoài kho), 큰불(ngoài kho)
- câu 85 B1: câu 85 (Đọc 31): 1/6 từ vượt trần cho phép: 캠핑(ngoài kho)
- câu 93 B1: câu 93 (Đọc 39): 2/6 từ vượt trần cho phép: 달려오다(ngoài kho), 되돌아가다(ngoài kho)
- câu 94 B1: câu 94 (Đọc 40): 3/6 từ vượt trần cho phép: 캠핑(ngoài kho), 텐트(ngoài kho), 합성(ngoài kho)
- câu 95 B1: câu 95 (Đọc 41): 6/6 từ vượt trần cho phép: 당기다(ngoài kho), 목공(ngoài kho), 반듯(ngoài kho), 삐뚤어지다(ngoài kho), 첫날(ngoài kho), 톱(ngoài kho)
- câu 96 B1: câu 96 (Đọc 42): 8/24 từ vượt trần cho phép: 개찰구(ngoài kho), 눈여겨보다(ngoài kho), 머뭇거리다(ngoài kho), 산골(ngoài kho), 승강장(ngoài kho), 쓸쓸(ngoài kho), 역장(ngoài kho), 이곳(ngoài kho)
- câu 97 B1: câu 97 (Đọc 43): 8/24 từ vượt trần cho phép: 개찰구(ngoài kho), 눈여겨보다(ngoài kho), 머뭇거리다(ngoài kho), 산골(ngoài kho), 승강장(ngoài kho), 쓸쓸(ngoài kho), 역장(ngoài kho), 이곳(ngoài kho)
- câu 102 B1: câu 102 (Đọc 48): 4/14 từ vượt trần cho phép: 내뿜다(ngoài kho), 머금다(ngoài kho), 아스팔트(ngoài kho), 옥상(ngoài kho)
- câu 103 B1: câu 103 (Đọc 49): 4/14 từ vượt trần cho phép: 내뿜다(ngoài kho), 머금다(ngoài kho), 아스팔트(ngoài kho), 옥상(ngoài kho)
- câu 104 B1: câu 104 (Đọc 50): 4/14 từ vượt trần cho phép: 내뿜다(ngoài kho), 머금다(ngoài kho), 아스팔트(ngoài kho), 옥상(ngoài kho)
- câu 73 D5: 3 nhiễu chỉ dùng một chiến lược (F3); quy tắc: ít nhất 2 chiến lược khác nhau

## 6. Lịch sử các vòng sửa

| Vòng | Ngày | Câu được test | CHẶN | CẢNH BÁO | Ghi chú |
|---|---|---|---|---|---|
| 1 | 2026-12-07 | 104 | 0 | 31 | 26 |

## 7. Chạy lại sau khi sửa

`python3 skill/scripts/b5_run_evals.py PBT-T2-0021` (không dùng -I). Chỉ câu mới hoặc đã sửa được test lại. Tối đa 3 vòng sửa mỗi tầng; quá thì dừng và báo lỗi còn lại.
