Bạn làm BƯỚC 4 (sửa bản nháp) của dự án tạo đề thi TOPIK. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn.

Thư mục dự án (công cụ đọc/ghi file): `/Users/jessikaa/MIWIZ/topik-exam-generator`. Trong bash cùng thư mục là `/sessions/<phiên>/mnt/<tên thư mục>` (xem đường dẫn bash của phiên hiện tại).
Bản nháp: `exams/pbt/PBT-T2-0024/de-nhap.md`. Báo cáo cần sửa theo: `exams/pbt/PBT-T2-0024/bao-cao-vong1.md` (mục "Phiếu sửa theo câu"). Loại đề: TOPIK II (PBT); trình độ: cấp 3–6 (B1–C2).

### 1. Việc cần sửa (chỉ đúng các mục này)

LỖI CHẶN (bắt buộc sửa hết):
(không có)

CẢNH BÁO được giao sửa:
(không có)

KHÔNG sửa:
- B4 câu None: [người duyệt ảo] [Đọc] '시간' (71, 76, 102, 104): 102 và 104 cùng bài đọc về giờ vào học nên lặp tự nhiên; 71 và 76 dùng với nghĩa khác (dành 
- D5 câu 3: [người duyệt ảo] Câu 3 là câu đồ thị: chiến lược nhiễu J5 của cả ba phương án sai đã được ghi trong khối [HÌNH]; phương án là bốn đồ thị, kh
- D6 câu 31: [người duyệt ảo] '모두' nằm ở phương án sai ④ (vấn đề giao thông 'đều biến mất'), sai rõ theo nội dung; từ tuyệt đối chỉ giúp loại nhanh, khôn
- D6 câu 32: [người duyệt ảo] '모두' ở phương án sai ① ('chấp nhận hết ý kiến đối phương, bỏ lập trường') sai rõ vì người nam giữ ý kiến; đáp án đúng ④ duy
- B5 câu 33: [người duyệt ảo] '해가 있는 쪽으로', '위쪽을 향해' dùng '쪽' rất thông dụng, hợp cấp 3–6; ngưỡng cấp 1–2 của gói không áp dụng cho đề TOPIK II. (A)
- B5 câu 34: [người duyệt ảo] Cùng lời đọc với câu 33, '쪽' thông dụng, không vượt cấp 3–6. (A)
- D6 câu 36: [người duyệt ảo] '모두' ở phương án sai ① ('10 đội nộp hồ sơ và tất cả đều nhận giải') sai rõ so với 200 đội nộp, 10 đội nhận giải. (A)
- D6 câu 40: [người duyệt ảo] '누구나' ở phương án sai ② sai rõ (lời đọc nói nơi dạy tập trung ở nội thành, người ở xa khó đến); không tạo đáp án thứ hai. (
- B5 câu 41: [người duyệt ảo] '소금이 많은 쪽으로' thông dụng, hợp cấp 3–6 (bài về thẩm thấu có từ '농도', '미생물' ở mức cấp 5–6). (A)
- D6 câu 41: [người duyệt ảo] '모두' ở phương án sai ④ ('bỏ hết muối trong thức ăn') sai rõ, ngược nội dung bài. (A)
- B5 câu 42: [người duyệt ảo] Cùng lời đọc câu 41, '쪽' không vượt cấp 3–6. (A)
- D6 câu 48: [người duyệt ảo] '모두' ở phương án sai ④ ('đồng ý hết ý đối phương, kỳ vọng lớn') sai rõ so với thái độ lo ngại của người nam. (A)
- D6 câu 80: [người duyệt ảo] Từ "모두" nằm ở phương án sai ①, là chỗ nhiễu cố ý (đảo chiều: chim rời đi). Đáp án đúng ② không có từ tuyệt đối nên không bị
- D6 câu 101: [người duyệt ảo] "모두" ở phương án sai ① là chiến lược nhiễu C6 có chủ ý, trái rõ với "모두 사실이라고 믿기는 어렵다" trong bài. Đáp án ② không dùng từ tu
- D6 câu 96: [người duyệt ảo] '모두' trong phương án ④ ('가진 돈을 모두 내민') là dữ kiện thật của truyện (đứa trẻ nói '제가 가진 돈은 이것밖에 없는데요'), không phải từ tuyệt đ
- A5 câu 53: [phân xử] Đáp án mẫu hiện tại đã đổi thành "필요 없는 물건을 처분하려는 이유가 40%로 가장 많았다", không còn "처분하려고가"; câu đúng ngữ pháp, tự nhiên. "가격이 저렴해서가 52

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
5. **Ngữ pháp trong trình độ cấp 3–6 (B1–C2).** Không dùng mẫu vượt trình độ (xem danh sách chặn của `b5_check_grammar.py` và báo cáo ngữ pháp). Nghi ngờ thì chọn mẫu đơn giản hơn.
6. **Độ dài nội dung** của nhóm nằm trong khoảng "nội dung A–B chữ Hàn" của design-guide (`design-guide/pbt/topik2-nghe.md`, `design-guide/pbt/topik2-doc.md`, `design-guide/pbt/topik2-viet.md`).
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
3. Chạy `python3 skill/scripts/b4_gen_scripts.py PBT-T2-0024` (phải không lỗi; sinh lại phần tự sinh).
4. Chạy `python3 skill/scripts/b5_check_structure.py PBT-T2-0024 --cau <khoảng câu đã sửa>` cho từng nhóm đã sửa; hết lỗi mới sang bước sau.
5. KHÔNG chạy evals đầy đủ, không ghi `vong1/*.json`: việc đó do điều phối (`00-dieu-phoi.md`) làm ở lượt sau.

### 8. Báo lại (ngắn gọn)

- Danh sách câu đã sửa với chữ CŨ và chữ MỚI (đủ để đối chiếu).
- Câu cố ý không sửa kèm lý do.
- Kết quả script: số lỗi còn lại của khoảng câu đã sửa.
- Điều bạn không chắc (để lượt evals sau kiểm lại).


---
### Nếu ứng dụng của bạn không có công cụ đọc/ghi file

Nội dung cần đọc được đính ở phụ lục bên dưới (nếu có). Khi không ghi được file, in JSON kết quả đầy đủ trong MỘT khối ```json; người dùng sẽ lưu vào đường dẫn kết quả ghi ở trên. Vẫn tuân thủ mọi điều cấm về việc xem tài liệu khác.

<!-- tự chứa -->
