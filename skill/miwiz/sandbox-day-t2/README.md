# Số hóa T2 trong sandbox, từng bước (làm 2026-12-04/05 cho PBT-T2-0007..0011)

Chạy được từng lệnh trong ~10 phút (công cụ bash có trần thời gian), trạng thái lưu ở `/tmp/mzs/`. Tối đa 4 trình duyệt cùng lúc; trước đó chạy `b8`, `b10_export_output.py`, `b10_build_deck.py`. Tài khoản qua `DOTENV_CONFIG_PATH` (script tự đặt tới `automation/.env`).

1. `mz_deck.sh <mã> nghe|doc [giây]`: tạo bộ thẻ theo đoạn 20 thẻ, chạy lại tới "HOÀN TẤT".
2. `mz_viet.sh <mã>`: bộ Viết.
3. `mz_lesson.sh <mã> nv` và `doc`: tạo hai bài (Công khai). Chủ đề: Nghe + Viết vào "TOPIK 2 - NGHE - VIẾT", Đọc vào "TOPIK 2 - ĐỌC" (người dùng chốt 2026-12-05; tạo chủ đề bằng topic-create.spec.ts với `TOPIC_NAME`).
4. `mz_lesson.sh <mã> gan`: gắn bộ thẻ vào bài + đặt Công khai.
5. `mz_lesson.sh <mã> ghep`: liên kết hai bài. **Thư viện của "Tài liệu liên quan" chỉ liệt kê bài CÙNG chủ đề**, nên stage này chuyển bài Đọc sang chủ đề Nghe + Viết, liên kết hai chiều, rồi chuyển về "TOPIK 2 - ĐỌC".
6. `mz_verify.sh <mã> nghe|doc <id bộ thẻ> FROM TO` (chia ≤ 25 thẻ; số câu theo `cau` trong json: Nghe 1–50, Đọc 1–50) và `mz_u1.sh <mã> nv|doc`.

Lỗi đã gặp: (a) tải lên hai tệp đính kèm cùng lúc, tệp thứ hai từng bị lưu thành nội dung tệp đầu (PBT-T2-0011 script-nghe = dap-an): U1 bắt được bằng so dung lượng; sửa bằng xóa tệp (nút × ở hàng tệp trên trang /update, Hoàn tất) rồi thêm lại bằng `lesson-pdf-create.spec.ts` với `LESSON_URL` + `LESSON_ATTACH`, rồi đặt lại Công khai; (b) chạy 5+ trình duyệt làm trang sập ("Page crashed"), chạy lại riêng; (c) gắn bộ thẻ bước đầu có thể thất bại do tìm chưa thấy bộ thẻ, chạy lại là qua; (d) tên chủ đề trên Miwiz do người dùng đổi nên kiểm danh sách chủ đề trước khi chạy (lệnh `topic-create` báo "Đã tạo" kể cả khi chủ đề cùng tên chưa thấy ở danh sách bài học).
