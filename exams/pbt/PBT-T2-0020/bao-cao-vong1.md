# Báo cáo tổng hợp evals vòng 1: PBT-T2-0020

Ngày: 2026-12-07 | Lần chạy (vòng sửa): 1

**Gửi cho:** bước 4 (soạn bản nháp) để sửa nội dung các mục dưới đây. Chỉ sửa các câu trong phiếu, không viết lại cả đề. Sau khi sửa, gọi lại evals: chỉ câu mới hoặc câu đã sửa được test lại, câu đã pass không test lại.

## Kết luận: CHƯA ĐẠT EVALS VÒNG 1 (chưa pass hết evals)

- Lỗi CHẶN còn mở: **0**
- CẢNH BÁO còn mở (người duyệt quyết): **30**
- Ghi chú: 46

| Tầng 1 kiểm | Kết quả |
|---|---|
| Đủ câu, voice, khối [HÌNH] | ĐẠT |
| Điểm, đáp án, phân bố, độ dài, từ vượt trần | ĐẠT |
| Ngữ pháp vượt cấp 2 | 0 CHẶN, 15 CẢNH BÁO |
| Câu cùng ý với đề khác | 0 cặp nghi ngờ (tầng 2 kết luận) |
| Kiểm bổ sung (ngày–thứ, tổng điểm, cấm nội dung, voice, trùng đề thật) | 0 CHẶN, 12 CẢNH BÁO, 2 ghi chú |
| Hình thức dòng Nhiễu | 3 CẢNH BÁO, 2 ghi chú |
| Cấu trúc câu sắp xếp, câu chèn | ĐẠT |

## Điều kiện đạt evals vòng 1

Pass đủ evals là sang bước 7, không cần người dùng duyệt. Cần đủ mọi điều kiện:

- [x] Tầng 1: mọi câu đã pass
- [ ] Tầng 2: mọi câu đã pass (còn 104 câu chưa: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104)
- [ ] Tầng 3: mọi câu đã pass (còn 104 câu chưa: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104)
- [x] Không còn lỗi CHẶN mở (0)
- [ ] Mọi CẢNH BÁO đã có quyết định chấp nhận hoặc đã sửa kèm lý do (còn 30 chưa)

## 0. Phạm vi test vòng này

- Câu **mới hoặc đã sửa** (được test lại): 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104
- Câu **đã pass, không test lại**: 0 câu
- Tầng 2 cần kiểm các câu: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104
- Tầng 3: chưa mở (tầng trước còn lỗi CHẶN)

## 1. Tóm tắt theo mảng

| Mảng | CHẶN | CẢNH BÁO | Ghi chú |
|---|---|---|---|
| B. Phạm vi kiến thức | 0 | 18 | 42 |
| D. Phân loại trình độ | 0 | 8 | 2 |
| G. Kịch bản voice | 0 | 1 | 0 |
| Khác | 0 | 3 | 2 |

## 2. Phiếu sửa theo câu (việc cho bước 4)

Với mỗi câu: đọc **Vấn đề**, sửa theo **Yêu cầu sửa**. Câu CHẶN phải sửa; câu CẢNH BÁO sửa hoặc ghi lý do chấp nhận để người duyệt quyết.

### câu 3

- **[CẢNH BÁO] D5** (tầng 1): câu không có dòng "Nhiễu:"
  - Yêu cầu sửa: Thêm dòng Nhiễu: ghi chiến lược của từng phương án sai.

### câu 23

- **[CẢNH BÁO] G3** (tầng 1): [Nghe] số Hán Hàn '백이십' đi với đơn vị thuần Hàn '명' trong '백이십 명'
  - Yêu cầu sửa: Đơn vị 시, 시간, 살, 개, 명, 권, 잔, 마리, 병 đi với số thuần Hàn (한, 두, 세...).

### câu 38

- **[CẢNH BÁO] D5** (tầng 1): 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau
  - Yêu cầu sửa: Đổi một nhiễu sang chiến lược khác trong cùng họ (chung.md mục 4) và sửa nhãn cho đúng.

