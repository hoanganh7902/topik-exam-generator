# Ghi chú duyệt: Chọn câu nói tiếp theo (Nghe 5–6) · TOPIK I cấp 1

Tệp: `cap1-nghe-cau5-6.json` → `cap1-nghe-cau5-6.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, mốc 80/200, câu lệnh, dạng câu | [CHUẨN] |
| Câu 1–16 cộng 55 điểm | tính từ bảng điểm [CHUẨN] (xem lưu ý cuối) |
| Năng lực cần có | [TC-NIIED] |
| Số lượt thoại, độ dài chữ Hàn, độ dài phương án | [ĐO] (`design-guide/pbt/topik1-nghe.md`) |
| Số lần nghe (2 lần) | [ĐỀ-ÂM] |
| Công thức các bước | Miwiz soạn, dựa trên `01-topik1-nghe.md` mục E2–E8 |
| Đọc trước phương án, không để trống | [TT] (`01-topik1-nghe.md` mục E1) |
| Cấp từ vựng, ngữ pháp | [NIKL] (kiểm bằng `kiem_bai.py`: 0 lỗi, 0 cảnh báo) |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Bẫy | [TK họ A] (`design-guide/pbt/chung.md` mục 4) |
| Luyện mỗi ngày | `01-topik1-nghe.md` mục C1: [NC-SH], [NC-GD] |
| Lộ trình | `01-topik1-nghe.md` mục B2 (gợi ý của Miwiz, không phải quy định) |
| Đề để luyện | [NIIED-ĐỀ], đề luyện Miwiz |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- Nghĩa của cả câu xã giao (안녕히 가십시오, 잘 먹겠습니다, 네, 말씀하세요...) là Miwiz soạn từ nghĩa từ đơn; KRDICT không có mục cho cả câu.
- 여보세요: KRDICT ghi "xin chào!, xin lỗi!" (gọi người ở gần). Trong ngữ cảnh điện thoại bài dùng "a lô".
- 괜찮다: KRDICT ghi "được" (khá tốt). Khi đáp lời xin lỗi bài dùng "không sao".
- 아니에요 (đáp lời cảm ơn): bài dùng "không có gì", Miwiz soạn.

## Điểm cần người duyệt xem

- Câu 잘 먹겠습니다 dịch "Tôi xin phép ăn ạ", 잘 먹었습니다 dịch "Vâng, tôi ăn ngon rồi ạ": cần người duyệt chọn cách dịch tự nhiên.
- Dùng 안녕히 계십시오 / 가십시오 thay 계세요 / 가세요 vì bộ tách từ tách sai 계세요; ô lưu ý có ghi lối nói -세요 dùng y như vậy.
- Câu mẫu 2: phương án ④ 네, 잠시만 기다리세요 là câu đáp khi đúng nhà và Sumi có ở nhà. Người duyệt xem có cần nói rõ hơn tình huống không.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. -으세요 · -을까요? · -겠습니다 · -았/었습니다 · -습니다
2. 만나서 반갑습니다.
3. 네, 반갑습니다.
4. 안녕히 계십시오.
5. 안녕히 가십시오.
6. 정말 고마워요.
7. 아니에요.
8. 늦어서 미안해요.
9. 괜찮아요.
10. 생일 축하해요.
11. 고마워요.
12. 자, 식사하세요.
13. 잘 먹겠습니다.
14. 식사 다 하셨어요?
15. 네, 잘 먹었습니다.
16. 같이 갈까요?
17. 네, 좋아요.
18. 여보세요.
19. 네, 여보세요.
20. 어서 오세요.
21. 안녕하세요.
22. 실례합니다.
23. 네, 말씀하세요.
24. 여기 앉으세요. → 네, 감사합니다.
25. -을까요?
26. 같이 갈까요? → 네, 좋아요.
27. 자, 식사하세요. → 잘 먹겠습니다.
28. 식사 다 하셨어요? → 네, 잘 먹었습니다.
29. 감사합니다. → 아니에요.
30. 네, 생일이에요.
31. 잘 먹었습니다.
32. 네, 학교예요.
33. 여자: 민수 씨, 생일 축하해요. 이거 선물이에요. / 남자: ________ || ① 저도 반가워요. ② 고맙습니다. ③ 괜찮아요. ④ 네, 선물이에요.
34. 남자: 여보세요. 수미 씨 집이에요? / 여자: ________ || ① 네, 잘 지내요. ② 네, 수미 씨 집에 가요. ③ 안녕히 계십시오. ④ 네, 잠시만 기다리세요.

## Lưu ý chung

- `01-topik1-nghe.md` mục A4 ghi câu 1–16 "tối đa 54 điểm". Tính lại từ bảng điểm [CHUẨN]: 7 câu 4 điểm (1, 2, 5, 10, 13, 15, 16) + 9 câu 3 điểm = 55 điểm. Bài này dùng 55; đề nghị sửa tệp 01 (chưa sửa vì không được phép).
- Bộ tách từ kiwi tách sai một số từ cấp 1 (계세요 → 계 5급, 드세요 → 드세다 6급, 부모님 → 부모 3급, 선생님 → 선생, 따뜻해요 → 따뜻). Các câu đó đã đổi cách nói (ví dụ 안녕히 계십시오, 가족) thay vì để cảnh báo.
