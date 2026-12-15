Bạn làm BƯỚC 4 (sửa bản nháp) của dự án tạo đề thi TOPIK. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn.

Thư mục dự án (công cụ đọc/ghi file): `/Users/jessikaa/MIWIZ/topik-exam-generator`. Trong bash cùng thư mục là `/sessions/<phiên>/mnt/<tên thư mục>` (xem đường dẫn bash của phiên hiện tại).
Bản nháp: `exams/pbt/PBT-T1-0042/de-nhap.md`. Báo cáo cần sửa theo: `exams/pbt/PBT-T1-0042/bao-cao-vong1.md` (mục "Phiếu sửa theo câu"). Loại đề: TOPIK I (PBT); trình độ: cấp 1–2 (A1–A2).

### 1. Việc cần sửa (chỉ đúng các mục này)

LỖI CHẶN (bắt buộc sửa hết):
(không có)

CẢNH BÁO được giao sửa:
- Câu 69 (A3): Đáp án ② 그런데 có thể bị tranh: '처음에는 어색해서 웃지 못했습니다. 그래서 사진을 찍을 때 아저씨가 ... 이야기를 했습니다' cũng đọc được tự nhiên (vì không cười được nên người chụp kể chuyện vui). Chữ '갑자기' chỉ làm yếu chứ không loại hẳn quan hệ nguyên nhân của ① 그래서. [B nêu, người phân xử đồng ý]; yêu cầu sửa: Làm rõ câu sau ㉠ để loại quan hệ nhân quả, ví dụ đổi thành '( ㉠ ) 사진을 찍는 순간 모두 갑자기 크게 웃었습니다' hoặc bỏ ý 'người chụp chủ động kể chuyện để làm mọi người cười'; hoặc đổi nhiễu ① sang liên từ không đọc được như nhân quả (ví dụ 그리고).

KHÔNG sửa:
- B4 câu None: [người duyệt ảo] '토요일' là từ chỉ thứ rất thường gặp, ở câu 17, 28 (Nghe, hai bối cảnh khác nhau) và 64; không gây trùng ý. (A)
- D5 câu 7: [người duyệt ảo] Ba nhiễu ① 서점 ② 식당 ④ 도서관 đều là địa điểm khác hẳn, sai rõ vì không có việc mua vé; chỉ dùng một chiến lược B3 là mục mềm, k
- D5 câu 31: [người duyệt ảo] Câu hỏi phạm trù cấp A1: ba nhiễu cùng là danh mục chung (시간, 이름, 나라) đều sai rõ so với 형, 누나. Một chiến lược B1 ở đây ổn. 
- J1 câu 31: [người duyệt ảo] Dạng "형, 누나 -> 가족" là dạng quen thuộc của loại câu 31-33. Chủ đề gia đình có hạn ở cấp 1. Điểm giống 0.65 với một đề, câu đ
- J1 câu 34: [người duyệt ảo] Cùng lý do với mục trên (đề 0008, 0.67). (B)
- J1 câu 35: [người duyệt ảo] Điểm giống 0.69 với một đề; ngữ cảnh (bạn chuyển nhà, mua quà) dễ thấy ở cấp A1 và đáp án đúng duy nhất. Chỉ một đề trùng. 
- J1 câu 39: [người duyệt ảo] Khuôn "월요일부터 토요일까지" là cặp trợ từ cơ bản của A1. Điểm giống 0.63 với một đề, đáp án và nhiễu đều sai rõ. (B)
- J1 câu 42: [người duyệt ảo] Điểm giống chỉ 0.48, thấp nhất trong bảng. Câu 42 là vé hòa nhạc với giá, khác hẳn đề kia. (B)
- D5 câu 56: [người duyệt ảo] Câu 56 là câu nội dung giống/khác. Ba nhiễu cùng C3 (trái nội dung) nhưng mỗi nhiễu sai rõ ở một chi tiết khác nhau, không 
- D5 câu 60: [người duyệt ảo] Ba nhiễu C3 đều trái rõ với bài (축제에 가지 못했습니다, 박수를 쳐 주지 않았습니다, 노래를 하지 않을 겁니다). Đáp án ③ duy nhất. (B)
- D5 câu 63: [người duyệt ảo] Câu mục đích ở 63: ba nhiễu E1 (병원에 같이, 표를 사려고, 길을 물어보려고) đều sai rõ. ① 약속을 바꾸려고 là đáp án duy nhất. (B)
- J1 câu 32: [người duyệt ảo] Điểm 0.45 với PBT-T1-0017 thấp, câu phạm trù đơn giản nên trùng khuôn nhẹ là khó tránh; sẽ được giải quyết cùng lần sửa câu
- J1 câu 37: [người duyệt ảo] 0.61 là mức trung bình, câu điền trạng từ 일찍/늦게 là khuôn rất cơ bản của TOPIK I; chỗ trống và nội dung nhỏ, không phải cùng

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
3. Chạy `python3 skill/scripts/b4_gen_scripts.py PBT-T1-0042` (phải không lỗi; sinh lại phần tự sinh).
4. Chạy `python3 skill/scripts/b5_check_structure.py PBT-T1-0042 --cau <khoảng câu đã sửa>` cho từng nhóm đã sửa; hết lỗi mới sang bước sau.
5. KHÔNG chạy evals đầy đủ, không ghi `vong1/*.json`: việc đó do điều phối (`00-dieu-phoi.md`) làm ở lượt sau.

### 8. Báo lại (ngắn gọn)

- Danh sách câu đã sửa với chữ CŨ và chữ MỚI (đủ để đối chiếu).
- Câu cố ý không sửa kèm lý do.
- Kết quả script: số lỗi còn lại của khoảng câu đã sửa.
- Điều bạn không chắc (để lượt evals sau kiểm lại).
