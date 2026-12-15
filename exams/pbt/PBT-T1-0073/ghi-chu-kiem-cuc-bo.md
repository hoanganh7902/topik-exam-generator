# Ghi chú kiểm cục bộ — PBT-T1-0073

Thời điểm chốt: 2026-12-11 13:36 UTC (20:36 giờ Việt Nam).

Đã soạn trực tiếp đủ 70 câu trong de-nhap.md: Nghe 1–30, Đọc 31–70. Giữ nguyên khung.tsv. Có giải thích tiếng Việt và phân tích từng phương án nhiễu; câu 57,58,59 có thử cả bốn phương án trong dòng Nhiễu. Không có kết quả giải mù/reviewer do người soạn tự viết.

Kết quả các lệnh runner bắt buộc ở lần chạy cuối:

- `scripts`: thành công; 31 tệp voice, 12 khối hình, phần kịch bản theo tệp đã sinh trong chính nháp; ước lượng 35,8 phút, chưa phải thời lượng audio thật.
- `check --cau all`: 70 câu, 0 lỗi, 46 ghi chú.
- `grammar`: 0 CHẶN, 56 CẢNH BÁO. Danh sách từng câu/mẫu nằm trong bao-cao-ngu-phap.md. Các nhóm cần đọc kỹ: 18,22–30,45,49–50,52,55,57,59–70. Một số cảnh báo nằm ở câu lệnh chuẩn bắt buộc như 52,63.
- `extra`: 0 CHẶN, 20 CẢNH BÁO, 2 ghi chú. D6: từ tuyệt đối ở nhiễu câu 48,54,56,66. B4: từ khóa đáp án lặp 사진 (43,46,66), 시간 (22,48,63), 음식 (18,29,41,46), 친구 (43,50,54). J3: trùng câu lệnh chuẩn ở 26,28,30,49,51,53,55,61,65,67,69. B3 có 7 từ ngoài kho được báo; D4 ước lượng điểm ngưỡng cấp1=95,6, chưa là kết quả kiểm thực nghiệm.
- `similar`: thành công, so với 72 đề; 4 cặp nghi ngờ, tối đa 1 cặp trên mỗi đề: câu5↔0001/5, câu2↔0006/2, câu39↔đề ghi trong bao-cao-cung-y.md/35, câu8↔0072/10. Chưa có kết luận reviewer về cùng ý.

Ghi chú độ dài mềm so với mức khó khung: câu16=29 chữ,45=52,47=53,48=47,57=86, nhóm59–60=139,61–62=144. Tất cả trong khoảng độ dài hợp lệ; cần reviewer cân nhắc thêm các đòn bẩy khác.

Ảnh 15/16: mỗi câu bốn khối loại A riêng, 715x475, cùng người/quần áo/cảnh; nhóm15 phân biệt đĩa lớn/nhỏ và vị trí/việc có hoa, nhóm16 phân biệt ngồi/đứng và ghế dưới cây/ngoài cây. 40,41,42 là hình chữ C;63 là giao diện D dựng bằng code. Chưa tạo hoặc xem ảnh thật.

Tiêu đề câu dùng `### câu` chữ thường vì bộ đọc cấu trúc hiện tại chỉ nhận mẫu đó. Không sửa code/chuẩn để đổi parser.

Chưa chạy evals, media, upload, Telegram; chưa nghe audio/xem PDF. Các kiểm máy này không thay ĐẠT EVALS VÒNG1. Không gặp lỗi429.
