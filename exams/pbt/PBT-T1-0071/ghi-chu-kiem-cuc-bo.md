# Kiểm cục bộ tác vụ soạn PBT-T1-0071

Thời điểm: 2026-12-11 13:19 UTC.

Đã soạn đủ 70 câu trực tiếp trong de-nhap.md theo khung.tsv; không sửa khung, chuẩn hay code. Đã kiểm mỗi nhóm khi soạn và sửa lỗi cấu trúc phát hiện. Có 31 tệp kịch bản voice tự sinh và 12 khối ảnh (8 tranh, 4 ảnh chữ).

- Runner scripts: thành công, cấu trúc tự động 0 lỗi. Audio ước lượng 36,9 phút, chưa tạo audio.
- Runner check --cau all: 0 lỗi, 46 ghi chú về từ ngoài trần trong hạn mức. Mọi câu có do_dai_muc_tieu đều nằm trong khoảng được giao.
- Runner grammar: 0 CHẶN, 38 cảnh báo mẫu cần reviewer đánh giá, 4 ghi chú.
- Runner extra: 0 CHẶN, 4 cảnh báo: quốc gia Việt Nam ở câu 12 (nội dung quốc tịch), từ tuyệt đối ở phương án nhiễu câu 22, 43, 70; 2 ghi chú. Không tự coi các cảnh báo này là đạt evals.
- Runner similar: còn một cặp nghi ngờ câu 61 với câu 61 PBT-T1-0008, chung đáp án liên từ nhưng khác tình huống (tài xế nghỉ phép và bạn ở quê qua điện thoại). Báo cáo bao-cao-cung-y.md lưu bằng chứng để reviewer quyết; không tự ghi kết quả reviewer. Các cặp cũ câu 1, 6, 31, 34 đã viết lại.

Chưa chạy evals, media, PDF, upload hoặc Telegram. Không gặp lỗi quyền/runtime/429 trong tác vụ này. Đây là bản nháp để điều phối đưa qua đầy đủ vai evals.
