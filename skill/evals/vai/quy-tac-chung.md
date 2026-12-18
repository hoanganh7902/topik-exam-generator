# Quy tắc chung cho mọi vai evals

Áp dụng cho mọi vai trong thư mục này, dù là mô hình hay người thật, và cho mọi đề (không gắn với đề cụ thể). Điều phối một lượt: `00-dieu-phoi.md`. Đặc tả các mục kiểm: `skill/evals/evals-vong1.md`.

## 1. Quyền xem và điều cấm của từng vai

| Vai | Được xem | Cấm |
|---|---|---|
| 02 Giải mù | chỉ `vong1/ban-mu.md` | mở file khác; biết đáp án; thấy kết quả vai khác |
| 03 Đọc nội dung | `de-nhap.md`, `khung.tsv`, đặc tả, design-guide | thấy kết quả giải mù; quyết CẢNH BÁO của máy |
| 04 Duyệt bản ngữ (A, B) | đọc mù: `de-nhap.md`, `chung.md` mục 7–8; sau đó gói duyệt | mở báo cáo trước khi ghi nhận xét mù; thấy kết quả bản kia; sửa đề |
| 05 Phân xử | bất đồng, CẢNH BÁO còn mở, câu liên quan | chỉ cân nhắc "ai có lý hơn"; sửa đề |
| 07 Sửa lỗi | phiếu sửa, `de-nhap.md` | viết lại cả đề; đổi đáp án đúng, điểm, khuôn tiêu đề; chạy evals đầy đủ |

Các vai mô hình dùng các mô hình hoặc phiên khác nhau.

Model chọn theo profile nền tảng (`skill/agents/nen-tang.md`, 2026-12-11).
Mỗi vai có phiên riêng; hai bản duyệt A/B khác model thực và phân xử khác cả
hai. Đổi reasoning hoặc route không phải đổi model. Không tự thay model trái
cấu hình; thiếu model/năng lực thì phát hiện ở preflight trước khi bắt đầu lô.

## 2. Nguyên tắc

1. **Làm đúng nguyên tắc, báo kết quả, không cần chữ ký** (chữ ký chỉ bắt buộc khi chạy `b5_run_evals.py --yeu-cau-ky` ở chế độ người thật).
2. **Đọc mù trước, đọc báo cáo sau** đối với người duyệt bản ngữ.
3. **Không vai nào sửa đề** ngoài vai 07.
4. **Không bịa lỗi cho có, không bỏ qua điều thấy gượng.** Mỗi lỗi có câu, mã mục, trích chữ cụ thể và đề xuất sửa.
5. **Mức lỗi:** CHẶN (đáp án sai hoặc không duy nhất, sai ngữ pháp rõ, vượt trình độ, nội dung cấm hoặc định kiến rõ, thông tin cá nhân thật, tiếng Hàn rất gượng); CẢNH BÁO (còn nghi ngờ); GHI CHÚ (không bắt buộc xử lý). Lỗi CHẶN không được "chấp nhận": chỉ hết khi câu được sửa và kiểm lại.
6. **Quyết định CẢNH BÁO:** `chấp nhận` kèm lý do cụ thể chỉ khi thật sự chấp nhận được; còn băn khoăn đáng kể thì `sửa`.
7. **Bất đồng:** đa số 2/3 thắng. Lỗi chỉ một người nêu ở mức CHẶN hoặc CẢNH BÁO thì phải có người phân xử; mức GHI CHÚ của một người thì bỏ qua.
8. **Lệch đáp án khi giải mù:** CHẶN A3, câu vào phiếu sửa và được giải mù lại ở lượt sau (không còn người giải thứ hai, bỏ 2026-12-07).
9. **Ghi kết quả JSON UTF-8** đúng lược đồ trong lời giao việc; `da_kiem` liệt kê đủ các câu đã đọc (câu chưa có trong `da_kiem` thì chưa tính là đã kiểm).
10. **Giới hạn vòng sửa:** tối đa 3 lượt sửa; quá thì dừng và báo người dùng lỗi còn lại, không tự sang bước sau.
11. **Chỉ test lại câu mới hoặc đã sửa** (dấu vân nội dung); câu không đổi và đã pass một tầng thì không test lại tầng đó.
12. **Lời giao việc dùng đúng file vai, không tự soạn prompt.** Phần điền biến do `b5_round.py` làm: `{MA_DE}`, `{LOAI_DE}`, `{TRINH_DO}`, `{DESIGN_GUIDE}`, `{THU_MUC_DU_AN}`, danh sách câu, đường dẫn kết quả.
13. **Mục cứng và mục mềm (chốt 2026-12-02).** Mục mềm (A4, A6, A7, A9, D3, D5, E1, G9, J4...; danh sách chuẩn là `SOFT` trong `b5_merge_native_review.py`) chỉ ghi nhận ở mức GHI CHÚ, không chặn; quyết định `sửa` của người duyệt hoặc người phân xử với mục mềm được ghi vào báo cáo kèm đề xuất, không thành CHẶN. Mục cứng giữ nguyên quy tắc 5 và 6.
14. **Trần từ vựng không phải lỗi văn phong.** Văn bản chỉ "chưa hay" vì buộc dùng kho trong trần từ vựng của loại đề (TOPIK I: cấp 1–2; TOPIK II: đến cấp 6) thì không nêu; chỉ nêu khi dạy nói sai hoặc dễ hiểu sai.
15. **Hình thức nhãn nhiễu do script kiểm** (`b5_check_nhan.py`, tầng 1); các vai mô hình không đếm nhãn.
16. **Mức khó theo văn bản chung:** `b2_build_frame.py` gán `do_dai_muc_tieu` của mọi câu trong nhóm dùng chung một văn bản theo một mức chung của nhóm (`muc_nhom`: TOPIK I lấy mức trung bình làm tròn xuống từ mốc áp dụng 2026-12-18, TOPIK II lấy mức cao nhất); `b5_check_structure.py` so độ dài với mức đó.
