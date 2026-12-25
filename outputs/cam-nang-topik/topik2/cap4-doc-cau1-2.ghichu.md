# Ghi chú duyệt: Điền ngữ pháp (Đọc 1–2) · TOPIK II cấp 4

Tệp: `cap4-doc-cau1-2.json` → `cap4-doc-cau1-2.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 1 cảnh báo (보고자).

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm, Đọc đánh số lại từ 1 | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-doc.md` |
| Cấp 4 = 150/300; Đọc khoảng 50/100 = 25 câu (chia đều ba phần) | `04-topik2-doc.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc câu 1–24, thêm câu 32–38 | `04-topik2-doc.md` mục A4 (Miwiz suy, không phải quy định); cấp tính theo tổng điểm [CHUẨN] |
| Chia giờ | `04-topik2-doc.md` mục F1 (gợi ý Miwiz theo [ĐO]); 1–18 khoảng 15 phút |
| Năng lực cần có | [TC-NIIED] (`04-topik2-doc.md` mục A3, cấp 4) |
| Độ dài văn bản, độ dài phương án, tỉ lệ từ cấp 1–2 | [ĐO] `design-guide/pbt/topik2-doc.md` (giới hạn của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một họ nhiễu, ghi trong ngoặc ở bảng giải |
| Công thức các bước, mẹo | Miwiz soạn, dựa trên `04-topik2-doc.md` mục E ([TK], [TT], [WEB]) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Luyện mỗi ngày, lộ trình tuần | `04-topik2-doc.md` mục B, C1, C2 (gợi ý của Miwiz, không phải quy định); ôn giãn cách [NC-GD] |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; tên người, địa danh hư cấu |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 그만: bài ghi "lỡ, đành (việc không mong muốn)"; bản KRDICT chỉ có nghĩa "đến mức đó"; Miwiz soạn, cần duyệt.
- 곧바로, 모처럼, 하도: dùng nghĩa KRDICT (ngay lập tức; hiếm hoi; quá mức); rút gọn.
- 지키다: bài ghi "giữ gìn, bảo vệ" theo ngữ cảnh 건강을 지키다.

## Điểm cần người duyệt xem

- Câu mẫu 1 ① 보는 김에 và ② 보더라도: đã cố ý chọn sai rõ (김에 cần việc làm thêm có chủ ý). Người duyệt xem có ai cãi ① là đúng không.
- Câu mẫu 3 ① 들더라도: "나이가 들더라도 건강에 더 신경을 쓰게 된다" bị loại vì xung đột với 더 và nghĩa nhượng bộ; xin người duyệt xác nhận.
- Câu mẫu 2 ② 가므로 loại vì -으므로 không đứng trước lời nhờ; quy tắc ngữ pháp phổ thông, cần giáo viên xác nhận.
- Bảng bẫy F2: -고자 + rủ rê -읍시다 (đáp án dự kiến 지키기 위해); bảng bẫy F4: -었더니 + chủ ngữ ngôi ba. Đây là ví dụ minh họa, không phải câu trắc nghiệm.
- Cảnh báo kiểm: 보고자 là phương án (Kiwi tách sai), giữ.
- Vị trí đáp án: ③, ①, ④. Độ dài câu đề: 15, 11, 14 chữ (giới hạn 11–17).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `văn bản || phương án`; các dòng sau là câu ví dụ trong bảng.

1.  휴대 전화를 보는 ( ) 내릴 역을 지나쳤다. || ① 보는 김에 ② 보더라도 ③ 보는 바람에 ④ 보고자
2.  마트에 ( ) 휴지도 사다 주세요. || ① 가는 김에 ② 가므로 ③ 가더니 ④ 갈수록
3.  나이가 ( ) 건강에 더 신경을 쓰게 된다. || ① 들더라도 ② 들자마자 ③ 들고자 ④ 들수록
4. 길이 막히는 바람에 늦었다.
5. 시장에 가는 김에 과일을 샀다.
6. 아침에는 맑더니 오후에는 비가 왔다.
7. 나이가 들수록 시간이 빨리 간다.
8. 힘들더라도 끝까지 하겠다.
9. 건강을 지키고자 매일 걷는다.
10. 도착하는 대로 전화하겠다.

## Lưu ý chung

- Ngữ pháp trong câu mẫu và phương án đều ≤ 4급 (đối chiếu `nikl-ngu-phap-cap.tsv` bằng tay): -는 바람에, -는 김에, -더니, -을수록, -더라도, -고자, -는 대로, -으므로 (4급), -자마자, -게 되다 (≤3급).
- Bộ thẻ đề xuất 18 thẻ = 7 ngữ pháp + 8 từ + 3 câu mẫu.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
