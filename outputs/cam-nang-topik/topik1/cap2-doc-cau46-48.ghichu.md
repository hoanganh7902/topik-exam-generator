# Ghi chú duyệt: Chọn ý chính (Đọc 46–48) · TOPIK I cấp 2

Tệp: `cap2-doc-cau46-48.json` → `cap2-doc-cau46-48.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 4 cảnh báo. Cảnh báo giữ: `섭섭`, `심심`, `답답` là gốc của 섭섭하다, 심심하다, 답답하다 (2급); `조용` là gốc của 조용하다 (1급). Kiwi tách gốc tính từ.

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
| Bẫy | [TK họ D] (D1, D3, D4, D5) (`design-guide/pbt/chung.md` mục 4) |
| Ý chính hay ở câu cuối, sau 그래서 | `02-topik1-doc.md` mục E6 ([WEB]); phần 그런데 / 그래서 là Miwiz soạn |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- 섭섭하다: KRDICT nghĩa 1 "thất vọng, ê chề". Bài dùng "buồn, tiếc (khi xa người, khi bị quên)", Miwiz soạn.
- 답답하다: KRDICT nghĩa 1 "ngột ngạt". Bài dùng nghĩa 2 viết gọn "bức bối, khó chịu trong lòng".
- 부럽다: KRDICT "ghen tị, ganh tị, thèm muốn...". Bài ghi "thèm, ghen tị (muốn được như người khác)".
- 심심하다: dùng mục sơ cấp "buồn chán" (KRDICT có ba mục cao cấp khác nghĩa).

## Điểm cần người duyệt xem

- Câu mẫu 1 ③ dùng -으려고 합니다 để nói lại -기로 했습니다. ② (chi tiết đúng câu 1) và ③ cần chắc chỉ ③ là ý chính.
- Câu mẫu 2 không có đuôi chỉ ý; ý chính 친구를 빨리 만나고 싶습니다 rút từ hành động. Xem ② 요즘 식당을 찾고 있습니다 có bị coi là bảo vệ được không.
- Câu mẫu 3: ② 공원에서 산책하는 것이 좋습니다 là khái quát từ hai câu cảm nhận.
- Câu ý chính ở bảng bẫy: 저는 드라마를 보면 한국어 공부가 됩니다. Xem cách nói 공부가 되다 có tự nhiên không.
- Không dạy -으면 좋겠다 (3급), -고 싶어 하다 (3급).
- Độ dài: 58, 51, 57 chữ Hàn (khung 38–59).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `đoạn || phương án`; dòng chỉ có `|| ...` là câu hỏi thứ hai của cùng đoạn. Các dòng khác là câu ví dụ trong bảng và phương án bẫy.

1. 친구들과 여행해서 즐거웠습니다.
2. 가족과 같이 있어서 행복합니다.
3. 혼자 살아서 가끔 외롭습니다.
4. 고향 음식이 그립습니다.
5. 한국어를 잘하는 친구가 부럽습니다.
6. 친구가 이사를 가서 섭섭합니다.
7. 방학에 할 일이 없어서 심심합니다.
8. 한국어를 잘 못해서 답답했습니다.
9. 집이 가까워서 편합니다.
10. 시험 때문에 걱정이 많습니다.
11. 이 책은 공부에 도움이 됩니다.
12. 운동을 하기로 결심했습니다.
13. 내년에 한국에 가기로 했습니다.
14. 이 일이 저한테 맞는 것 같습니다.
15. 한국 음식을 만들어 보고 싶습니다.
16. 한국 친구를 많이 사귀게 되었습니다.
17. 어제 시장에 갔는데 사람이 많았습니다.
18. 집이 멀기 때문에 일찍 나갑니다.
19. 저는 요즘 저녁마다 한국 드라마를 봅니다. 처음에는 말이 빨라서 잘 몰랐는데 지금은 많이 알아듣게 되었습니다. 드라마가 한국어 공부에 도움이 되는 것 같습니다.
20. 저는 저녁마다 드라마를 봅니다.
21. 저는 드라마가 어려워서 싫습니다.
22. 저는 텔레비전을 보는 것을 다 좋아합니다.
23. 저는 드라마를 만들고 싶습니다.
24. 저는 드라마를 보면 한국어 공부가 됩니다.
25. 저는 회사까지 매일 지하철을 탑니다. 그런데 아침에는 사람이 너무 많아서 힘듭니다. 그래서 다음 주부터 자전거를 타고 회사에 가기로 했습니다. || ① 저는 지하철을 타는 것을 좋아합니다. ② 저는 매일 지하철로 회사에 다닙니다. ③ 저는 자전거를 타고 회사에 다니려고 합니다. ④ 저는 회사 근처로 이사하고 싶습니다.
26. 제 고향 친구가 다음 주에 한국에 옵니다. 친구를 못 만난 지 삼 년이 되었습니다. 그래서 요즘 친구와 같이 갈 식당을 찾고 있습니다. || ① 저는 고향에 가고 싶습니다. ② 저는 요즘 식당을 찾고 있습니다. ③ 저는 친구를 자주 만납니다. ④ 저는 친구를 빨리 만나고 싶습니다.
27. 저는 주말마다 집 근처 공원에서 산책을 합니다. 공원은 나무가 많고 조용해서 기분이 좋습니다. 산책을 한 후에는 공부도 더 잘 되는 것 같습니다. || ① 저는 주말마다 공원에 갑니다. ② 저는 공원에서 산책하는 것이 좋습니다. ③ 저는 운동하는 것을 다 좋아합니다. ④ 저는 공원에서 공부하고 싶습니다.
