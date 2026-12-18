# Ghi chú duyệt: Chọn câu nói tiếp theo (Nghe 5–6) · TOPIK I cấp 2

Tệp: `cap2-nghe-cau5-6.json` → `cap2-nghe-cau5-6.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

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
| "Câu dài thường có hai câu: kể tình huống rồi mới nhờ, rủ" | Miwiz nhận xét từ khoảng chia độ dài trong design-guide (dài ≥ 18 chữ), chưa đo riêng. Cần duyệt |
| Bảng cặp câu cấp 2 | Miwiz soạn theo tình huống trong design-guide nhóm 5–6 và chủ đề cấp 2 (`chung.md` mục 2) |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- 수고하셨습니다 → "anh/chị cũng vất vả rồi": dịch theo ngữ dụng, Miwiz soạn.
- 잘 다녀오세요 → "đi rồi về bình an nhé", 잘 쓸게요 → "tôi sẽ dùng cẩn thận": dịch theo ngữ dụng, Miwiz soạn.
- Cột "Nghĩa" của ngữ pháp -는데요 "(nêu tình huống, chờ phản hồi)": Miwiz soạn, cần duyệt.

## Điểm cần người duyệt xem

- Câu mẫu 1 ③ 문 좀 열어 주세요 được giải là đổi vai (A5). Xem có cần đổi sang chiến lược khác không.
- Câu mẫu 2 ① 잘 다녀오세요 và ② 축하해요 cùng là sai chức năng (A4); ba nhiễu dùng 2 chiến lược (A4, A1), đạt quy tắc tối thiểu.
- Câu mẫu 3 ① 네, 목이 길어요: câu nhiễu vô lý cố ý (lặp 목). Người duyệt xem có quá lộ không.
- Bảng cặp câu dùng 잘하시네요, 수고하셨습니다: kính ngữ cho người trên hoặc đồng nghiệp, cần giáo viên xác nhận độ tự nhiên.
- Vị trí đáp án: ①, ③, ②. Độ dài lượt nghe 12, 17, 14 chữ (giới hạn 10–22); phương án trung bình 7,0; 6,2; 7,0 chữ (giới hạn 4–7).
- Câu 잘 먹겠습니다 (phương án nhiễu câu mẫu 3) trùng câu xã giao cố định đã có trong bài cấp 1; giữ vì là câu cố định, vai trò khác (nhiễu).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 남자: 짐이 많아요. 문 좀 열어 주세요. / 여자: ________ || ① 네, 제가 열게요. ② 네, 문이 아주 커요. ③ 문 좀 열어 주세요. ④ 고마워요. 잘 쓸게요.
2. 여자: 미안해요. 오늘 갑자기 일이 생겨서 못 가요. / 남자: ________ || ① 잘 다녀오세요. ② 축하해요. ③ 괜찮아요. 다음에 봐요. ④ 네, 일이 많아요.
3. 남자: 어제부터 감기 때문에 목이 아파요. / 여자: ________ || ① 네, 목이 길어요. ② 물을 많이 마시세요. ③ 날씨가 정말 덥네요. ④ 잘 먹겠습니다.
4. 가방 좀 들어 주세요.
5. 네, 제가 들게요.
6. 이 의자에 앉아도 돼요?
7. 네, 앉으세요.
8. 감기에 걸려서 열이 나요.
9. 약 먹고 푹 쉬세요.
10. 다음 달에 결혼해요.
11. 정말 축하해요.
12. 오랜만이에요.
13. 네, 그동안 잘 지냈어요?
14. 내일 고향에 다녀올게요.
15. 잘 다녀오세요.
16. 한국어를 정말 잘하시네요.
17. 아니에요. 아직 잘 못해요.
18. 지금 자리에 없는데요.
19. 그럼 이따가 다시 전화할게요.
20. 오늘 수고하셨습니다.
21. 네, 수고하셨습니다.
22. 같이 점심 먹을래요?
23. 좋아요. 어디로 갈까요?
24. 길이 막혀서 늦었어요.
25. 괜찮아요. 저도 방금 왔어요.
26. 이거 작은 선물이에요.
27. 고마워요. 잘 쓸게요.
28. 사진 좀 찍어 주세요.
29. 네, 알겠어요.
30. 여기 앉아도 돼요?
31. 그럼 내일 다시 올게요.
32. 네, 기다릴게요.
33. 미안해요. 약속이 있어요.
34. 민수 씨는 지금 없는데요.
35. 그럼 나중에 올게요.
36. 가방이 예쁘네요.
37. 고마워요. 어제 샀어요.
38. 시험을 못 봤어요.
39. 너무 걱정하지 마세요.
40. 괜찮아요. 걱정하지 마세요.
41. 잘 다녀오겠습니다.
42. 네, 저는 안 먹을래요.
43. 창문을 닫아 주세요.
44. 네, 창문이 커요.
45. 날씨가 정말 좋네요.

## Lưu ý chung

- Bài cấp 2 là bài riêng: không chép câu mẫu của bài cấp 1 (đã đối chiếu bằng script, chỉ trùng câu lệnh chuẩn và câu xã giao cố định nêu ở trên nếu có).
- Bộ thẻ đề xuất 22 thẻ = số dòng bảng từ vựng + số dòng bảng ngữ pháp + số câu mẫu (mỗi câu hỏi một thẻ). Chưa tạo thẻ.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
