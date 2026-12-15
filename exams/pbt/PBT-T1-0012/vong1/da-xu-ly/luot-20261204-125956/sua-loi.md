Bạn làm BƯỚC 4 (sửa bản nháp) của dự án tạo đề thi TOPIK. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn.

Thư mục dự án (công cụ đọc/ghi file): `/Users/jessikaa/MIWIZ/topik-exam-generator`. Trong bash cùng thư mục là `/sessions/<phiên>/mnt/<tên thư mục>` (xem đường dẫn bash của phiên hiện tại).
Bản nháp: `exams/pbt/PBT-T1-0012/de-nhap.md`. Báo cáo cần sửa theo: `exams/pbt/PBT-T1-0012/bao-cao-vong1.md` (mục "Phiếu sửa theo câu"). Loại đề: TOPIK I (PBT); trình độ: cấp 1–2 (A1–A2).

### 1. Việc cần sửa (chỉ đúng các mục này)

LỖI CHẶN (bắt buộc sửa hết):
- Câu 24 (A5): Lượt cuối của người nữ: "돈도 적게 쓰고 시간도 빨리 걸려서 좋아요". "시간이 빨리 걸리다" là cách nói sai (걸리다 đi với 시간이 많이/적게/오래 걸리다, không đi với 빨리). Dạy người học nói sai; câu này nằm trong đoạn nghe và lặp lại ở kịch bản voice.; yêu cầu sửa: Đổi thành "돈도 적게 쓰고 시간도 적게 걸려서 좋아요" hoặc "돈도 적게 쓰고 시간도 아낄 수 있어서 좋아요" (sửa cả khối [VOICE] câu 24; phần tự sinh chạy lại b4_gen_scripts.py).
- Câu 62 (A2): Đáp án ② "저는 어제 집에 들어가지 못했습니다" mâu thuẫn với diễn biến của đoạn: sau khi "아저씨가 ... 문을 열어 주셨습니다" người viết đã vào được nhà (chỉ lúc đầu "집에 들어갈 수 없었습니다"). Hiểu hợp lý thì ② là SAI; không phương án nào đúng hoàn toàn.; yêu cầu sửa: Đổi ② thành câu đúng tuyệt đối, ví dụ "저는 어제 집 열쇠를 가지고 나오지 않았습니다." (giữ vị trí ②, các phương án còn lại sai như cũ).

CẢNH BÁO được giao sửa:
- Câu 1 (J1): nghi cùng ý với câu 3 của đề PBT-T1-0004 (điểm giống 0.54); chi tiết trong bao-cao-cung-y.md; mô hình kết luận ở tầng 2; yêu cầu sửa: Viết lại câu cùng ý với đề khác (đổi tình huống, thông tin cần tìm và đáp án đúng, không chỉ đổi cách diễn đạt).
- Câu 36 (A2): Phương án ② "만들었습니다" ("요리를 좋아합니다. 그래서 주말마다 음식을 만들었습니다.") vẫn là câu đúng ngữ pháp, thì quá khứ diễn tả thói quen trong quá khứ nên người đọc kỹ có thể bảo vệ được; nhãn nhiễu "sai thì" không chắc chắn. Có nguy cơ hai đáp án.; yêu cầu sửa: Thay ② bằng dạng sai chức năng rõ, ví dụ "만드십시오" hoặc "만들까요"; hoặc đổi vế đầu thành thì quá khứ không tương thích.
- Câu 46 (A5): "저는 지난달에 고양이를 키웠습니다. 고양이는 저를 기다립니다. 집에 오면 고양이가 있어서...": quá khứ "키웠습니다" với "지난달에" nghĩa là đã nuôi và kết thúc, mâu thuẫn với hiện tại "기다립니다 / 있어서" (đang nuôi). Tự nhiên phải là bắt đầu nuôi từ tháng trước.; yêu cầu sửa: Đổi câu đầu thành "저는 지난달부터 고양이를 키웁니다." hoặc "저는 지난달에 고양이를 키우기 시작했습니다." (kiểm lại trần ngữ pháp, tránh vĩ tố ngoài cấp 2).

KHÔNG sửa:
- J1 câu 57: [người duyệt ảo] Đã đối chiếu câu 57 của PBT-T1-0002: đó là chuỗi đi chợ nấu bữa tối (마트, 저녁), còn đây là sinh nhật (생일, 케이크, 선물); chỉ trùng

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
3. Chạy `python3 skill/scripts/b4_gen_scripts.py PBT-T1-0012` (phải không lỗi; sinh lại phần tự sinh).
4. Chạy `python3 skill/scripts/b5_check_structure.py PBT-T1-0012 --cau <khoảng câu đã sửa>` cho từng nhóm đã sửa; hết lỗi mới sang bước sau.
5. KHÔNG chạy evals đầy đủ, không ghi `vong1/*.json`: việc đó do điều phối (`00-dieu-phoi.md`) làm ở lượt sau.

### 8. Báo lại (ngắn gọn)

- Danh sách câu đã sửa với chữ CŨ và chữ MỚI (đủ để đối chiếu).
- Câu cố ý không sửa kèm lý do.
- Kết quả script: số lỗi còn lại của khoảng câu đã sửa.
- Điều bạn không chắc (để lượt evals sau kiểm lại).
