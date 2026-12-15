# Báo cáo tổng hợp evals vòng 1: PBT-T2-0019

Ngày: 2026-12-07 | Lần chạy (vòng sửa): 1

**Gửi cho:** bước 4 (soạn bản nháp) để sửa nội dung các mục dưới đây. Chỉ sửa các câu trong phiếu, không viết lại cả đề. Sau khi sửa, gọi lại evals: chỉ câu mới hoặc câu đã sửa được test lại, câu đã pass không test lại.

## Kết luận: CHƯA ĐẠT EVALS VÒNG 1 (chưa pass hết evals)

- Lỗi CHẶN còn mở: **0**
- CẢNH BÁO còn mở (người duyệt quyết): **49**
- Ghi chú: 44

| Tầng 1 kiểm | Kết quả |
|---|---|
| Đủ câu, voice, khối [HÌNH] | ĐẠT |
| Điểm, đáp án, phân bố, độ dài, từ vượt trần | ĐẠT |
| Ngữ pháp vượt cấp 2 | 0 CHẶN, 15 CẢNH BÁO |
| Câu cùng ý với đề khác | 1 cặp nghi ngờ (tầng 2 kết luận) |
| Kiểm bổ sung (ngày–thứ, tổng điểm, cấm nội dung, voice, trùng đề thật) | 0 CHẶN, 25 CẢNH BÁO, 4 ghi chú |
| Hình thức dòng Nhiễu | 8 CẢNH BÁO, 3 ghi chú |
| Cấu trúc câu sắp xếp, câu chèn | ĐẠT |

## Điều kiện đạt evals vòng 1

Pass đủ evals là sang bước 7, không cần người dùng duyệt. Cần đủ mọi điều kiện:

- [x] Tầng 1: mọi câu đã pass
- [ ] Tầng 2: mọi câu đã pass (còn 104 câu chưa: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104)
- [ ] Tầng 3: mọi câu đã pass (còn 104 câu chưa: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104)
- [x] Không còn lỗi CHẶN mở (0)
- [ ] Mọi CẢNH BÁO đã có quyết định chấp nhận hoặc đã sửa kèm lý do (còn 49 chưa)

## 0. Phạm vi test vòng này

- Câu **mới hoặc đã sửa** (được test lại): 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104
- Câu **đã pass, không test lại**: 0 câu
- Tầng 2 cần kiểm các câu: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104
- Tầng 3: chưa mở (tầng trước còn lỗi CHẶN)

## 1. Tóm tắt theo mảng

| Mảng | CHẶN | CẢNH BÁO | Ghi chú |
|---|---|---|---|
| B. Phạm vi kiến thức | 0 | 23 | 33 |
| D. Phân loại trình độ | 0 | 12 | 6 |
| F. Đạo đức | 0 | 0 | 2 |
| G. Kịch bản voice | 0 | 5 | 0 |
| J. Chống trùng | 0 | 1 | 0 |
| Khác | 0 | 8 | 3 |

## 2. Phiếu sửa theo câu (việc cho bước 4)

Với mỗi câu: đọc **Vấn đề**, sửa theo **Yêu cầu sửa**. Câu CHẶN phải sửa; câu CẢNH BÁO sửa hoặc ghi lý do chấp nhận để người duyệt quyết.

### câu 3

- **[CẢNH BÁO] G3** (tầng 1): [Nghe] số Hán Hàn '이백' đi với đơn vị thuần Hàn '명' trong '이백 명'
  - Yêu cầu sửa: Đơn vị 시, 시간, 살, 개, 명, 권, 잔, 마리, 병 đi với số thuần Hàn (한, 두, 세...).
- **[CẢNH BÁO] D5** (tầng 1): câu không có dòng "Nhiễu:"
  - Yêu cầu sửa: Thêm dòng Nhiễu: ghi chiến lược của từng phương án sai.

### câu 11

- **[CẢNH BÁO] B5** (tầng 1): câu 11: mẫu '을게' không thấy trong giáo trình: …컵케이크는 내가 집에서 구울게.…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 17

- **[CẢNH BÁO] D6** (tầng 1): [Nghe] từ tuyệt đối '모두' ở phương án ②
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 20

