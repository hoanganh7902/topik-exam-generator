# Context cache

Đọc `session-state.json` trước. Chỉ mở file thuộc phase hiện tại.

- Dùng đúng model và role đã resolve trong plan.
- Agent con dùng context riêng và `fork_turns="none"`.
- Không tự điền eval, không đoán mã đề, không đổi quyền/rules.
- Đọc lại hướng dẫn gốc khi `rules-hashes.json` thay đổi.
- Ghi lỗi ngắn vào checkpoint, không đưa toàn bộ log cũ vào context.
