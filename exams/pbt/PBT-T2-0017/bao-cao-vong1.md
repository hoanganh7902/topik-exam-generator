# Báo cáo tổng hợp evals vòng 1: PBT-T2-0017

Ngày: 2026-12-07 | Lần chạy (vòng sửa): 1

**Gửi cho:** bước 4 (soạn bản nháp) để sửa nội dung các mục dưới đây. Chỉ sửa các câu trong phiếu, không viết lại cả đề. Sau khi sửa, gọi lại evals: chỉ câu mới hoặc câu đã sửa được test lại, câu đã pass không test lại.

## Kết luận: CHƯA ĐẠT EVALS VÒNG 1 (chưa pass hết evals)

- Lỗi CHẶN còn mở: **0**
- CẢNH BÁO còn mở (người duyệt quyết): **25**
- Ghi chú: 68

| Tầng 1 kiểm | Kết quả |
|---|---|
| Đủ câu, voice, khối [HÌNH] | ĐẠT |
| Điểm, đáp án, phân bố, độ dài, từ vượt trần | ĐẠT |
| Ngữ pháp vượt cấp 2 | 0 CHẶN, 7 CẢNH BÁO |
| Câu cùng ý với đề khác | 0 cặp nghi ngờ (tầng 2 kết luận) |
| Kiểm bổ sung (ngày–thứ, tổng điểm, cấm nội dung, voice, trùng đề thật) | 0 CHẶN, 16 CẢNH BÁO, 2 ghi chú |
| Hình thức dòng Nhiễu | 2 CẢNH BÁO, 2 ghi chú |
| Cấu trúc câu sắp xếp, câu chèn | ĐẠT |

## Điều kiện đạt evals vòng 1

Pass đủ evals là sang bước 7, không cần người dùng duyệt. Cần đủ mọi điều kiện:

- [x] Tầng 1: mọi câu đã pass
- [ ] Tầng 2: mọi câu đã pass (còn 104 câu chưa: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104)
- [ ] Tầng 3: mọi câu đã pass (còn 104 câu chưa: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104)
- [x] Không còn lỗi CHẶN mở (0)
- [ ] Mọi CẢNH BÁO đã có quyết định chấp nhận hoặc đã sửa kèm lý do (còn 25 chưa)

## 0. Phạm vi test vòng này

- Câu **mới hoặc đã sửa** (được test lại): 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104
- Câu **đã pass, không test lại**: 0 câu
- Tầng 2 cần kiểm các câu: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104
- Tầng 3: chưa mở (tầng trước còn lỗi CHẶN)

## 1. Tóm tắt theo mảng

| Mảng | CHẶN | CẢNH BÁO | Ghi chú |
|---|---|---|---|
| B. Phạm vi kiến thức | 0 | 11 | 59 |
| D. Phân loại trình độ | 0 | 12 | 7 |
| Khác | 0 | 2 | 2 |

## 2. Phiếu sửa theo câu (việc cho bước 4)

Với mỗi câu: đọc **Vấn đề**, sửa theo **Yêu cầu sửa**. Câu CHẶN phải sửa; câu CẢNH BÁO sửa hoặc ghi lý do chấp nhận để người duyệt quyết.

### câu 3

- **[CẢNH BÁO] D5** (tầng 1): câu không có dòng "Nhiễu:"
  - Yêu cầu sửa: Thêm dòng Nhiễu: ghi chiến lược của từng phương án sai.

### câu 31

- **[CẢNH BÁO] B5** (tầng 1): câu 31: mẫu '는+쪽' không thấy trong giáo trình: …그래서 금지하기보다 가게마다 지킬 규칙을 분명히 알리고…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 32

- **[CẢNH BÁO] B5** (tầng 1): câu 32: mẫu '는+쪽' không thấy trong giáo trình: …그래서 금지하기보다 가게마다 지킬 규칙을 분명히 알리고…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 45

- **[CẢNH BÁO] B5** (tầng 1): câu 45: mẫu '은+쪽' không thấy trong giáo trình: …바닷가에서 태어난 새끼 거북은 밝은 쪽으로 가는 습성이…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 46

- **[CẢNH BÁO] B5** (tầng 1): câu 46: mẫu '은+쪽' không thấy trong giáo trình: …바닷가에서 태어난 새끼 거북은 밝은 쪽으로 가는 습성이…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 82

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ②
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.
- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '전혀' ở phương án ①
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 86

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ①
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 89

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '반드시' ở phương án ②
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 91

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '전혀' ở phương án ①
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 97

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '전혀' ở phương án ①
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.
- **[CẢNH BÁO] D5** (tầng 1): 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau
  - Yêu cầu sửa: Đổi một nhiễu sang chiến lược khác trong cùng họ (chung.md mục 4) và sửa nhãn cho đúng.

