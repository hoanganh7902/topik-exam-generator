# Ghi chú duyệt: Viết bài nghị luận (Viết 54) · TOPIK II cấp 3

Tệp: `cap3-viet-cau54.json` → `cap3-viet-cau54.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 21 cảnh báo. 16 cảnh báo "từ trên cấp bài, đã giải nghĩa" (từ cấp 4, đều có dòng trong bảng từ vựng, trần 4). 5 cảnh báo "không có trong danh mục", giữ: 스마트폰 (KRDICT có, chưa xếp cấp), 익숙 (Kiwi tách 익숙하다, 2급), 이러 (이러한), 에 / 을 (đứng sau ký hiệu ○○ của câu khung).

## Độ dài bài mẫu (đếm bằng script, cả dấu cách, không tính ô trống đầu đoạn)

- Bài mẫu 1 (대학생 아르바이트): **638 자**, 4 đoạn.
- Bài mẫu 2 (독서): **646 자**, 4 đoạn.

Ngữ pháp trong bài mẫu giữ ở cấp 3 trở xuống: đã bỏ -는지 (4급) ("돈이 얼마나 소중한지" → "돈을 아껴 쓰게 된다"); không dùng 으로 인해, -으므로, -으며 (4급). Từ cấp 4 dùng có chủ đích để có điểm ngôn ngữ, đều giải nghĩa trong bảng.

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
| Câu lệnh, 600–700 자, không chép đề, 50 điểm | Đề thật kỳ 52, 60; [CHUẨN] mục 5 |
| Barem 12 / 12 / 13×2, mức A–F | [CHUẨN] mục 5, [W24] trang 5–6 |
| Mỗi câu hỏi một nhiệm vụ; ý ở phần ưu điểm lặp lại ở phần ý kiến không được tính | [ĐA-60] barem câu 54 |
| Chuyển ý thì xuống đoạn; mở–thân–kết; ngôn ngữ trung–cao cấp; không -습니다 / -아요; không gạch đầu dòng | [W24] trang 6 |
| 616자, 693자 | [ĐA-52], [ĐA-60] |
| Mẫu câu chính thức (요즘은 … 경우가 많다, 좋은 점도 있지만 문제점도 있다, 가장 큰 장점은 …다는 점이다, 또 다른, 이 외에도, …을 고려하였을 때, 이러한 이유로) | [ĐA-60] (cụm ngắn) |
| Ba dạng bộ câu hỏi | `design-guide/pbt/topik2-viet.md` |
| Bỏ trắng mất 50 điểm; ví dụ 10 điểm cấp 3; một số người thi chọn dồn 51–53 | `05-topik2-viet.md` A2 ([TT] cho ý cuối) |
| 25 phút gồm 3–5 phút dàn ý; lộ trình tuần 6–7 | `05` F1 [WEB], B |
| Khung tối thiểu, độ dài từng đoạn, bảng lỗi "Viết tắt, văn nói" (알바, 근데) | Miwiz soạn, cần duyệt |
| "Tài liệu NIIED không ghi cách trừ điểm cho bài ngắn hơn 600 자" | Đã đọc toàn văn [W24] và barem [ĐA-52], [ĐA-60]: không có quy định này. Bài không khẳng định mức trừ |

## KRDICT lệch hoặc thiếu, đã sửa (cần duyệt)

- 반대: mục đầu 'sự trái ngược'; dùng 'sự phản đối'.
- 다만: hai mục đầu 'duy, chỉ', 'dù chỉ'; dùng 'tuy nhiên' và thêm 'có điều' (Miwiz soạn).
- 부담: mục đầu 'trọng trách'; dùng 'gánh nặng'.
- 어려워하다: KRDICT 'thấy khó gần' (đối xử với người); trong bài là 'thấy khó (làm việc gì)', Miwiz soạn.
- 이어지다: dùng 'được tiếp diễn', thêm 'kéo dài' (Miwiz soạn).
- 문제점 'vấn đề', 근거 'sự căn cứ' (mục 2; mục 1 là 'cơ sở' của cuộc sống), 멀어지다 'trở nên xa dần, trở nên xa rời': theo KRDICT.
- 필요성: KRDICT 'tính tất yếu'; bài ghi 'sự cần thiết' cho hợp ngữ cảnh 독서의 필요성, Miwiz soạn.
- 고려: bỏ mục 'Goryeo, Cao Ly'; dùng 'sự cân nhắc'.
- -다는 것이다, -다고 생각하다, -기 때문이다: nghĩa Miwiz soạn.

## Đề tự soạn

- Hai đề (대학생 아르바이트; 독서의 필요성과 방법) và hai bài mẫu do Miwiz soạn; chủ đề khác đề đã công bố (không dùng 조기 교육, 의사소통, 환경오염). Đề 1 theo dạng (ưu điểm, vấn đề, ý kiến), đề 2 theo dạng (ý nghĩa, nguyên nhân, cách làm).
- Bài mẫu không chép câu của đề: đoạn mở viết lại hiện tượng; câu hỏi 2, 3 của đề 2 được diễn đạt lại.

## Điểm cần người duyệt xem

- Bài mẫu 1 đoạn 4: "찬성한다. 다만 … 범위에서 해야 한다고 생각한다" (찬성 có điều kiện) có được coi là trả lời rõ câu hỏi 찬반 không.
- Bài mẫu 2: "소설 속 인물의 이야기를 읽으면서 나와 다른 사람을 이해하는 마음도 생긴다", "하루에 열 쪽 읽기처럼 쉬운 목표부터" có tự nhiên không.
- Câu mở bài mẫu 2 "지하철에서 책을 읽는 사람보다 스마트폰을 보는 사람이 훨씬 많다" là quan sát chung, không phải số liệu; người duyệt xem có cần làm mềm.
- Khung tối thiểu ước "350–450 자" là ước tính của Miwiz cho 4 đoạn × 2–3 câu, chưa đo trên bài người học.
- Bảng tự đánh giá theo barem là Miwiz tự đối chiếu, chưa có giáo viên chấm điểm.
- Đề xuất 15 thẻ, chưa tạo.

## Mọi chuỗi tiếng Hàn trong bài (để giáo viên bản ngữ duyệt)

Gồm câu mẫu, đáp án, ví dụ trong bảng, phương án bị trừ (gạch ngang trong bài), nhãn tài liệu.

1. Đoạn dẫn nêu chủ đề xã hội + 3 câu hỏi gợi ý; viết 600–700 자, không chép đề
2. Đánh số 3 câu hỏi → dàn ý 4 đoạn → mở bài → mỗi câu hỏi một đoạn → kết, đếm 자
3. 먼저 · 또한 · 그러나 · 예를 들어 · 왜냐하면 … 때문이다 · 따라서 · 이처럼
4. Thiếu câu hỏi · lặp ý · chép đề · không chia đoạn · đuôi -습니다 / -아요 · gạch đầu dòng
5. Dàn ý 5 phút → viết 17 phút → đếm 자, soát 3 phút
6. 다음을 주제로 하여 자신의 생각을 600~700자로 글을 쓰시오. 단, 문제를 그대로 옮겨 쓰지 마시오. (50점)
7. 600–700 자, đếm cả dấu cách. Bài mẫu chính thức: kỳ 52 ghi 616자, kỳ 60 ghi 693자
8. Khoảng 70–110 자
9. Khoảng 150–200 자
10. Đoạn 4: câu hỏi 3 + kết. Ý kiến, lý do mới, câu kết; rồi đếm 자
11. Khoảng 180–220 자
12. 요즘 ○○ 사람이 많다. ○○에는 좋은 점과 나쁜 점이 모두 있다.
13. 먼저 이 일의 가장 큰 장점은 ○○다는 것이다. 예를 들어 ○○면 ○○ 수 있다.
14. -다는 것이다 · -으면
15. 그러나 ○○면 ○○게 된다. 또한 ○○기 때문에 ○○기 어렵다.
16. -게 되다 · -기 때문에
17. 나는 ○○에 찬성한다. 왜냐하면 ○○기 때문이다. 따라서 ○○는 것이 좋다.
18. -기 때문이다 · -는 것이 좋다
19. Khung tối thiểu cho bài khoảng 350–450 자: đủ 3 câu hỏi, có chia đoạn, đuôi -다. Tài liệu NIIED không ghi cách trừ điểm cho bài ngắn hơn 600 자; bài ngắn khó đạt mức cao vì nội dung chưa phong phú. Viết đủ khung trước, còn giờ thì thêm ví dụ vào đoạn 2 và 3 để tiến tới 600 자.
20. 요즘 주변에서 ○○을 쉽게 볼 수 있다. · ○○에는 장점과 단점이 모두 있다.
21. 먼저 아르바이트의 가장 큰 장점은 ○○다는 것이다.
22. 또한 ○○ · 다음으로 ○○ · 마지막으로 ○○
23. 예를 들어 ○○면 ○○게 된다.
24. 그러나 ○○ · 반면 ○○
25. 이 때문에 ○○ · 그래서 ○○
26. 나는 ○○에 찬성한다 / 반대한다. · ○○다고 생각한다.
27. 왜냐하면 ○○기 때문이다. · ○○기 때문이다.
28. 따라서 ○○는 것이 좋다. · 이처럼 ○○면 ○○을 수 있다.
29. Mẫu trong đáp án chính thức: 요즘은 … 경우가 많다, 좋은 점도 있지만 문제점도 있다, 먼저 … 가장 큰 장점은 …다는 점이다, 또 다른 …, 이 외에도, 그러나, …을 고려하였을 때 …다고 생각한다, 이러한 이유로. Khi đã chắc ngữ pháp cấp 3, thay dần bằng các mẫu này.
30. 장점 / 단점
31. 장점과 단점이 모두 있다
32. 찬성
33. ○○에 찬성한다
34. 반대
35. ○○에 반대한다
36. 의견
37. 자신의 의견
38. 방해
39. 공부에 방해가 되다
40. 부담
41. 부담이 적다
42. 목표
43. 목표를 세우다
44. 꾸준히
45. 꾸준히 읽다
46. 고려
47. …을 고려하였을 때 (mẫu chính thức)
48. 문제점
49. 아르바이트의 문제점
50. 근거
51. 근거를 들다
52. 필요성
53. 독서의 필요성
54. 독립
55. 경제적으로 독립하다
56. 사회생활
57. 사회생활에 필요한 태도
58. 책임감
59. 책임감을 배우다
60. 다만
61. 다만 ○○해야 한다
62. 범위
63. 방해가 되지 않는 범위에서
64. 지식
65. 지식을 얻다
66. 인물
67. 소설 속 인물
68. 멀어지다
69. 책에서 멀어지다
70. 이어지다
71. 늦게까지 이어지는 일
72. 어려워하다
73. 긴 글을 어려워하다
74. 흥미
75. 흥미가 줄어들다
76. 줄어들다
77. 점점 줄어든다
78. 활용
79. 짧은 시간을 활용하다
80. 참여
81. 모임에 참여하다
82. -는다 / -ㄴ다 / -다
83. Dùng cho mọi câu trong bài. Không dùng -습니다, -아요
84. 나는 이 의견에 찬성한다.
85. -기 위해(서)
86. 경험을 쌓기 위해 일을 한다.
87. -기 때문이다
88. 공부가 가장 중요하기 때문이다.
89. -다는 것이다
90. cấp 3 (-다고)
91. Dùng khi gọi tên ưu điểm, vấn đề sau 장점은, 문제는. Không dùng ở câu mở bài
92. 장점은 돈을 벌 수 있다는 것이다.
93. -게 되다
94. 친구를 사귀게 되었다.
95. -어지다
96. 공부할 시간이 부족해진다.
97. -는 반면(에)
98. 돈을 버는 반면 시간이 줄어든다.
99. -으려면
100. 습관을 만들려면 목표가 필요하다.
101. -어 두다
102. 시간을 미리 정해 둔다.
103. -다고 생각하다
104. 계획이 필요하다고 생각한다.
105. Viết ưu điểm, vấn đề nhưng không nói 찬성 hay 반대
106. Đoạn ý kiến lại viết 돈을 벌 수 있다 (đã nêu ở đoạn ưu điểm)
107. Đưa lý do mới: 공부가 가장 중요하다
108. 대학생 아르바이트의 장점은 무엇인가? chép làm câu mở
109. Đuôi văn nói, -습니다
110. 찬성해요 / 찬성합니다
111. 찬성한다
112. - 장점: 돈 / - 단점: 시간
113. 알바 / 근데
114. 아르바이트 / 그런데
115. 54. 다음을 주제로 하여 자신의 생각을 600~700자로 글을 쓰시오. 단, 문제를 그대로 옮겨 쓰지 마시오. (50점)
116. 요즘 공부를 하면서 아르바이트를 하는 대학생이 많다. 대학생 아르바이트에 대해서는 찬성하는 사람도 있고 반대하는 사람도 있다. 아래의 내용을 중심으로 ‘대학생 아르바이트’에 대한 자신의 의견을 쓰라. / · 대학생 아르바이트의 장점은 무엇인가? / · 대학생 아르바이트의 문제점은 무엇인가? / · 대학생 아르바이트에 찬성하는가, 반대하는가? 근거를 들어 자신의 의견을 쓰라.
117. Bài mẫu (638 자, đếm cả dấu cách, không tính ô trống đầu đoạn)
118. 요즘 주변에서 공부와 일을 함께 하는 대학생을 쉽게 볼 수 있다. 학생들은 생활비를 벌거나 사회 경험을 쌓기 위해 아르바이트를 한다. 이러한 아르바이트에는 장점과 단점이 모두 있다. / 먼저 아르바이트의 가장 큰 장점은 스스로 돈을 벌어 경제적으로 독립할 수 있다는 것이다. 부모님께 용돈을 받지 않고 직접 번 돈으로 생활하면 돈을 아껴 쓰게 된다. 또한 일을 하면서 사회생활에 필요한 태도와 책임감을 배울 수 있다. 예를 들어 식당에서 일하면 손님을 친절하게 대하는 방법과 다른 직원과 함께 일하는 방법을 익히게 된다. / 그러나 아르바이트를 너무 많이 하면 공부할 시간이 부족해진다. 밤늦게까지 일을 하면 다음 날 수업에 집중하기 어렵고 건강이 나빠질 수도 있다. 이 때문에 성적이 떨어지는 학생도 적지 않다. 또한 일하는 시간이 길어지면 친구를 사귀거나 동아리 활동을 할 시간이 없어서 대학 생활을 제대로 즐기지 못한다. / 나는 대학생 아르바이트에 찬성한다. 다만 공부에 방해가 되지 않는 범위에서 해야 한다고 생각한다. 대학생에게 가장 중요한 일은 공부이기 때문이다. 일주일에 일하는 시간을 미리 정해 두고, 시험 기간에는 일을 줄이면 공부와 일을 함께 할 수 있다. 따라서 대학생은 자신의 상황에 맞게 계획을 세우고 아르바이트를 하는 것이 좋다.
119. Đoạn 2 trả lời câu hỏi 1 (độc lập kinh tế, thái độ và trách nhiệm); đoạn 3 câu hỏi 2 (thiếu giờ học, sức khỏe, đời sống đại học); đoạn 4 câu hỏi 3 (찬성 có điều kiện, lý do mới: việc chính là học)
120. 4 đoạn; từ nối 먼저, 또한, 예를 들어, 그러나, 이 때문에, 다만, 따라서
121. Mọi câu -다; dùng -기 위해, -다는 것이다, -게 되다, -어지다, -어 두다, -기 때문이다
122. ✅ Độ dài: 638 자 (đếm cả dấu cách), trong khoảng 600–700. Miwiz tự đối chiếu barem, giáo viên chưa chấm.
123. 책은 오랫동안 사람들에게 지식과 생각을 전해 왔다. 그런데 최근에는 일 년 동안 책을 한 권도 읽지 않는 사람이 늘고 있다. 아래의 내용을 중심으로 ‘독서의 필요성과 방법’에 대한 자신의 생각을 쓰라. / · 책을 읽는 것은 왜 필요한가? / · 사람들이 책을 잘 읽지 않는 이유는 무엇인가? / · 책을 꾸준히 읽으려면 어떻게 해야 하는가?
124. Bài mẫu (646 자, đếm cả dấu cách, không tính ô trống đầu đoạn)
125. 요즘 지하철에서 책을 읽는 사람보다 스마트폰을 보는 사람이 훨씬 많다. 그러나 독서는 지금도 우리 삶에 꼭 필요한 활동이다. / 독서가 필요한 이유는 먼저 책을 통해 지식을 얻을 수 있기 때문이다. 책에는 오랜 시간 동안 쌓인 정보와 생각이 잘 정리되어 있다. 또한 책을 읽으면 가 보지 못한 곳이나 해 보지 못한 일을 경험할 수 있다. 소설 속 인물의 이야기를 읽으면서 나와 다른 사람을 이해하는 마음도 생긴다. / 그런데 많은 사람들이 책에서 멀어진 데에는 두 가지 이유가 있다. 첫째, 바쁜 생활 때문에 책을 읽을 시간이 부족하다. 학생은 공부와 시험 준비로, 직장인은 늦게까지 이어지는 일로 피곤해서 책을 펴기 어렵다. 둘째, 스마트폰으로 짧은 영상과 글을 보는 데 익숙해져서 긴 글을 끝까지 읽는 것을 어려워한다. 긴 책을 읽다가 중간에 그만두는 일이 반복되면 독서에 대한 흥미도 점점 줄어든다. / 독서를 습관으로 만들기 위해서는 먼저 작은 목표를 세우는 것이 좋다. 하루에 열 쪽 읽기처럼 쉬운 목표부터 시작하면 부담이 적다. 다음으로 출퇴근 시간처럼 짧은 시간을 활용하면 바쁜 사람도 책을 읽을 수 있다. 마지막으로 독서 모임에 참여하여 다른 사람과 생각을 나누면 독서가 더 즐거워진다. 이처럼 작은 노력부터 시작하면 누구나 책 읽는 습관을 만들 수 있다.
126. 4 đoạn; 첫째, 둘째 cho nguyên nhân; 먼저, 다음으로, 마지막으로 cho cách làm; câu kết 이처럼
127. Mọi câu -다; dùng -기 때문이다, -어지다, -다가, -기 위해서는, -는 것이 좋다
128. Câu hỏi 2, 3 được diễn đạt lại: 책에서 멀어진 데에는 …, 독서를 습관으로 만들기 위해서는 …
129. ✅ Độ dài: 646 자 (đếm cả dấu cách), trong khoảng 600–700. Miwiz tự đối chiếu barem, giáo viên chưa chấm.
130. Đếm 자, tự chấm: đủ 3 câu hỏi chưa, không lặp ý chưa, 4 đoạn chưa, mọi câu -다 chưa
