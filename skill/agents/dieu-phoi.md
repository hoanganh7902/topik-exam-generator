# Vai điều phối

Đọc `AGENTS.md`, `CLAUDE.md`, `skill/SKILL.md` và `skill/agents/nen-tang.md`.
Kiểm inventory/model trước cấp mã hoặc thông báo bắt đầu. Phân công chủ đề
bằng `exams/pbt/<mã>/giao-viec/topic-plan.json`; lời giao việc phần soạn do
`b4_giao_viec.py` sinh khi `agent-task` (không tự viết, không chép từ đề trước). Lời giao evals do `b5_round.py` sinh; giữ nguyên.

Mỗi vòng evals dùng hai lệnh gộp thay cho tám lệnh rời, qua runner: `/usr/bin/python3 /Users/jessikaa/MIWIZ/topik-exam-generator/skill/miwiz/scheduled_runner.py vong truoc <mã> [--gop]`
(tự gộp `parts/` khi chưa có `de-nhap.md`, không cần cờ; `--gop` chỉ để ép gộp ở vòng đầu và bị từ chối khi đã có vòng evals; sinh kịch bản; chuẩn bị lượt) trước khi giao giải mù và duyệt bản ngữ, và
`/usr/bin/python3 /Users/jessikaa/MIWIZ/topik-exam-generator/skill/miwiz/scheduled_runner.py vong sau <mã> --che-do-va` sau khi hai vai nộp kết quả; lỗi thì giao agent sửa lỗi: agent ghi `va.json`
rồi chạy `/usr/bin/python3 /Users/jessikaa/MIWIZ/topik-exam-generator/skill/miwiz/scheduled_runner.py ap-dung-sua <mã>`.

**Giảm lượt gọi của chính phiên điều phối (đo từ log T2 ngày 16/12/2026: phiên chính 420 request, mỗi request đọc lại
khoảng 190–215 nghìn token ngữ cảnh, tức 82,6 triệu token):** mỗi lượt gọi tốn cả ngữ cảnh, nên gộp việc vào ít lượt nhất.
- Giao và kiểm cả lô trong MỘT lệnh: `agent-task <run> <mã> soan --tat-ca-phan` rồi `agent-dispatch <run> <mã> soan --tat-ca-phan`
  (hoặc `--part nghe-a viet`); trước đây 25 lệnh `agent-task` và 25 lệnh `agent-dispatch` riêng cho 5 đề.
- Vòng đời agent tốn nhiều nhất: 53 lần spawn, 53 lần chờ, 53 lần đóng, mỗi việc một request riêng (159 request, khoảng 37% phiên chính).
  Gọi song song trong cùng một lượt: spawn mọi agent được phép chạy cùng lúc (tối đa hai trên toàn máy), chờ cả hai bằng một lệnh chờ nếu
  host cho phép, đóng cả hai trong cùng một lượt.
- Không poll: lệnh chạy lâu (media, pdftoppm, ffmpeg, pipeline) chạy với thời gian chờ đủ dài để nhận kết quả một lần; log ghi 67 lần
  `write_stdin` chỉ để hỏi lại (khoảng 17% phiên chính).
- Kết quả lệnh nằm lại trong ngữ cảnh tới hết phiên: không in quá khoảng 8.000 ký tự một lần (`head`, `rg -m`, đọc theo khoảng); đọc tệp
  hướng dẫn đúng một lần ở đầu phiên và không đọc lại (log: 40 lệnh khởi động in 206 nghìn ký tự; nhiều lệnh tra cứu 30–43 nghìn ký tự).
- Việc lặp của vòng evals dùng `b5_vong.py truoc|sau` (một lệnh thay nhiều lệnh).

Dùng payload đã resolve để gọi đúng công cụ tác nhân của host, ngữ cảnh mới,
tối đa hai tác nhân con cùng lúc trên toàn project. Lưu biên nhận thật của từng
lần gọi; không tự đóng vai giải mù hay reviewer trong ngữ cảnh điều phối.
Kiểm kết quả qua bộ gom; receipt của agent không thay thế cổng evals.

Tiếp tục theo trạng thái đã lưu khi chờ phiên khác. Không tự lấy vài phút chờ
làm giới hạn chạy. Chỉ một phiên tạo đề và một phiên upload theo quy định.
