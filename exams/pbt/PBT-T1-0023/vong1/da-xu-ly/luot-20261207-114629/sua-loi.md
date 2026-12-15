Bạn làm BƯỚC 4 (sửa bản nháp) của dự án tạo đề thi TOPIK. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn.

Thư mục dự án (công cụ đọc/ghi file): `/Users/jessikaa/MIWIZ/topik-exam-generator`. Trong bash cùng thư mục là `/sessions/<phiên>/mnt/<tên thư mục>` (xem đường dẫn bash của phiên hiện tại).
Bản nháp: `exams/pbt/PBT-T1-0023/de-nhap.md`. Báo cáo cần sửa theo: `exams/pbt/PBT-T1-0023/bao-cao-vong1.md` (mục "Phiếu sửa theo câu"). Loại đề: TOPIK I (PBT); trình độ: cấp 1–2 (A1–A2).

### 1. Việc cần sửa (chỉ đúng các mục này)

LỖI CHẶN (bắt buộc sửa hết):
- Câu 67 (J1): người duyệt ảo yêu cầu sửa CẢNH BÁO: Câu điền liên từ nguyên nhân – kết quả (그래서) với mẫu lời khuyên mua sắm trùng ý với câu 67 của PBT-T1-0019. Sửa: đổi tình huống sang chủ đề khác (ví dụ cách giữ trái cây hoặc bánh mì ở nhà) và đổi đáp án liên từ đúng sang loại khác, chẳng hạn 그러나 hoặc 그리고, với chỗ trống ở giữa đoạn thay vì ở câu cuối. (B); yêu cầu sửa: Câu điền liên từ nguyên nhân – kết quả (그래서) với mẫu lời khuyên mua sắm trùng ý với câu 67 của PBT-T1-0019. Sửa: đổi tình huống sang chủ đề khác (ví dụ cách giữ trái cây hoặc bánh mì ở nhà) và đổi đáp án liên từ đúng sang loại khác, chẳng hạn 그러나 hoặc 그리고, với chỗ trống ở giữa đoạn thay vì ở câu cuối. (B)

CẢNH BÁO được giao sửa:
- Câu 67 (J1): nghi cùng ý với câu 67 của đề PBT-T1-0019 (điểm giống 0.58); chi tiết trong bao-cao-cung-y.md; mô hình kết luận ở tầng 2; yêu cầu sửa: Viết lại câu cùng ý với đề khác (đổi tình huống, thông tin cần tìm và đáp án đúng, không chỉ đổi cách diễn đạt).

