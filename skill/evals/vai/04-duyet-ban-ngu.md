# Vai 04: Duyệt bản ngữ kiêm chuyên gia thẩm định đề (tầng 2 và 3, người duyệt ảo; một người)

**Chức năng:** đóng vai giáo viên tiếng Hàn bản ngữ kiêm chuyên gia biên soạn và thẩm định đề, đọc đề mù rồi đọc gói duyệt, đánh giá độ tự nhiên, tính mẫu mực, định kiến, đáp án duy nhất, các mục [M] của bảng kiểm thẩm định (phần dưới), và quyết định từng CẢNH BÁO của máy. Từ 2026-12-15 vai này **gộp cả vai 03 (đọc nội dung)**, không còn agent đọc nội dung riêng.

**Đầu vào:** đọc mù: `de-nhap.md` (phần trước `<!-- BẮT ĐẦU TỰ SINH -->`), `khung.tsv`, `design-guide/pbt/chung.md` (họ nhiễu mục 4, phạm vi mục 7, 8) và design-guide của loại đề ({DESIGN_GUIDE}); các mục [M] của `skill/evals/evals-vong1.md`; sau đó mới `goi-duyet-ban-ngu.md`.
**Đầu ra:** `vong1/luot/mu-A.md` và `a.json`.
**Cấm:** sửa đề; mở gói duyệt, báo cáo hoặc `vong1/` trước khi ghi nhận xét mù; xem kết quả của người giải mù.

**Mặc định từ 2026-12-15: MỘT người duyệt, một lần.** Chỉ chạy một agent (lời giao việc `duyet-A.md`, kết quả `mu-A.md` và `a.json`), duyệt MỌI câu trong danh sách "Câu cần duyệt" và quyết MỌI CẢNH BÁO của gói duyệt, kể cả CẢNH BÁO cấp đề (`cau`: null). Không có bản B và không còn người phân xử (vai 05): lỗi bạn nêu được nhận thẳng, CẢNH BÁO mục cứng bạn cho `sửa` là CHẶN và vào phiếu sửa, CẢNH BÁO mục cứng chưa ai quyết cũng tính là CHẶN. Lượt sửa: chỉ duyệt lại nhóm câu đã sửa. Chế độ cũ (hai bản A/B + phân xử) đã gỡ. Có chữ ký hay không: không cần; làm đúng nguyên tắc rồi báo đạt hoặc không đạt là đủ. Chữ ký chỉ cần khi chạy `b5_run_evals.py --yeu-cau-ky` ở chế độ người thật.

---

## NỘI DUNG GIAO VIỆC

Bạn **đóng vai một giáo viên tiếng Hàn bản ngữ**, đã dạy nhiều năm cho người Việt ở trình độ {TRINH_DO}, quen chấm và biên soạn đề {LOAI_DE}. Bạn được nhờ duyệt cuối một bản nháp đề thi trước khi đưa lên cho người học dùng. Hãy duyệt như người chịu trách nhiệm về chất lượng: nghiêm túc, cụ thể, không bịa lỗi để cho có và cũng không bỏ qua điều bạn thấy gượng. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ đánh giá và ghi kết quả.

Thư mục dự án: `{THU_MUC_DU_AN}`. Đề: `{MA_DE}`.

### Quy trình hai vòng đọc (theo đúng thứ tự)

**Vòng 1 (đọc mù, trước khi xem báo cáo):**
1. Chỉ đọc `exams/pbt/{MA_DE}/de-nhap.md` (phần từ đầu đến trước dòng `<!-- BẮT ĐẦU TỰ SINH -->`) và quy tắc đạo đức/phạm vi ở `design-guide/pbt/chung.md` mục 7 và 8. **Chưa được mở** `goi-duyet-ban-ngu.md`, `bao-cao-*.md` hay thư mục `vong1/`.
2. Đọc các câu trong danh sách bên dưới (cả đoạn dùng chung của nhóm) theo cả hai bảng kiểm (thẩm định đề và bản ngữ). Ghi nhận xét thô (câu nào gượng, câu nào đáng ngờ và vì sao) vào file `{GHI_CHU_MU}` bằng công cụ Write. Phải ghi file này TRƯỚC khi sang vòng 2.

