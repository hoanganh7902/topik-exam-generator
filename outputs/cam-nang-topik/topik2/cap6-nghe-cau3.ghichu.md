# Ghi chú duyệt: Chọn đồ thị (Nghe 3) · TOPIK II cấp 6

Tệp: `cap6-nghe-cau3.json` → `cap6-nghe-cau3.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi (`tran_tu_vung: 6`); `dung_html.py` dựng xong.

## Nguồn từng phần

Như bài cấp 5 cùng dạng: điểm nhóm, câu lệnh, số lần nghe, độ dài, họ nhiễu J: [CHUẨN]/[ĐO] `standard/pbt/PBT-standard.md`, `design-guide/pbt/topik2-nghe.md`, `chung.md` mục 4. Cấp 6 = 230/300, Nghe khoảng 78/100 = 39 câu đúng (chia đều ba phần, `03-topik2-nghe.md` mục A2); vùng cần chắc là cả đề và lộ trình tuần 2 (không sai câu nào ở 1–20), tuần 6–7: `03-topik2-nghe.md` mục A4, B2 (Miwiz suy, không phải quy định). Năng lực: [TC-NIIED] mục A3. Cấp từ vựng, ngữ pháp: [NIKL]; nghĩa: [NIKL-DICT] qua `tra_krdict.py`. Câu mẫu do Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; chủ đề đã grep trong `topik2/*.json` để không trùng cấp 3, 4, 5.

## Từ vựng, cảnh báo
- Không có cảnh báo (kiem_bai ĐẠT, 0 lỗi, 0 cảnh báo). 전기 자동차 viết rời (전기 + 자동차); 휴가지 thay bằng 휴가 장소; 을/를 viết dạng N을 để khỏi bị tách nhầm.
- Mọi số liệu là số tự đặt để luyện nghe, không phải thống kê thật.
## Ngữ pháp (đối chiếu tay với `nikl-ngu-phap-cap.tsv`)
- -는다는, N을 막론하고: 6급. -는 가운데: 5급. -는 반면 (3급), 에 따르면 (4급): nhắc lại.
## Điểm cần người duyệt xem
- Câu mẫu 1: ③ đúng (2.000 → 6.000 → 18.000, tức ba lần rồi lại ba lần, gấp chín). Số đã tính: 2.000×3=6.000, ×3=18.000.
- Câu mẫu 2: ① đúng; 38+29+21+12=100. 성별을 막론하고 ... 성인 천 명 nói người trả lời gồm cả hai giới, không đổi đáp án. Mốc 3년 전 31% là thông tin phụ.
- Câu mẫu 3: ② đúng (바다 45→38, 산과 계곡 20→41, hơn gấp đôi 20 và vượt 38). ④ là bẫy đổi số: 38 < 41 nên chưa vượt; ① 31 không hơn gấp đôi. 앞질렀다는 결과 là -는다는 (6급) trong lời bản tin.
- Độ dài bản tin 95, 115, 95 chữ Hàn (giới hạn 38–126), 1 lượt mỗi câu.
- Vị trí đáp án: ③, ①, ②.

## Lưu ý chung

- Bộ thẻ đề xuất = số dòng bảng từ, ngữ pháp, đọc số (nếu có) và số câu mẫu. Chưa tạo thẻ.
- Đáp án do Miwiz tự giải lại; chưa có người giải mù độc lập, chưa có giáo viên bản ngữ duyệt. Chưa đăng Miwiz.
