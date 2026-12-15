# Kiểm cục bộ bản nháp PBT-T1-0072

Thời điểm: 2026-12-11 13:21 UTC (20:21 giờ Việt Nam).

Đã soạn trực tiếp đủ 70 câu trong `de-nhap.md`: Nghe 1–30, Đọc 31–70; giữ nguyên khung. Mỗi nhóm đã chạy `scheduled_runner.py check PBT-T1-0072 --cau a-b`, sửa lỗi cứng trước nhóm sau. Các câu sắp xếp 57–58 và chèn 59 có thử đủ bốn phương án và ghi lập luận ở Nhiễu.

Kết quả lần kiểm cuối:

- `scripts`: thành công, 31 tệp voice, 12 khối hình, đủ 70 câu; phần kịch bản tệp nằm trong chính nháp. Audio ước lượng 37,0 phút, chưa tổng hợp.
- `check --cau all`: 0 lỗi, 33 ghi chú từ ngoài trần trong mức cho phép; hết ghi chú lệch khoảng độ dài mục tiêu.
- `grammar`: 0 CHẶN, 54 CẢNH BÁO, 1 ghi chú; báo cáo đầy đủ ở `bao-cao-ngu-phap.md`. Cần reviewer xem các mẫu như lời nói gián tiếp với 들었어요 ở 18, 자고 ở 20, 텐데요 ở 27–28, 가져다드릴게요 ở 29–30, các mẫu 는지/던/자/고 나니/어 놓다 ở phần Đọc. Không tự đánh dấu các cảnh báo này là đạt.
- `extra`: 0 CHẶN, 18 CẢNH BÁO, 1 ghi chú. Còn D6 từ tuyệt đối ở 50/66/68/70; B4 từ khóa 가족 (27/43/63), 그림 (25/56/68), 모임 (27/28/43); 11 cảnh báo J3 là câu lệnh chuẩn theo guide, cần duyệt độc lập. B3 ghi từ ngoài kho 달빛, 윗, 윗글, 이거, 이곳, 저거, 창밖.
- `similar`: đã so với 71 đề trong sổ, không liệt kê cặp tương đồng vượt ngưỡng 0,45.

Chưa chạy evals/reviewer, media, PDF, upload hoặc Telegram. Chưa xác nhận bản nháp đạt evals. Không có lỗi quyền/runtime và không quan sát lỗi 429.