### câu 98

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '모두' ở phương án ③
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.
- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '누구나' ở phương án ②
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 100

- **[CẢNH BÁO] B5** (tầng 1): câu 100 (Đọc 46): mẫu '는+데+들' không thấy trong giáo trình: …물론 모든 빈 땅을 텃밭으로 바꿀 수는 없고 관리하는 …
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 101

- **[CẢNH BÁO] B5** (tầng 1): câu 101 (Đọc 47): mẫu '는+데+들' không thấy trong giáo trình: …물론 모든 빈 땅을 텃밭으로 바꿀 수는 없고 관리하는 …
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 102

- **[CẢNH BÁO] B5** (tầng 1): câu 102 (Đọc 48): mẫu '는+쪽' không thấy trong giáo trình: …전통 기술이 이어지도록 배우는 사람을 돕는 쪽으로 지원…
  - Yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.

### câu 103

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '누구나' ở phương án ④
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

### câu 104

- **[CẢNH BÁO] D6** (tầng 1): [Đọc] từ tuyệt đối '누구나' ở phương án ①
  - Yêu cầu sửa: Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.

## 3. Vấn đề cấp đề (không gắn một câu)

- **[CẢNH BÁO] B4** (tầng 1): [Nghe] từ '먼저' là từ khóa đáp án đúng của 4 câu (19, 21, 37, 38); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] B4** (tầng 1): [Nghe] từ '직접' là từ khóa đáp án đúng của 3 câu (25, 30, 36); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] D6** (tầng 1): [Nghe] đáp án đúng là phương án dài nhất ở 26/47 câu (55%)
  - Yêu cầu sửa: Cân lại độ dài các phương án.
- **[CẢNH BÁO] B4** (tầng 1): [Đọc] từ '기계' là từ khóa đáp án đúng của 3 câu (74, 80, 99); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] B4** (tầng 1): [Đọc] từ '스스' là từ khóa đáp án đúng của 3 câu (70, 83, 90); tối đa 2
  - Yêu cầu sửa: Đổi từ khóa ở các câu thừa.
- **[CẢNH BÁO] D6** (tầng 1): [Đọc] đáp án đúng là phương án dài nhất ở 25/44 câu (56%)
  - Yêu cầu sửa: Cân lại độ dài các phương án.

## 4. CẢNH BÁO cần người duyệt quyết định

| Câu | Mã mục | Vấn đề | Quyết định (sửa / chấp nhận kèm lý do) |
|---|---|---|---|
| đề | B4 | [Nghe] từ '먼저' là từ khóa đáp án đúng của 4 câu (19, 21, 37, 38); tối đa 2 | |
| đề | B4 | [Nghe] từ '직접' là từ khóa đáp án đúng của 3 câu (25, 30, 36); tối đa 2 | |
| đề | D6 | [Nghe] đáp án đúng là phương án dài nhất ở 26/47 câu (55%) | |
| đề | B4 | [Đọc] từ '기계' là từ khóa đáp án đúng của 3 câu (74, 80, 99); tối đa 2 | |
| đề | B4 | [Đọc] từ '스스' là từ khóa đáp án đúng của 3 câu (70, 83, 90); tối đa 2 | |
| đề | D6 | [Đọc] đáp án đúng là phương án dài nhất ở 25/44 câu (56%) | |
| 31 | B5 | câu 31: mẫu '는+쪽' không thấy trong giáo trình: …그래서 금지하기보다 가게마다 지킬 규칙을 분명히 알리고… | |
| 32 | B5 | câu 32: mẫu '는+쪽' không thấy trong giáo trình: …그래서 금지하기보다 가게마다 지킬 규칙을 분명히 알리고… | |
| 45 | B5 | câu 45: mẫu '은+쪽' không thấy trong giáo trình: …바닷가에서 태어난 새끼 거북은 밝은 쪽으로 가는 습성이… | |
| 46 | B5 | câu 46: mẫu '은+쪽' không thấy trong giáo trình: …바닷가에서 태어난 새끼 거북은 밝은 쪽으로 가는 습성이… | |
| 100 | B5 | câu 100 (Đọc 46): mẫu '는+데+들' không thấy trong giáo trình: …물론 모든 빈 땅을 텃밭으로 바꿀 수는 없고 관리하는 … | |
| 101 | B5 | câu 101 (Đọc 47): mẫu '는+데+들' không thấy trong giáo trình: …물론 모든 빈 땅을 텃밭으로 바꿀 수는 없고 관리하는 … | |
| 102 | B5 | câu 102 (Đọc 48): mẫu '는+쪽' không thấy trong giáo trình: …전통 기술이 이어지도록 배우는 사람을 돕는 쪽으로 지원… | |
| 82 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ② | |
| 82 | D6 | [Đọc] từ tuyệt đối '전혀' ở phương án ① | |
| 86 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ① | |
| 89 | D6 | [Đọc] từ tuyệt đối '반드시' ở phương án ② | |
| 91 | D6 | [Đọc] từ tuyệt đối '전혀' ở phương án ① | |
| 97 | D6 | [Đọc] từ tuyệt đối '전혀' ở phương án ① | |
| 98 | D6 | [Đọc] từ tuyệt đối '모두' ở phương án ③ | |
| 98 | D6 | [Đọc] từ tuyệt đối '누구나' ở phương án ② | |
| 103 | D6 | [Đọc] từ tuyệt đối '누구나' ở phương án ④ | |
| 104 | D6 | [Đọc] từ tuyệt đối '누구나' ở phương án ① | |
| 3 | D5 | câu không có dòng "Nhiễu:" | |
| 97 | D5 | 3 nhiễu chỉ dùng một chiến lược (C3); quy tắc: ít nhất 2 chiến lược khác nhau | |