- **[CẢNH BÁO] B5** (tầng 1): câu 20: mẫu '다면+요' không thấy trong giáo trình: …집에서 일해 보려는 회사에 하실 말씀이 있다면요?…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 21

- **[CẢNH BÁO] D6** (tầng 1): [Nghe] từ tuyệt đối '모두' ở phương án ④
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 26

- **[CẢNH BÁO] D6** (tầng 1): [Nghe] từ tuyệt đối '모두' ở phương án ①
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.
- **[CẢNH BÁO] D5** (tầng 1): 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau
  - Yêu cầu sửa: Đổi một nhiễu sang chiến lược khác trong cùng họ (chung.md mục 4) và sửa nhãn cho đúng.

### câu 28

- **[CẢNH BÁO] D6** (tầng 1): [Nghe] từ tuyệt đối '전혀' ở phương án ④
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 29

- **[CẢNH BÁO] B5** (tầng 1): câu 29: mẫu '려는+분' không thấy trong giáo trình: …요즘은 직접 도배를 해 보려는 분들도 많은데 작은 방부…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 30

- **[CẢNH BÁO] B5** (tầng 1): câu 30: mẫu '려는+분' không thấy trong giáo trình: …요즘은 직접 도배를 해 보려는 분들도 많은데 작은 방부…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] D5** (tầng 1): 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau
  - Yêu cầu sửa: Đổi một nhiễu sang chiến lược khác trong cùng họ (chung.md mục 4) và sửa nhãn cho đúng.

### câu 31

- **[CẢNH BÁO] B5** (tầng 1): câu 31: mẫu 'ᆫ+쪽' không thấy trong giáo trình: …부족한 쪽부터 채우자는 것입니다.…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 32

- **[CẢNH BÁO] B5** (tầng 1): câu 32: mẫu 'ᆫ+쪽' không thấy trong giáo trình: …부족한 쪽부터 채우자는 것입니다.…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 34

- **[CẢNH BÁO] D6** (tầng 1): [Nghe] từ tuyệt đối '모두' ở phương án ④
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 37

- **[CẢNH BÁO] G5** (tầng 1): [Nghe] câu 37 có 4 lượt thoại, design-guide nhóm 37–38 quy định 2
  - Yêu cầu sửa: Chỉnh số lượt thoại cho đúng nhóm.

### câu 38

- **[CẢNH BÁO] D6** (tầng 1): [Nghe] từ tuyệt đối '모두' ở phương án ④
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 39

- **[CẢNH BÁO] G5** (tầng 1): [Nghe] câu 39 có 4 lượt thoại, design-guide nhóm 39–40 quy định 2
  - Yêu cầu sửa: Chỉnh số lượt thoại cho đúng nhóm.

### câu 41

- **[CẢNH BÁO] B5** (tầng 1): câu 41: mẫu '던+무렵' không thấy trong giáo trình: …한국 영화가 처음 극장에 걸리던 무렵에는 소리가 없는 …
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 42

- **[CẢNH BÁO] B5** (tầng 1): câu 42: mẫu '던+무렵' không thấy trong giáo trình: …한국 영화가 처음 극장에 걸리던 무렵에는 소리가 없는 …
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 43

- **[CẢNH BÁO] G3** (tầng 1): [Nghe] số Hán Hàn '이백' đi với đơn vị thuần Hàn '명' trong '이백 명'
  - Yêu cầu sửa: Đơn vị 시, 시간, 살, 개, 명, 권, 잔, 마리, 병 đi với số thuần Hàn (한, 두, 세...).

### câu 47

- **[CẢNH BÁO] B5** (tầng 1): câu 47: mẫu 'ᆯ+즈음' không thấy trong giáo trình: …처음에는 낯선 소리라서 어색해하시지만, 공연이 끝날 즈…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] G5** (tầng 1): [Nghe] câu 47 có 4 lượt thoại, design-guide nhóm 47–48 quy định 2
  - Yêu cầu sửa: Chỉnh số lượt thoại cho đúng nhóm.

### câu 48

