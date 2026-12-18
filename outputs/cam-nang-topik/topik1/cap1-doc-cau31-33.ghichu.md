# Ghi chú duyệt: Chọn chủ đề (Đọc 31–33) · TOPIK I cấp 1

Tệp: `cap1-doc-cau31-33.json` → `cap1-doc-cau31-33.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, mốc 80/200, câu lệnh, bản đồ dạng câu | [CHUẨN] (`standard/pbt/PBT-standard.md` mục 3, 4) |
| Đọc khoảng 40 điểm, 14–20 câu, vùng nên chắc 31–48 | `02-topik1-doc.md` mục A2, A4 (tính từ [CHUẨN]) |
| Năng lực cần có | [TC-NIIED] (`02-topik1-doc.md` mục A3) |
| Loại văn bản, độ dài chữ Hàn, độ dài phương án, đòn bẩy độ khó | [ĐO] (`design-guide/pbt/topik1-doc.md`) |
| Công thức các bước | Miwiz soạn, dựa trên `02-topik1-doc.md` mục E1–E9 |
| Bẫy | [TK họ B] (B1, B2, B3, B4) (`design-guide/pbt/chung.md` mục 4) |
| Chia giờ | `02-topik1-doc.md` mục F1 (gợi ý của Miwiz, không phải quy định) |
| Lộ trình | `02-topik1-doc.md` mục B: tuần 2 |
| Cấp từ vựng, ngữ pháp | [NIKL] (`du-lieu/nikl-tu-vung-cap.tsv`, `nikl-ngu-phap-cap.tsv`; kiểm bằng `kiem_bai.py` và quét thêm mọi đuôi định ngữ, đuôi nối: chỉ có mục 1급) |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Luyện mỗi ngày | `02-topik1-doc.md` mục C1, C2: [WEB], [NC-GD] |
| Đề để luyện | [NIIED-ĐỀ], đề luyện Miwiz |
| Câu mẫu, đoạn văn, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở đề thật |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- 날짜: KRDICT ghi "số ngày" (nghĩa 1). Bài dùng "ngày tháng" vì đây là phạm trù của đề (삼월 오일, 며칠), Miwiz soạn.
- Các phạm trù 맛, 기분, 값: dùng nghĩa KRDICT ngắn gọn ("vị", "tâm trạng", "giá cả").

## Điểm cần người duyệt xem

- Câu mẫu 2: phương án ② 건강 là bẫy "lấy chi tiết 병원 suy ra phạm trù". Người duyệt xem 직업 có phải đáp án duy nhất (câu 1 회사에 다닙니다 không nêu nghề cụ thể).
- Bẫy "phạm trù của chi tiết khác": 저는 버스를 탑니다. 동생은 지하철을 탑니다. → 교통, bẫy 가족. Người duyệt xem 가족 có bị coi là bảo vệ được không.
- Bẫy "quá hẹp": 바지 + 가방 → 쇼핑, bẫy 옷.
- Không dùng 나이 (NIKL 2급), 색깔 (2급), 동물 (2급) dù đề thật có thể ra các phạm trù này; bài chỉ dạy từ 1급.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `đoạn || phương án`; dòng chỉ có `|| ...` là câu hỏi thứ hai của cùng đoạn. Các dòng khác là câu ví dụ trong bảng và phương án bẫy.

1. 날씨가 덥습니다.
2. 형은 회사원입니다.
3. 딸기도 있습니다.
4. 친구는 가수입니다.
5. 시간이 없습니다.
6. 오늘은 비가 안 옵니다.
7. 저는 주말에 수영을 합니다. 테니스도 칩니다.
8. 저는 버스를 탑니다. 동생은 지하철을 탑니다.
9. 오늘은 월요일입니다. 내일은 화요일입니다.
10. 시장에서 바지를 샀습니다. 가방도 샀습니다.
11. 오늘은 비가 옵니다. 바람도 붑니다. || ① 계절 ② 날씨 ③ 시간 ④ 요일
12. 저는 회사에 다닙니다. 친구는 병원에서 일합니다. || ① 친구 ② 건강 ③ 직업 ④ 공부
