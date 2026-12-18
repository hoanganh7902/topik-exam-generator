# Ghi chú duyệt: Viết bài theo biểu đồ (Viết 53) · TOPIK II cấp 3

Tệp: `cap3-viet-cau53.json` → `cap3-viet-cau53.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 12 cảnh báo. 7 cảnh báo "từ trên cấp bài, đã giải nghĩa" (비율, 절반, 감소, 줄어들다, 응답, 활용, 급증: đều có dòng trong bảng từ vựng, trần 4). 5 cảnh báo "không có trong danh mục", giữ: 걷기 (danh từ có trong KRDICT, 'việc đi bộ'), 원고지 (thuật ngữ đề thi, KRDICT 'giấy kẻ ô'), 이러 (Kiwi tách 이러한), 을 / 으 (nhãn ngữ pháp).

## Độ dài bài mẫu (đếm bằng script, cả dấu cách)

- Bài mẫu 1 (걷기 운동): **263 자**.
- Bài mẫu 2 (점심시간): **263 자**.

Đã tránh ngữ pháp trên cấp 3 trong bài mẫu: bỏ -는지 (4급) ở câu mở bài mẫu 2, không dùng -으며 (4급), -ㄴ다면 (4급), 에 따르면 (4급) dù đáp án chính thức có dùng.

## Cách đếm 자 (đã xác định bằng script)

Đếm lại bài mẫu chính thức (text rút bằng `pdftotext`, nối dòng theo ngữ cảnh: dòng ngắt giữa từ thì nối liền, ngắt ở ranh giới từ thì thêm dấu cách):

| Bài mẫu | NIIED ghi | Đếm cả dấu cách | Không đếm dấu cách |
|---|---|---|---|
| Câu 53 kỳ 60 (`Dap_an_11587226798.pdf`) | 299자 | 300 | 230 |
| Câu 53 kỳ 52 (`Dap_an_11122293598.pdf`) | 258자 | 256 | 203 |
| Câu 54 kỳ 60 | 693자 | 684 (688 nếu tính 4 ô đầu đoạn) | 513 |

Kết luận: NIIED đếm **cả dấu cách**. Lệch nhỏ còn lại (1–9 자) có thể do cách nối dòng của PDF hoặc đếm trên 원고지; chưa xác định được. Bài mẫu Miwiz đếm bằng `len()` của chuỗi: mọi chữ, số, dấu câu, dấu cách; không đếm ô trống đầu đoạn và không đếm ký tự xuống dòng. Bài mẫu đặt ở giữa khoảng cho phép để chịu được lệch này.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Câu lệnh, 200–300 자, không tiêu đề, 30 điểm | Đề thật kỳ 52, 60; [CHUẨN] mục 5 |
| Barem 7 / 7 / 8×2, mức A–F | [CHUẨN] mục 5, [W24] trang 3–4 |
| 3 nhiệm vụ kỳ 60; mọi thông tin trên đồ thị (từng năm, mức tăng); so sánh mức tăng | [ĐA-60] barem câu 53 |
| Mở–thân–kết, không ý riêng, không gạch đầu dòng, không -습니다 / -아요, ngôn ngữ trung cấp trở lên | [W24] trang 4 |
| Mẫu câu chính thức (조사하였다, 살펴보면, 그 결과, 증가하였다, 급증한 것으로 나타났다, 이와 같이 … 때문인 것으로 보인다, 가장 높은 증가율을 보였다) | [ĐA-52], [ĐA-60] (cụm ngắn) |
| Làm câu 53 trước | [GV-SCRIBD], ghi rõ là kinh nghiệm |
| 15 phút, lộ trình tuần 4–5, ví dụ 16 điểm | `05-topik2-viet.md` F1, B, A2 |
| 원고지 (mỗi ô một chữ, hai chữ số một ô, đầu đoạn trống một ô) | `05` D7 [WEB-TIQ]; quy tắc "dấu cách chiếm một ô" là suy ra từ mẫu 원고지 in trên đề kỳ 60, cần duyệt |
| Mẫu câu cấp 3, công thức 5 bước, bảng lỗi | Miwiz soạn từ nguồn trên, cần duyệt |

## KRDICT lệch hoặc thiếu, đã sửa (cần duyệt)

- 대상: hai mục đầu là 'đại doanh nhân', 'giải nhất' (đồng âm); dùng 'đối tượng'.
- 조사: hai mục đầu là 'điếu văn', 'trợ từ'; dùng 'sự điều tra'.
- 기타: bỏ mục 'đàn ghi-ta'; dùng 'khác, vân vân'.
- 활용: KRDICT 'sự hoạt dụng, sự tận dụng'; bài chỉ ghi 'sự tận dụng'.
- 감소: rút gọn thành 'sự giảm bớt'.
- -기 때문이다, -을 것으로 예상되다, 보다 (trợ từ so sánh): KRDICT trong `ngu-phap-krdict.json` không có hoặc gắn nhầm mục 보다 (động từ bổ trợ 'thử'); nghĩa Miwiz soạn.

## Đề tự soạn

- Hai đề và số liệu do Miwiz đặt (một thành phố giả định 한국시, khảo sát giả định), không phải số liệu thật; chủ đề khác đề đã công bố (không dùng 자전거, 인터넷, 아이를 낳는 것). Số liệu đã kiểm: mẫu 2 mỗi cột cộng 100%; mẫu 1: 20→34→51 (tăng 14 rồi 17 điểm, gấp 2,55 lần nên ghi "두 배 넘게").
- Đề thật dùng đồ thị dạng hình; bài thể hiện số liệu bằng bảng (khối "bang") theo yêu cầu.

## Điểm cần người duyệt xem

- Bài mẫu 1: "특히 2020년 이후에 더 크게 늘어났다" (14 → 17 điểm %) có đủ rõ không, hay nên ghi cụ thể mức tăng.
- Bài mẫu 2: các nhãn trích dẫn ‘공부를 한다’, ‘쉰다’ trong câu "…가 38%로 가장 많았고" có tự nhiên không; "그 뒤를 이었다".
- Bài mẫu 2 câu cuối "이를 통해 … 알 수 있다": điều rút ra từ bảng, không phải ý kiến riêng; người duyệt xác nhận không bị coi là thêm ý.
- Bảng tự đánh giá theo barem là Miwiz tự đối chiếu, chưa có giáo viên chấm điểm.
- Đề xuất 15 thẻ, chưa tạo.

## Mọi chuỗi tiếng Hàn trong bài (để giáo viên bản ngữ duyệt)

Gồm câu mẫu, đáp án, ví dụ trong bảng, phương án bị trừ (gạch ngang trong bài), nhãn tài liệu.

1. 💡 Cách dùng: Học khung 3 phần và bảng mẫu câu, đọc cách đếm 자, tự viết 2 đề mẫu trong 15 phút rồi mới so với bài mẫu và barem.
2. Bảng, đồ thị, sơ đồ cho sẵn; câu lệnh nêu chủ đề; viết 200–300 자, không tiêu đề
3. Đánh số nhiệm vụ → dàn ý 3 phần → viết mở bài → thân bài đủ mọi số liệu → kết bài từ tài liệu, đếm 자
4. -는다 · 에 대해 · -은 결과 · -는 반면 · -기 때문이다 · -어지다 · 보다
5. Đuôi -습니다 · thêm ý kiến riêng · thiếu số liệu · viết tiêu đề · gạch đầu dòng
6. Dàn ý 3 phút → viết 10 phút → đếm 자, tự chấm 2 phút
7. 다음을 참고하여 ‘…’에 대한 글을 200~300자로 쓰시오. 단, 글의 제목을 쓰지 마시오. (30점)
8. 200–300 자, đếm cả dấu cách (xem mục đếm 자)
9. …을 대상으로 …에 대해 조사하였다
10. Kết bài: 1 câu, rồi đếm 자
11. ○○에서 ○○ 1,000명을 대상으로 ○○에 대해 조사하였다.
12. 그 결과 ○○은 ○○%로 가장 많았다.
13. ○○은 2015년 20%에서 2025년 51%로 증가하였다 / 늘어났다.
14. 10년 동안 두 배 넘게 늘어났다. 특히 2020년 이후에 더 크게 늘어났다.
15. 20대는 ○○이 가장 많은 반면 40대는 ○○이 가장 많았다.
16. ○○이 38%로 가장 많았고, ○○이 32%로 그 뒤를 이었다.
17. 이와 같이 ○○이 늘어난 이유는 ○○기 때문이다.
18. 2030년에는 ○○%까지 늘어날 것으로 예상된다.
19. Mẫu trong đáp án chính thức: …을 대상으로 … 조사하였다, 살펴보면, 그 결과, 약 5배 증가하였다, 급증한 것으로 나타났다, 이와 같이 … 기 때문인 것으로 보인다, 가장 높은 증가율을 보였다.
20. Đếm 자: NIIED tính cả dấu cách
21. 299자
22. 258자
23. 693자
24. Cách đếm của Miwiz: đếm mọi chữ, số, dấu câu và dấu cách; không đếm ô trống đầu đoạn. Cách này lệch con số NIIED ghi dưới 10 자, còn cách bỏ dấu cách lệch gần 70 자. Trên 원고지: mỗi ô một chữ, hai chữ số chung một ô, dấu cách chiếm một ô, đầu đoạn để trống một ô.
25. 대상
26. 시민을 대상으로
27. 조사
28. 조사하였다 · 조사 결과
29. 결과
30. 그 결과
31. 증가
32. 증가하였다
33. 늘어나다
34. 두 배 넘게 늘어났다
35. 변화
36. 이러한 변화
37. 예상
38. 늘어날 것으로 예상된다
39. 직장인
40. 직장인 1,000명
41. 기타
42. 기타 12%
43. 비율
44. 비율이 높아지다
45. 절반
46. 절반이 넘다
47. 감소
48. 감소하였다
49. 줄어들다
50. 조금씩 줄어들었다
51. 응답
52. ‘기타’ 응답
53. 활용
54. 점심시간 활용 (trong câu lệnh mẫu 2)
55. 급증
56. 급증하였다 (mẫu chính thức)
57. 원고지
58. 원고지에 쓰다
59. Từ cấp 4 trong bảng (비율, 절반, 감소, 줄어들다, 응답, 급증) hay xuất hiện trong đề và đáp án câu 53. Bài mẫu chỉ dùng thêm hai từ cấp 4 là 비율 và 절반.
60. -는다 / -ㄴ다 / -다
61. Dùng cho mọi câu. Không dùng -습니다, -아요
62. 비율이 크게 늘어났다.
63. 에 대해(서)
64. Dùng khi nêu chủ đề khảo sát. Không dùng cho người được hỏi (dùng 을 대상으로)
65. 걷기 운동에 대해 조사하였다.
66. -은 결과 / 그 결과
67. 그 결과 20대가 가장 많았다.
68. -는 반면(에)
69. 20대는 늘어난 반면 40대는 줄었다.
70. -기 때문이다
71. 관심이 높아졌기 때문이다.
72. -어지다
73. Dùng khi trạng thái thay đổi dần: 높아지다, 많아지다. Không dùng với danh từ
74. 길이 많아졌다.
75. -을 것으로 예상되다
76. cấp 2 (-을 것)
77. 60%까지 늘어날 것으로 예상된다.
78. 보다 (trợ từ)
79. 40대가 20대보다 많았다.
80. Đuôi văn nói, đuôi -습니다
81. 비율이 증가했어요 / 증가했습니다
82. 비율이 증가하였다
83. 나는 걷기 운동이 가장 좋은 운동이라고 생각한다.
84. Chỉ viết 2015년 và 2025년, bỏ 2020년
85. 걷기 운동의 변화
86. - 2015년: 20% / - 2020년: 34%
87. 세 배 넘게 늘어났다 (20% → 51%)
88. Tính lại: 51 ÷ 20 ≈ 2,6 → 두 배 넘게
89. 늘어날것으로
90. 늘어날 것으로
91. 다음을 참고하여 ‘한국시 시민의 걷기 운동 변화’에 대한 글을 200~300자로 쓰시오. 단, 글의 제목을 쓰지 마시오. (30점)
92. 조사 대상
93. 한국시 시민 2,000명
94. 걷기 운동을 하는 시민의 비율
95. 2015년 20% → 2020년 34% → 2025년 51%
96. 증가 이유
97. 걷기 좋은 길이 많아짐 · 건강에 대한 관심이 높아짐
98. 앞으로의 전망
99. 2030년 60% 예상
100. Bài mẫu (263 자, đếm cả dấu cách)
101. 한국시에서 시민 2,000명을 대상으로 걷기 운동에 대해 조사하였다. 그 결과 걷기 운동을 하는 시민의 비율은 2015년 20%에서 2020년 34%, 2025년 51%로 10년 동안 두 배 넘게 증가하였다. 특히 2020년 이후에 더 크게 늘어났다. 이와 같이 걷기 운동을 하는 시민이 늘어난 이유는 걷기 좋은 길이 많아지고 건강에 대한 관심이 높아졌기 때문이다. 이러한 변화가 계속되면 2030년에는 걷기 운동을 하는 시민의 비율이 60%까지 늘어날 것으로 예상된다.
102. Mở bài 1 câu (조사하였다) → thân bài số liệu, mức tăng, lý do (그 결과, 특히, 이와 같이) → kết bài dự báo
103. Mọi câu kết thúc bằng -다; dùng -은 결과, -어지다, -기 때문이다, -을 것으로 예상되다
104. ✅ Độ dài: 263 자 (đếm cả dấu cách), trong khoảng 200–300. Miwiz tự đối chiếu barem, giáo viên chưa chấm.
105. 다음을 참고하여 ‘직장인의 점심시간 활용’에 대한 글을 200~300자로 쓰시오. 단, 글의 제목을 쓰지 마시오. (30점) / 조사 대상: 직장인 1,000명 (20대 500명, 40대 500명) / 질문: 점심을 먹은 후에 무엇을 합니까?
106. 공부를 한다
107. 쉰다
108. 운동을 한다
109. 직장인 1,000명을 대상으로 점심시간에 하는 일에 대해 조사하였다. 그 결과 20대는 '공부를 한다'가 38%로 가장 많았고, '쉰다'가 32%, '운동을 한다'가 18%로 그 뒤를 이었다. 반면 40대는 '쉰다'가 54%로 절반이 넘었고, '운동을 한다'가 26%, '공부를 한다'가 12%였다. '기타'는 20대가 12%, 40대가 8%로 나타났다. 이를 통해 20대는 점심시간에 공부를 하는 사람이 가장 많고, 40대는 쉬는 사람이 가장 많다는 것을 알 수 있다.
110. Mở bài 1 câu → 20대 theo thứ tự cao xuống thấp → 반면 40대 → 기타 → câu rút ra
111. Đuôi -다; dùng -는 반면, 그 뒤를 이었다, -는다는 것을 알 수 있다
112. Bị trừ: thêm câu 젊은 사람들은 점심시간에 더 쉬어야 한다 là ý kiến riêng, tài liệu không có.
113. Viết một đề mới trong 15 phút: 3 phút dàn ý, 10 phút viết, 2 phút đếm 자 và soát
114. Tự chấm: đủ mọi số liệu chưa, không có ý riêng chưa, có mở–thân–kết chưa, mọi câu -다 chưa, 200–300 자 chưa