- **[CẢNH BÁO] B5** (tầng 1): câu 48: mẫu 'ᆯ+즈음' không thấy trong giáo trình: …처음에는 낯선 소리라서 어색해하시지만, 공연이 끝날 즈…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] D5** (tầng 1): 3 nhiễu chỉ dùng một chiến lược (K1); quy tắc: ít nhất 2 chiến lược khác nhau
  - Yêu cầu sửa: Đổi một nhiễu sang chiến lược khác trong cùng họ (chung.md mục 4) và sửa nhãn cho đúng.

### câu 57

- **[CẢNH BÁO] J1** (tầng 1): nghi cùng ý với câu 58 của đề PBT-T2-0018 (điểm giống 1.00); chi tiết trong bao-cao-cung-y.md; mô hình kết luận ở tầng 2
  - Yêu cầu sửa: Viết lại câu cùng ý với đề khác (đổi tình huống, thông tin cần tìm và đáp án đúng, không chỉ đổi cách diễn đạt).

### câu 61

- **[CẢNH BÁO] D5** (tầng 1): 3 nhiễu chỉ dùng một chiến lược (B1); quy tắc: ít nhất 2 chiến lược khác nhau
  - Yêu cầu sửa: Đổi một nhiễu sang chiến lược khác trong cùng họ (chung.md mục 4) và sửa nhãn cho đúng.

### câu 76

- **[CẢNH BÁO] D5** (tầng 1): 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau
  - Yêu cầu sửa: Đổi một nhiễu sang chiến lược khác trong cùng họ (chung.md mục 4) và sửa nhãn cho đúng.

### câu 78

- **[CẢNH BÁO] D5** (tầng 1): 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau
  - Yêu cầu sửa: Đổi một nhiễu sang chiến lược khác trong cùng họ (chung.md mục 4) và sửa nhãn cho đúng.

### câu 82

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ②
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 83

- **[CẢNH BÁO] B8** (tầng 1): [Đọc] số Hán Hàn '일일이' đi với đơn vị thuần Hàn '명' trong '일일이 명'
  - Yêu cầu sửa: Đơn vị 시, 시간, 살, 개, 명, 권, 잔, 마리, 병 đi với số thuần Hàn (한, 두, 세...).
- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '항상' ở phương án ②
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 89

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '반드시' ở phương án ③
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 96

- **[CẢNH BÁO] B5** (tầng 1): câu 96 (Đọc 42): mẫu '느냐고' không thấy trong giáo trình: …아버지는 전화할 때마다 바쁜데 뭘 내려오느냐고만 하셨고…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] B5** (tầng 1): câu 96 (Đọc 42): mẫu '어야+겠+네' không thấy trong giáo trình: …“아이고, 그럼 얼른 가 봐야겠네.…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 97

- **[CẢNH BÁO] B5** (tầng 1): câu 97 (Đọc 43): mẫu '느냐고' không thấy trong giáo trình: …아버지는 전화할 때마다 바쁜데 뭘 내려오느냐고만 하셨고…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] B5** (tầng 1): câu 97 (Đọc 43): mẫu '어야+겠+네' không thấy trong giáo trình: …“아이고, 그럼 얼른 가 봐야겠네.…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- **[CẢNH BÁO] B5** (tầng 1): câu 97 (Đọc 43): mẫu '겠+느냐고' không thấy trong giáo trình: …할머니는 먼저 떡을 먹겠느냐고 물어보고 건넸다.…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 103

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ②
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 104

- **[CẢNH BÁO] D5** (tầng 1): 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau
  - Yêu cầu sửa: Đổi một nhiễu sang chiến lược khác trong cùng họ (chung.md mục 4) và sửa nhãn cho đúng.

## 3. Vấn đề cấp đề (không gắn một câu)

- **[CẢNH BÁO] B4** (tầng 1): [Nghe] từ '관객' là từ khóa đáp án đúng của 3 câu (35, 41, 47); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] B4** (tầng 1): [Nghe] từ '바꿔' là từ khóa đáp án đúng của 3 câu (4, 7, 42); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] B4** (tầng 1): [Nghe] từ '시간' là từ khóa đáp án đúng của 3 câu (7, 17, 36); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] B4** (tầng 1): [Nghe] từ '탐사선' là từ khóa đáp án đúng của 3 câu (39, 40, 50); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] D6** (tầng 1): [Nghe] đáp án đúng là phương án dài nhất ở 26/47 câu (55%)
  - Yêu cầu sửa: Cân lại độ dài các phương án.