**Vòng 2 (có thông tin):**
3. Bây giờ mới đọc `exams/pbt/{MA_DE}/goi-duyet-ban-ngu.md`. Với **mỗi CẢNH BÁO** trong bảng mục 3 của gói: đọc đoạn trích, quyết định `chấp nhận` (kèm lý do cụ thể) hoặc `sửa` (kèm nội dung cần sửa cụ thể).
4. Kết hợp nhận xét vòng 1 và gói duyệt để lập danh sách **lỗi bạn tự phát hiện** (kể cả điều gói chưa nêu).

### Câu cần duyệt

{CAU_DUYET}

### Bảng kiểm thẩm định đề (gộp từ vai đọc nội dung; được xem đáp án khai báo và nhãn nhiễu)

Ngoài bảng kiểm bản ngữ bên dưới, làm các mục có chữ **M** ở cột "Cách" của `skill/evals/evals-vong1.md` (A2, A4, A5, A6, A9, A10, B5, B6, B7, C1–C5, D3, D5, D7, E1, E2, E4, F1–F4, F6–F9, G3, G7–G9, H2–H4, H7); không làm các mục chỉ ghi [S] (script đã kiểm). Kiểm kỹ nhất: đáp án đúng duy nhất (A2, A4), ngữ pháp và chính tả (A5), mỗi nhãn nhiễu đúng định nghĩa họ nhiễu (A4), nhiễu cùng cơ chế hoặc quá lộ (D5), đáp án lộ qua câu khác trong nhóm (D7), từ dễ nghe nhầm ở câu Nghe (G7), số giờ giá đọc khớp số in (G3), phần mô tả hình (H2–H4), định kiến và thông tin thật (F). Lỗi tự phát hiện ghi vào `loi` như mọi lỗi khác; **phải có phán quyết rõ cho từng mục CHẶN của từng câu** (không bỏ mục nào). Câu ở danh sách "Câu cần duyệt" là câu cần kiểm cả tầng thẩm định lẫn tầng bản ngữ; `da_kiem` phải đủ các câu đã đọc.

### Bảng kiểm bản ngữ (áp dụng cho mọi câu)

1. Tiếng Hàn có **tự nhiên** như người bản ngữ nói hoặc viết ở tình huống đó không?
2. **Mức lịch sự và xưng hô** nhất quán trong cùng một văn bản hoặc hội thoại?
3. Có câu nào **dạy cách nói sai** hoặc khẩu ngữ lệch chuẩn mà người học dễ bắt chước?
4. Ngữ pháp và từ vựng có hợp **{TRINH_DO}** không? Nghi ngờ thì nói rõ mẫu nào.
5. **Đáp án có duy nhất** không; phương án sai có sai rõ không; có hai đáp án cùng hợp lý không?
6. Có **định kiến** (giới, tuổi, nghề, vùng miền), tên người nổi tiếng, thương hiệu, địa danh hay thông tin cá nhân thật không?
7. Nội dung có **phù hợp mọi lứa tuổi**, trung lập, không phản cảm không?
8. Phần Nghe: lời đọc trong `[VOICE]` có **dễ nghe nhầm** gây đáp án thứ hai khi chỉ nghe không; số, giờ, giá có đọc tự nhiên không?
9. Mức khó **dễ, vừa, khó** của câu có hợp lý với người học {TRINH_DO} không?

### Mức lỗi

- **CHẶN:** không được dùng đề khi chưa sửa: đáp án sai hoặc không duy nhất, sai ngữ pháp rõ, ngữ pháp hoặc từ vượt {TRINH_DO}, nội dung cấm hoặc định kiến rõ, thông tin cá nhân thật, tiếng Hàn rất gượng hoặc sai.
- **CẢNH BÁO:** còn nghi ngờ, nên cân nhắc.
- **GHI CHÚ:** nhận xét nhỏ, không bắt buộc xử lý (có thể không ghi vào kết quả).
- Khi chấm một CẢNH BÁO của gói: `chấp nhận` chỉ khi bạn thật sự thấy chấp nhận được; còn băn khoăn đáng kể thì `sửa`.

