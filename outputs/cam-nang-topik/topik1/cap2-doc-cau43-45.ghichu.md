# Ghi chú duyệt: Chọn nội dung giống (Đọc 43–45) · TOPIK I cấp 2

Tệp: `cap2-doc-cau43-45.json` → `cap2-doc-cau43-45.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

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
| Bẫy | [TK họ C] (C1, C2, C3, C4, C5, C6, C7) (`design-guide/pbt/chung.md` mục 4) |
| Bảng 8 cặp nói lại | Miwiz soạn |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- Không có mục lệch trong bài (bài không có bảng nghĩa từ đơn; bảng từ vựng là cặp câu nói lại).

## Điểm cần người duyệt xem

- Câu mẫu 1 ②: đoạn ghi 학교까지 걸어서 십 분밖에 안 걸립니다, phương án nói lại 걸어서 학교에 갑니다. Người duyệt xem đây là nói lại hay đã là suy luận.
- Câu mẫu 2 ③: gộp câu 1 (미술관) và câu 3 (저 혼자 그림을 보고 왔습니다).
- Câu mẫu 3 ①: 온 지 일 년이 되었습니다 → 일 년 전에 왔습니다.
- Bẫy suy diễn sai: 저는 동생에게 수영을 배웁니다.
- Bảng cặp nói lại: 처음에는 ≈ 전에는 là gần nghĩa, không hoàn toàn trùng.
- Độ dài: 56, 52, 50 chữ Hàn (khung 41–56). Câu mẫu 1 chạm trần.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `đoạn || phương án`; dòng chỉ có `|| ...` là câu hỏi thứ hai của cùng đoạn. Các dòng khác là câu ví dụ trong bảng và phương án bẫy.

1. 한국에 온 지 일 년이 되었습니다.
2. 일 년 전에 한국에 왔습니다.
3. 미술관에 가기로 했습니다.
4. 미술관에 갈 계획이었습니다.
5. 십 분밖에 안 걸립니다.
6. 십 분만 걸립니다.
7. 토요일마다 수영장에 갑니다.
8. 매주 토요일에 수영장에 갑니다.
9. 감기에 걸려서 못 왔습니다.
10. 아파서 오지 못했습니다.
11. 집이 학교에서 멉니다.
12. 집이 학교에서 가깝지 않습니다.
13. 처음에는 매운 음식을 못 먹었습니다.
14. 전에는 매운 음식을 먹지 못했습니다.
15. 한복을 입어 봤습니다.
16. 한복을 입은 적이 있습니다.
17. 서울에 산 지 삼 년이 되었습니다.
18. 친구와 영화를 보기로 했습니다.
19. 형은 바쁜데 저는 시간이 많습니다.
20. 회사 근처로 이사하게 되었습니다.
21. 교실에 두 명밖에 없습니다.
22. 일요일마다 청소를 합니다.
23. 저는 토요일마다 동생과 수영장에 갑니다. 동생은 수영을 잘하는데 저는 아직 잘 못합니다. 그래서 다음 달부터 수영을 배우기로 했습니다.
24. 동생은 수영을 잘 못합니다.
25. 저는 수영을 배우지 않기로 했습니다.
26. 수영장은 집 근처에 있습니다.
27. 저는 지난달부터 수영을 배웠습니다.
28. 저는 매일 수영장에 갑니다.
29. 저는 동생에게 수영을 배웁니다.
30. 저는 다음 달에 수영을 배울 계획입니다.
31. 저는 지난주에 학교 근처로 이사했습니다. 전에는 집이 멀어서 버스를 한 시간 동안 탔습니다. 지금은 학교까지 걸어서 십 분밖에 안 걸립니다. || ① 저는 지금 학교에서 먼 곳에 삽니다. ② 저는 요즘 걸어서 학교에 갑니다. ③ 저는 다음 주에 이사를 합니다. ④ 저는 지금도 버스를 한 시간 동안 탑니다.
32. 저는 일요일에 친구와 미술관에 가기로 했습니다. 그런데 친구가 감기에 걸려서 못 왔습니다. 그래서 저 혼자 그림을 보고 왔습니다. || ① 저는 일요일에 감기에 걸렸습니다. ② 저와 친구는 같이 그림을 봤습니다. ③ 저는 미술관에 혼자 갔습니다. ④ 친구는 미술관에 가고 싶지 않았습니다.
33. 저는 한국에 온 지 일 년이 되었습니다. 처음에는 전화를 받을 때 무서웠습니다. 지금은 한국 친구와 전화로 자주 이야기합니다. || ① 저는 일 년 전에 한국에 왔습니다. ② 저는 지금도 전화를 받을 때 무섭습니다. ③ 저는 한국 친구가 한 명밖에 없습니다. ④ 저는 일 년 후에 한국에 갑니다.
