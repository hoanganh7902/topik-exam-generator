# Ghi chú duyệt: Điền chỗ trống (Đọc 34–39) · TOPIK I cấp 1

Tệp: `cap1-doc-cau34-39.json` → `cap1-doc-cau34-39.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 1 cảnh báo («④ 을»: bộ tách từ đọc trợ từ đứng riêng là danh từ lạ; đây là phương án trợ từ, giữ).

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, mốc 80/200, câu lệnh, bản đồ dạng câu | [CHUẨN] (`standard/pbt/PBT-standard.md` mục 3, 4) |
| Đọc khoảng 40 điểm, 14–20 câu, vùng nên chắc 31–48 | `02-topik1-doc.md` mục A2, A4 (tính từ [CHUẨN]) |
| Năng lực cần có | [TC-NIIED] (`02-topik1-doc.md` mục A3) |
| Loại văn bản, độ dài chữ Hàn, độ dài phương án, đòn bẩy độ khó | [ĐO] (`design-guide/pbt/topik1-doc.md`) |
| Công thức các bước | Miwiz soạn, dựa trên `02-topik1-doc.md` mục E1–E9 |
| Bẫy | [TK họ F] (F1, F2, F3, F6) (`design-guide/pbt/chung.md` mục 4) |
| Chia giờ | `02-topik1-doc.md` mục F1 (gợi ý của Miwiz, không phải quy định) |
| Lộ trình | `02-topik1-doc.md` mục B: tuần 3 |
| Cấp từ vựng, ngữ pháp | [NIKL] (`du-lieu/nikl-tu-vung-cap.tsv`, `nikl-ngu-phap-cap.tsv`; kiểm bằng `kiem_bai.py` và quét thêm mọi đuôi định ngữ, đuôi nối: chỉ có mục 1급) |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Luyện mỗi ngày | `02-topik1-doc.md` mục C1, C2: [WEB], [NC-GD] |
| Đề để luyện | [NIIED-ĐỀ], đề luyện Miwiz |
| Câu mẫu, đoạn văn, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở đề thật |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- 별로: KRDICT ghi "một cách đặc biệt". Bài dùng "không ... lắm (đi với phủ định)", Miwiz soạn.
- 에게 / 한테: KRDICT nghĩa đầu "đối với (sở thuộc, vị trí)". Bài dùng "cho, đến (người nhận)", Miwiz soạn.
- 으로: KRDICT nghĩa đầu "sang (hướng)". Bài ghi "bằng; về phía" (phương tiện + hướng), Miwiz soạn.
- Trợ từ 이/가, 을/를: KRDICT không có từ tương ứng tiếng Việt; bài ghi chức năng "trợ từ chủ ngữ / tân ngữ".

## Điểm cần người duyệt xem

- Câu "Câu 3 điểm (37, 38): ở các đề thật đã đo chỉ gặp trạng từ hoặc vị ngữ" lấy từ design-guide (đo trên các kỳ dự án có), không phải quy định NIIED.
- Câu mẫu 2 (배가 아픕니다. 그래서 밥을 ( ) 먹었습니다): người duyệt xem 빨리/자주/다시 có phương án nào bảo vệ được không; bài đã bỏ 빨리.
- Ký hiệu ~에, ~에서, ~도, ~만, ~보다 dùng dấu ~ thay cho cách viết trợ từ đứng riêng để bộ kiểm không đọc nhầm thành danh từ.
- Giải thích -어서 "không dùng trước câu mệnh lệnh, rủ rê" và -으러 "chỉ trước 가다, 오다" là quy tắc giản lược cho cấp 1 (thực tế còn 다니다...).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `đoạn || phương án`; dòng chỉ có `|| ...` là câu hỏi thứ hai của cùng đoạn. Các dòng khác là câu ví dụ trong bảng và phương án bẫy.

1. 학교에 갑니다.
2. 책이 방에 있습니다.
3. 도서관에서 공부합니다.
4. 은행에서 일합니다.
5. 친구를 만납니다.
6. 동생에게 선물을 줍니다.
7. 버스를 탑니다.
8. 머리가 아픕니다.
9. 주말에 자주 등산을 합니다.
10. 동생과 같이 갑니다.
11. 저는 혼자 삽니다.
12. 이 옷이 아주 예쁩니다.
13. 가방이 너무 무겁습니다.
14. 밥을 많이 먹었습니다.
15. 커피를 조금 마셨습니다.
16. 시간이 없습니다. 빨리 오세요.
17. 천천히 읽으세요.
18. 아침에 일찍 일어났습니다.
19. 내일 다시 오겠습니다.
20. 제가 먼저 가겠습니다.
21. 아직 숙제를 안 했습니다.
22. 열심히 공부합니다.
23. 날씨가 별로 안 춥습니다.
24. 저는 사과를 제일 좋아합니다.
25. 빵을 먹습니다.
26. 세 시에 학교에 갑니다.
27. 식당에서 밥을 먹습니다.
28. 친구에게 편지를 보냅니다.
29. 지하철로 회사에 갑니다.
30. 저도 학생입니다.
31. 저는 물만 마십니다.
32. 버스보다 지하철이 빠릅니다.
33. 아홉 시부터 일합니다.
34. 친구하고 영화를 봅니다.
35. 밥을 먹고 숙제를 합니다.
36. 비가 와서 집에 있었습니다.
37. 김치는 맵지만 맛있습니다.
38. 책을 사러 서점에 갑니다.
39. 배가 고픕니다. 빵을 ( ).
40. 도서관( ) 공부합니다.
41. 비가 옵니다. ( ) 우산을 씁니다.
42. 방이 덥습니다. 에어컨을 ( ).
43. 어제 공원에 갔습니다. 공원( ) 친구를 만났습니다. || ① 에 ② 이 ③ 에서 ④ 을
44. 배가 아픕니다. 그래서 밥을 ( ) 먹었습니다. || ① 자주 ② 많이 ③ 다시 ④ 조금
45. 오늘은 날씨가 춥습니다. 그래서 창문을 ( ). || ① 열었습니다 ② 닫았습니다 ③ 켰습니다 ④ 입었습니다
