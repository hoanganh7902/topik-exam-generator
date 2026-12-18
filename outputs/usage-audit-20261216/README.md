# Dữ liệu request và tool của hai phiên TOPIK ngày 16/12/2026

## Phạm vi

- TOPIK I thủ công: chat `01a27d72-00a5-7122-81e6-4aa2851a084a` và mọi agent con truy theo `parent_thread_id`.
- TOPIK II lúc 06:00: chat `01a27bf2-8a6d-7c11-b71f-a18c8cb518c6` và mọi agent con truy theo `parent_thread_id`.
- Bao gồm các lượt hỏi tiếp theo có trong log tại lúc xuất, kể cả lượt kiểm token/xuất dữ liệu này. Đây là snapshot; không tự cập nhật.
- Không gộp chat khác. Guardian/kiểm quyền không có liên kết cha xác minh được trong session metadata nên không nằm trong tổng này. Không phải hóa đơn nhà cung cấp.

## Tệp

- `requests.csv`: một dòng mỗi bản ghi request, có token, model, thời điểm, session/agent/cha, vai, mã đề và tên tool liên quan.
- `requests.jsonl`: cùng dữ liệu dạng JSONL.
- `tools.csv`: một dòng mỗi tool call; nối với requests bằng `(session_id, request_id)`. Có lệnh shell, tool lồng trong `exec`, runner subcommand và dung lượng kết quả.
- `sessions.csv`: danh mục session, agent, cha, vai và model.
- `summary.json`: số lượng và tổng token theo hai phiên.
- `export_usage.py`: script tái xuất, chỉ đọc session logs và ghi các tệp dữ liệu trong thư mục này.

CSV dùng UTF-8 BOM. Thời điểm có cả UTC và giờ Việt Nam UTC+07:00. `timestamp_utc` trong requests là thời điểm ghi usage sau response, không phải thời điểm bắt đầu request; log không cung cấp timestamp bắt đầu chính xác.

## Token và chi phí

Nguồn chính xác: bản ghi `token_usage_record`, dùng `payload.usage`, không cộng lại các sự kiện `token_count` trùng thông tin. Khử trùng bằng response/request ID trong mỗi session.

- `input_total_tokens`: toàn bộ input theo usage.
- `input_uncached_tokens = input_total_tokens - cache_read_tokens - cache_write_tokens`.
- `cache_read_tokens`: `cached_input_tokens` trong log.
- `cache_write_tokens`: `cache_write_input_tokens` trong log; các bản ghi hiện tại đều là 0. Không suy ra lượt ghi cache khác ngoài usage.
- `output_tokens`: output ghi trong usage, đã bao gồm reasoning; `reasoning_output_tokens` chỉ là cột phụ, KHÔNG cộng thêm lần nữa.
- `total_tokens = input_total_tokens + output_tokens`.
- `cost`, `currency` để trống; `cost_status=not_recorded`. Không dùng bảng giá suy đoán cho các route model.

Model là tên model/route thực được log ghi cho request, không phải chứng minh danh tính model nền phía nhà cung cấp.

## Tool, mã đề và độ tin cậy

Tool call và kết quả nối chính xác bằng `call_id`. Wrapper `exec` có `nested_tool_names` để thấy `exec_command`, `write_stdin`, `apply_patch`... `command` trích các chuỗi `cmd` từ wrapper; không thực thi lại lệnh. Lệnh sinh động bằng biến có thể không trích được. `runner_subcommands` trích từ lệnh có `scheduled_runner.py`.

Log không ghi response_id trực tiếp trên tool call: nối tool vào usage gần nhất theo timestamp trong cùng turn, dự phòng cùng session nếu không có turn khớp. Đây là phép ghép suy ra, KHÔNG phải khóa provider xác nhận. `request_link_distance_seconds` cho phép lọc các ghép xa. Không phân bổ chi phí request cho từng tool: một request có thể gọi nhiều tool và tool không phải đơn vị tính giá model. Tool có thể rỗng ở request chỉ sinh văn bản.

`output_chars`/`output_utf8_bytes` đo phần text kết quả đã ghi trong log, gồm wrapper nếu có; không gồm byte ảnh/audio, không phải số token chính xác. `output_reported_original_tokens` giữ số token công cụ tự báo khi có (có thể nhiều số ở nhiều lớp wrapper), không tự cộng chúng. `output_truncated` báo log có nhãn cắt ngắn. Tool đang chạy tại thời điểm snapshot có thể chưa có output. Không xuất nội dung kết quả tool.

`exam_codes` lấy từ tham số tool liên quan, tên agent có mã đề, hoặc lời giao việc chỉ có một mã; `exam_attribution` chỉ rõ nguồn. Mã xuất hiện trong tham số có thể là đề được nhắc/đối chiếu, chưa chắc là đề đang chỉnh. Điều phối làm cả lô nên không gán toàn bộ request cho mã nằm trong tên agent. Trường không xác định để trống, không đoán theo thứ tự đề.

Vai agent lấy từ tên/path agent hoặc tên file lời giao việc ở task đầu. `coordinator_author` là agent vừa soạn/sửa vừa điều phối; log không tách chính xác từng request thành các vai đó. `child_unknown` giữ agent ID/tên và cha để tra tiếp.

Các giá trị mã hóa không được giải mã; script bỏ trường nội dung tin nhắn, không xuất raw log và che chuỗi token/mật khẩu thông dụng trong lệnh. Có đường dẫn `.env` trong lệnh cũ nhưng không đọc hay xuất nội dung tệp bí mật.

## Cách dùng nhanh

1. Vẽ token theo thời gian từ requests, chia `session_label`, `agent_role`, `model`.
2. Áp bảng giá của nhà cung cấp bạn thực trả lên bốn cột token để tính chi phí.
3. Dùng tools để nhóm `runner_subcommands`, sắp giảm dần `output_chars` để tìm log dài.
4. Dùng `exam_attribution` và `request_link_distance_seconds` để lọc trường suy ra; không nhân bản token khi join một request với nhiều tool.