### câu 70

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ②
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 74

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '반드시' ở phương án ④
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 76

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '전혀' ở phương án ③
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.
- **[CẢNH BÁO] D5** (tầng 1): 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau
  - Yêu cầu sửa: Đổi một nhiễu sang chiến lược khác trong cùng họ (chung.md mục 4) và sửa nhãn cho đúng.

### câu 80

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '누구나' ở phương án ③
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 86

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ③
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 88

- **[CẢNH BÁO] B5** (tầng 1): câu 88 (Đọc 34): mẫu '는+쪽' không thấy trong giáo trình: …기름과 어울리는 쪽은 기름때에 붙고 물과 어울리는 쪽은…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 89

- **[CẢNH BÁO] B5** (tầng 1): câu 89 (Đọc 35): mẫu '는+쪽' không thấy trong giáo trình: …그러나 물건을 쓰는 시간이 짧다면 모든 것을 직접 갖는…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 90

- **[CẢNH BÁO] B5** (tầng 1): câu 90 (Đọc 36): mẫu '라+버리' không thấy trong giáo trình: …재활용은 쓰레기를 없애 주는 것이 아니라 버리는 때를 …
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 94

- **[CẢNH BÁO] B5** (tầng 1): câu 94 (Đọc 40): mẫu '여야+하' không thấy trong giáo trình: …( ㉢ ) 이때 새로 쓰는 돌은 옛 돌과 같은 종류여야…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 96

- **[CẢNH BÁO] B5** (tầng 1): câu 96 (Đọc 42): mẫu '잖니' không thấy trong giáo trình: …내일 일찍 일어나야 하잖니.…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] B5** (tầng 1): câu 96 (Đọc 42): mẫu '는+쪽' không thấy trong giáo trình: …앨범의 맨 뒤쪽에는 아직 비어 있는 쪽이 남아 있었다.…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] B5** (tầng 1): câu 96 (Đọc 42): mẫu 'ᆫ+쪽' không thấy trong giáo trình: …내일이 지나면 그 빈 쪽에도 사진 한 장이 들어갈 것이…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 97

- **[CẢNH BÁO] B5** (tầng 1): câu 97 (Đọc 43): mẫu '잖니' không thấy trong giáo trình: …내일 일찍 일어나야 하잖니.…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] B5** (tầng 1): câu 97 (Đọc 43): mẫu '는+쪽' không thấy trong giáo trình: …앨범의 맨 뒤쪽에는 아직 비어 있는 쪽이 남아 있었다.…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] B5** (tầng 1): câu 97 (Đọc 43): mẫu 'ᆫ+쪽' không thấy trong giáo trình: …내일이 지나면 그 빈 쪽에도 사진 한 장이 들어갈 것이…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 98

- **[CẢNH BÁO] B5** (tầng 1): câu 98 (Đọc 44): mẫu '라+줄' không thấy trong giáo trình: …그러므로 새치기를 하는 사람은 단지 시간을 줄이는 것이…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 99

- **[CẢNH BÁO] B5** (tầng 1): câu 99 (Đọc 45): mẫu '라+줄' không thấy trong giáo trình: …그러므로 새치기를 하는 사람은 단지 시간을 줄이는 것이…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 102

- **[CẢNH BÁO] B5** (tầng 1): câu 102 (Đọc 48): mẫu '려다' không thấy trong giáo trình: …갑자기 뛰어든 동물을 피하려다 운전자가 다치는 사고도 …
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 103

- **[CẢNH BÁO] B5** (tầng 1): câu 103 (Đọc 49): mẫu '려다' không thấy trong giáo trình: …갑자기 뛰어든 동물을 피하려다 운전자가 다치는 사고도 …
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ④
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 104

- **[CẢNH BÁO] B5** (tầng 1): câu 104 (Đọc 50): mẫu '려다' không thấy trong giáo trình: …갑자기 뛰어든 동물을 피하려다 운전자가 다치는 사고도 …
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

## 3. Vấn đề cấp đề (không gắn một câu)

