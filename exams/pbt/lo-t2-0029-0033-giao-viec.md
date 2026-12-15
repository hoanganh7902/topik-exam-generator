# Lời giao việc chung, lô PBT-T2-0029..0033 (2026-12-09)

Bạn soạn MỘT phần của MỘT đề (xem "Việc của bạn" trong lời giao ngắn). Làm đúng `skill/soan-song-song.md` mục 2 (lời giao việc cho một phần) và mục 4 (bài học).

Đọc: `design-guide/pbt/chung.md`, file design-guide đúng phần (`topik2-nghe.md` | `topik2-doc.md` | `topik2-viet.md`), `exams/pbt/<mã>/khung.tsv` (điểm, mức khó, đáp án đúng, `do_dai_muc_tieu` PHẢI đúng), `exams/pbt/<mã>/tu-goi-y.md`, `skill/SKILL.md` mục "Định dạng kịch bản", và `exams/pbt/PBT-T2-0027/parts/<cùng tên file>` làm mẫu định dạng (chỉ xem cách viết, KHÔNG chép nội dung hay chủ đề).

Ghi vào `exams/pbt/<mã>/parts/<file>.md`. Không đụng file nào khác.

Bài học lỗi hay gặp (từ các lô trước), tránh ngay từ đầu:
- Câu sắp xếp (67–69) và câu chèn (93–95): dễ ra hai đáp án; tự giải lại từng phương án nhiễu, ghi vì sao sai trong dòng `Nhiễu:`.
- Thông báo/quảng cáo dạng khung chữ câu 59–62: chọn loại dịch vụ ít gặp; kiểm bằng `b5_check_part.py`.
- Chính tả liền, trợ từ sai, liên từ hai đáp án; "한 시" bị nghe thành 1 giờ; nhiễu "trước-sau" vẫn khớp lời nghe.
- Câu Viết 51–54 cần mẫu đáp án riêng, mẫu 54 không chép đề; đồ thị loại E cột cần dòng `Chuỗi:` trước `Số liệu:`.
- Thứ tự tệp tranh phải khớp đáp án.
- Chủ đề trùng giữa các đề cùng lô không bị máy bắt: tuân đúng danh sách chủ đề riêng của đề bạn bên dưới và KHÔNG dùng các chủ đề đã có trong `exams/pbt/PBT-T2-00*/de-nhap.md` (đọc lướt `grep -h "^### câu\|^\*\*" ` hoặc dùng `b5_check_part.py`). Kể cả cầu vồng, băng nổi, cốc đặt cọc, ô nhiễm ánh sáng, thuê bao, bản đồ cổ.
- Không tên thật, thương hiệu, chủ đề cấm.

Chủ đề riêng từng đề (gợi ý lĩnh vực, bạn chọn cụ thể và đa dạng trong lĩnh vực):
- 0029: nghe-a = thể thao nghiệp dư, thư viện, thú cưng, nhà hàng; nghe-b = kiến trúc, ngôn ngữ học, nông nghiệp đô thị; doc-a = du lịch địa phương, ẩm thực, hội chợ; doc-b = lịch sử y học, tâm lý học, kinh tế hành vi.
- 0030: nghe-a = ngân hàng, bưu điện, sửa nhà, thời tiết; nghe-b = thiên văn, âm nhạc truyền thống, giao thông công cộng; doc-a = thủ công, làm vườn, tình nguyện; doc-b = môi trường biển, giáo dục từ xa, nhiếp ảnh.
- 0031: nghe-a = bệnh viện, phòng gym, xe đạp, họp lớp; nghe-b = cổ sinh vật, năng lượng gió, nghề truyền thống; doc-a = đọc sách, câu lạc bộ, chuyển nhà; doc-b = tâm lý đám đông, dịch thuật, lịch.
- 0032: nghe-a = cửa hàng điện máy, trường mầm non, phòng khám thú y, thuê phòng; nghe-b = khảo cổ, trí tuệ nhân tạo trong đời sống, rừng ngập mặn; doc-a = cà phê, xe buýt, lễ hội làng; doc-b = triết học đạo đức, kiến trúc xanh, truyền thông.
- 0033: nghe-a = phòng thí nghiệm, tiệm giặt, tour ngắn, quán sách cũ; nghe-b = nước ngầm, thiết kế đồ họa, văn hóa đọc; doc-a = nghề thủ công làng, vận động, thư gửi; doc-b = sinh thái ong, tiền điện tử cơ bản (không thương hiệu), xã hội già hóa.
Phần viet: mỗi đề chọn thư/thông báo, đoạn giải thích, đồ thị, nghị luận theo lĩnh vực riêng của đề.

Nộp báo cáo cuối ngắn (nhóm đã soạn, kết quả script, việc chưa làm). Không chép lại nội dung đề. Nếu gặp lỗi 429: chờ 60 giây rồi chạy lại đúng lệnh, tối đa 3 lần.
