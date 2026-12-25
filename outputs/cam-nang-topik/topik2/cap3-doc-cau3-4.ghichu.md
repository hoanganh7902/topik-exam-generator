# Ghi chú duyệt: Chọn cấu trúc gần nghĩa (Đọc 3–4) · TOPIK II cấp 3

Tệp: `cap3-doc-cau3-4.json` → `cap3-doc-cau3-4.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm, Đọc đánh số lại từ 1 | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-doc.md` |
| Cấp 3 = 120/300; Đọc khoảng 40/100 = 20 câu (chia đều ba phần) | `04-topik2-doc.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc câu 1–18, thêm vài câu 19–24 | `04-topik2-doc.md` mục A4 (Miwiz suy, không phải quy định); cấp tính theo tổng điểm [CHUẨN] |
| Chia giờ (1–18 khoảng 15 phút; 19–41 khoảng 30 phút) | `04-topik2-doc.md` mục F1 (gợi ý Miwiz theo [ĐO]) |
| Năng lực cần có | [TC-NIIED] (`04-topik2-doc.md` mục A3) |
| Độ dài văn bản, độ dài phương án, tỉ lệ từ cấp 1–2, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik2-doc.md` (giới hạn và đòn bẩy độ khó của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược của họ, ghi trong ngoặc ở bảng giải |
| Công thức các bước, mẹo | Miwiz soạn, dựa trên `04-topik2-doc.md` mục E ([TK], [TT], [WEB]) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Luyện mỗi ngày | `04-topik2-doc.md` mục C1, C2; ôn giãn cách [NC-GD] |
| Lộ trình tuần | `04-topik2-doc.md` mục B (gợi ý của Miwiz, không phải quy định) |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; tên người, địa danh hư cấu |
| Cặp ngữ pháp gần nghĩa | `04-topik2-doc.md` mục D3 (-자마자 ↔ -는 대로) và Miwiz chọn thêm các cặp 1–3급; cấp [NIKL]. Cặp do Miwiz chọn, cần giáo viên bản ngữ duyệt |
| Họ M1–M4 | [TK họ M] |


## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- Bảng từ đi kèm: 보니(까) ghi "thấy ... nên", Miwiz soạn (không phải mục từ riêng).
- 결국: bài ghi "rốt cuộc".

## Điểm cần người duyệt xem

- Câu mẫu 2: đáp án 봐서 (-어서) cho -느라고. -느라고 còn nghĩa "đang mải làm" mà -어서 không có; đề thật thường ghép -느라고 với -는 바람에 (4급). Người duyệt xác nhận cặp -느라고 ≈ -어서 chấp nhận được ở mức cấp 3.
- Câu mẫu 1: đã cố ý không đưa -는 것 같다 và -을 수도 있다 vào phương án vì có thể cãi là gần nghĩa.
- Câu mẫu 3 ② 만들기로 했다: gắn M1 (quyết định, chưa chắc đã làm). Câu gốc có 미리 và thì quá khứ nên chỉ -어 두다 giữ nghĩa "đã làm sẵn".
- Bảng bẫy M1: 좋은 편이다 cho 좋은가 보다. Bảng M2: -어서 trình tự vs nguyên nhân (친구를 만나서 영화를 봤다).
- -는 대로 và -어 버리다 là 4급, chỉ nêu trong bảng và ô chú ý để nhận ra, không dùng làm đáp án.
- Vị trí đáp án: ④, ②, ③. Độ dài câu đề: 22, 20, 18 chữ (giới hạn 15–23).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `văn bản || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 밖이 시끄러운 걸 보니 무슨 일이 있나 보다.
2. 창문을 열어 놓았다.
3. 청소하느라고 전화를 못 받았다.
4. 살을 빼기 위해서 운동을 한다.
5. 수업이 끝나자마자 집에 갔다.
6. 늦잠을 자서 비행기를 놓치고 말았다.
7. 기분이 좋은가 보다
8. 좋은 편이다
9. 만났기 때문에
10. 도착하자마자
11. 도착하기 전에
12. 만들어 놓았다
13. 만들어 보았다
14. 동생이 아까부터 계속 웃는 걸 보니 기분이 좋은가 보다. || ① 좋아야 한다 ② 좋은 편이다 ③ 좋으면 좋겠다 ④ 좋은 모양이다
15. 어젯밤에 드라마를 보느라고 숙제를 하지 못했다. || ① 보려고 ② 봐서 ③ 보기 전에 ④ 봐도
16. 손님이 오기 전에 음식을 미리 만들어 놓았다. || ① 만들어 보았다 ② 만들기로 했다 ③ 만들어 두었다 ④ 만들고 싶었다

## Lưu ý chung

- Phần gạch chân dựng bằng thẻ <u> trong khối doan.
- Ngữ pháp đáp án và phương án đều 1–3급: -은가 보다, -는 모양이다, -는 편이다, -으면 좋겠다, -어 놓다, -어 두다, -느라고 (3급); -어 보다, -기로 하다, -어서, -으려고, -기 전에, -고 싶다 (1–2급).
- Bộ thẻ đề xuất 17 thẻ. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
