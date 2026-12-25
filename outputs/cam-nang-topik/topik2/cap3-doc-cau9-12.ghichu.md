# Ghi chú duyệt: Chọn nội dung giống (Đọc 9–12) · TOPIK II cấp 3

Tệp: `cap3-doc-cau9-12.json` → `cap3-doc-cau9-12.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 2 cảnh báo giữ lại: 참가비 (từ ghép 참가 3급 + 비, không có mục riêng trong danh mục), 걷기 (danh từ hóa của 걷다 1급 + -기).

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm, Đọc đánh số lại từ 1 | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-doc.md` |
| Cấp 3 = 120/300; Đọc khoảng 40/100 = 20 câu (chia đều ba phần) | `04-topik2-doc.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc câu 1–18, thêm vài câu 19–24 | `04-topik2-doc.md` mục A4 (Miwiz suy, không phải quy định); cấp tính theo tổng điểm [CHUẨN] |
| Chia giờ (1–18 khoảng 15 phút; 19–41 khoảng 30 phút) | `04-topik2-doc.md` mục F1 (gợi ý Miwiz theo [ĐO]) |
| Năng lực cần có | [TC-NIIED] (`04-topik2-doc.md` mục A3) |
| Độ dài văn bản, độ dài phương án, tỉ lệ từ cấp 1–2, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik2-doc.md` (giới hạn và đòn bẩy độ khó của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược của họ, ghi trong ngoặc ở bảng giải |
| Công thức các bước, mẹo | Miwiz soạn, dựa trên `04-topik2-doc.md` mục E ([TK], [TT], [WEB]) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Luyện mỗi ngày | `04-topik2-doc.md` mục C1, C2; ôn giãn cách [NC-GD] |
| Lộ trình tuần | `04-topik2-doc.md` mục B (gợi ý của Miwiz, không phải quy định) |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; tên người, địa danh hư cấu |
| Bốn loại văn bản cố định 9 thông báo, 10 biểu đồ, 11–12 bài báo; phương án 13–23 chữ | [CHUẨN] khung và [ĐO] `design-guide/pbt/topik2-doc.md` |
| Họ C1–C8 | [TK họ C] |
| Mẹo đối chiếu thứ hạng, chiều tăng giảm của biểu đồ | `04-topik2-doc.md` mục E5 |


## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 대상: KRDICT trả về "đại doanh nhân", "giải nhất" trước, mục "đối tượng" ở sau. Bài dùng "đối tượng".
- 무료: KRDICT có mục "vô vị". Bài dùng "miễn phí".
- 조사: bài ghi "khảo sát, điều tra" (KRDICT có cả mục trợ từ).
- 여가: bài ghi "thời gian rảnh".

## Điểm cần người duyệt xem

- Câu mẫu 2 (biểu đồ): đáp án nói về số người (남자가 여자보다 많다) chỉ đúng vì tiêu đề ghi 남녀 각 500명. Đã thêm ô chú ý về điều này. Người duyệt xem có muốn đổi sang cách nói tỉ lệ (비율, 4급, vượt trần cấp 3) không.
- Câu mẫu 2: biểu đồ trong đề thật là hình; bài ghi thành bảng, số liệu nhất quán (mỗi cột cộng 100).
- Câu mẫu 1 ② 비가 오면 대회가 취소된다: thông báo nói dời sang thứ Bảy tuần sau; bài coi là trái nội dung (C3). Đã tránh cách nói 대회를 하지 않는다 vì có thể cãi là đúng cho ngày 10/10.
- Câu mẫu 3 bài báo 87 chữ (giới hạn đến 141). ④ gắn C8: đông người là điều kiện mở rộng, không phải lý do bắt đầu.
- 하늘시, 하늘공원 là tên hư cấu.
- Vị trí đáp án: ④, ③, ②.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `văn bản || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 홈페이지
2. 여가 시간에 하는 일
3. 시는 도서관 문을 연다.
4. 도서관을 늘릴 계획이다.
5. 참가비를 내지 않아도 된다.
6. 조사한 결과 운동을 하는 사람이 많았다.
7. 운동을 한다고 답한 사람
8. 게임: 남자 20, 여자 5
9. 게임을 하는 여자가 남자보다 많다.
10. 비가 오면 다음 주 토요일로 바뀝니다.
11. 비가 오면 대회가 취소된다.
12. 참가한 가족에게 모자를 드립니다.
13. 참가한 가족은 점심을 먹을 수 있다.
14. 오전 9시~12시
15. 대회는 오후에 시작한다.
16. 도서관 세 곳
17. 모든 도서관이 늦게까지 문을 연다.
18. 이용하는 사람이 많으면 늘릴 계획이다.
19. 이용하는 사람이 많아서 시작했다.
20. ◎ 날짜: 10월 10일(토) 오전 9시~12시 / ◎ 장소: 하늘공원 (비가 오면 다음 주 토요일로 바뀝니다) / ◎ 참가 대상: 하늘시에 사는 가족 누구나 / ◎ 신청: 10월 1일까지 홈페이지에서 / ※ 참가비는 없습니다. 참가한 가족에게 모자를 드립니다. || ① 이 대회는 오후에 시작한다. ② 비가 오면 대회가 취소된다. ③ 대회 날 공원에서 신청할 수 있다. ④ 참가하는 가족은 돈을 내지 않아도 된다.
21. Gạch: 오후 / 취소 / 대회 날 + 공원에서 신청 / 돈을 내지 않아도
22. 영화 보기
23. 위 그래프의 내용과 같은 것을 고르십시오. || ① 남자는 영화 보기보다 게임을 더 많이 한다. ② 여자가 가장 많이 하는 일은 여행이다. ③ 운동을 한다고 답한 사람은 남자가 여자보다 많다. ④ 게임을 한다고 답한 사람은 여자가 남자보다 많다.
24. 하늘시는 다음 달부터 시내 도서관 세 곳의 문을 밤 10시까지 연다. 지금까지는 모든 도서관이 저녁 6시에 문을 닫아서 회사원들이 이용하기 어려웠다. 시는 이용하는 사람이 많으면 다른 도서관도 늦게까지 문을 열 계획이다. || ① 지금은 도서관이 밤 10시에 문을 닫는다. ② 지금까지는 회사원들이 퇴근 후에 도서관에 가기 어려웠다. ③ 다음 달부터 모든 도서관이 늦게까지 문을 연다. ④ 이용하는 사람이 많아서 도서관 문을 늦게까지 열기로 했다.
25. Gạch: 지금은 + 10시 / 회사원 + 퇴근 후 / 모든 / 많아서

## Lưu ý chung

- Không dùng 시립 (5급), 제도 (4급), 당일 (4급), 비율 (4급) để giữ trần cấp 3.
- Bộ thẻ đề xuất 20 thẻ. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