- **[CẢNH BÁO] B4** (tầng 1): [Đọc] từ '갯벌' là từ khóa đáp án đúng của 3 câu (102, 103, 104); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] B4** (tầng 1): [Đọc] từ '지역' là từ khóa đáp án đúng của 4 câu (90, 91, 98, 99); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] B4** (tầng 1): [Đọc] từ '함께' là từ khóa đáp án đúng của 4 câu (65, 76, 88, 103); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] D6** (tầng 1): [Đọc] đáp án đúng là phương án dài nhất ở 22/44 câu (50%)
  - Yêu cầu sửa: Cân lại độ dài các phương án.

## 4. CẢNH BÁO cần người duyệt quyết định

| Câu | Mã mục | Vấn đề | Quyết định (sửa / chấp nhận kèm lý do) |
|---|---|---|---|
| đề | B4 | [Nghe] từ '관객' là từ khóa đáp án đúng của 3 câu (35, 41, 47); tối đa 2 | |
| đề | B4 | [Nghe] từ '바꿔' là từ khóa đáp án đúng của 3 câu (4, 7, 42); tối đa 2 | |
| đề | B4 | [Nghe] từ '시간' là từ khóa đáp án đúng của 3 câu (7, 17, 36); tối đa 2 | |
| đề | B4 | [Nghe] từ '탐사선' là từ khóa đáp án đúng của 3 câu (39, 40, 50); tối đa 2 | |
| đề | D6 | [Nghe] đáp án đúng là phương án dài nhất ở 26/47 câu (55%) | |
| đề | B4 | [Đọc] từ '갯벌' là từ khóa đáp án đúng của 3 câu (102, 103, 104); tối đa 2 | |
| đề | B4 | [Đọc] từ '지역' là từ khóa đáp án đúng của 4 câu (90, 91, 98, 99); tối đa 2 | |
| đề | B4 | [Đọc] từ '함께' là từ khóa đáp án đúng của 4 câu (65, 76, 88, 103); tối đa 2 | |
| đề | D6 | [Đọc] đáp án đúng là phương án dài nhất ở 22/44 câu (50%) | |
| 11 | B5 | câu 11: mẫu '을게' không thấy trong giáo trình: …컵케이크는 내가 집에서 구울게.… | |
| 20 | B5 | câu 20: mẫu '다면+요' không thấy trong giáo trình: …집에서 일해 보려는 회사에 하실 말씀이 있다면요?… | |
| 29 | B5 | câu 29: mẫu '려는+분' không thấy trong giáo trình: …요즘은 직접 도배를 해 보려는 분들도 많은데 작은 방부… | |
| 30 | B5 | câu 30: mẫu '려는+분' không thấy trong giáo trình: …요즘은 직접 도배를 해 보려는 분들도 많은데 작은 방부… | |
| 31 | B5 | câu 31: mẫu 'ᆫ+쪽' không thấy trong giáo trình: …부족한 쪽부터 채우자는 것입니다.… | |
| 32 | B5 | câu 32: mẫu 'ᆫ+쪽' không thấy trong giáo trình: …부족한 쪽부터 채우자는 것입니다.… | |
| 41 | B5 | câu 41: mẫu '던+무렵' không thấy trong giáo trình: …한국 영화가 처음 극장에 걸리던 무렵에는 소리가 없는 … | |
| 42 | B5 | câu 42: mẫu '던+무렵' không thấy trong giáo trình: …한국 영화가 처음 극장에 걸리던 무렵에는 소리가 없는 … | |
| 47 | B5 | câu 47: mẫu 'ᆯ+즈음' không thấy trong giáo trình: …처음에는 낯선 소리라서 어색해하시지만, 공연이 끝날 즈… | |
| 48 | B5 | câu 48: mẫu 'ᆯ+즈음' không thấy trong giáo trình: …처음에는 낯선 소리라서 어색해하시지만, 공연이 끝날 즈… | |
| 96 | B5 | câu 96 (Đọc 42): mẫu '느냐고' không thấy trong giáo trình: …아버지는 전화할 때마다 바쁜데 뭘 내려오느냐고만 하셨고… | |
| 96 | B5 | câu 96 (Đọc 42): mẫu '어야+겠+네' không thấy trong giáo trình: …“아이고, 그럼 얼른 가 봐야겠네.… | |
| 97 | B5 | câu 97 (Đọc 43): mẫu '느냐고' không thấy trong giáo trình: …아버지는 전화할 때마다 바쁜데 뭘 내려오느냐고만 하셨고… | |
| 97 | B5 | câu 97 (Đọc 43): mẫu '어야+겠+네' không thấy trong giáo trình: …“아이고, 그럼 얼른 가 봐야겠네.… | |
| 97 | B5 | câu 97 (Đọc 43): mẫu '겠+느냐고' không thấy trong giáo trình: …할머니는 먼저 떡을 먹겠느냐고 물어보고 건넸다.… | |
| 57 | J1 | nghi cùng ý với câu 58 của đề PBT-T2-0018 (điểm giống 1.00); chi tiết trong bao-cao-cung-y.md; mô hình kết luận ở tầng 2 | |
| 3 | G3 | [Nghe] số Hán Hàn '이백' đi với đơn vị thuần Hàn '명' trong '이백 명' | |
| 43 | G3 | [Nghe] số Hán Hàn '이백' đi với đơn vị thuần Hàn '명' trong '이백 명' | |
| 17 | D6 | [Nghe] từ tuyệt đối '모두' ở phương án ② | |
| 21 | D6 | [Nghe] từ tuyệt đối '모두' ở phương án ④ | |
| 26 | D6 | [Nghe] từ tuyệt đối '모두' ở phương án ① | |
| 28 | D6 | [Nghe] từ tuyệt đối '전혀' ở phương án ④ | |
| 34 | D6 | [Nghe] từ tuyệt đối '모두' ở phương án ④ | |
| 38 | D6 | [Nghe] từ tuyệt đối '모두' ở phương án ④ | |
| 37 | G5 | [Nghe] câu 37 có 4 lượt thoại, design-guide nhóm 37–38 quy định 2 | |
| 39 | G5 | [Nghe] câu 39 có 4 lượt thoại, design-guide nhóm 39–40 quy định 2 | |
| 47 | G5 | [Nghe] câu 47 có 4 lượt thoại, design-guide nhóm 47–48 quy định 2 | |
| 83 | B8 | [Đọc] số Hán Hàn '일일이' đi với đơn vị thuần Hàn '명' trong '일일이 명' | |
| 82 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ② | |
| 83 | D6 | [Đọc] từ tuyệt đối '항상' ở phương án ② | |
| 89 | D6 | [Đọc] từ tuyệt đối '반드시' ở phương án ③ | |
| 103 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ② | |
| 3 | D5 | câu không có dòng "Nhiễu:" | |
| 26 | D5 | 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau | |
| 30 | D5 | 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau | |
| 48 | D5 | 3 nhiễu chỉ dùng một chiến lược (K1); quy tắc: ít nhất 2 chiến lược khác nhau | |
| 61 | D5 | 3 nhiễu chỉ dùng một chiến lược (B1); quy tắc: ít nhất 2 chiến lược khác nhau | |
| 76 | D5 | 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau | |
| 78 | D5 | 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau | |
| 104 | D5 | 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau | |

