Bạn làm BƯỚC 4 (sửa bản nháp) của dự án tạo đề thi TOPIK. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn.

Thư mục dự án (công cụ đọc/ghi file): `/Users/jessikaa/MIWIZ/topik-exam-generator`. Trong bash cùng thư mục là `/sessions/<phiên>/mnt/<tên thư mục>` (xem đường dẫn bash của phiên hiện tại).
Bản nháp: `exams/pbt/PBT-T1-0062/de-nhap.md`. Báo cáo cần sửa theo: `exams/pbt/PBT-T1-0062/bao-cao-vong1.md` (mục "Phiếu sửa theo câu"). Loại đề: TOPIK I (PBT); trình độ: cấp 1–2 (A1–A2).

### 1. Việc cần sửa (chỉ đúng các mục này)

LỖI CHẶN (bắt buộc sửa hết):
- Câu 65 (A3): người phân xử yêu cầu sửa CẢNH BÁO: Trước ㉠ là ý tích cực (낮잠 giúp làm việc tốt, tâm trạng tốt, ai cũng vậy), sau ㉠ là cảnh báo (ngủ lâu thì mất ngủ ban đêm): cần liên từ tương phản. 그래도 nghĩa là 'dù vậy/dù thế' và thường đi sau một điều bất lợi, nên đặt sau ý tích cực nghe gượng; trong khi 그리고 vẫn đọc được như thêm một lưu ý. Vì vậy ② không nổi bật là duy nhất đúng, đáp án mơ hồ (lỗi cứng A3).; yêu cầu sửa: Thay đáp án đúng bằng 하지만 (từ cấp 1, có sẵn nghĩa tương phản): ① 그래서　② 하지만　③ 그리고　④ 그러면, giữ đáp án ②. Sửa dòng Nhiễu cho khớp: ① 그래서 F3 (nguyên nhân–kết quả, câu sau trái chiều); ③ 그리고 F3 (nối cùng chiều, câu sau đối lập); ④ 그러면 F3 (điều kiện, câu trước không phải điều kiện). Bỏ 그래도 khỏi phương án.

CẢNH BÁO được giao sửa:
- Câu 65 (A3): giải độc lập khớp đáp án nhưng người giải chắc chắn thấp; người giải thấy có phương án thứ hai cũng đúng được; người giải thấy câu mơ hồ. Cần liên từ tương phản (하지만/그런데) nhưng không có. Chọn ② 그래도 (tạm nhượng bộ) vì gần nghĩa nhất; ③ 그리고 cũng bảo vệ được yếu hơn (nối thêm ý); ① và ④ sai ngữ nghĩa.; yêu cầu sửa: làm phương án sai rõ hơn hoặc bổ sung căn cứ cho đáp án đúng

KHÔNG sửa:
- B4 câu None: [người duyệt ảo] Mục '시험' (câu 11, 18, 64): ba câu thuộc ba dạng khác nhau (chọn chủ đề, nghe nội dung, đọc tin nhắn), từ 시험 là từ rất cơ bả
- G5 câu 29: [người duyệt ảo] 7 lượt thoại thay vì 6 là lệch hình thức, không phải lỗi tiếng Hàn: hội thoại tự nhiên, lịch sự nhất quán (해요체), đáp án 29 
- J3 câu 49: [người duyệt ảo] Đây là câu lệnh chuẩn của đề thi TOPIK ("㉠에 들어갈 말로 가장 알맞은 것을 고르십시오"), phải giữ nguyên văn; nội dung đoạn văn khác. (B)
- J3 câu 55: [người duyệt ảo] Câu lệnh chuẩn của đề thi, phải giữ nguyên văn. (B)
- J3 câu 67: [người duyệt ảo] Câu lệnh chuẩn của đề thi, phải giữ nguyên văn. (B)
- J3 câu 69: [người duyệt ảo] Câu lệnh chuẩn của đề thi, phải giữ nguyên văn. (B)
- J3 câu 51: [người duyệt ảo] Đây là câu lệnh chuẩn cố định của TOPIK ('câu lệnh giữ nguyên văn' theo design-guide mục 7); đổi sẽ lệch dạng đề thật. Nội 
- J3 câu 53: [người duyệt ảo] Câu lệnh chuẩn của dạng điền vào chỗ trống, phải giữ nguyên văn; tình huống đề (trả lại ví) không chép từ giáo trình. / Câu
- J3 câu 61: [người duyệt ảo] Câu lệnh chuẩn cố định của dạng đề; đoạn văn yoga là nội dung mới. / Câu lệnh chuẩn cố định, giữ nguyên văn theo quy định; 
- J3 câu 65: [người duyệt ảo] Câu lệnh '㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.' là mẫu cố định của TOPIK I, quy tắc yêu cầu giữ nguyên văn câu lệnh; đoạn văn và các 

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
3. Chạy `python3 skill/scripts/b4_gen_scripts.py PBT-T1-0062` (phải không lỗi; sinh lại phần tự sinh).
4. Chạy `python3 skill/scripts/b5_check_structure.py PBT-T1-0062 --cau <khoảng câu đã sửa>` cho từng nhóm đã sửa; hết lỗi mới sang bước sau.
5. KHÔNG chạy evals đầy đủ, không ghi `vong1/*.json`: việc đó do điều phối (`00-dieu-phoi.md`) làm ở lượt sau.

### 8. Báo lại (ngắn gọn)

- Danh sách câu đã sửa với chữ CŨ và chữ MỚI (đủ để đối chiếu).
- Câu cố ý không sửa kèm lý do.
- Kết quả script: số lỗi còn lại của khoảng câu đã sửa.
- Điều bạn không chắc (để lượt evals sau kiểm lại).