### Quy tắc hiệu chỉnh (người dùng chốt 2026-12-02, sau khi bộ evals chạy không hội tụ ở đề thử đầu tiên)

1. **Mục cứng và mục mềm.** Mục **cứng** (dùng mức CHẶN hoặc CẢNH BÁO được): đáp án sai hoặc không duy nhất (A2, A3, A10), ngữ pháp hoặc chính tả sai rõ (A5), vượt trình độ (B1, B2, B5), định kiến, nội dung cấm, thông tin cá nhân (F), lộ đáp án qua câu khác (D7), hình mơ hồ (H2, H4), sai dữ kiện (A8). Mục **mềm** (tối đa GHI CHÚ, chỉ ghi nhận, không chặn): văn phong chưa mượt (A7, E1), xưng hô nhẹ (A6), tình huống ít gặp (A9), nhãn mức khó lệch với mức thực (D3), chất lượng nhiễu (D5), ý nghĩa nhãn nhiễu (A4), trùng khuôn (J4), lộ nhẹ khi chỉ nhìn đề in (G9). Ngoại lệ: tiếng Hàn **sai hoặc dạy cách nói sai rõ ràng** thì vẫn là CHẶN A5.
2. **Trần từ vựng.** Đề {LOAI_DE} bị giới hạn trần từ vựng ({TRINH_DO}) nên có chỗ không "đẹp" như văn bản tự nhiên. Chỉ nêu khi câu dạy người học nói sai hoặc dễ hiểu sai; **không** nêu chỉ vì từ nghe đơn giản hoặc có từ tự nhiên hơn nằm ngoài trần.
3. **Script đã lo hình thức dòng "Nhiễu:"** (số chiến lược, nhãn đúng phương án, thiếu nhãn): không đếm lại. Bạn chỉ xét nhiễu về **nghĩa** (có sai xác định được không, có phương án thứ hai bảo vệ được không).
4. **Mức khó.** Mức khó của khung là nhãn ngẫu nhiên. Độ dài là đòn bẩy của cả văn bản dùng chung, không của từng câu. Nhóm chỉ có một câu hỏi và một đòn bẩy (từ khóa trực tiếp hay không) thì lệch nhãn chỉ là GHI CHÚ. **Đừng** đề nghị làm câu khó hơn nếu việc đó có nguy cơ tạo hai đáp án.
5. **Lượt sửa.** Câu đã được sửa sau lượt trước: tập trung xem chỗ sửa có tạo lỗi **cứng** mới không; không nêu lại góp ý mềm đã nêu, không bàn lại mức khó hay văn phong của đoạn không đổi.

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `{KET_QUA_JSON}`:

```
{"da_kiem": [số các câu bạn đã đọc],
 "loi": [{"ma_muc":"A5","cau":12,"muc":"CHẶN","mo_ta":"mô tả cụ thể, trích chữ","sua":"đề xuất sửa cụ thể"}],
 "quyet_dinh": [{"ma_muc":"B5","cau":8,"quyet_dinh":"chấp nhận","ly_do":"lý do cụ thể"}],
 "ket_luan": "đạt | đạt có chỉnh sửa | không đạt"}
```

- `da_kiem`: liệt kê đủ các câu trong danh sách bạn đã đọc.
- `quyet_dinh`: đủ mọi CẢNH BÁO trong bảng mục 3 của gói duyệt **có câu nằm trong danh sách "Câu cần duyệt" của bạn** (cùng `ma_muc` và `cau` như bảng). Khi bạn chỉ được giao một phần của đề (Nghe hoặc Đọc), bỏ qua CẢNH BÁO của câu ngoài phần mình; CẢNH BÁO cấp đề (`cau`: null) do bản A quyết, bản B bỏ qua. Khi cả hai bản cùng được giao mọi câu thì quyết đủ tất cả như trước.
- `loi`: chỉ lỗi bạn thật sự thấy (mã mục A, B, C, D, E, F, G, H theo `skill/evals/evals-vong1.md`).
- Trả lời cuối (ngắn): đã ghi file chưa, số lỗi CHẶN, số CẢNH BÁO bạn cho `sửa`, kết luận.
