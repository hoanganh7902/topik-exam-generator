# Ghi chú duyệt: Chọn chủ đề (Đọc 31–33) · TOPIK I cấp 2

Tệp: `cap2-doc-cau31-33.json` → `cap2-doc-cau31-33.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 1 cảnh báo. Cảnh báo giữ: `조용` là gốc của 조용하다 (1급) bị Kiwi tách.

Bài riêng cho người nhắm cấp 2: không chép bài cấp 1, không dùng lại câu mẫu cấp 1 (đã đối chiếu với `cap1-doc-*.json` cùng dạng).

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, mốc 140/200, câu lệnh, bản đồ dạng câu | [CHUẨN] (`standard/pbt/PBT-standard.md` mục 2, 3, 4) |
| Đọc khoảng 70 điểm, 25–30 câu; chắc 31–48, lấy thêm ở 49–70 | `02-topik1-doc.md` mục A2, A4 (tính từ [CHUẨN]); 31–48 = 45 điểm, 49–70 = 55 điểm, tính từ bảng điểm |
| Năng lực cấp 2 | [TC-NIIED] (`02-topik1-doc.md` mục A3) |
| Loại văn bản, độ dài chữ Hàn, độ dài phương án, đòn bẩy độ khó | [ĐO] (`design-guide/pbt/topik1-doc.md`) |
| Công thức các bước, cặp dễ nhầm, bảng nói lại | Miwiz soạn, dựa trên `02-topik1-doc.md` mục E1–E9 |
| Lộ trình cấp 2, chia giờ | `02-topik1-doc.md` mục B2, F1 (gợi ý của Miwiz, không phải quy định) |
| Luyện mỗi ngày | `02-topik1-doc.md` mục C1, C2: [WEB], [NC-GD] |
| Cấp từ vựng, ngữ pháp | [NIKL] (`du-lieu/nikl-tu-vung-cap.tsv`, `nikl-ngu-phap-cap.tsv`). Từ: `kiem_bai.py`. Ngữ pháp: quét thêm bằng regex mọi mẫu 3급 trở lên (-어지다, -어 드리다, -으려면, -으면 좋겠다, -은 다음에, -어도 ngoài -어도 되다, -는지, -던, 대신, 위해...): chỉ còn trong câu lệnh chuẩn của đề |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Đề để luyện | [NIIED-ĐỀ], đề luyện Miwiz |
| Câu mẫu, đoạn văn, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở đề thật |
| Bẫy | [TK họ B] (B1, B2, B3, B4) (`design-guide/pbt/chung.md` mục 4) |
| Bảng 18 phạm trù cấp 2 | Miwiz chọn từ danh mục [NIKL] cấp ≤ 2 và chủ đề cấp 2 ở `02-topik1-doc.md` mục D1. Không phải danh sách phạm trù đề thật đã ra |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- 모양: KRDICT nghĩa 1 ghi "hình ảnh, bóng dáng". Bài dùng "hình dáng" (phương án ④ câu mẫu 1), Miwiz soạn.
- 약속: KRDICT ghi "sự hứa hẹn, lời hứa". Bài dùng "lời hẹn, cuộc hẹn" vì đây là phạm trù của đề (hẹn gặp), Miwiz soạn.
- 이사: KRDICT có mục đồng âm "giám đốc" (고급). Bài dùng mục sơ cấp "việc chuyển nhà".
- 키: KRDICT có 4 mục đồng âm. Bài dùng mục sơ cấp "chiều cao".

## Điểm cần người duyệt xem

- Câu mẫu 2 (약속): ① 영화 là việc sẽ làm trong cuộc hẹn, ③ 시간 chỉ khớp câu 2. Người duyệt xem 영화 có bị coi là bảo vệ được không.
- Câu mẫu 1 (색깔): ② 가방 là từ phụ, ① 교통 lấy từ 차.
- Bẫy 결혼 / 가족 (형): xem 가족 có bị coi là bảo vệ được không.
- Bẫy 성격 / 기분: 언니는 잘 웃고 밝습니다 có thể bị hiểu là tâm trạng; câu 2 (말이 없고 조용합니다) giữ hướng tính cách.
- Bảng 5 cặp dễ nhầm (약속/계획, 나이/생일, 성격/기분, 휴일/주말, 위치/장소) là phân biệt Miwiz soạn, cần giáo viên xác nhận.
- Độ dài 3 câu mẫu: 18, 20, 21 chữ Hàn (khung 13–21). Câu mẫu 3 chạm trần.
- Không dạy -으면 좋겠다 (3급).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `đoạn || phương án`; dòng chỉ có `|| ...` là câu hỏi thứ hai của cùng đoạn. Các dòng khác là câu ví dụ trong bảng và phương án bẫy.

1. 언니와 같이 등산하기로 했습니다.
2. 저는 한복을 입은 적이 있습니다.
3. 저는 하얀 강아지를 키웁니다.
4. 형은 키가 큰데 저는 작습니다.
5. 연휴이기 때문에 회사에 안 갑니다.
6. 추석마다 할머니 댁에 갑니다.
7. 저는 고양이를 두 마리 키웁니다. 친구는 강아지를 키웁니다.
8. 형은 다음 달에 결혼합니다. 결혼식은 호텔에서 합니다.
9. 언니는 잘 웃고 밝습니다. 동생은 말이 없고 조용합니다.
10. 토요일과 일요일에는 쉽니다. 다음 주 월요일도 공휴일이라서 쉽니다.
11. 제 차는 빨간색입니다. 가방도 빨간색입니다. || ① 교통 ② 가방 ③ 색깔 ④ 모양
12. 친구와 영화를 보기로 했습니다. 세 시에 만납니다. || ① 영화 ② 약속 ③ 시간 ④ 취미
13. 저는 스무 살입니다. 언니는 저보다 세 살이 많습니다. || ① 생일 ② 언니 ③ 키 ④ 나이