- **[CẢNH BÁO] B4** (tầng 1): [Nghe] từ '날짜' là từ khóa đáp án đúng của 3 câu (23, 24, 33); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] B4** (tầng 1): [Nghe] từ '오래' là từ khóa đáp án đúng của 3 câu (16, 31, 37); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] D6** (tầng 1): [Nghe] đáp án đúng là phương án dài nhất ở 24/47 câu (51%)
  - Yêu cầu sửa: Cân lại độ dài các phương án.
- **[CẢNH BÁO] B4** (tầng 1): [Đọc] từ '물건' là từ khóa đáp án đúng của 3 câu (72, 89, 101); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] D6** (tầng 1): [Đọc] đáp án đúng là phương án dài nhất ở 23/42 câu (54%)
  - Yêu cầu sửa: Cân lại độ dài các phương án.

## 4. CẢNH BÁO cần người duyệt quyết định

| Câu | Mã mục | Vấn đề | Quyết định (sửa / chấp nhận kèm lý do) |
|---|---|---|---|
| đề | B4 | [Nghe] từ '날짜' là từ khóa đáp án đúng của 3 câu (23, 24, 33); tối đa 2 | |
| đề | B4 | [Nghe] từ '오래' là từ khóa đáp án đúng của 3 câu (16, 31, 37); tối đa 2 | |
| đề | D6 | [Nghe] đáp án đúng là phương án dài nhất ở 24/47 câu (51%) | |
| đề | B4 | [Đọc] từ '물건' là từ khóa đáp án đúng của 3 câu (72, 89, 101); tối đa 2 | |
| đề | D6 | [Đọc] đáp án đúng là phương án dài nhất ở 23/42 câu (54%) | |
| 88 | B5 | câu 88 (Đọc 34): mẫu '는+쪽' không thấy trong giáo trình: …기름과 어울리는 쪽은 기름때에 붙고 물과 어울리는 쪽은… | |
| 89 | B5 | câu 89 (Đọc 35): mẫu '는+쪽' không thấy trong giáo trình: …그러나 물건을 쓰는 시간이 짧다면 모든 것을 직접 갖는… | |
| 90 | B5 | câu 90 (Đọc 36): mẫu '라+버리' không thấy trong giáo trình: …재활용은 쓰레기를 없애 주는 것이 아니라 버리는 때를 … | |
| 94 | B5 | câu 94 (Đọc 40): mẫu '여야+하' không thấy trong giáo trình: …( ㉢ ) 이때 새로 쓰는 돌은 옛 돌과 같은 종류여야… | |
| 96 | B5 | câu 96 (Đọc 42): mẫu '잖니' không thấy trong giáo trình: …내일 일찍 일어나야 하잖니.… | |
| 96 | B5 | câu 96 (Đọc 42): mẫu '는+쪽' không thấy trong giáo trình: …앨범의 맨 뒤쪽에는 아직 비어 있는 쪽이 남아 있었다.… | |
| 96 | B5 | câu 96 (Đọc 42): mẫu 'ᆫ+쪽' không thấy trong giáo trình: …내일이 지나면 그 빈 쪽에도 사진 한 장이 들어갈 것이… | |
| 97 | B5 | câu 97 (Đọc 43): mẫu '잖니' không thấy trong giáo trình: …내일 일찍 일어나야 하잖니.… | |
| 97 | B5 | câu 97 (Đọc 43): mẫu '는+쪽' không thấy trong giáo trình: …앨범의 맨 뒤쪽에는 아직 비어 있는 쪽이 남아 있었다.… | |
| 97 | B5 | câu 97 (Đọc 43): mẫu 'ᆫ+쪽' không thấy trong giáo trình: …내일이 지나면 그 빈 쪽에도 사진 한 장이 들어갈 것이… | |
| 98 | B5 | câu 98 (Đọc 44): mẫu '라+줄' không thấy trong giáo trình: …그러므로 새치기를 하는 사람은 단지 시간을 줄이는 것이… | |
| 99 | B5 | câu 99 (Đọc 45): mẫu '라+줄' không thấy trong giáo trình: …그러므로 새치기를 하는 사람은 단지 시간을 줄이는 것이… | |
| 102 | B5 | câu 102 (Đọc 48): mẫu '려다' không thấy trong giáo trình: …갑자기 뛰어든 동물을 피하려다 운전자가 다치는 사고도 … | |
| 103 | B5 | câu 103 (Đọc 49): mẫu '려다' không thấy trong giáo trình: …갑자기 뛰어든 동물을 피하려다 운전자가 다치는 사고도 … | |
| 104 | B5 | câu 104 (Đọc 50): mẫu '려다' không thấy trong giáo trình: …갑자기 뛰어든 동물을 피하려다 운전자가 다치는 사고도 … | |
| 23 | G3 | [Nghe] số Hán Hàn '백이십' đi với đơn vị thuần Hàn '명' trong '백이십 명' | |
| 70 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ② | |
| 74 | D6 | [Đọc] từ tuyệt đối '반드시' ở phương án ④ | |
| 76 | D6 | [Đọc] từ tuyệt đối '전혀' ở phương án ③ | |
| 80 | D6 | [Đọc] từ tuyệt đối '누구나' ở phương án ③ | |
| 86 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ③ | |
| 103 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ④ | |
| 3 | D5 | câu không có dòng "Nhiễu:" | |
| 38 | D5 | 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau | |
| 76 | D5 | 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau | |

