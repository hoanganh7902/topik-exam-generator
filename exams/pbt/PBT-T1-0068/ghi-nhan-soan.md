# Ghi nhận soạn PBT-T1-0068

Checkpoint: 2026-12-10 22:17:55 +07:00 (15:17:55 UTC).

- Đã soạn đủ 70 câu: Nghe 1–30, Đọc 31–70; giữ nguyên đáp án, điểm và mức khó của khung. Chỉ sửa trong thư mục 0068.
- Bản nháp có 31 kịch bản tệp voice đầy đủ tự sinh từ lời thoại, 12 khối hình: 8 tranh A, 3 hình thông tin C, 1 thư giao diện D. Chưa tạo media.
- Đã kiểm từng nhóm và sửa trước khi tiếp tục; lượt toàn đề cuối: `scripts` thành công; `check --cau all`: 0 lỗi, 38 ghi chú; `grammar`: 0 CHẶN, 14 CẢNH BÁO; `extra`: 0 CHẶN, 14 CẢNH BÁO, 2 ghi chú; `similar`: không có cặp cùng ý được báo. Tất cả dùng scheduled_runner bằng /usr/bin/python3, không sửa runtime/rules/script.
- Kiểm riêng bằng bộ đếm của b5_check_structure: cả 36 nhóm/câu có do_dai_muc_tieu đều nằm đúng khoảng khung. Câu 11 dài 24 chữ đúng khoảng 19–24 của khung; ghi chú mức khó của máy dùng biên chia khác nên vẫn báo “khó”.
- `b1_da_dung.py kiem PBT-T1-0068`: so 69 đề, không có đáp án trùng nhiều đề. Đã đổi các đáp án bão hòa sau đối chiếu cả đề mới 0065/0067. Đáp án cuối: địa điểm 항구/베란다/휴게실/세차장; phạm trù 성별/국적/결혼/비용; Đọc 31–33 값/종류/순서. Đã tránh các đáp án địa điểm/phạm trù được điều phối báo cho 0066/0069.
- Nhiễu có giải thích từng phương án; tự kiểm thứ tự 57: nhận kính → nghi hộp → mở xác minh → đổi lại rồi ra; 58: tiếng gõ → mở cửa → giải thích của trẻ → nghe giải thích/nhận giày/tiễn. Câu 59 chèn lời chủ chó tại ㉡, trước “그 말에”.

## Cảnh báo để duyệt độc lập quyết định

Không coi các cảnh báo dưới đây là đã được chấp nhận trong evals.

- Ngữ pháp còn 14 cảnh báo, chi tiết nguyên văn ở bao-cao-ngu-phap.md: câu 24 (kính ngữ + định ngữ, 은데요); 25 (게 하다 trong mục đích); 27–28 (고 나서, 어 놓다); 49–50 (기다리게 하다); 55–56 (어 놓다); 67–68 (누구 음식인지, 찾아 버리다). Các cấu trúc gián tiếp, 잖아요, 도록, 더니, 던, 으므로 rõ vượt cấp đã đơn giản hóa; không xóa hàng loạt mẫu chỉ vì bộ tách hình vị cảnh báo.
- F2: quốc gia 중국 ở câu 12, địa danh 서울/부산 ở câu 36. Giữ để reviewer quyết định về bối cảnh thông dụng.
- G3 câu 25: máy trích “오십시” từ đuôi kính ngữ “오십시오”, không có giờ 오십 시 trong nội dung.
- D6: từ tuyệt đối luôn/tất cả trong nhiễu câu 23③, 24③, 56④; reviewer xem độ hấp dẫn của nhiễu.
- B4: 이름 nằm trong đáp án đúng câu 26, 41, 68; ba chức năng khác nhau: nhận lại vé, phí thêm tên lên khăn, nhãn thực phẩm chung.
- G5 câu 1/5/7/11/17: máy đếm gộp lời ví dụ của nhóm vào câu đầu. Lời thoại chính câu 1/5 có một lượt và đáp án lựa chọn thay lượt thứ hai; 7/11 có đúng hai lượt; 17 có ba lượt. Kịch bản đọc được sinh không đọc lượt trống.
- B3 có 9 mục ngoài kho, không vượt trần số từ cho phép từng câu: 가격표, 겨울옷, 두드리다, 물소리, 안내실, 이거, 이곳, 이름표, 저쪽. Các từ vượt cấp trong nội dung còn nằm đúng số lượng cho phép của từng dạng; phương án không có từ vượt trần theo máy.
- D4: điểm kỳ vọng cấp 1 98,1 so ngưỡng mô hình 80±15; cần reviewer đánh giá độ khó thực tế. Không đổi khung.

Chưa làm: các vai evals độc lập, tổng hợp evals, media/PDF, kiểm người, upload Miwiz. Chưa đánh dấu ĐẠT EVALS VÒNG 1. Không gặp lỗi 429 trong công cụ của tác nhân này.
