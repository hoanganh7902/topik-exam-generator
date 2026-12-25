# Ghi chú duyệt: Chọn tranh (Nghe 1–2) · TOPIK II cấp 6

Tệp: `cap6-nghe-cau1-2.json` → `cap6-nghe-cau1-2.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi (`tran_tu_vung: 6`); `dung_html.py` dựng xong.

## Nguồn từng phần

Như bài cấp 5 cùng dạng: điểm nhóm, câu lệnh, số lần nghe, độ dài, họ nhiễu J: [CHUẨN]/[ĐO] `standard/pbt/PBT-standard.md`, `design-guide/pbt/topik2-nghe.md`, `chung.md` mục 4. Cấp 6 = 230/300, Nghe khoảng 78/100 = 39 câu đúng (chia đều ba phần, `03-topik2-nghe.md` mục A2); vùng cần chắc là cả đề và lộ trình tuần 2 (không sai câu nào ở 1–20), tuần 6–7: `03-topik2-nghe.md` mục A4, B2 (Miwiz suy, không phải quy định). Năng lực: [TC-NIIED] mục A3. Cấp từ vựng, ngữ pháp: [NIKL]; nghĩa: [NIKL-DICT] qua `tra_krdict.py`. Câu mẫu do Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; chủ đề đã grep trong `topik2/*.json` để không trùng cấp 3, 4, 5.

## Từ vựng, cảnh báo
- Cảnh báo giữ lại: 사다리, 페인트 (không có trong danh mục NIKL, là danh từ nội dung thật của câu mẫu 3, không thay được mà không đổi tranh; đã có trong bảng từ vựng kèm nghĩa Miwiz soạn, cần duyệt). 거세 trong phần giải câu mẫu 2 là dạng chia 거세요 của 걸다 (gọi điện) bị tách nhầm; từ 거세다 (5급) trong lời mẫu 1 đúng danh mục.
- 보험 (3급) dùng thay 보험사; 엑스 자 thay bằng 서로 엇갈리게 (băng keo dán chéo nhau).
- KRDICT: 거세다 "mạnh, dữ dội" dùng theo nghĩa gió; 터지다 dùng nghĩa "nổ, bục"; 칠하다 nghĩa "sơn, quét".
## Ngữ pháp (đối chiếu tay với `nikl-ngu-phap-cap.tsv`)
- -는 마당에, -기 일쑤이다, -을 바에, -을라치면, -어 치우다: 6급. -을 테니까, -어 놓다: 3급 (nhắc lại). -는 바람에 (4급) trong lời mẫu 2.
- Không dùng ngữ pháp vượt 6급.
## Điểm cần người duyệt xem
- Câu mẫu 1: ② đúng (nữ bê chậu, nam dán băng keo). ① cảnh sau, ③ đổi người, ④ cảnh trước. Cần xác nhận cách nói 서로 엇갈리게 붙이다 và 날아가기 일쑤 là tự nhiên.
- Câu mẫu 2: ③ đúng. 충전기를 찾아 헤맬 바에는: việc tìm dây sạc là việc bị loại nên không có tranh nào vẽ nam đi tìm dây sạc (chỉ nêu ở bảng bẫy). Bối cảnh đường quê, không phải cao tốc, để khỏi dạy hành vi đứng ngoài đường cao tốc.
- Câu mẫu 3: ① đúng, nữ bắt đầu trèo (chân ở bậc đầu, cọ đã nhúng sơn). ② là cảnh sau (đã ở trên cao quét sơn): ranh giới 'bắt đầu trèo' và 'đang quét' dựa trên nguyên tắc 'tranh vẽ lúc lời cuối vừa nói xong'; cần người duyệt xác nhận. ③ đổi người, ④ cảnh trước.
- Độ dài lời thoại 108, 119, 106 chữ Hàn (giới hạn 38–126), cả ba câu 3 lượt.
- Vị trí đáp án: ②, ③, ①.

## Lưu ý chung

- Bộ thẻ đề xuất = số dòng bảng từ, ngữ pháp, đọc số (nếu có) và số câu mẫu. Chưa tạo thẻ.
- Đáp án do Miwiz tự giải lại; chưa có người giải mù độc lập, chưa có giáo viên bản ngữ duyệt. Chưa đăng Miwiz.