## 5. Ghi chú (chỉ để biết)

- câu đề B3: [Nghe] 14 từ ngoài kho giáo trình: 그거 (câu 16; KRDICT 초급); 너 (câu 11,12; KRDICT 초급); 덮다 (câu 43,44; KRDICT 중급); 변사 (câu 41,42; KRDICT 고급); 부스 (câu 11; KRDICT 없음); 블록 (câu 2; KRDICT không có); 설계도 (câu 29; KRDICT 고급); 수도관 (câu 29; KRDICT 고급); 앨범 (câu 14; KRDICT 초급); 울퉁불퉁 (câu 29,30; KRDICT 고급); 재료비 (câu 11; KRDICT 중급); 탐사선 (câu 39,40,49,50; KRDICT 고급); 프린터 (câu 10; KRDICT 중급); 휴게소 (câu 3; KRDICT 고급)
- câu đề B3: [Đọc] 27 từ ngoài kho giáo trình: 객석 (câu 85; KRDICT 고급); 건드리다 (câu 96,97; KRDICT 중급); 견적 (câu 61; KRDICT 고급); 끌어당기다 (câu 86; KRDICT 중급); 낡다 (câu 65,90; KRDICT 중급); 단단 (câu 102,103,104; KRDICT không có); 머금다 (câu 102,103,104; KRDICT 고급); 무어 (câu 71; KRDICT 고급); 바깥쪽 (câu 86; KRDICT 초급); 박자 (câu 85; KRDICT 고급); 빈집 (câu 65; KRDICT 중급); 시곗바늘 (câu 93; KRDICT 중급); 신문지 (câu 96,97; KRDICT 중급); 쓸쓸 (câu 84; KRDICT không có); 악단 (câu 87; KRDICT 고급); 어수선 (câu 82; KRDICT không có); 자라나다 (câu 102,103,104; KRDICT 중급); 전시장 (câu 95; KRDICT 중급); 점심때 (câu 96,97; KRDICT 중급); 쥐이다 (câu 96,97; KRDICT không có); 짚다 (câu 85; KRDICT 중급); 창밖 (câu 77,78; KRDICT 중급); 탐사선 (câu 83,86; KRDICT 고급); 톱니바퀴 (câu 93; KRDICT 고급); 한동안 (câu 77,78; KRDICT 중급); 핸들 (câu 100,101; KRDICT 중급); 휴게소 (câu 60; KRDICT 고급)
- câu 21 D3: câu 21: mức khó khung 'khó', độ dài 170 chữ thuộc khoảng 'dễ' (kiểm các đòn bẩy khác ở vòng 2)
- câu 79 D3: câu 79 (Đọc 25): mức khó khung 'vừa', độ dài 15 chữ thuộc khoảng 'dễ' (kiểm các đòn bẩy khác ở vòng 2)
- câu 82 D3: câu 82 (Đọc 28): mức khó khung 'vừa', độ dài 133 chữ thuộc khoảng 'dễ' (kiểm các đòn bẩy khác ở vòng 2)
- câu 86 D3: câu 86 (Đọc 32): mức khó khung 'vừa', độ dài 155 chữ thuộc khoảng 'dễ' (kiểm các đòn bẩy khác ở vòng 2)
- câu 88 D3: câu 88 (Đọc 34): mức khó khung 'vừa', độ dài 144 chữ thuộc khoảng 'dễ' (kiểm các đòn bẩy khác ở vòng 2)
- câu 89 D3: câu 89 (Đọc 35): mức khó khung 'vừa', độ dài 163 chữ thuộc khoảng 'khó' (kiểm các đòn bẩy khác ở vòng 2)
- câu 2 B1: câu 2: 1/1 từ vượt trần cho phép: 블록(ngoài kho)
- câu 10 B1: câu 10: 1/2 từ vượt trần cho phép: 프린터(ngoài kho)
- câu 11 B1: câu 11: 2/2 từ vượt trần cho phép: 너(ngoài kho), 부스(ngoài kho)
- câu 12 B1: câu 12: 1/2 từ vượt trần cho phép: 너(ngoài kho)
- câu 14 B1: câu 14: 1/4 từ vượt trần cho phép: 앨범(ngoài kho)
- câu 16 B1: câu 16: 1/4 từ vượt trần cho phép: 그거(ngoài kho)
- câu 29 B1: câu 29: 1/4 từ vượt trần cho phép: 울퉁불퉁(ngoài kho)
- câu 30 B1: câu 30: 1/4 từ vượt trần cho phép: 울퉁불퉁(ngoài kho)
- câu 41 B1: câu 41: 1/5 từ vượt trần cho phép: 변사(ngoài kho)
- câu 42 B1: câu 42: 1/5 từ vượt trần cho phép: 변사(ngoài kho)
- câu 43 B1: câu 43: 1/8 từ vượt trần cho phép: 덮다(ngoài kho)
- câu 44 B1: câu 44: 1/8 từ vượt trần cho phép: 덮다(ngoài kho)
- câu 61 B1: câu 61 (Đọc 7): 1/1 từ vượt trần cho phép: 견적(ngoài kho)
- câu 65 B1: câu 65 (Đọc 11): 2/2 từ vượt trần cho phép: 낡다(ngoài kho), 빈집(ngoài kho)
- câu 71 B1: câu 71 (Đọc 17): 1/4 từ vượt trần cho phép: 무어(ngoài kho)
- câu 77 B1: câu 77 (Đọc 23): 1/6 từ vượt trần cho phép: 창밖(ngoài kho)
- câu 78 B1: câu 78 (Đọc 24): 1/6 từ vượt trần cho phép: 창밖(ngoài kho)
- câu 82 B1: câu 82 (Đọc 28): 1/6 từ vượt trần cho phép: 어수선(ngoài kho)
- câu 84 B1: câu 84 (Đọc 30): 1/6 từ vượt trần cho phép: 쓸쓸(ngoài kho)
- câu 85 B1: câu 85 (Đọc 31): 3/6 từ vượt trần cho phép: 객석(ngoài kho), 박자(ngoài kho), 짚다(ngoài kho)
- câu 86 B1: câu 86 (Đọc 32): 1/8 từ vượt trần cho phép: 끌어당기다(ngoài kho)
- câu 87 B1: câu 87 (Đọc 33): 1/8 từ vượt trần cho phép: 악단(ngoài kho)
- câu 90 B1: câu 90 (Đọc 36): 1/5 từ vượt trần cho phép: 낡다(ngoài kho)
- câu 93 B1: câu 93 (Đọc 39): 2/6 từ vượt trần cho phép: 시곗바늘(ngoài kho), 톱니바퀴(ngoài kho)
- câu 96 B1: câu 96 (Đọc 42): 2/24 từ vượt trần cho phép: 건드리다(ngoài kho), 쥐이다(ngoài kho)
- câu 97 B1: câu 97 (Đọc 43): 2/24 từ vượt trần cho phép: 건드리다(ngoài kho), 쥐이다(ngoài kho)
- câu 100 B1: câu 100 (Đọc 46): 1/12 từ vượt trần cho phép: 핸들(ngoài kho)
- câu 101 B1: câu 101 (Đọc 47): 1/12 từ vượt trần cho phép: 핸들(ngoài kho)
- câu 102 B1: câu 102 (Đọc 48): 3/14 từ vượt trần cho phép: 단단(ngoài kho), 머금다(ngoài kho), 자라나다(ngoài kho)
- câu 103 B1: câu 103 (Đọc 49): 3/14 từ vượt trần cho phép: 단단(ngoài kho), 머금다(ngoài kho), 자라나다(ngoài kho)
- câu 104 B1: câu 104 (Đọc 50): 3/14 từ vượt trần cho phép: 단단(ngoài kho), 머금다(ngoài kho), 자라나다(ngoài kho)
- câu 35 F2: [Nghe] địa danh thật '한국' trong: 남자 : 안녕하십니까? 한국 영화 백 년을 기념하는 이번 영화제의 개막을 알리게 되어 기쁩
- câu 41 F2: [Nghe] địa danh thật '한국' trong: 남자 : 한국 영화가 처음 극장에 걸리던 무렵에는 소리가 없는 영화였습니다. 그런데 극장에
- câu 55 D5: 3 nhiễu chỉ dùng một chiến lược (F3); quy tắc: ít nhất 2 chiến lược khác nhau
- câu 56 D5: 3 nhiễu chỉ dùng một chiến lược (F3); quy tắc: ít nhất 2 chiến lược khác nhau
- câu 73 D5: 3 nhiễu chỉ dùng một chiến lược (F3); quy tắc: ít nhất 2 chiến lược khác nhau

## 6. Lịch sử các vòng sửa

| Vòng | Ngày | Câu được test | CHẶN | CẢNH BÁO | Ghi chú |
|---|---|---|---|---|---|
| 1 | 2026-12-07 | 104 | 0 | 49 | 44 |

## 7. Chạy lại sau khi sửa

`python3 skill/scripts/b5_run_evals.py PBT-T2-0019` (không dùng -I). Chỉ câu mới hoặc đã sửa được test lại. Tối đa 3 vòng sửa mỗi tầng; quá thì dừng và báo lỗi còn lại.
