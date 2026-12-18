# Tiêu chí chấp nhận cho kế hoạch giảm lượt gọi và token

Ngày 2026-12-17. Mỗi cách thay đổi chỉ được giữ lại nếu qua cả hai cổng dưới đây. Qua cổng thì mới sang cách kế tiếp; không qua thì lùi lại (commit riêng từng cách để hoàn lại).

Thứ tự làm: cách 4 (agent sửa ghi JSON, script áp dụng) → cách 1 (gộp tài liệu vào một tệp) → cách 2 (cảnh báo thành chặn, cần bạn duyệt) → cách 3 (danh sách kịch bản đã dùng, cần bạn quyết) → cách 5 (điều phối bằng script).

## Điều kiện cố định, mọi cách đều phải giữ
- Không sửa `standard/`, `design-guide/`, `skill/evals/`; không bỏ vai hay tầng evals nào; giải mù và duyệt bản ngữ vẫn là hai agent mới, khác model.
- Không đổi cách tính điểm hay tiêu chí chấm của người duyệt.
- Test đơn vị hiện có phải đạt (trừ 3 lỗi phông macOS đã biết), và có test mới cho phần đổi.
- T2 không đổi hành vi: mọi thay đổi chỉ thêm nhánh cho T1.

## Cổng 1: độ đạt chuẩn đúng đắn
So sánh cách mới với bản trước nó trên CÙNG 30 câu nghe, CÙNG model soạn, CÙNG cặp giải mù và duyệt, chạy ít nhất 2 lần (người duyệt không ổn định giữa các lần chạy).

| Chỉ số | Mốc hiện tại (lần thử 2026-12-17) | Đạt khi |
|---|---|---|
| Số câu cần sửa ở vòng 1 | 11–12 trên 30 | không tăng quá 25% so với bản trước |
| Số lượt sửa tới ĐẠT | 3 lượt, còn 1 câu | không quá 3; mục tiêu ≤ 2 |
| Giải mù lệch đáp án khai báo | 0 | 0 |
| Câu bị đổi ngoài danh sách sửa | không đo | 0 (kiểm bằng diff trước/sau mỗi lượt sửa) |
| Cách 4: thử vòng tròn trên đề 0076–0080 | chưa có | 100% đề giữ nguyên khi thay mỗi khối bằng chính nó |
| Kiểm cấu trúc sau mỗi lần áp sửa | không có | 0 lỗi, nếu có thì dừng và giữ bản sao lưu |

Lùi lại ngay nếu: số câu cần sửa vòng 1 tăng hơn 25%, cần lượt sửa thứ 4, có câu bị đổi ngoài ý muốn, hoặc cảnh báo bị chặn làm agent viết lại câu đúng nhiều lần (bẫy của cách 2).

## Cổng 2: lượt gọi và token
Đơn vị: giống log hai phiên cũ, tức input chưa cache + cache read + output, tách ba loại, tính theo vai và theo câu. Cần log gateway cho khoảng thời gian thử. Nếu chưa có thì chỉ báo số lượt gọi công cụ và số agent, không báo token.

| Chỉ số | Mốc cũ | Mục tiêu sau cách 4 + 1 | Mục tiêu sau cách 2 + 3 | Mốc xa (khoảng $2) |
|---|---|---|---|---|
| Lượt gọi công cụ, 30 câu nghe | 138 | ≤ 90 | ≤ 70 | – |
| Lượt gọi của agent soạn | 50 | ≤ 35 | ≤ 25 | – |
| Lượt gọi mỗi lần sửa | 14–23 | ≤ 8 | ≤ 8 | – |
| Số agent, 30 câu nghe | 12 | ≤ 11 | ≤ 9 | – |
| Token mỗi câu (log) | T1 262 nghìn, T2 383 nghìn (soạn riêng 176 nghìn) | giảm ≥ 20% | giảm ≥ 40% | giảm ≥ 75% (T1 ≤ 4,6M mỗi đề, T2 ≤ 10M mỗi đề) |

Quy tắc dừng: sau cách 4 và cách 1, nếu token mỗi câu không giảm ít nhất 10% thì dừng, xem lại nguyên nhân thay vì thêm cách khác.
Quy ra tiền: chỉ làm khi có bảng giá token từng loại của từng model. Nếu thiếu thì chỉ báo token.

