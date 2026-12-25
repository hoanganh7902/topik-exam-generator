# Ghi chú duyệt: Viết bài theo biểu đồ (Viết 53) · TOPIK II cấp 4

Tệp: `cap4-viet-cau53.json` → `cap4-viet-cau53.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 5 cảnh báo. Giữ cả 5: 포인트 / %포인트 (từ ngoại lai của "percentage point", NIKL không có mục; cần giáo viên duyệt có đưa vào `ngoai-danh-muc.tsv` không), 원고지 (thuật ngữ đề thi, đã có trong `ngoai-danh-muc.tsv`), 에 / 으 (nhãn ngữ pháp 에 따라, 으로 인하여 bị tách). Từ trên cấp bài đã giải nghĩa: 인 (5급, "1인 가구", có dòng trong bảng từ vựng). Từ cấp 4 trong bài mẫu (비율, 이용자, 온라인) đều có trong bảng.

## Độ dài bài mẫu (đếm bằng `len()` của chuỗi, cả dấu cách, không tính ô trống đầu đoạn)

- Bài mẫu 1 (1인 가구): **239 자**.
- Bài mẫu 2 (온라인 쇼핑): **283 자**.

Cách đếm 자 giữ như bài cấp 3 (NIIED tính cả dấu cách; bảng so sánh với bài mẫu chính thức kỳ 52, 60 lấy từ cấp 3, đã xác định bằng script). Số liệu hư cấu đã tính lại: 1인 가구 27−18 = 9 và 36−27 = 9, 36÷18 = 2, 36% > 1/3; bảng khảo sát mỗi cột cộng 100%.

Ngữ pháp trong bài mẫu: cấp 4 dùng -은 결과 (cấp 3), 에 비하여, -으며 (cấp 4); không dùng 에도 불구하고 hoặc cấp 5 trở lên.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Câu lệnh, 200–300 자, không tiêu đề, 30 điểm | Đề thật kỳ 52, 60; [CHUẨN] mục 5 |
| Barem 7 / 7 / 8×2, mức A–F, mọi thông tin trên đồ thị | [CHUẨN], [W24], [ĐA-60] |
| Mẫu câu chính thức (조사하였다, 살펴보면, 그 결과, 증가하였다, 이와 같이 …) | [ĐA-52], [ĐA-60] (cụm ngắn) |
| 15 phút, tuần 3 (mẫu câu) và tuần 4 (tính giờ) | `05-topik2-viet.md` B, F1 |
| 원고지 (mỗi ô một chữ, hai chữ số một ô, đầu đoạn trống một ô) | `05` D7 [WEB-TIQ]; "dấu cách chiếm một ô" là suy ra từ mẫu 원고지 trên đề kỳ 60, cần duyệt |
| Cấp ngữ pháp, từ vựng | [NIKL] `du-lieu/nikl-*.tsv` |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py` |
| Mục tiêu cấp 4 (150/300, chia đều 50 điểm, ví dụ phân bổ, năng lực) | `05-topik2-viet.md` A2, A3 [TC-NIIED]; ví dụ của Miwiz, không phải quy định |
| Dùng AI, cấm thi 2 năm | `05-topik2-viet.md` C2, F2 [BGD] |
| Công thức, bảng tín hiệu, bảng lỗi, giải thích "dùng khi / không dùng khi", đề và bài mẫu | Miwiz soạn từ nguồn trên, cần duyệt; không chép đề thật, không mở `exams/pbt/TOPIK_De_thi` |

## Cần giáo viên bản ngữ duyệt

- Đề và bài mẫu (한국시, số liệu 1인 가구, khảo sát 온라인 쇼핑) hoàn toàn hư cấu, tên "한국시" là địa danh giả theo cấp 3.
- "10년마다 9%포인트씩 높아졌으며": đọc đúng từ số liệu (27−18 = 9, 36−27 = 9). Câu suy ra "세 가구 중 한 가구 이상" đã bỏ khỏi bài mẫu vì không có trong tài liệu của đề (Miwiz bỏ để đúng quy tắc câu 53).
- Bài mẫu 2 kết bằng "30대는 가격 때문에, 60대는 가게에 가기 어려워서 이용하는 사람이 가장 많다": chỉ rút từ hàng cao nhất của mỗi cột.
- Giải thích "dùng khi / không dùng khi" của 에 따르면, 에 비하여, -으며, 으로 인하여 là Miwiz soạn.
