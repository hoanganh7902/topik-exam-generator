# Ghi chú kiểm cục bộ của vai soạn

Ngày 2026-12-11. Bản nháp đủ 70 câu, Nghe 1–30 và Đọc 31–70, giữ điểm và đáp án khung. Toàn bộ lời dẫn voice theo 31 tệp đã được runner scripts sinh trong de-nhap.md; 12 khối hình gồm 8 tranh A và 4 hình thông tin C/D.

Đã kiểm lần lượt từng nhóm khi soạn, sửa lỗi trước khi tiếp tục. Kiểm cuối bằng scheduled_runner.py: scripts đạt; check --cau all: 0 lỗi, 36 ghi chú; grammar: 0 CHẶN, 56 CẢNH BÁO, 8 ghi chú; extra: 0 CHẶN; similar: không có cặp vượt ngưỡng 0.45.

Cần reviewer xem các cảnh báo ngữ pháp tự động và tính phù hợp cấp 2; các từ ngoài trần đều trong mức máy cho phép. Câu 61 có độ dài sát ranh 131 chữ, máy ghi chú lệch khoảng độ dài mục tiêu. Cảnh báo J3 của extra hiện chủ yếu là câu lệnh bắt buộc trùng nguyên văn; không tự sửa câu lệnh để né máy. Từ 한국 ở câu quốc tịch 12 được extra ghi chú tên nước thật. Câu 57–58 và 59 đã tự thử đủ bốn lựa chọn trong dòng Nhiễu, chưa thay thế giải mù độc lập.

Chưa thực hiện evals, media, PDF, upload hoặc Telegram; không ghi kết quả reviewer. Thời lượng 36.5 phút là ước lượng văn bản của scripts, chưa phải audio thực tế.
