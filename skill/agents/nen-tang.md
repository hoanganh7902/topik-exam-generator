# Vai, model và nền tảng

Nguồn vai: `vai.json`; model: `profiles.json`; resolver/payload:
`../scripts/agent_runtime.py`; CLI: `../scripts/b0_agents.py`. Profile là cấu hình
ban đầu để thử, không chứng nhận chất lượng model tương đương nhau.

## Chọn profile

| Vai | Claude Code | Codex |
|---|---|---|
| Điều phối | Sonnet (từ 2026-12-17, vai không phán đoán nội dung; trước là Opus) | gpt-6.1-sol, high |
| Soạn, sửa | Sonnet | gpt-6.1-sol, high |
| Giải mù | Sonnet, phiên riêng | gpt-5.6-sol, high, phiên riêng |
| Duyệt A | Opus, phiên riêng | gpt-6.1-sol, high, phiên riêng |
| Duyệt B | Sonnet, phiên riêng | gpt-5.6-sol, high, phiên riêng |
| Phân xử | Cần khai báo model thứ ba đủ năng lực | gpt-6-sol, high, phiên riêng |

Không mặc định `fable` luôn tồn tại. Claude phải khai báo model phân xử thực sự
gọi được hoặc cầu nối sẵn có tới model thứ ba. Không tự cài CLI/lấy token/đổi
quyền làm cầu nối. Không hạ chất lượng bằng model nhẹ chưa thử.

`generic` không có model mặc định: khai báo đủ tám vai. Không suy ra năng lực
từ tên ứng dụng. Host thiếu adapter/công cụ chỉ xuất gói chuyển giao. Không
cam kết mọi host chạy scheduled trọn vẹn. Model dự phòng cần khai báo rõ theo
vai, qua preflight và giữ A/B/phân xử khác nhau; không đổi tùy ý khi lỗi.

## Kiểm trước lượt

Điều phối lấy danh sách model và công cụ từ phiên hiện hành, không đọc bí mật.
Ghi inventory mới mỗi lượt vào `skill/miwiz/automation/outputs/agent-runs/<run-id>/runtime.json`.
Cấu trúc mẫu (không chép ví dụ thành bằng chứng):

```json
{
  "schema_version": 1,
  "adapter": "codex",
  "observed_at": "2026-12-11T07:00:00+07:00",
  "capabilities": {
    "isolated_contexts": true, "read_files": true, "write_files": true,
    "run_checks": true, "json_results": true
  },
  "models": {
    "gpt-6.1-sol": {"available": true, "identity": "openai:gpt-6.1", "reasoning_efforts": ["high"]},
    "gpt-5.6-sol": {"available": true, "identity": "openai:gpt-5.6", "reasoning_efforts": ["high"]},
    "gpt-6-sol": {"available": true, "identity": "openai:gpt-6", "reasoning_efforts": ["high"]}
  }
}
```

`identity` dựa trên host/provider. Gom các route/alias cùng model về cùng
identity; không suy ra model mới từ hậu tố sol/luna/terra hoặc mức reasoning.
Không xác minh được danh tính khác nhau thì báo rõ, không tự bịa.

Scheduled gọi trực tiếp runner cố định, không sửa rules để cho phép lệnh mới:

```
/usr/bin/python3 /Users/jessikaa/MIWIZ/topik-exam-generator/skill/miwiz/scheduled_runner.py agents codex RUN_ID
```

Runner đọc `runtime.json`, `bindings.json` tùy chọn trong thư mục lượt và ghi
`plan.json`. Bindings là object ánh xạ vai-model, ví dụ `{"duyet-A":"model-thu-ba"}`.
Nếu quản trị từ chối, báo đúng lỗi; không đổi cách gọi để lách. Tác vụ thường
hoặc host khác dùng `b0_agents.py preflight --help` với đường dẫn được chỉ định.

