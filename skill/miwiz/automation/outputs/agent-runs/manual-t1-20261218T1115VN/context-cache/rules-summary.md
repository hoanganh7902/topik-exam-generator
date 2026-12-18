# Context cache

Đây là bản tóm tắt điều phối, không thay thế file quy định gốc.

- Đọc `session-state.json` trước để biết phase, đề đang xử lý và file cần mở.
- Chỉ đọc file thuộc phase hiện tại; dùng checkpoint thay cho log của phase cũ.
- Agent soạn/eval dùng context riêng, `fork_turns="none"`, đúng model trong plan.
- Không tự điền kết quả reviewer, không đổi quyền/rules, không đoán mã đề.
- Khi hash hướng dẫn thay đổi, đọc lại file gốc và cập nhật cache trước khi giao việc.
- Khi có lỗi, ghi lỗi ngắn vào state và trỏ tới log chi tiết; không chép toàn bộ log vào context.
