# Ghi chú duyệt: Đọc đoạn văn, trả lời hai câu hỏi (Đọc 49–70) · TOPIK I cấp 1

Tệp: `cap1-doc-cau49-70.json` → `cap1-doc-cau49-70.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 2 cảnh báo (따뜻, 시원: bộ tách từ tách 따뜻하다, 시원하다 (1급) thành gốc từ; không phải từ vượt cấp, giữ).

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, mốc 80/200, câu lệnh, bản đồ dạng câu | [CHUẨN] (`standard/pbt/PBT-standard.md` mục 3, 4) |
| Đọc khoảng 40 điểm, 14–20 câu, vùng nên chắc 31–48 | `02-topik1-doc.md` mục A2, A4 (tính từ [CHUẨN]) |
| Năng lực cần có | [TC-NIIED] (`02-topik1-doc.md` mục A3) |
| Loại văn bản, độ dài chữ Hàn, độ dài phương án, đòn bẩy độ khó | [ĐO] (`design-guide/pbt/topik1-doc.md`) |
| Công thức các bước | Miwiz soạn, dựa trên `02-topik1-doc.md` mục E1–E9 |
| Bẫy | [TK họ F] cho ㉠, [TK họ C] cho câu nội dung, [TK họ B] cho 52, [TK họ E] cho 63, C7 cho 70 (`design-guide/pbt/chung.md` mục 4) |
| Chia giờ | `02-topik1-doc.md` mục F1 (gợi ý của Miwiz, không phải quy định) |
| Lộ trình | `02-topik1-doc.md` mục B: tuần 6–7 (đề đầy đủ) |
| Cấp từ vựng, ngữ pháp | [NIKL] (`du-lieu/nikl-tu-vung-cap.tsv`, `nikl-ngu-phap-cap.tsv`; kiểm bằng `kiem_bai.py` và quét thêm mọi đuôi định ngữ, đuôi nối: chỉ có mục 1급) |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Luyện mỗi ngày | `02-topik1-doc.md` mục C1, C2: [WEB], [NC-GD] |
| Đề để luyện | [NIIED-ĐỀ], đề luyện Miwiz |
| Câu mẫu, đoạn văn, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở đề thật |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- 그러니까: KRDICT "vì vậy, vì thế"; bài ghi "vì thế nên" và dùng như từ nối dẫn lời khuyên, Miwiz soạn.
- Bảng 4 kiểu câu hỏi thứ hai: nghĩa tiếng Việt do Miwiz soạn.

## Điểm cần người duyệt xem

- Điểm từng nhóm tính từ bảng điểm [CHUẨN]: 49–50: 4, 51–52: 5, 53–54: 5, 55–56: 5, 61–62: 4, 63–64: 5, 65–66: 5, 67–68: 6, 69–70: 6 = 45 điểm, 18 câu.
- Câu "Câu bỏ trống chắc chắn 0 điểm" là suy luận hiển nhiên; bài KHÔNG nói "TOPIK không trừ điểm câu sai" vì chưa có nguồn trong dự án.
- Câu mẫu 1 dùng từ nối 그런데 làm đáp án; đã không đưa 하지만 vào phương án để tránh hai đáp án.
- Câu mẫu 2: ㉠ là cụm vị ngữ; phương án ④ 창문을 열고 잡니다 là nhiễu "trái câu trước". Người duyệt xem 4 phương án có cùng độ dài, cùng khung.
- Câu mẫu 3 (kiểu 63): đáp án 수업을 목요일로 바꾸려고. Cách nói mục đích đầy đủ hơn (ví dụ báo rằng giờ học đã đổi) cần đuôi định ngữ, thuộc ngữ pháp 2급 trở lên; bài giữ dạng 1급. Người duyệt xem có tự nhiên không.
- "Đuôi nối ngoài cấp 1: -거나, -으면 (cấp 2)": theo danh mục NIKL (-으면 2급; -거나 là mục 2급 trong 02-topik1-doc.md D4b).
- Lộ trình cấp 2 ghi theo 02-topik1-doc.md mục B2 (tuần 3: ㉠; tuần 5: 63, 69–70).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `đoạn || phương án`; dòng chỉ có `|| ...` là câu hỏi thứ hai của cùng đoạn. Các dòng khác là câu ví dụ trong bảng và phương án bẫy.

1. 밥을 먹고 공원에 갑니다.
2. 눈이 와서 학교에 못 갔습니다.
3. 춥지만 날씨가 맑습니다.
4. 비가 오니까 집에서 쉽시다.
5. 스키를 타러 산에 갑니다.
6. 수업 시간을 바꾸려고 글을 썼습니다.
7. 자기 전에 책을 읽습니다.
8. 수업이 끝난 후에 만납시다.
9. 처음에는 힘들었습니다. ( 그래서 ) 지금은 재미있습니다.
10. 겨울에는 춥습니다. 그래서 바다에서 수영을 합니다 .
11. 저는 매일 아침 일곱 시에 일어납니다. 일어나서 집 앞 공원에서 삼십 분 동안 걷습니다. 처음에는 아침 운동이 힘들었습니다. ( ㉠ ) 지금은 아침 운동이 아주 재미있습니다. 공원에서 친구도 사귀었습니다. 주말에는 그 친구와 같이 산에도 갑니다. || ① 그래서 ② 그러니까 ③ 그런데 ④ 그리고
12.  || ① 저는 저녁에 공원에서 걷습니다. ② 저는 친구와 같이 아침 운동을 시작했습니다. ③ 저는 주말에 혼자 산에 갑니다. ④ 저는 공원에서 친구를 사귀었습니다.
13. 한국에는 봄, 여름, 가을, 겨울, 네 계절이 있습니다. 봄에는 날씨가 따뜻하고 꽃이 많습니다. 여름에는 아주 덥고 비가 많이 옵니다. 가을에는 날씨가 시원하고 산이 아주 아름답습니다. 겨울에는 춥고 눈이 많이 옵니다. 그래서 겨울에는 사람들이 ( ㉠ ). || ① 바다에서 수영을 합니다 ② 산에서 스키를 탑니다 ③ 공원에서 꽃을 구경합니다 ④ 창문을 열고 잡니다
14.  || ① 한국의 계절 ② 한국의 꽃 ③ 겨울 운동 ④ 한국 여행
15. 요리 교실 안내 / 요리 교실 학생 여러분, 안녕하세요. 다음 주 수요일에는 수업이 없습니다. 제가 수요일에 학교에 일이 있습니다. 그래서 수업을 목요일 오후 세 시로 바꿉니다. 교실은 바꾸지 않습니다. 목요일에 만납시다. 요리 교실 선생님 || ① 요리 교실을 소개하려고 ② 교실을 바꾸려고 ③ 수업을 목요일로 바꾸려고 ④ 학교 일을 도와주려고
16.  || ① 다음 주 수요일에 수업이 있습니다. ② 교실은 바꾸지 않습니다. ③ 목요일 수업은 오전에 합니다. ④ 학생들이 수업 날짜를 바꿨습니다.