## 5. Ghi chú (chỉ để biết)

- câu đề B3: [Nghe] 27 từ ngoài kho giáo trình: 계산대 (câu 2; KRDICT 중급); 그거 (câu 31,32; KRDICT 초급); 그날그날 (câu 47,48; KRDICT 중급); 깔다 (câu 49,50; KRDICT 중급); 날갯짓 (câu 43,44; KRDICT 고급); 냉장 (câu 33,34; KRDICT 중급); 단단 (câu 29,30; KRDICT không có); 덜덜 (câu 12; KRDICT 고급); 도려내다 (câu 29,30; KRDICT 고급); 번식 (câu 43,44; KRDICT 고급); 브이 (câu 43,44; KRDICT không có); 서예 (câu 35,36; KRDICT 고급); 수공예품 (câu 15; KRDICT không có); 시들다 (câu 16; KRDICT 중급); 실온 (câu 33,34; KRDICT 고급); 앞바퀴 (câu 12; KRDICT 중급); 앞자리 (câu 43,44; KRDICT 중급); 영양분 (câu 29,30; KRDICT 중급); 예약금 (câu 23; KRDICT 중급); 원장 (câu 25,26; KRDICT 고급); 웨딩홀 (câu 23,24; KRDICT không có); 유리병 (câu 49,50; KRDICT 중급); 이용료 (câu 31,32; KRDICT 중급); 저희 (câu 25,26,27,28; KRDICT 초급); 전시장 (câu 35,36; KRDICT 중급); 포장지 (câu 33,34; KRDICT 중급); 핸들 (câu 12; KRDICT 중급)
- câu đề B3: [Đọc] 33 từ ngoài kho giáo trình: 갈라놓다 (câu 102,103,104; KRDICT 고급); 결혼식장 (câu 63; KRDICT 중급); 기름때 (câu 88; KRDICT 중급); 길목 (câu 102,103,104; KRDICT 고급); 꼭지 (câu 67; KRDICT 고급); 나란히 (câu 92; KRDICT 중급); 낡다 (câu 95,96,97; KRDICT 중급); 내려놓다 (câu 77,78; KRDICT 중급); 너 (câu 96,97; KRDICT 초급); 누리집 (câu 63; KRDICT không có); 단단히 (câu 67; KRDICT 고급); 두루미 (câu 81; KRDICT 중급); 둘러앉다 (câu 77,78; KRDICT 고급); 드릴 (câu 82; KRDICT 중급); 멀쩡 (câu 94; KRDICT không có); 반대쪽 (câu 88; KRDICT 중급); 밥그릇 (câu 77,78; KRDICT 중급); 벗겨지다 (câu 69; KRDICT 중급); 벼루 (câu 85; KRDICT 고급); 새치기 (câu 98,99; KRDICT 중급); 손짓 (câu 95; KRDICT 고급); 슬며시 (câu 96,97; KRDICT 고급); 신문지 (câu 75,76; KRDICT 중급); 안장 (câu 96,97; KRDICT 고급); 알림 (câu 73,74; KRDICT không có); 앞니 (câu 96,97; KRDICT 중급); 앨범 (câu 96,97; KRDICT 초급); 이곳 (câu 66; KRDICT 초급); 이용료 (câu 66; KRDICT 중급); 주무 (câu 96,97; KRDICT 고급); 집밥 (câu 77,78; KRDICT không có); 하늘색 (câu 96,97; KRDICT 초급); 학용품 (câu 66; KRDICT 중급)
- câu 72 D3: câu 72 (Đọc 18): mức khó khung 'vừa', độ dài 105 chữ thuộc khoảng 'dễ' (kiểm các đòn bẩy khác ở vòng 2)
- câu 77 D3: câu 77 (Đọc 23): mức khó khung 'khó', độ dài 267 chữ thuộc khoảng 'dễ' (kiểm các đòn bẩy khác ở vòng 2)
- câu 12 B1: câu 12: 2/2 từ vượt trần cho phép: 덜덜(ngoài kho), 핸들(ngoài kho)
- câu 16 B1: câu 16: 1/4 từ vượt trần cho phép: 시들다(ngoài kho)
- câu 25 B1: câu 25: 2/5 từ vượt trần cho phép: 원장(ngoài kho), 저희(ngoài kho)
- câu 26 B1: câu 26: 2/5 từ vượt trần cho phép: 원장(ngoài kho), 저희(ngoài kho)
- câu 27 B1: câu 27: 1/4 từ vượt trần cho phép: 저희(ngoài kho)
- câu 28 B1: câu 28: 1/4 từ vượt trần cho phép: 저희(ngoài kho)
- câu 29 B1: câu 29: 2/4 từ vượt trần cho phép: 단단(ngoài kho), 도려내다(ngoài kho)
- câu 30 B1: câu 30: 2/4 từ vượt trần cho phép: 단단(ngoài kho), 도려내다(ngoài kho)
- câu 31 B1: câu 31: 1/4 từ vượt trần cho phép: 그거(ngoài kho)
- câu 32 B1: câu 32: 1/4 từ vượt trần cho phép: 그거(ngoài kho)
- câu 33 B1: câu 33: 2/5 từ vượt trần cho phép: 냉장(ngoài kho), 실온(ngoài kho)
- câu 34 B1: câu 34: 2/5 từ vượt trần cho phép: 냉장(ngoài kho), 실온(ngoài kho)
- câu 35 B1: câu 35: 1/7 từ vượt trần cho phép: 서예(ngoài kho)
- câu 36 B1: câu 36: 1/7 từ vượt trần cho phép: 서예(ngoài kho)
- câu 43 B1: câu 43: 3/8 từ vượt trần cho phép: 날갯짓(ngoài kho), 번식(ngoài kho), 브이(ngoài kho)
- câu 44 B1: câu 44: 3/8 từ vượt trần cho phép: 날갯짓(ngoài kho), 번식(ngoài kho), 브이(ngoài kho)
- câu 47 B1: câu 47: 1/4 từ vượt trần cho phép: 그날그날(ngoài kho)
- câu 48 B1: câu 48: 1/4 từ vượt trần cho phép: 그날그날(ngoài kho)
- câu 49 B1: câu 49: 1/10 từ vượt trần cho phép: 깔다(ngoài kho)
- câu 50 B1: câu 50: 1/10 từ vượt trần cho phép: 깔다(ngoài kho)
- câu 63 B1: câu 63 (Đọc 9): 1/2 từ vượt trần cho phép: 누리집(ngoài kho)
- câu 66 B1: câu 66 (Đọc 12): 1/2 từ vượt trần cho phép: 이곳(ngoài kho)
- câu 67 B1: câu 67 (Đọc 13): 2/4 từ vượt trần cho phép: 꼭지(ngoài kho), 단단히(ngoài kho)
- câu 69 B1: câu 69 (Đọc 15): 1/4 từ vượt trần cho phép: 벗겨지다(ngoài kho)
- câu 73 B1: câu 73 (Đọc 19): 1/2 từ vượt trần cho phép: 알림(ngoài kho)
- câu 74 B1: câu 74 (Đọc 20): 1/2 từ vượt trần cho phép: 알림(ngoài kho)
- câu 77 B1: câu 77 (Đọc 23): 3/6 từ vượt trần cho phép: 내려놓다(ngoài kho), 둘러앉다(ngoài kho), 집밥(ngoài kho)
- câu 78 B1: câu 78 (Đọc 24): 3/6 từ vượt trần cho phép: 내려놓다(ngoài kho), 둘러앉다(ngoài kho), 집밥(ngoài kho)
- câu 82 B1: câu 82 (Đọc 28): 1/6 từ vượt trần cho phép: 드릴(ngoài kho)
- câu 85 B1: câu 85 (Đọc 31): 1/6 từ vượt trần cho phép: 벼루(ngoài kho)
- câu 92 B1: câu 92 (Đọc 38): 1/5 từ vượt trần cho phép: 나란히(ngoài kho)
- câu 94 B1: câu 94 (Đọc 40): 1/6 từ vượt trần cho phép: 멀쩡(ngoài kho)
- câu 95 B1: câu 95 (Đọc 41): 2/6 từ vượt trần cho phép: 낡다(ngoài kho), 손짓(ngoài kho)
- câu 96 B1: câu 96 (Đọc 42): 7/24 từ vượt trần cho phép: 낡다(ngoài kho), 너(ngoài kho), 슬며시(ngoài kho), 안장(ngoài kho), 앞니(ngoài kho), 앨범(ngoài kho), 주무(ngoài kho)
- câu 97 B1: câu 97 (Đọc 43): 7/24 từ vượt trần cho phép: 낡다(ngoài kho), 너(ngoài kho), 슬며시(ngoài kho), 안장(ngoài kho), 앞니(ngoài kho), 앨범(ngoài kho), 주무(ngoài kho)
- câu 98 B1: câu 98 (Đọc 44): 1/8 từ vượt trần cho phép: 새치기(ngoài kho)
- câu 99 B1: câu 99 (Đọc 45): 1/8 từ vượt trần cho phép: 새치기(ngoài kho)
- câu 102 B1: câu 102 (Đọc 48): 2/14 từ vượt trần cho phép: 갈라놓다(ngoài kho), 길목(ngoài kho)
- câu 103 B1: câu 103 (Đọc 49): 2/14 từ vượt trần cho phép: 갈라놓다(ngoài kho), 길목(ngoài kho)
- câu 104 B1: câu 104 (Đọc 50): 2/14 từ vượt trần cho phép: 갈라놓다(ngoài kho), 길목(ngoài kho)
- câu 55 D5: 3 nhiễu chỉ dùng một chiến lược (F3); quy tắc: ít nhất 2 chiến lược khác nhau
- câu 56 D5: 3 nhiễu chỉ dùng một chiến lược (F2); quy tắc: ít nhất 2 chiến lược khác nhau

## 6. Lịch sử các vòng sửa

| Vòng | Ngày | Câu được test | CHẶN | CẢNH BÁO | Ghi chú |
|---|---|---|---|---|---|
| 1 | 2026-12-07 | 104 | 0 | 30 | 46 |

## 7. Chạy lại sau khi sửa

`python3 skill/scripts/b5_run_evals.py PBT-T2-0020` (không dùng -I). Chỉ câu mới hoặc đã sửa được test lại. Tối đa 3 vòng sửa mỗi tầng; quá thì dừng và báo lỗi còn lại.
