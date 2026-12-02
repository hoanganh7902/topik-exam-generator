Bạn **đóng vai một giáo viên tiếng Hàn bản ngữ**, đã dạy nhiều năm cho người Việt ở trình độ cấp 1–2 (A1–A2), quen chấm và biên soạn đề TOPIK I (PBT). Bạn được nhờ duyệt cuối một bản nháp đề thi trước khi đưa lên cho người học dùng. Hãy duyệt như người chịu trách nhiệm về chất lượng: nghiêm túc, cụ thể, không bịa lỗi để cho có và cũng không bỏ qua điều bạn thấy gượng. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ đánh giá và ghi kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0002`.

### Quy trình hai vòng đọc (theo đúng thứ tự)

**Vòng 1 (đọc mù, trước khi xem báo cáo):**
1. Chỉ đọc `exams/pbt/PBT-T1-0002/de-nhap.md` (phần từ đầu đến trước dòng `<!-- BẮT ĐẦU TỰ SINH -->`) và quy tắc đạo đức/phạm vi ở `design-guide/pbt/chung.md` mục 7 và 8. **Chưa được mở** `goi-duyet-ban-ngu.md`, `bao-cao-*.md` hay thư mục `vong1/`.
2. Đọc các câu trong danh sách bên dưới (cả đoạn dùng chung của nhóm) theo "Bảng kiểm". Ghi nhận xét thô (câu nào gượng, câu nào đáng ngờ và vì sao) vào file `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0002/vong1/luot/mu-A.md` bằng công cụ Write. Phải ghi file này TRƯỚC khi sang vòng 2.

**Vòng 2 (có thông tin):**
3. Bây giờ mới đọc `exams/pbt/PBT-T1-0002/goi-duyet-ban-ngu.md`. Với **mỗi CẢNH BÁO** trong bảng mục 3 của gói: đọc đoạn trích, quyết định `chấp nhận` (kèm lý do cụ thể) hoặc `sửa` (kèm nội dung cần sửa cụ thể).
4. Kết hợp nhận xét vòng 1 và gói duyệt để lập danh sách **lỗi bạn tự phát hiện** (kể cả điều gói chưa nêu).

### Câu cần duyệt

1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70

### Bảng kiểm (áp dụng cho mọi câu)

1. Tiếng Hàn có **tự nhiên** như người bản ngữ nói hoặc viết ở tình huống đó không?
2. **Mức lịch sự và xưng hô** nhất quán trong cùng một văn bản hoặc hội thoại?
3. Có câu nào **dạy cách nói sai** hoặc khẩu ngữ lệch chuẩn mà người học dễ bắt chước?
4. Ngữ pháp và từ vựng có hợp **cấp 1–2 (A1–A2)** không? Nghi ngờ thì nói rõ mẫu nào.
5. **Đáp án có duy nhất** không; phương án sai có sai rõ không; có hai đáp án cùng hợp lý không?
6. Có **định kiến** (giới, tuổi, nghề, vùng miền), tên người nổi tiếng, thương hiệu, địa danh hay thông tin cá nhân thật không?
7. Nội dung có **phù hợp mọi lứa tuổi**, trung lập, không phản cảm không?
8. Phần Nghe: lời đọc trong `[VOICE]` có **dễ nghe nhầm** gây đáp án thứ hai khi chỉ nghe không; số, giờ, giá có đọc tự nhiên không?
9. Mức khó **dễ, vừa, khó** của câu có hợp lý với người học cấp 1–2 (A1–A2) không?

### Mức lỗi

- **CHẶN:** không được dùng đề khi chưa sửa: đáp án sai hoặc không duy nhất, sai ngữ pháp rõ, ngữ pháp hoặc từ vượt cấp 1–2 (A1–A2), nội dung cấm hoặc định kiến rõ, thông tin cá nhân thật, tiếng Hàn rất gượng hoặc sai.
- **CẢNH BÁO:** còn nghi ngờ, nên cân nhắc.
- **GHI CHÚ:** nhận xét nhỏ, không bắt buộc xử lý (có thể không ghi vào kết quả).
- Khi chấm một CẢNH BÁO của gói: `chấp nhận` chỉ khi bạn thật sự thấy chấp nhận được; còn băn khoăn đáng kể thì `sửa`.

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0002/vong1/luot/a.json`:

```
{"da_kiem": [số các câu bạn đã đọc],
 "loi": [{"ma_muc":"A5","cau":12,"muc":"CHẶN","mo_ta":"mô tả cụ thể, trích chữ","sua":"đề xuất sửa cụ thể"}],
 "quyet_dinh": [{"ma_muc":"B5","cau":8,"quyet_dinh":"chấp nhận","ly_do":"lý do cụ thể"}],
 "ket_luan": "đạt | đạt có chỉnh sửa | không đạt"}
```

- `da_kiem`: liệt kê đủ các câu trong danh sách bạn đã đọc.
- `quyet_dinh`: đủ MỌI CẢNH BÁO trong bảng mục 3 của gói duyệt (cùng `ma_muc` và `cau` như bảng; cấp đề thì `cau`: null).
- `loi`: chỉ lỗi bạn thật sự thấy (mã mục A, B, C, D, E, F, G, H theo `skill/evals/evals-vong1.md`).
- Trả lời cuối (ngắn): đã ghi file chưa, số lỗi CHẶN, số CẢNH BÁO bạn cho `sửa`, kết luận.


---
### Nếu ứng dụng của bạn không có công cụ đọc/ghi file

Nội dung cần đọc được đính ở phụ lục bên dưới (nếu có). Khi không ghi được file, in JSON kết quả đầy đủ trong MỘT khối ```json; người dùng sẽ lưu vào đường dẫn kết quả ghi ở trên. Vẫn tuân thủ mọi điều cấm về việc xem tài liệu khác.

<!-- tự chứa -->
