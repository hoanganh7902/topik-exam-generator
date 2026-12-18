# Ghi chú duyệt: Chọn câu trả lời (Nghe 1–4) · TOPIK I cấp 2

Tệp: `cap2-nghe-cau1-4.json` → `cap2-nghe-cau1-4.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 1 cảnh báo (giải thích ở mục Điểm cần duyệt).

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, mốc 140/200, câu lệnh, dạng câu | [CHUẨN] `standard/pbt/PBT-standard.md` mục 2–4 |
| Nghe khoảng 70 điểm, 20–23 câu đúng | `01-topik1-nghe.md` mục A2 (chia đều hai phần, tính từ bảng điểm [CHUẨN]) |
| Câu 1–16 cộng 55 điểm; thiếu 15 điểm so với 70 | Tính từ bảng điểm [CHUẨN]: 7 câu 4 điểm + 9 câu 3 điểm = 55 |
| Năng lực cần có | [TC-NIIED] (`01-topik1-nghe.md` mục A3, cấp 2) |
| Số lượt thoại, độ dài chữ Hàn, độ dài phương án, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik1-nghe.md` (giới hạn và đòn bẩy độ khó của nhóm) |
| Số lần nghe (2 lần) | [ĐỀ-ÂM] |
| Công thức các bước | Miwiz soạn, dựa trên `01-topik1-nghe.md` mục E2–E8 |
| Đọc trước phương án, không để trống | [TT] (`01-topik1-nghe.md` mục E1), kinh nghiệm, không phải quy định |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; kiểm bằng `kiem_bai.py` |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Luyện mỗi ngày | `01-topik1-nghe.md` mục C1: chép chính tả, đọc đuổi [NC-SH] (nghiên cứu trên người học tiếng Anh), ôn giãn cách [NC-GD] |
| Lộ trình, 45 phút mỗi ngày | `01-topik1-nghe.md` mục B3 (gợi ý của Miwiz, không phải quy định) |
| Đề để luyện | [NIIED-ĐỀ], đề luyện Miwiz |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi` |
| Bẫy | [TK họ A] (`design-guide/pbt/chung.md` mục 4); mỗi phương án sai gắn một chiến lược của họ |
| "Câu khó hơn ở đâu" | Đòn bẩy độ khó nhóm 1–4 trong `design-guide/pbt/topik1-nghe.md` |
| Ô "Âm nghe khác chữ viết" | Quy tắc phát âm chuẩn (nối âm, căng hóa), `01-topik1-nghe.md` mục D2; cấp 2 cần nghe ra biến âm [TC-NIIED]. Miwiz soạn, cần duyệt |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- 얼마나: KRDICT nghĩa đầu là "biết bao" (cảm thán). Bài dùng nghĩa hỏi "bao lâu, bao nhiêu". Miwiz soạn, cần duyệt.
- 혹시: KRDICT cho "biết đâu, nhỡ đâu". Bài dùng nghĩa trong câu hỏi lịch sự "không biết có... không". Miwiz soạn, cần duyệt.
- 한 번도, 몇 번: cụm từ, KRDICT không có mục riêng. Nghĩa do Miwiz soạn.
- Cột "Nghĩa" của ngữ pháp (-을래요?, -지요?, -기로 하다...) do Miwiz soạn, chưa có nghĩa tiếng Việt chính thức (`00-muc-luc-va-nguon.md` mục 6).

## Điểm cần người duyệt xem

- Cảnh báo còn giữ: "업" không có trong danh mục, do chữ phiên âm [업써요] trong ô Âm nghe khác chữ viết. Đây là cách đọc, không phải từ; giữ để dạy biến âm của 없어요. Người duyệt quyết giữ hay bỏ.
- Phiên âm [저기 이써요], [업써요], [멷뻔]: theo quy tắc phát âm chuẩn, cần giáo viên xác nhận.
- Câu mẫu 1: đáp án dùng dạng gọn 만든 적이 없어요 cho câu hỏi 만들어 본 적이 있어요?. Người duyệt xem có cần giữ 만들어 본 cho rõ khung không (giữ thì phương án dài quá 8,8 chữ trung bình).
- Câu mẫu 1 ④ 아니요, 김치가 맛있어요 và câu mẫu 2 ④ 네, 회사가 멀어요: xem có ai cãi là câu đáp chấp nhận được không. Miwiz cho là không (không trả lời đúng câu hỏi).
- Câu mẫu 3: ③ 네, 찍지 마세요 và ④ 아니요, 찍지 마세요 chỉ khác 네 / 아니요, cố ý để dạy bẫy A3.
- Vị trí đáp án ba câu mẫu: ③, ①, ④. Độ dài câu hỏi 12, 13, 12 chữ (giới hạn 9–13); phương án trung bình 8,8; 7,2; 7,8 chữ (giới hạn 5–8,8).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 여자: 김치를 만들어 본 적이 있어요? / 남자: ________ || ① 네, 김치를 먹어요. ② 네, 만든 적이 없어요. ③ 아니요, 만든 적이 없어요. ④ 아니요, 김치가 맛있어요.
2. 남자: 집에서 회사까지 얼마나 걸려요? / 여자: ________ || ① 한 시간 정도 걸려요. ② 지하철로 가요. ③ 아침 여덟 시에 가요. ④ 네, 회사가 멀어요.
3. 여자: 여기에서 사진을 찍어도 돼요? / 남자: ________ || ① 네, 사진을 찍었어요. ② 아니요, 사진이 예뻐요. ③ 네, 찍지 마세요. ④ 아니요, 찍지 마세요.
4. 얼마나 기다렸어요?
5. 삼십 분 기다렸어요.
6. 학교에 어떻게 가요?
7. 걸어서 가요.
8. 어느 색이 좋아요?
9. 파란색이 좋아요.
10. 거기에 몇 번 가 봤어요?
11. 두 번 가 봤어요.
12. 벌써 다 읽었어요?
13. 네, 어제 다 읽었어요.
14. 숙제를 했어요?
15. 아니요, 아직 안 했어요.
16. 요리를 자주 해요?
17. 아니요, 가끔 해요.
18. 혹시 우산 있어요?
19. 네, 하나 있어요.
20. 비행기를 타 봤어요?
21. 아니요, 한 번도 못 타 봤어요.
22. 한복을 입은 적이 있어요?
23. 아니요, 입은 적이 없어요.
24. 이 노래를 들어 봤어요?
25. 네, 들어 봤어요.
26. 창문을 열어도 돼요?
27. 네, 열어도 돼요.
28. 여기에서 먹어도 돼요?
29. 아니요, 먹지 마세요.
30. 뭐 마실래요?
31. 저는 주스 마실래요.
32. 내일 시험이 있지요?
33. 네, 오전에 있어요.
34. 주말에 뭐 하기로 했어요?
35. 친구하고 등산하기로 했어요.
36. 들어가도 돼요?
37. 네, 들어가지 마세요.
38. 한국 노래를 불러 봤어요?
39. 네, 지금 불러요.
40. 세 시에 왔어요.
41. 친구가 주스를 마셔요.
42. 이 책을 읽어 봤어요?
43. 네, 책이 많아요.

## Lưu ý chung

- Bài cấp 2 là bài riêng: không chép câu mẫu của bài cấp 1 (đã đối chiếu bằng script, chỉ trùng câu lệnh chuẩn và câu xã giao cố định nêu ở trên nếu có).
- Bộ thẻ đề xuất 19 thẻ = số dòng bảng từ vựng + số dòng bảng ngữ pháp + số câu mẫu (mỗi câu hỏi một thẻ). Chưa tạo thẻ.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