`inventory_checked` chỉ kiểm thông tin được khai báo. Điều phối còn gọi thử
model nếu chưa xác nhận dùng được trong phiên, giữ kết quả thật của host;
không coi kiểm tĩnh là đã gọi agent hoặc đạt evals. Chưa cấp mã/notify start
trước khi kiểm model đạt. `doctor` vẫn chỉ kiểm runtime Python/media.

## Giao việc và bằng chứng

Soạn: ghi phạm vi/chủ đề theo mẫu `soan-song-song.md` vào
`exams/pbt/<mã>/giao-viec/<nghe-a|nghe-b|viet|doc-a|doc-b>.md`.
Evals: lời giao `vong1/luot/*.md` do `b5_round.py` sinh, không tự soạn lại.

```
/usr/bin/python3 /Users/jessikaa/MIWIZ/topik-exam-generator/skill/miwiz/scheduled_runner.py agent-task RUN_ID PBT-T2-0054 giai-mu
```

Vai soạn thêm `--part nghe-a` (đổi phần theo phân công). Runner ghi payload vào
`tasks/<mã>-<vai>[-<phần>].json`. CLI thường: `b0_agents.py task --help`.

- Codex: đọc `arguments`, gọi thật `collaboration.spawn_agent` với model,
  reasoning và `fork_turns="none"` trong payload. Không truyền lịch sử parent,
  không gọi công cụ collaboration từ shell/functions.exec.
- Claude: sinh `.claude/agents/` theo cùng bindings, gọi công cụ Agent của host
  với tên agent/model/prompt đã resolve. Xác nhận giao diện host nhận model đó;
  model ngoài qua cầu nối cần adapter thực sự, không giả định Agent hỗ trợ.
- Generic: payload `host_adapter_required` là gói chuyển giao. Muốn tự động
  phải bổ sung adapter và test công cụ thật; không tự nhận đã giao tác vụ.

**Ngay trước mỗi lần gọi host**, chạy `scheduled_runner.py agent-dispatch
RUN_ID <mã> <vai>` (soạn thêm `--part`), hoặc CLI `b0_agents.py dispatch`.
Lệnh đối chiếu payload với **plan mới nhất** qua `plan_id` và hash lời giao;
chỉ dùng arguments do bước này trả về. Không dùng lại payload cũ nếu preflight
thất bại, chạy lại hoặc lời giao đã đổi. Đây là kiểm trước lời gọi, không tự
gọi host và không bảo đảm host đã chạy thành công.

Payload chỉ đưa đường dẫn lời giao của vai, không đưa kết quả vai khác.
Giữ hash lời giao, không đổi file giữa lúc giao và nhận. Duyệt A/B vẫn phải
ghi nhận xét mù trước rồi mới đọc gói duyệt; kiểm metadata không thay kiểm này.

Receipt thật trong `receipts/` gồm `exam`, `role`, `model`, `model_identity`,
`session_id`, `instruction_sha256`, `fresh_context: true`, `status: completed`,
`output` (đường dẫn kết quả). Lấy session/model từ host, không bịa biên nhận.
`b0_agents.py receipts --help` kiểm khớp model/tác vụ và phiên riêng. Sau đó
vẫn kiểm JSON kết quả và gom bằng `b5_round.py`; receipt không thay evals.

## Xuất và mở rộng

`b5_export_agents.py claude-code --profile claude-code` sinh agent riêng A/B.
Phân xử chưa có model ghi `.unconfigured`, không sinh agent thừa kế model.
`--role-model duyet-A=MODEL` khai báo model đã xác minh; không sửa tay bản sinh.

`b5_export_agents.py json --profile codex` và `markdown --profile codex` đều giữ
model/reasoning từng vai. `--model-map` theo bậc vẫn dùng được; override theo vai
ưu tiên hơn, vẫn kiểm A/B/phân xử khác nhau trước khi chạy.

Host mới thêm profile cùng cấu trúc, xuất JSON/Markdown để tích hợp. Adapter
chưa có thì chuyển giao; phải thử lời gọi thật trước khi dùng tự động. Giữ
nguyên chuẩn đề, đầy đủ vai, ba lượt sửa, cổng media/PDF và upload tuần tự.