## 5. Ghi chú (chỉ để biết)

- câu đề B3: [Nghe] 39 từ ngoài kho giáo trình: 계량기 (câu 39,40; KRDICT 고급); 고깃집 (câu 11; KRDICT 중급); 공방 (câu 35,36; KRDICT 고급); 구르다 (câu 49,50; KRDICT 중급); 구슬 (câu 49,50; KRDICT 고급); 군중 (câu 37,38; KRDICT 고급); 낟알 (câu 43,44; KRDICT 고급); 낡다 (câu 29,30; KRDICT 중급); 내려앉다 (câu 43,44; KRDICT 중급); 누리집 (câu 13; KRDICT không có); 도면 (câu 35,36; KRDICT 고급); 두루미 (câu 43,44; KRDICT 중급); 뒷바퀴 (câu 4; KRDICT 중급); 등록비 (câu 21; KRDICT 중급); 레벨 (câu 21,22; KRDICT 중급); 모내기 (câu 33,34; KRDICT 고급); 밤하늘 (câu 45,46; KRDICT 중급); 방전 (câu 23,24; KRDICT không có); 사나흘 (câu 29,30; KRDICT 고급); 송아지 (câu 33,34; KRDICT 중급); 수확량 (câu 45,46; KRDICT 고급); 습성 (câu 45,46; KRDICT 고급); 식권 (câu 14; KRDICT 중급); 윗단 (câu 49,50; KRDICT 고급); 이곳 (câu 35,36,43,44; KRDICT 초급); 자갈 (câu 39,40; KRDICT 고급); 작업대 (câu 29,30; KRDICT 고급); 재료비 (câu 35,36; KRDICT 중급); 저쪽 (câu 1,2,5; KRDICT 초급); 저희 (câu 25,26,27,28; KRDICT 초급); 지하수 (câu 39,40; KRDICT 고급); 창포 (câu 33,34; KRDICT 고급); 천적 (câu 43,44; KRDICT 고급); 프린터 (câu 35,36; KRDICT 중급); 프린팅 (câu 35,36; KRDICT không có); 학습지 (câu 41,42; KRDICT 고급); 한자리 (câu 33,34; KRDICT 고급); 항아리 (câu 49,50; KRDICT 고급); 흘려보내다 (câu 37,38; KRDICT 중급)
- câu đề B3: [Đọc] 53 từ ngoài kho giáo trình: 가도 (câu 70; KRDICT 고급); 간판 (câu 70; KRDICT 중급); 갈리다 (câu 89; KRDICT 고급); 군중 (câu 82; KRDICT 고급); 그곳 (câu 77,78; KRDICT 초급); 그림책 (câu 83; KRDICT 중급); 그제야 (câu 77,78; KRDICT 중급); 김장 (câu 88; KRDICT 없음); 깜박이다 (câu 85; KRDICT 중급); 낡다 (câu 96,97; KRDICT 중급); 너 (câu 96,97; KRDICT 초급); 눈여겨보다 (câu 70; KRDICT 고급); 늦가을 (câu 88; KRDICT 중급); 대패 (câu 96,97; KRDICT 고급); 더듬거리다 (câu 96,97; KRDICT 고급); 되풀이 (câu 83,96,97; KRDICT 중급); 등받이 (câu 96,97; KRDICT 고급); 만만 (câu 100,101; KRDICT không có); 목공소 (câu 96,97; KRDICT 고급); 밀려나다 (câu 98,99; KRDICT 고급); 반기다 (câu 94; KRDICT 중급); 북적 (câu 81; KRDICT 고급); 서당 (câu 95; KRDICT 없음); 선로 (câu 92; KRDICT 고급); 소방서 (câu 66; KRDICT 중급); 손바닥 (câu 96,97; KRDICT 초급); 승강장 (câu 92; KRDICT 고급); 시시 (câu 94; KRDICT không có); 쓸모 (câu 87; KRDICT 고급); 알아맞히다 (câu 83; KRDICT 중급); 압력 (câu 68; KRDICT 중급); 오래가다 (câu 92; KRDICT 고급); 오르내리다 (câu 75,76; KRDICT 중급); 옥상 (câu 100,101; KRDICT 고급); 올려다보다 (câu 82; KRDICT 중급); 이음새 (câu 96,97; KRDICT 고급); 입가 (câu 96,97; KRDICT 고급); 작업대 (câu 96,97; KRDICT 고급); 작업실 (câu 79; KRDICT 고급); 좌판 (câu 77,78; KRDICT không có); 줄자 (câu 96,97; KRDICT 고급); 지나오다 (câu 70; KRDICT 중급); 짜내다 (câu 86; KRDICT 고급); 창포 (câu 81; KRDICT 고급); 초록 (câu 85; KRDICT 고급); 초속 (câu 93; KRDICT 고급); 키오스크 (câu 98,99; KRDICT 중급); 프린터 (câu 80,86; KRDICT 중급); 한구석 (câu 77,78; KRDICT 고급); 항아리 (câu 88; KRDICT 고급); 헌혈 (câu 63; KRDICT 고급); 호떡 (câu 77,78; KRDICT 없음); 화끈거리다 (câu 77,78; KRDICT 고급)
- câu 23 D3: câu 23: mức khó khung 'khó', độ dài 190 chữ thuộc khoảng 'vừa' (kiểm các đòn bẩy khác ở vòng 2)
- câu 39 D3: câu 39: mức khó khung 'vừa', độ dài 263 chữ thuộc khoảng 'khó' (kiểm các đòn bẩy khác ở vòng 2)
- câu 49 D3: câu 49: mức khó khung 'vừa', độ dài 259 chữ thuộc khoảng 'dễ' (kiểm các đòn bẩy khác ở vòng 2)
- câu 63 D3: câu 63 (Đọc 9): mức khó khung 'dễ', độ dài 51 chữ thuộc khoảng 'vừa' (kiểm các đòn bẩy khác ở vòng 2)
- câu 64 D3: câu 64 (Đọc 10): mức khó khung 'khó', độ dài 25 chữ thuộc khoảng 'dễ' (kiểm các đòn bẩy khác ở vòng 2)
- câu 71 D3: câu 71 (Đọc 17): mức khó khung 'vừa', độ dài 105 chữ thuộc khoảng 'dễ' (kiểm các đòn bẩy khác ở vòng 2)
- câu 75 D3: câu 75 (Đọc 21): mức khó khung 'khó', độ dài 157 chữ thuộc khoảng 'vừa' (kiểm các đòn bẩy khác ở vòng 2)
- câu 1 B1: câu 1: 1/1 từ vượt trần cho phép: 저쪽(ngoài kho)
- câu 2 B1: câu 2: 1/1 từ vượt trần cho phép: 저쪽(ngoài kho)
- câu 4 B1: câu 4: 1/1 từ vượt trần cho phép: 뒷바퀴(ngoài kho)
- câu 5 B1: câu 5: 1/1 từ vượt trần cho phép: 저쪽(ngoài kho)
- câu 11 B1: câu 11: 1/2 từ vượt trần cho phép: 고깃집(ngoài kho)
- câu 13 B1: câu 13: 1/4 từ vượt trần cho phép: 누리집(ngoài kho)
- câu 14 B1: câu 14: 1/4 từ vượt trần cho phép: 식권(ngoài kho)
- câu 21 B1: câu 21: 1/2 từ vượt trần cho phép: 레벨(ngoài kho)
- câu 22 B1: câu 22: 1/2 từ vượt trần cho phép: 레벨(ngoài kho)
- câu 23 B1: câu 23: 1/2 từ vượt trần cho phép: 방전(ngoài kho)
- câu 24 B1: câu 24: 1/2 từ vượt trần cho phép: 방전(ngoài kho)
- câu 25 B1: câu 25: 1/5 từ vượt trần cho phép: 저희(ngoài kho)
- câu 26 B1: câu 26: 1/5 từ vượt trần cho phép: 저희(ngoài kho)
- câu 27 B1: câu 27: 1/4 từ vượt trần cho phép: 저희(ngoài kho)
- câu 28 B1: câu 28: 1/4 từ vượt trần cho phép: 저희(ngoài kho)
- câu 29 B1: câu 29: 1/4 từ vượt trần cho phép: 낡다(ngoài kho)
- câu 30 B1: câu 30: 1/4 từ vượt trần cho phép: 낡다(ngoài kho)
- câu 33 B1: câu 33: 3/5 từ vượt trần cho phép: 모내기(ngoài kho), 송아지(ngoài kho), 창포(ngoài kho)
- câu 34 B1: câu 34: 3/5 từ vượt trần cho phép: 모내기(ngoài kho), 송아지(ngoài kho), 창포(ngoài kho)
- câu 35 B1: câu 35: 5/7 từ vượt trần cho phép: 공방(ngoài kho), 도면(ngoài kho), 이곳(ngoài kho), 프린터(ngoài kho), 프린팅(ngoài kho)
- câu 36 B1: câu 36: 5/7 từ vượt trần cho phép: 공방(ngoài kho), 도면(ngoài kho), 이곳(ngoài kho), 프린터(ngoài kho), 프린팅(ngoài kho)
- câu 37 B1: câu 37: 2/5 từ vượt trần cho phép: 군중(ngoài kho), 흘려보내다(ngoài kho)
- câu 38 B1: câu 38: 2/5 từ vượt trần cho phép: 군중(ngoài kho), 흘려보내다(ngoài kho)
- câu 39 B1: câu 39: 1/7 từ vượt trần cho phép: 자갈(ngoài kho)
- câu 40 B1: câu 40: 1/7 từ vượt trần cho phép: 자갈(ngoài kho)
- câu 43 B1: câu 43: 4/8 từ vượt trần cho phép: 낟알(ngoài kho), 내려앉다(ngoài kho), 이곳(ngoài kho), 천적(ngoài kho)
- câu 44 B1: câu 44: 4/8 từ vượt trần cho phép: 낟알(ngoài kho), 내려앉다(ngoài kho), 이곳(ngoài kho), 천적(ngoài kho)
- câu 45 B1: câu 45: 1/5 từ vượt trần cho phép: 습성(ngoài kho)
- câu 46 B1: câu 46: 1/5 từ vượt trần cho phép: 습성(ngoài kho)
- câu 49 B1: câu 49: 4/10 từ vượt trần cho phép: 구르다(ngoài kho), 구슬(ngoài kho), 윗단(ngoài kho), 항아리(ngoài kho)
- câu 50 B1: câu 50: 4/10 từ vượt trần cho phép: 구르다(ngoài kho), 구슬(ngoài kho), 윗단(ngoài kho), 항아리(ngoài kho)
- câu 63 B1: câu 63 (Đọc 9): 1/2 từ vượt trần cho phép: 헌혈(ngoài kho)
- câu 68 B1: câu 68 (Đọc 14): 1/4 từ vượt trần cho phép: 압력(ngoài kho)
- câu 70 B1: câu 70 (Đọc 16): 4/4 từ vượt trần cho phép: 가도(ngoài kho), 간판(ngoài kho), 눈여겨보다(ngoài kho), 지나오다(ngoài kho)
- câu 75 B1: câu 75 (Đọc 21): 1/4 từ vượt trần cho phép: 오르내리다(ngoài kho)
- câu 76 B1: câu 76 (Đọc 22): 1/4 từ vượt trần cho phép: 오르내리다(ngoài kho)
- câu 77 B1: câu 77 (Đọc 23): 5/6 từ vượt trần cho phép: 그곳(ngoài kho), 그제야(ngoài kho), 좌판(ngoài kho), 호떡(ngoài kho), 화끈거리다(ngoài kho)
- câu 78 B1: câu 78 (Đọc 24): 5/6 từ vượt trần cho phép: 그곳(ngoài kho), 그제야(ngoài kho), 좌판(ngoài kho), 호떡(ngoài kho), 화끈거리다(ngoài kho)
- câu 80 B1: câu 80 (Đọc 26): 1/3 từ vượt trần cho phép: 프린터(ngoài kho)
- câu 81 B1: câu 81 (Đọc 27): 2/3 từ vượt trần cho phép: 북적(ngoài kho), 창포(ngoài kho)
- câu 82 B1: câu 82 (Đọc 28): 2/6 từ vượt trần cho phép: 군중(ngoài kho), 올려다보다(ngoài kho)
- câu 83 B1: câu 83 (Đọc 29): 2/6 từ vượt trần cho phép: 되풀이(ngoài kho), 알아맞히다(ngoài kho)
- câu 85 B1: câu 85 (Đọc 31): 2/6 từ vượt trần cho phép: 깜박이다(ngoài kho), 초록(ngoài kho)
- câu 86 B1: câu 86 (Đọc 32): 2/8 từ vượt trần cho phép: 짜내다(ngoài kho), 프린터(ngoài kho)
- câu 87 B1: câu 87 (Đọc 33): 1/8 từ vượt trần cho phép: 쓸모(ngoài kho)
- câu 88 B1: câu 88 (Đọc 34): 3/8 từ vượt trần cho phép: 김장(ngoài kho), 늦가을(ngoài kho), 항아리(ngoài kho)
- câu 89 B1: câu 89 (Đọc 35): 1/5 từ vượt trần cho phép: 갈리다(ngoài kho)
- câu 92 B1: câu 92 (Đọc 38): 3/5 từ vượt trần cho phép: 선로(ngoài kho), 승강장(ngoài kho), 오래가다(ngoài kho)
- câu 93 B1: câu 93 (Đọc 39): 1/6 từ vượt trần cho phép: 초속(ngoài kho)
- câu 94 B1: câu 94 (Đọc 40): 2/6 từ vượt trần cho phép: 반기다(ngoài kho), 시시(ngoài kho)
- câu 95 B1: câu 95 (Đọc 41): 1/6 từ vượt trần cho phép: 서당(ngoài kho)
- câu 96 B1: câu 96 (Đọc 42): 10/24 từ vượt trần cho phép: 낡다(ngoài kho), 너(ngoài kho), 대패(ngoài kho), 더듬거리다(ngoài kho), 되풀이(ngoài kho), 등받이(ngoài kho), 목공소(ngoài kho), 이음새(ngoài kho), 입가(ngoài kho), 줄자(ngoài kho)
- câu 97 B1: câu 97 (Đọc 43): 10/24 từ vượt trần cho phép: 낡다(ngoài kho), 너(ngoài kho), 대패(ngoài kho), 더듬거리다(ngoài kho), 되풀이(ngoài kho), 등받이(ngoài kho), 목공소(ngoài kho), 이음새(ngoài kho), 입가(ngoài kho), 줄자(ngoài kho)
- câu 98 B1: câu 98 (Đọc 44): 2/8 từ vượt trần cho phép: 밀려나다(ngoài kho), 키오스크(ngoài kho)
- câu 99 B1: câu 99 (Đọc 45): 2/8 từ vượt trần cho phép: 밀려나다(ngoài kho), 키오스크(ngoài kho)
- câu 100 B1: câu 100 (Đọc 46): 2/12 từ vượt trần cho phép: 만만(ngoài kho), 옥상(ngoài kho)
- câu 101 B1: câu 101 (Đọc 47): 2/12 từ vượt trần cho phép: 만만(ngoài kho), 옥상(ngoài kho)
- câu 56 D5: 3 nhiễu chỉ dùng một chiến lược (F3); quy tắc: ít nhất 2 chiến lược khác nhau
- câu 73 D5: 3 nhiễu chỉ dùng một chiến lược (F3); quy tắc: ít nhất 2 chiến lược khác nhau

## 6. Lịch sử các vòng sửa

| Vòng | Ngày | Câu được test | CHẶN | CẢNH BÁO | Ghi chú |
|---|---|---|---|---|---|
| 1 | 2026-12-07 | 104 | 0 | 25 | 68 |

## 7. Chạy lại sau khi sửa

`python3 skill/scripts/b5_run_evals.py PBT-T2-0017` (không dùng -I). Chỉ câu mới hoặc đã sửa được test lại. Tối đa 3 vòng sửa mỗi tầng; quá thì dừng và báo lỗi còn lại.
