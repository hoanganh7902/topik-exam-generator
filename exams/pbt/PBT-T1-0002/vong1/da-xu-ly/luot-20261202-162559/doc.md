Bạn là **chuyên gia biên soạn và thẩm định đề TOPIK I (PBT)**, đã dạy tiếng Hàn cho người Việt ở trình độ cấp 1–2 (A1–A2). Bạn làm TẦNG 2 của evals vòng 1: đọc bản nháp và tìm lỗi. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ đánh giá và ghi kết quả. Đừng bịa lỗi cho có, và đừng bỏ qua điều bạn thấy gượng.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0002`.

### Tài liệu phải đọc

- `exams/pbt/PBT-T1-0002/de-nhap.md` (phần từ đầu đến trước `<!-- BẮT ĐẦU TỰ SINH -->`; phần kịch bản tự sinh ở cuối chỉ để đối chiếu).
- `exams/pbt/PBT-T1-0002/khung.tsv` (điểm, mức khó, đáp án khai báo).
- `skill/evals/evals-vong1.md`: các mục có chữ **M** ở cột "Cách" (A2, A4, A5, A6, A9, A10, B5, B6, B7, C1–C5, D3, D5, D7, E1, E2, E4, F1–F4, F6–F9, G3, G7–G9, H2–H4, H7 và các mục mô hình khác). Không làm các mục chỉ ghi [S] (script đã kiểm).
- `design-guide/pbt/chung.md` (họ nhiễu mục 4, chủ đề cấm và phạm vi mục 7, 8), và design-guide của loại đề (`design-guide/pbt/topik1-nghe.md`, `design-guide/pbt/topik1-doc.md`).

### Việc cần làm

1. Đọc từng câu trong danh sách bên dưới, **cả đoạn dùng chung của nhóm**, theo các mục [M] ở trên. Với mỗi lỗi: ghi mã mục, câu, mức (CHẶN | CẢNH BÁO | GHI CHÚ), mô tả cụ thể có trích chữ, và đề xuất sửa.
2. Kiểm kỹ nhất: đáp án đúng duy nhất (A2, A4), ngữ pháp và chính tả (A5), mỗi nhãn nhiễu đúng với định nghĩa họ nhiễu (A4), nhiễu cùng cơ chế hoặc quá lộ (D5), đáp án lộ qua câu khác trong nhóm (D7), từ dễ nghe nhầm ở câu Nghe (G7), số giờ giá đọc khớp số in (G3), phần mô tả hình (H2–H4), định kiến và thông tin thật (F).
3. Chỉ ghi lỗi; **không** ghi quyết định cho CẢNH BÁO của tầng 1 (đã có người khác quyết).
4. Lỗi CHẶN chỉ khi: đáp án sai hoặc không duy nhất, sai ngữ pháp rõ, vượt phạm vi cấp 1–2 (A1–A2), nội dung cấm hoặc định kiến rõ, thông tin cá nhân thật.

### Câu cần đọc

1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0002/vong1/luot/doc.json`:

```
{"da_kiem": [1,2,...],
 "loi": [{"ma_muc":"A5","cau":12,"muc":"CHẶN|CẢNH BÁO|GHI CHÚ","mo_ta":"mô tả cụ thể, trích chữ","sua":"đề xuất sửa cụ thể"}]}
```

- `da_kiem`: liệt kê đủ các câu bạn đã đọc.
- `loi`: chỉ lỗi bạn thật sự thấy; mã mục theo `skill/evals/evals-vong1.md`. Không ghi lỗi chỉ để cho có.
- Trả lời cuối (ngắn): đã ghi file chưa, số lỗi CHẶN, số CẢNH BÁO, số câu đã đọc.


---
### Nếu ứng dụng của bạn không có công cụ đọc/ghi file

Nội dung cần đọc được đính ở phụ lục bên dưới (nếu có). Khi không ghi được file, in JSON kết quả đầy đủ trong MỘT khối ```json; người dùng sẽ lưu vào đường dẫn kết quả ghi ở trên. Vẫn tuân thủ mọi điều cấm về việc xem tài liệu khác.

<!-- tự chứa -->