## Cách đo
1. Soạn lại 30 câu nghe bằng cách cũ (đủ tài liệu, kiểm sau mỗi nhóm) với cùng model, chạy cùng các lượt sửa; đây là đối chứng.
2. Mỗi cách chạy ít nhất 2 lần, báo trung bình và khoảng giá trị, không báo một lần duy nhất.
3. Với đề đủ 70 câu, từ vòng 2 chỉ kiểm câu đã sửa; kết quả trên đề thiếu phần đọc phải ghi rõ là đã tính lại toàn bộ 30 câu mỗi vòng.
4. Ghi vào `outputs/thu-nghiem-t1-nghe/` kèm lịch sử từng vòng.

## Những gì không cam kết
- Mục tiêu khoảng $2 mỗi đề. Các cách trên ước tính chỉ giảm token khoảng 20–50%; chạm $2 cần giảm khoảng 75%, và có thể đòi hỏi đánh đổi (model rẻ hơn cho vai không phán đoán nội dung, bớt chu kỳ sửa) mà mình sẽ không làm khi chưa hỏi bạn.
- Độ đạt chuẩn tuyệt đối: evals chỉ bắt lỗi, và người duyệt cho kết quả khác nhau giữa các lần chạy.

## Đã được bạn đồng ý (2026-12-17)
Dùng model rẻ hơn cho các vai không phán đoán nội dung, hoặc giảm bớt chu kỳ sửa. Điều kiện áp dụng:
- Vai không phán đoán nội dung chỉ gồm điều phối (và các bước máy làm được). Soạn, giải mù, duyệt bản ngữ và sửa lỗi vẫn giữ model hiện tại vì chúng quyết định độ đúng của đề.
- Đổi từng vai một, qua Cổng 1 và Cổng 2 trước khi đổi vai khác; cần danh sách model gọi được và bảng giá.
- "Giảm chu kỳ sửa" nghĩa là bản nháp đầu đạt sớm hơn (cách 2, 3, 4), KHÔNG phải cắt bớt vòng đánh giá hay hạ giới hạn 3 lượt sửa.

## Cần bạn quyết hoặc cung cấp
1. Log gateway cho các lần thử, và bảng giá token từng loại của ba model.
2. Cách 2: có đồng ý biến cảnh báo ngữ pháp B5 và kiểm đáp án đã dùng thành bước chặn không (kèm ngoại lệ có lý do).
3. Cách 3: có đồng ý đưa danh sách kịch bản đã dùng theo nhóm câu vào gói đọc của agent soạn (trái quy tắc "không đọc đề cũ" hiện tại) không.

## Kết quả đối chiếu với tiêu chí (cập nhật 2026-12-17, lần thử thứ hai, một mẫu)
| Tiêu chí | Mốc cũ | Đạt được | Qua? |
|---|---|---|---|
| Cổng 1: câu cần sửa vòng 1 không tăng quá 25% | 11–12/30 | 1/30 | Có (giảm) |
| Cổng 1: lượt sửa tới ĐẠT ≤ 3 | 3 lượt, còn 1 câu | 3 lượt, tầng 2 và 3 sạch | Có |
| Cổng 1: giải mù lệch đáp án | 0 | 0 | Có |
| Cổng 1: câu bị đổi ngoài danh sách sửa | không đo | 0 (script chặn) | Có |
| Cổng 1: thử vòng tròn 168 đề thật | – | 100% y nguyên | Có |
| Cổng 2: lượt gọi mỗi lần sửa ≤ 8 | 14–23 | 5, 4, 4 | Có |
| Cổng 2: lượt gọi công cụ cho 30 câu ≤ 90 (sau cách 4 + 1) | 138 | 109 | Chưa (≤ 90) |
| Cổng 2: lượt gọi của agent soạn ≤ 35 | 50 | 60 | Không (tăng) |
| Cổng 2: số agent ≤ 11 | 12 | 12 | Chưa |
| Cổng 2: token mỗi câu giảm ≥ 20% (log gateway) | T1 262 nghìn | chưa đo (cần log) | Chưa biết |
Ghi chú: chỉ một mẫu, người duyệt không ổn định; chưa chạy lặp lại; chưa có log gateway.
