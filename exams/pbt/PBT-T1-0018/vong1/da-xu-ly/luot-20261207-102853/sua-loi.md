Bạn làm BƯỚC 4 (sửa bản nháp) của dự án tạo đề thi TOPIK. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn.

Thư mục dự án (công cụ đọc/ghi file): `/Users/jessikaa/MIWIZ/topik-exam-generator`. Trong bash cùng thư mục là `/sessions/<phiên>/mnt/<tên thư mục>` (xem đường dẫn bash của phiên hiện tại).
Bản nháp: `exams/pbt/PBT-T1-0018/de-nhap.md`. Báo cáo cần sửa theo: `exams/pbt/PBT-T1-0018/bao-cao-vong1.md` (mục "Phiếu sửa theo câu"). Loại đề: TOPIK I (PBT); trình độ: cấp 1–2 (A1–A2).

### 1. Việc cần sửa (chỉ đúng các mục này)

LỖI CHẶN (bắt buộc sửa hết):
(không có)

CẢNH BÁO được giao sửa:
(không có)

KHÔNG sửa:
- B4 câu None: [mục mềm, ghi nhận không chặn; nên sửa nếu tiện] 청소 xuất hiện ở đáp án đúng câu 25 và câu 63 với cùng ý 'tìm người cùng dọn dẹp' (hầu như tr
- D5 câu 6: [người duyệt ảo] D5 là mục mềm; ba phương án sai đều sai rõ (lời cảm ơn, lời tiễn, lời chúc không khớp lời đề nghị giúp), không có đáp án th
- J1 câu 7: [người duyệt ảo] Điểm 0.58, nội dung chỉ 0.15; bãi đỗ xe với tình huống/hội thoại khác, điểm cao chủ yếu vì cùng dạng 'địa điểm'. (A)
- J1 câu 9: [người duyệt ảo] Nội dung chỉ 0.21 và 0.17 so với 0003 và 0021; chi tiết 세탁 khác tình huống đề cũ, chỉ trùng loại đáp án. (A)
- J1 câu 13: [người duyệt ảo] Như trên. (A)
- J1 câu 14: [người duyệt ảo] Như trên. (A)
- J1 câu 31: [người duyệt ảo] Như trên. (B)
- J1 câu 32: [người duyệt ảo] Điểm 0.59, chủ đề mùa; khuôn nhóm 31-33 hẹp. (B)
- J1 câu 37: [người duyệt ảo] Điểm 0.58, câu điền trạng từ hẹp; tình huống khác đề cũ không rõ ràng đến mức phải viết lại. (B)
- J1 câu 48: [người duyệt ảo] Điểm 0.46 thấp, ý chính (chăm hoa) khác nhau về tình huống. (B)
- J1 câu 65: [người duyệt ảo] Như trên (0.58). (B)
- J1 câu 10: [người duyệt ảo] Cùng địa điểm 수영장 với câu 7 của PBT-T1-0004 nhưng thông tin hỏi khác (hỏi được bơi không và độ sâu, so với mũ bơi); nội dun
- D5 câu 12: [người duyệt ảo] Mục mềm; câu phạm trù cấp 1 đơn giản, ba nhiễu (음식, 나이, 이름) đều sai rõ so với 물고기/새. / Mục mềm. Cả ba nhiễu (음식, 나이, 이름) đề
- J1 câu 12: [người duyệt ảo] Dạng hỏi phạm trù (동물) ở câu 11–14 vốn lặp mẫu; đề vẫn dùng cặp từ 물고기/새 và đáp án riêng, điểm giống 0.65 chỉ do khuôn câu 
- J1 câu 53: [người duyệt ảo] Điểm giống 0.58, cùng lý do: trùng khuôn điền liên từ, không trùng thông tin hay tình huống. / Chỉ trùng đáp án 그런데; tình h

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
3. Chạy `python3 skill/scripts/b4_gen_scripts.py PBT-T1-0018` (phải không lỗi; sinh lại phần tự sinh).
4. Chạy `python3 skill/scripts/b5_check_structure.py PBT-T1-0018 --cau <khoảng câu đã sửa>` cho từng nhóm đã sửa; hết lỗi mới sang bước sau.
5. KHÔNG chạy evals đầy đủ, không ghi `vong1/*.json`: việc đó do điều phối (`00-dieu-phoi.md`) làm ở lượt sau.

### 8. Báo lại (ngắn gọn)

- Danh sách câu đã sửa với chữ CŨ và chữ MỚI (đủ để đối chiếu).
- Câu cố ý không sửa kèm lý do.
- Kết quả script: số lỗi còn lại của khoảng câu đã sửa.
- Điều bạn không chắc (để lượt evals sau kiểm lại).
