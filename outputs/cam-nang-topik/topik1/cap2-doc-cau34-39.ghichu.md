# Ghi chú duyệt: Điền chỗ trống (Đọc 34–39) · TOPIK I cấp 2

Tệp: `cap2-doc-cau34-39.json` → `cap2-doc-cau34-39.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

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
| Bẫy | [TK họ F] (F1, F2, F3, F4, F6) (`design-guide/pbt/chung.md` mục 4) |
| Câu 37, 38 chỉ gặp trạng từ hoặc vị ngữ | [ĐO] (`design-guide/pbt/topik1-doc.md`) |
| Danh sách trợ từ, vĩ tố cấp 2 | [NIKL] 2급, đúng các mục lời giao việc nêu (처럼, 마다, 밖에, 이나, -거나, -는데, -으면, -으면서, -게 되다, -기 때문에) thêm 한테서 |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- 별로: KRDICT nghĩa 1 "một cách đặc biệt". Bài dùng "không ... lắm" (đi với phủ định), Miwiz soạn.
- 혹시: KRDICT "biết đâu, không chừng". Bài dùng "liệu, có khi nào" (nghĩa trong câu hỏi), Miwiz soạn.
- 곧: KRDICT "ngay". Bài ghi "sắp, ngay".
- 이미: KRDICT "trước, rồi". Bài ghi "đã (xong) rồi".
- 벌써: KRDICT "đã". Bài ghi "đã ... rồi (sớm hơn nghĩ)" theo phần giải nghĩa.
- 훨씬: KRDICT "hơn hẳn, rất". Bài ghi "hơn nhiều".
- 직접: KRDICT "trực tiếp". Bài ghi "tự mình, trực tiếp".

## Điểm cần người duyệt xem

- Bẫy F2 lúc đầu định dùng 친구( ) 선물을 받았습니다 với bẫy 에게; đã bỏ vì 에게 + 받다 vẫn đúng chuẩn. Bẫy hiện tại: 두 명( ) 있습니다, bẫy 밖에.
- Câu mẫu 1: 물( ) 없습니다, đáp án 밖에. 물도 없습니다 cũng tự nhiên nhưng 도 không có trong phương án.
- Câu mẫu 2: ② 먹을 수 없습니다 bị loại vì mất thế đối lập 처음에는 ... 지금은 잘. Người duyệt xem có bảo vệ được không.
- Câu mẫu 3: ③ 벌써 bị loại vì không hợp thói quen hiện tại; xem cách giải thích "gần nghĩa thời gian, khác sắc thái".
- Giải thích -는데 ghi hai nghĩa (đối lập, bối cảnh); -으면 ghi "không dùng cho một việc đã xảy ra một lần trong quá khứ" (thói quen quá khứ vẫn dùng được, xem bài 49–70).
- Độ dài: 16, 17, 17 chữ Hàn (khung 10–19).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `đoạn || phương án`; dòng chỉ có `|| ...` là câu hỏi thứ hai của cùng đoạn. Các dòng khác là câu ví dụ trong bảng và phương án bẫy.

1. 가끔 부모님께 전화합니다.
2. 형은 항상 일찍 일어납니다.
3. 벌써 열 시입니다.
4. 영화가 이미 시작했습니다.
5. 아까 은행에 갔습니다.
6. 곧 수업이 끝납니다.
7. 내일은 아마 비가 올 것 같습니다.
8. 갑자기 비가 왔습니다.
9. 드디어 시험이 끝났습니다.
10. 숙제를 거의 다 했습니다.
11. 자꾸 기침이 납니다.
12. 우리는 서로 도와줍니다.
13. 언니와 저는 방을 따로 씁니다.
14. 케이크를 직접 만들었습니다.
15. 표를 미리 샀습니다.
16. 지하철이 버스보다 훨씬 빠릅니다.
17. 정류장에서 오래 기다렸습니다.
18. 혹시 제 우산을 봤습니까?
19. 저는 수영을 전혀 못 합니다.
20. 이 식당은 별로 안 비쌉니다.
21. 아직 점심을 안 먹었습니다.
22. 교실에 학생이 두 명밖에 없습니다.
23. 동생은 가수처럼 노래를 잘합니다.
24. 주말마다 수영장에 갑니다.
25. 지갑에 천 원밖에 없습니다.
26. 주스나 우유를 마시겠습니다.
27. 친구한테서 편지를 받았습니다.
28. 주말에는 책을 읽거나 쉽니다.
29. 비가 오는데 우산이 없습니다.
30. 비가 오면 집에서 쉽니다.
31. 음악을 들으면서 공부합니다.
32. 한국 회사에서 일하게 되었습니다.
33. 길이 막히기 때문에 지하철을 탑니다.
34. 교실에 학생이 두 명( ) 있습니다.
35. 시간이 ( ) 같이 영화를 봅시다.
36. 저는 ( ) 점심을 안 먹었습니다. 배가 고픕니다.
37. 지하철이 버스보다 훨씬 ( ). 그래서 지하철을 탑니다.
38. 냉장고에 우유가 없습니다. 물( ) 없습니다. || ① 마다 ② 밖에 ③ 처럼 ④ 이나
39. 처음에는 김치를 못 먹었습니다. 지금은 잘 ( ). || ① 먹지 마십시오 ② 먹을 수 없습니다 ③ 먹게 되었습니다 ④ 먹은 적이 없습니다
40. 저는 커피를 ( ) 안 마십니다. 우유만 마십니다. || ① 미리 ② 훨씬 ③ 벌써 ④ 전혀
