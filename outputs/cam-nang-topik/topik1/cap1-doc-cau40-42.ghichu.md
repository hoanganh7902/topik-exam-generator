# Ghi chú duyệt: Chọn nội dung không đúng (Đọc 40–42) · TOPIK I cấp 1

Tệp: `cap1-doc-cau40-42.json` → `cap1-doc-cau40-42.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, mốc 80/200, câu lệnh, bản đồ dạng câu | [CHUẨN] (`standard/pbt/PBT-standard.md` mục 3, 4) |
| Đọc khoảng 40 điểm, 14–20 câu, vùng nên chắc 31–48 | `02-topik1-doc.md` mục A2, A4 (tính từ [CHUẨN]) |
| Năng lực cần có | [TC-NIIED] (`02-topik1-doc.md` mục A3) |
| Loại văn bản, độ dài chữ Hàn, độ dài phương án, đòn bẩy độ khó | [ĐO] (`design-guide/pbt/topik1-doc.md`) |
| Công thức các bước | Miwiz soạn, dựa trên `02-topik1-doc.md` mục E1–E9 |
| Bẫy | [TK họ I] (I1–I5) (`design-guide/pbt/chung.md` mục 4) |
| Chia giờ | `02-topik1-doc.md` mục F1 (gợi ý của Miwiz, không phải quy định) |
| Lộ trình | `02-topik1-doc.md` mục B: tuần 4 |
| Cấp từ vựng, ngữ pháp | [NIKL] (`du-lieu/nikl-tu-vung-cap.tsv`, `nikl-ngu-phap-cap.tsv`; kiểm bằng `kiem_bai.py` và quét thêm mọi đuôi định ngữ, đuôi nối: chỉ có mục 1급) |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Luyện mỗi ngày | `02-topik1-doc.md` mục C1, C2: [WEB], [NC-GD] |
| Đề để luyện | [NIIED-ĐỀ], đề luyện Miwiz |
| Câu mẫu, đoạn văn, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở đề thật |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- 안내: KRDICT "sự hướng dẫn"; bài ghi "(sự) hướng dẫn, thông báo" vì dùng làm tiêu đề thông báo.
- Bảng cách đọc số (giờ số thuần Hàn, phút và tiền số Hán Hàn, 유월/시월) là Miwiz soạn, cần duyệt.

## Điểm cần người duyệt xem

- Đề thật in văn bản 40–42 dạng hình; bài viết lại bằng chữ trong khung. Thứ viết tắt (토) bị bộ tách từ đọc thành 토 (3급) nên bài ghi 토요일 đầy đủ; người duyệt cân nhắc có cần ô nói rằng đề thật thường viết tắt.
- Câu mẫu 2: phương án sai 콘서트는 시청 안에서 합니다 (văn bản ghi 시청 앞 공원). Người duyệt xem độ khó có phù hợp cấp 1.
- Không dùng 어른 (2급), 무료 (2급), 할인 (2급), 입구 (2급) dù thông báo thật hay có.
- Tên 하나 도서관, 하나 식당, 봄 콘서트 là tên hư cấu.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `đoạn || phương án`; dòng chỉ có `|| ...` là câu hỏi thứ hai của cùng đoạn. Các dòng khác là câu ví dụ trong bảng và phương án bẫy.

1. 월요일에는 문을 닫습니다.
2. 책을 빌릴 수 있습니다.
3. 일요일에는 문을 열지 않습니다.
4. 표를 사세요.
5. 토요일만 문을 엽니다.
6. 공원에서 콘서트를 합니다.
7. 오전 열 시에 문을 엽니다.
8. 시청 안에서 합니다.
9. 표는 천 원입니다.
10. 학생만 빌릴 수 있습니다.
11. 일요일에 문을 닫습니다.
12. 하나 도서관 안내 / • 시간: 오전 9시 ~ 오후 6시 • 월요일: 문을 닫습니다. • 책: 한 사람이 다섯 권까지 일주일 동안 빌릴 수 있습니다. || ① 월요일에는 도서관 문을 닫습니다. ② 아침 아홉 시에 문을 엽니다. ③ 책을 열 권 빌릴 수 있습니다. ④ 책을 일주일 동안 빌릴 수 있습니다.
13. 봄 콘서트 / • 날짜: 4월 12일 토요일 오후 7시 • 장소: 시청 앞 공원 • 표: 10,000원 (학생 5,000원) || ① 콘서트는 토요일에 합니다. ② 콘서트는 시청 안에서 합니다. ③ 학생 표는 오천 원입니다. ④ 콘서트는 저녁에 시작합니다.
14. 하나 식당 / • 김밥 3,000원 • 라면 4,000원 • 비빔밥 7,000원 • 시간: 오전 10시 ~ 오후 9시 || ① 김밥이 제일 쌉니다. ② 비빔밥은 칠천 원입니다. ③ 저녁에도 밥을 먹을 수 있습니다. ④ 이 식당은 일요일에 문을 닫습니다.