KHÔNG sửa:
- B4 câu None: [người duyệt ảo] "친구" là từ vựng nền tảng, xuất hiện tự nhiên trong các ngữ cảnh khác nhau (24 hội thoại về vay tiền, 50 gửi bưu kiện, 60 th
- D5 câu 5: [người duyệt ảo] Mục mềm. Cả ba nhiễu (xin lỗi, chào lần đầu, chào tạm biệt) đều sai rõ so với lời khen và không có phương án nào bảo vệ đượ
- J1 câu 7: [người duyệt ảo] Dạng câu "đoán địa điểm từ hai chi tiết" là khuôn bắt buộc của câu 7-10; tôi không được xem câu 9 của đề PBT-T1-0022 nên kh
- J1 câu 31: [người duyệt ảo] Dạng 'khái quát từ hai danh từ' là khuôn bắt buộc của câu 31–33, điểm 0.58 thấp; nội dung (새, 물고기 -> 동물) là chi tiết khác, 
- J1 câu 55: [người duyệt ảo] Điểm 0.59 thấp; câu điền liên từ 그래서 theo quan hệ nguyên nhân-kết quả là dạng chung, đoạn văn (đi đường tuyết) là nội dung 
- J1 câu 57: [người duyệt ảo] Điểm 0.58 thấp; sắp xếp câu có khuôn chung, tình huống (xe đạp hỏng, đem đi sửa) cụ thể và riêng. (B)

### 2. Phạm vi

- Chỉ sửa các câu trên (và đoạn dùng chung của nhóm nếu câu thuộc nhóm dùng chung). Không viết lại cả đề, không sửa `khung.tsv`, không đụng câu khác.
- KHÔNG sửa phần tự sinh ở cuối `de-nhap.md` giữa `<!-- BẮT ĐẦU TỰ SINH -->` và `<!-- HẾT TỰ SINH -->`; sau khi sửa tay chạy lại để sinh lại.
- Không tạo thêm file nào. Không dùng curl hay wget.

### 3. Giữ nguyên

- Điểm, **đáp án đúng** (cột `dap_an_dung` của `khung.tsv`), khuôn tiêu đề `### câu N (điểm; mức; đáp án X)`, cấu trúc khối `[VOICE]` và `[HÌNH]`.
- Cập nhật dòng "Nhiễu:" khi đổi phương án: mỗi nhãn đúng với **định nghĩa** của họ nhiễu trong `design-guide/pbt/chung.md` mục 4 (đừng gán nhãn theo cảm giác).

### 4. Ràng buộc nội dung (mọi sửa đều phải thỏa)

1. **Đáp án duy nhất:** đúng một phương án đúng; mỗi nhiễu sai vì một lý do xác định được; không có phương án thứ hai bảo vệ được dù theo cách hiểu hợp lý. Với câu điền liên từ hoặc vĩ tố: nhiễu không được cùng nghĩa với đáp án hoặc hợp lý trong văn cảnh.
2. **Đa dạng nhiễu:** mỗi câu có ít nhất 2 chiến lược nhiễu khác nhau trong 3 nhiễu.
3. **Đáp án không lộ:** không nổi bật qua độ dài, từ tuyệt đối hay lỗi ngữ pháp.
4. **Từ vựng:** mọi từ trong **phương án** phải trong trần từ vựng của câu (cột `tran_tu_vung` của khung; kho `vocab/vocab_final.tsv`, dùng grep để chắc chắn từ nào đạt). Từ trong nội dung có thể vượt trần nhưng không quá giới hạn "từ ngoài trần" của nhóm (design-guide, mục "Giới hạn").
5. **Ngữ pháp trong trình độ cấp 1–2 (A1–A2).** Không dùng mẫu vượt trình độ (xem danh sách chặn của `b5_check_grammar.py` và báo cáo ngữ pháp). Nghi ngờ thì chọn mẫu đơn giản hơn.
6. **Độ dài nội dung** của nhóm nằm trong khoảng "nội dung A–B chữ Hàn" của design-guide (`design-guide/pbt/topik1-nghe.md`, `design-guide/pbt/topik1-doc.md`).
7. **Phạm vi và đạo đức:** không tên người nổi tiếng, thương hiệu, tổ chức, địa danh có thật (kể cả tên nước hoặc thành phố); không thông tin cá nhân thật (số điện thoại, địa chỉ); không định kiến giới, tuổi, nghề (đừng gán vai theo khuôn mẫu); tên người hư cấu nhất quán với giới.
8. **Nhất quán:** khi một sửa chạm nhiều chỗ thì sửa tất cả (lời thoại `[VOICE]` và phương án, đoạn chung của nhóm và cả các câu, mô tả hình và lớp chữ).
9. **Mức khó:** giữ mức khó của câu theo khung (`muc_kho`); đừng làm câu dễ đi khi rút ngắn hay làm quá khó khi kéo dài.

### 5. Cạm bẫy đã gặp (đừng lặp lại)

- Đổi một liên từ để "sửa lỗi" làm xuất hiện đáp án đúng thứ hai.
- Thêm một câu để có căn cứ cho đáp án rồi dùng mẫu ngữ pháp quá trình độ.
- Rút ngắn đoạn cho đúng khoảng độ dài làm câu "khó" thành "dễ", rồi kéo dài lại thì vượt khoảng.
- Chỉ sửa phương án mà quên sửa lời đọc `[VOICE]` hoặc mô tả hình tương ứng.
- Từ vượt cấp nằm ở phương án chứ không ở nội dung nên script nội dung không bắt.
- Sửa để giảm lặp từ khóa nhưng cả ba nhiễu mới lại cùng một chiến lược (vi phạm đa dạng nhiễu).

### 6. Trước khi báo xong, tự giải lại

Đọc từng câu đã sửa như một thí sinh không biết đáp án: có chọn được đúng đáp án khai báo, có phương án thứ hai nào cũng hợp lý không. Sai thì sửa tiếp.

### 7. Các bước chạy

1. Đọc các câu liên quan trong `de-nhap.md` (cả đoạn chung của nhóm).
2. Sửa bằng công cụ Edit.
3. Chạy `python3 skill/scripts/b4_gen_scripts.py PBT-T1-0023` (phải không lỗi; sinh lại phần tự sinh).
4. Chạy `python3 skill/scripts/b5_check_structure.py PBT-T1-0023 --cau <khoảng câu đã sửa>` cho từng nhóm đã sửa; hết lỗi mới sang bước sau.
5. KHÔNG chạy evals đầy đủ, không ghi `vong1/*.json`: việc đó do điều phối (`00-dieu-phoi.md`) làm ở lượt sau.

### 8. Báo lại (ngắn gọn)

- Danh sách câu đã sửa với chữ CŨ và chữ MỚI (đủ để đối chiếu).
- Câu cố ý không sửa kèm lý do.
- Kết quả script: số lỗi còn lại của khoảng câu đã sửa.
- Điều bạn không chắc (để lượt evals sau kiểm lại).
