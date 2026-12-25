# Ghi chú duyệt: Chọn ý chính (Nghe 17–20) · TOPIK II cấp 6

Tệp: `cap6-nghe-cau17-20.json` → `cap6-nghe-cau17-20.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 4 cảnh báo giữ lại (`tran_tu_vung: 6`); `dung_html.py` đã dựng.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-nghe.md` |
| Câu 1–20 phát 1 lần | [CHUẨN], [ĐỀ-ÂM] (`03-topik2-nghe.md` mục A1) |
| Cấp 6 = 230/300; Nghe khoảng 78/100 = 39 câu đúng (chia đều ba phần) | `03-topik2-nghe.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc: cả đề; không sai câu nào ở 1–20 thì cần thêm khoảng 19 câu trong 21–50 (số học 39 − 20) | `03-topik2-nghe.md` mục A4 và B2 (Miwiz suy, không phải quy định); cấp tính theo tổng điểm [CHUẨN]. Bài không hứa đỗ hay điểm số |
| Năng lực cần có | [TC-NIIED] (`03-topik2-nghe.md` mục A3, cấp 6) |
| Số lượt, độ dài chữ Hàn, độ dài phương án, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik2-nghe.md`; chủ yếu ở cận trên của khung |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược của họ |
| Công thức các bước, mẹo, luyện mỗi ngày, lộ trình | Miwiz soạn, dựa trên `03-topik2-nghe.md` mục B2, C1, E (gợi ý của Miwiz, không phải quy định) |
| Nhắc AI chỉ để soát lỗi khi luyện, cấm thiết bị AI trong phòng thi | Quy định thi; đề luyện chỉ dẫn topik.go.kr và Miwiz |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/*.tsv`; từ vựng kiểm bằng `kiem_bai.py` (trần 6) |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi dưới |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; chủ đề đã grep trong `topik2/*.json`, không trùng cấp 3–5 |

## Từ ngoài danh mục NIKL (cảnh báo giữ)

- 통역사, 평서문, 의문문: từ chuyên ngành của chính chủ đề (người phiên dịch ngôn ngữ ký hiệu, loại câu). "일하다" bị báo do tách gốc từ, không phải từ ngoài danh mục.

## Nghĩa KRDICT lệch hoặc tự viết (cần duyệt)

- 서운하다: bài viết "buồn lòng, thấy tiếc nuối vì mong đợi không thành" (Miwiz soạn). 수어: KRDICT chỉ ghi "viết tắt của 수화 언어", bài ghi "ngôn ngữ ký hiệu". 터놓다 không dùng. 안정적, 닥치다, 양육 theo KRDICT.

## Ngữ pháp (đối chiếu tay)

- -을망정, -는 한이 있더라도 (= -는 한이 있어도), -기 일쑤이다, -느니만큼: 6급. -는 법이다, -더라고요: 5급. -잖아요: 3급. Không dùng ngữ pháp trên 6급.

## Điểm cần người duyệt xem

- Hội thoại 17–19 là hư cấu (đổi việc, chọn ngành cho con, bà trông cháu). Câu 20 là phỏng vấn tự soạn, không có người thật.
- Câu 17: ② là lập luận của người nữ (-는 법이고요), người nam không đồng ý; kiểm xem có bị cãi là đúng không. ④ "삼 년" chỉ là ví dụ của người nam.
- Câu 18: ③ "부모가 막아 주어야" chưa từng được nói; người nam nói khó khăn vẫn đến (힘든 일이 닥쳐도).
- Câu 19: ② không cấm đồ ăn vặt, người nam chỉ nói chốt 간식 시간 từ đầu. Cần giáo viên bản ngữ xem câu "서운하실까 봐" tự nhiên chưa.
- Câu 20 (sự thật): trong ngôn ngữ ký hiệu, nét mặt và ánh nhìn là một phần ngữ pháp; việc nhướng mày để phân biệt câu hỏi với câu trần thuật là đặc điểm chung của nhiều ngôn ngữ ký hiệu, cần chuyên gia xác nhận với tiếng Hàn ký hiệu (한국수어). Bài mô tả ở mức "có thể".
- Vị trí đáp án: 17③, 18①, 19④, 20② (cấp 5 là ②④①).
- Độ dài lời nghe (chữ Hàn): 17: 162, 18: 159, 19: 166, 20: 166 (khung 87–167).
