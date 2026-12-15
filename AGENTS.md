# Hướng dẫn chung cho mọi coding agent

Đọc `CLAUDE.md` để giữ quy định của dự án, rồi `skill/SKILL.md` khi tạo đề.
Model đa nền tảng hiện hành: `skill/agents/nen-tang.md` và `profiles.json` bên
cạnh, thay ghi chú cũ bắt buộc Sonnet/Opus cho mọi host.

- Claude Code dùng profile `claude-code`; Codex dùng `codex`. ChatGPT/host khác
  chỉ dùng `codex` nếu có cùng công cụ tác nhân/model; còn lại dùng `generic`.
- Nguồn vai: `skill/agents/vai.json`. Mỗi vai có model riêng theo profile.
- Trước cấp mã/gửi thông báo bắt đầu: kiểm model và năng lực thực của phiên,
  tạo inventory và chạy preflight. `doctor` chỉ kiểm Python/media.
- Dùng payload đã resolve để gọi tác nhân. Mỗi vai evals có ngữ cảnh mới; trên
  Codex dùng `fork_turns="none"`, không fork lịch sử chứa đáp án. A/B khác
  model thực; phân xử khác cả hai. Đổi reasoning hoặc route không tạo model mới.
- Tối đa hai tác nhân con trên toàn project; một phiên tạo đề, một phiên
  upload. Không tự dừng chỉ vì hết một lượt chờ công cụ; tiếp tục theo state.
- Không giảm vai hoặc tự điền kết quả evals để thích nghi host thiếu năng lực.
  Không thay quyền/rules, đọc bí mật, push hoặc đăng thử để kiểm model.
- Khi sửa cơ chế agent, dùng dữ liệu kiểm thử riêng, không tự chạy lô tạo đề.
  Khi được yêu cầu tiếp tục lô, dùng mã đã giữ, kiểm state trước, không cấp lại.
