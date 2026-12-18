# Ghi chú duyệt: Chọn ý chính (Đọc 46–48) · TOPIK I cấp 1

Tệp: `cap1-doc-cau46-48.json` → `cap1-doc-cau46-48.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, mốc 80/200, câu lệnh, bản đồ dạng câu | [CHUẨN] (`standard/pbt/PBT-standard.md` mục 3, 4) |
| Đọc khoảng 40 điểm, 14–20 câu, vùng nên chắc 31–48 | `02-topik1-doc.md` mục A2, A4 (tính từ [CHUẨN]) |
| Năng lực cần có | [TC-NIIED] (`02-topik1-doc.md` mục A3) |
| Loại văn bản, độ dài chữ Hàn, độ dài phương án, đòn bẩy độ khó | [ĐO] (`design-guide/pbt/topik1-doc.md`) |
| Công thức các bước | Miwiz soạn, dựa trên `02-topik1-doc.md` mục E1–E9 |
| Bẫy | [TK họ D] (D1, D3, D4, D5; D6 chỉ dùng cho TOPIK II) (`design-guide/pbt/chung.md` mục 4) |
| Chia giờ | `02-topik1-doc.md` mục F1 (gợi ý của Miwiz, không phải quy định) |
| Lộ trình | `02-topik1-doc.md` mục B: tuần 5 |
| Cấp từ vựng, ngữ pháp | [NIKL] (`du-lieu/nikl-tu-vung-cap.tsv`, `nikl-ngu-phap-cap.tsv`; kiểm bằng `kiem_bai.py` và quét thêm mọi đuôi định ngữ, đuôi nối: chỉ có mục 1급) |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Luyện mỗi ngày | `02-topik1-doc.md` mục C1, C2: [WEB], [NC-GD] |
| Đề để luyện | [NIIED-ĐỀ], đề luyện Miwiz |
| Câu mẫu, đoạn văn, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở đề thật |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- 그런데 / 그래서: bài thêm ghi chú "ý sau 그런데 thường là điều người viết muốn nói" theo 02-topik1-doc.md mục E1 ("câu sau 그런데"), không phải nghĩa từ điển.
- Nghĩa các từ tình cảm lấy từ KRDICT, rút gọn (힘들다 "vất vả, mệt" từ "mất sức, mệt mỏi").

## Điểm cần người duyệt xem

- Câu mẫu 2 (khó): ý chính 저는 어머니가 보고 싶습니다 phải rút từ "sống một mình + thư của mẹ + 고향 생각이 많이 났습니다". Người duyệt xem có phương án nào khác bảo vệ được không.
- 02-topik1-doc.md mục E6 nêu -으면 좋겠다 là dấu hiệu ý chính; danh mục NIKL xếp -으면 좋겠다 ở 3급 (-으면 ở 2급). Bài cấp 1 chỉ nhắc nhận ra, không dạy. Đề nghị ghi rõ cấp trong tệp 02 (chưa sửa vì không được phép).
- -어야 하다 là dạng đồng nghĩa ghi kèm mục 1급 -어야 되다 trong danh mục NIKL.
- Không dùng 한국어 (NIKL xếp 3급) nên câu mẫu 1 đổi sang học piano.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `đoạn || phương án`; dòng chỉ có `|| ...` là câu hỏi thứ hai của cùng đoạn. Các dòng khác là câu ví dụ trong bảng và phương án bẫy.

1. 저는 봄이 제일 좋습니다.
2. 저는 겨울이 싫습니다.
3. 친구를 만나서 기쁩니다.
4. 친구가 고향에 가서 슬픕니다.
5. 요즘 수영이 재미있습니다.
6. 아르바이트가 조금 힘듭니다.
7. 친구에게 정말 고맙습니다.
8. 피아노를 잘 치고 싶습니다.
9. 내일은 일찍 일어나야 합니다.
10. 힘들지만 재미있습니다.
11. 일찍 일어나려고 일찍 잡니다.
12. 저는 운동을 싫어했습니다. 그런데 작년부터 동생과 같이 수영을 배웁니다. 지금은 수영이 아주 재미있습니다.
13. 저는 작년부터 수영을 배웁니다.
14. 저는 운동이 재미없습니다.
15. 저는 운동을 다 좋아합니다.
16. 저는 동생과 같이 운동하고 싶습니다.
17. 저는 요즘 수영이 재미있습니다.
18. 저는 요즘 피아노를 배웁니다. 매일 저녁에 한 시간 동안 연습합니다. 피아노를 더 잘 치고 싶습니다. || ① 저는 매일 저녁에 연습을 합니다. ② 저는 피아노를 잘 치고 싶습니다. ③ 저는 피아노 연습이 싫습니다. ④ 저는 피아노를 가르치고 싶습니다.
19. 저는 한국에 혼자 삽니다. 어제 고향에서 어머니가 김치와 편지를 보냈습니다. 편지를 읽고 고향 생각이 많이 났습니다. || ① 저는 어제 어머니의 편지를 받았습니다. ② 저는 고향 김치를 좋아합니다. ③ 저는 어머니가 보고 싶습니다. ④ 저는 혼자 살아서 좋습니다.
