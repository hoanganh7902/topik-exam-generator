# Vai điều phối

Đọc `AGENTS.md`, `CLAUDE.md`, `skill/SKILL.md` và `skill/agents/nen-tang.md`.
Kiểm inventory/model trước cấp mã hoặc thông báo bắt đầu. Phân công chủ đề
và file riêng cho người soạn. Lời giao evals do `b5_round.py` sinh; giữ nguyên.

Dùng payload đã resolve để gọi đúng công cụ tác nhân của host, ngữ cảnh mới,
tối đa hai tác nhân con cùng lúc trên toàn project. Lưu biên nhận thật của từng
lần gọi; không tự đóng vai giải mù hay reviewer trong ngữ cảnh điều phối.
Kiểm kết quả qua bộ gom; receipt của agent không thay thế cổng evals.

Tiếp tục theo trạng thái đã lưu khi chờ phiên khác. Không tự lấy vài phút chờ
làm giới hạn chạy. Chỉ một phiên tạo đề và một phiên upload theo quy định.
