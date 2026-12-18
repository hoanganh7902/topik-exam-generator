# Ghi chú: chuẩn bị chạy thử quy trình mới (cập nhật 2026-12-18)

Làm ở phần Scheduled bên Codex (app này không thấy các tác vụ đó nên mình không sửa thay được).

## 0. Làm một lần ở máy, TRƯỚC khi chạy

1. Chép bản nguồn rules sang nơi Codex đọc, vì có thêm lệnh con `quota`, `vong`, `ap-dung-sua`:
   `skill/miwiz/topik-scheduled.rules` → `~/.codex/rules/topik-scheduled.rules`
   Thiếu bước này thì các lệnh con mới bị chặn quyền và phiên điều phối sẽ lỗi hoặc tự đi đường vòng.
2. Chạy `doctor` như mọi lượt.

## 1. Những gì thay đổi trong prompt tác vụ

- Bỏ: viết hoặc chép `generate_prompts.py`; tạo tay `giao-viec/<phần>.md`; câu "kiểm part-check sau MỖI nhóm".
- Với mỗi đề, chỉ ghi `exams/pbt/<mã>/giao-viec/topic-plan.json`:
  - T2: 5 khóa `nghe-a`, `nghe-b`, `viet`, `doc-a`, `doc-b`;
  - T1: 2 khóa `nghe`, `doc`.
  Mỗi giá trị là chuỗi chủ đề của phần đó (số câu kèm chủ đề, ngăn bằng `;`). Rồi giao cả lô:
  `scheduled_runner.py agent-task <run_id> <mã> soan --tat-ca-phan` và `agent-dispatch ... --tat-ca-phan`.
- Mỗi vòng evals: `scheduled_runner.py vong truoc <mã> [--gop]` (chỉ vòng đầu mới dùng `--gop`) → giao giải mù và duyệt bản ngữ → `scheduled_runner.py vong sau <mã> --che-do-va`.
- Có lỗi: agent sửa lỗi ghi `exams/pbt/<mã>/vong1/luot/va.json` rồi chạy `scheduled_runner.py ap-dung-sua <mã>` (không Edit từng câu).
- Đầu mỗi phiên: `scheduled_runner.py quota <1|2> --bo-qua <mã-lượt>`; 6 phiên mỗi ngày (T2 06:00, 08:30, 11:00; T1 13:00, 15:30, 18:00), mỗi phiên tối đa 2 đề.
- Điều phối làm theo `skill/agents/dieu-phoi.md`: gọi song song spawn/chờ/đóng, không poll, không in quá khoảng 8.000 ký tự một lần.

## 2. Những gì đã được kiểm và chưa được kiểm

- Đã kiểm bằng test đơn vị (481 test) và một lần thử 30 câu nghe T1 trong sandbox Linux.
- **Chưa kiểm** trong runtime macOS thật của Scheduled: lệnh con `vong`, `ap-dung-sua`, giao theo lô, `quota`; việc Codex có cho gọi song song spawn/chờ/đóng hay không; T2 với quy trình mới; phần `doc` của T1.
- Nếu lệnh con báo lỗi quyền: báo đúng lỗi, không đổi cách gọi để lách (quy tắc cũ).

## 3. Sau khi chạy, cần xuất để mình đo

1. Log gateway hoặc log phiên Codex cho đúng khoảng thời gian chạy (từng request: token input chưa cache, cache read, output, thời điểm, session, vai), như bản xuất ngày 16/12 trong `outputs/usage-audit-20261216/`.
2. Bảng giá token (input, cache read, output) của các model.
3. Báo cáo từng vòng của mỗi đề (`bao-cao-vong1.md`, `vong1/lich-su.json`).

Mốc cũ để so: T1 khoảng 262 nghìn token mỗi câu (18,3M mỗi đề), T2 khoảng 383 nghìn (39,8M mỗi đề); phiên chính T2 82,6M token, 420 request; số vòng đạt evals của 5 đề T1 cũ: 3, 2, 5, 2, 4.

## 4. Lưu ý

- Mọi câu đổi nội dung vẫn phải qua giải mù và duyệt bản ngữ; không có đường tắt "đóng vòng bằng máy".
- Quota không tính đề dở của phiên bị giết; phiên sau cấp mã mới.
- Một phiên bắt đầu mà quá 6 giờ không có `complete` hay `failed` được coi là đã chết và không chặn phiên sau.
