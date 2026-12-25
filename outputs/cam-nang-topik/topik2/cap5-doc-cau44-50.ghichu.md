# Ghi chú duyệt: Đọc đoạn nghị luận (Đọc 44–50) · TOPIK II cấp 5

Tệp: `cap5-doc-cau44-50.json` → `cap5-doc-cau44-50.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 13 cảnh báo; từ trên cấp đã giải nghĩa: 막대, 이의, 감면 (6급)

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-doc.md` |
| Cấp 5 = 190/300; Đọc khoảng 64/100 = 32 câu trên 50 (chia đều ba phần) | `04-topik2-doc.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc (câu 1–41 phần lớn) | `04-topik2-doc.md` mục A4 (Miwiz suy, không phải quy định) |
| Chia giờ | `04-topik2-doc.md` mục F1 (gợi ý Miwiz theo [ĐO]) |
| Năng lực cần có | [TC-NIIED] (`04-topik2-doc.md` mục A3, cấp 5) |
| Độ dài văn bản, độ dài phương án, tỉ lệ từ cấp 1–2 | [ĐO] `design-guide/pbt/topik2-doc.md` (giới hạn của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một họ nhiễu, ghi trong ngoặc ở bảng giải |
| Lộ trình tuần, luyện mỗi ngày | `04-topik2-doc.md` mục B, C1 (gợi ý của Miwiz, không phải quy định) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; hư cấu |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 막대, 이의, 감면: nghĩa theo KRDICT, rút gọn (이의 có hai mục gần nhau; bài dùng "ý kiến phản đối").
- 유니버설 디자인: loanword, nghĩa Miwiz soạn. 먹거리, 장터, 방문객, 여행객, 유모차, 휠체어, 신뢰, 촉구: không có trong danh mục NIKL hoặc không đúng dạng, nghĩa Miwiz soạn.
- 곤란하다 (곤란 3급), 정확하다 (정확 2급): tính theo gốc.

## Từ ngoài danh mục NIKL được giữ (cảnh báo còn lại)

- `누리`, `학당`: trong tên 누리-세종학당 ở mục lộ trình, là tên riêng, giữ nguyên.
- `촉구`, `정확하다`, `그렇게`: tách gốc từ khi dò. `먹거리`, `휠체어`, `유모차`, `여행객`, `장터`, `방문객`, `신뢰`: từ thật, đã giải nghĩa trong bảng.

## Điểm cần người duyệt xem

- Câu 44 ③ và 45 ②: 45 không còn câu chữ trùng với 44; xin xác nhận không ai cãi 45 ③ ("chỉ cho người ngồi xe lăn") là chủ đề, đã bị loại vì đoạn nói "không chỉ cho người ngồi xe lăn".
- Câu 46 ①: "phê phán và đòi đổi hướng" là duy nhất; ④ quá mạnh (câu 물론 đã nói ăn uống và biểu diễn làm lễ hội vui hơn); xin xác nhận ③ (trung lập) không hợp lý.
- Câu 48 ②: câu đã viết khái quát ("바꿀 것을 제안") để câu 49 ④ không bị lộ; xin xác nhận ②, ④ đều bị loại hợp lý.
- Câu 49 ①: "법에서 쓰는 표현을 그대로 옮겨" là ý nhượng bộ ở câu 5; xin xác nhận đây là F7, không phải đáp án thứ hai.
- Sự thật: các bài đều là tình huống giả định. "수백 개의 지역 축제" không phải số liệu thật, cần xác minh nếu dùng lâu dài; "안내문을 끝까지 읽고도 몰라서 창구를 다시 찾는 사람도 적지 않다" là nhận định chung, không phải kết quả điều tra.
- Không dùng lại cấp 3 (자막, 짧은 영상, 못난이 농산물), cấp 4 (불빛, 재개발, 영수증).
- Vị trí đáp án: câu 44 ③, 45 ②, 46 ①, 47 ④, 48 ②, 49 ④, 50 ③.
- Độ dài (chữ Hàn): bài 268, 251, 303 (giới hạn 258–304, 244–372, 297–373); phương án trung bình 19,3 · 25,0 / 26,0 · 23,5 / 25,8 · 21,5 · 22,5.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

- Ba bài nghị luận (44–45, 46–47, 48–50) và 20 phương án.
