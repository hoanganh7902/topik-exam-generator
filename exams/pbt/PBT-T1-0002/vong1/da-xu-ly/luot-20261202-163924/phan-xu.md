Bạn là **người phân xử**, đóng vai giáo viên tiếng Hàn bản ngữ đã dạy nhiều năm cho người Việt ở trình độ cấp 1–2 (A1–A2), quen biên soạn đề TOPIK I (PBT). Hai người duyệt đã làm xong đợt 1; bạn xét các điểm còn chưa chốt. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0002`.

### Việc cần làm

1. **Bất đồng giữa hai người duyệt** (file: `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0002/vong1/nguoi-duyet-ao/bat-dong.json`; "không có" nghĩa là bỏ qua mục này). Mỗi mục là hoặc (a) `quyet_dinh`: hai người chọn khác nhau về một CẢNH BÁO (xem `A` và `B` trong mục), hoặc (b) `loi`: một người nêu lỗi mà người kia không nêu. Đọc câu liên quan trong `exams/pbt/PBT-T1-0002/de-nhap.md` (cả đoạn dùng chung của nhóm), tự đánh giá độc lập.
2. **CẢNH BÁO còn mở chưa có quyết định:**

- [CẢNH BÁO] D3 câu 7: Khai báo 'khó' (đòn bẩy: gợi địa điểm bằng kết hợp hai chi tiết) nhưng một cụm từ khóa trực tiếp "머리를 짧게 자르고 싶어요" đã đủ xác định 미용실; lượt hai "의자에 앉으세요" không cần thiết.
- [CẢNH BÁO] D5 câu 7: Cả ba nhiễu (② 옷 가게, ③ 병원, ④ 사진관) đều ghi cùng chiến lược B1, vi phạm yêu cầu ít nhất 2 chiến lược khác nhau mỗi câu.
- [CẢNH BÁO] H3 câu 16: Tranh ③ ghi "chỉ có nhân viên nữ trong tranh, không có khách": bốn tranh không còn cùng nhân vật, và nhiễu này thực chất là sai số người (J3) chứ không chỉ sai hành động J1 như nhãn ghi.
- [CẢNH BÁO] A4 câu 25: Nhãn nhiễu không khớp định nghĩa họ E: ② "노래하는 방법을 가르쳐 주려고" ghi E4 nhưng E4 là động từ mục đích gần nghĩa khác loại văn bản (알려 주려고/안내하려고/확인하려고); ② thực ra là mục đích cùng chủ đề khác nội dung (E1). ④ "노래 연습 시간을 알려 주려고" ghi E5 (chi tiết phụ) nhưng giờ tập hát không hề có trong thông báo, nên không phải E5.
- [CẢNH BÁO] A4 câu 29: Dòng Nhiễu ghi ④ "E1 (cùng chủ đề đại hội nhưng khác nội dung)": chữ 'đại hội' là sót từ câu khác; "친구를 만나려고" là việc có thật trong hội thoại (hẹn bạn 2 giờ) nhưng chỉ là chi tiết phụ, tức E5, không phải E1.
- [CẢNH BÁO] D3 câu 30: Câu khai báo 'khó' nhưng chi tiết đáp án "삼십 분쯤 걸려요" được nói trực tiếp và người nữ còn lặp lại "삼십 분이요?"; đáp án gần như lặp nguyên văn, không cần đối chiếu hay suy luận.
- [CẢNH BÁO] D7 câu 30: Đáp án câu 30 ② "안경을 고치는 데 삼십 분쯤 걸립니다" (và nhiễu ③ "고치는 값은...") in sẵn trên đề nói rằng kính đang được sửa, lộ đáp án câu 29 ① "안경을 고치려고" cho thí sinh chỉ nhìn đề in.
- [CẢNH BÁO] D5 câu 35: Câu 'khó' nhưng cả ba nhiễu đều ở thì quá khứ ("했습니다", "하지 않았습니다", "하고 싶었습니다"), chỉ đáp án "할 겁니다" là không quá khứ; thí sinh chỉ cần thấy "내일" là loại được cả ba, nhiễu cùng một cơ chế và quá lộ.
- [CẢNH BÁO] D3 câu 62: Khai báo 'khó' nhưng đáp án ① "저는 친구에게 도움을 받아서 메뉴를 공부했습니다" lặp gần nguyên văn câu 3 của đoạn ("친구에게 도움을 받아서 메뉴를 열심히 공부했습니다").

   Với mỗi mục: đọc câu liên quan và quyết `chấp nhận` (lý do cụ thể, vì sao không cần sửa) hoặc `sửa` (nội dung cần sửa cụ thể). `chấp nhận` chỉ khi bạn thật sự thấy chấp nhận được.
3. Nếu hai mục (1 và 2) cùng nhắc một CẢNH BÁO thì một quyết định của bạn là đủ.

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0002/vong1/luot/c.json`:

```
{"quyet_dinh": [{"ma_muc":"B5","cau":8,"quyet_dinh":"chấp nhận|sửa","ly_do":"..."}],
 "xet_lai": [{"ma_muc":"F4","cau":20,"y_kien":"đồng ý|không đồng ý","ly_do":"..."}],
 "canh_bao_mo": [{"ma_muc":"A3","cau":12,"quyet_dinh":"chấp nhận|sửa","ly_do":"...","sua":"nội dung sửa nếu quyết sửa"}]}
```

- `quyet_dinh`: cho mục loại (a) của việc 1.
- `xet_lai`: cho mục loại (b) của việc 1 (đồng ý nghĩa là lỗi có thật và cần giữ).
- `canh_bao_mo`: cho việc 2 (cấp đề thì `cau`: null).
- Phải trả lời ĐỦ mọi mục. Mục không có thì để mảng rỗng.
- Trả lời cuối (ngắn): đã ghi file chưa, số mục bạn nghiêng về `sửa` hoặc `đồng ý`.


---
### Nếu ứng dụng của bạn không có công cụ đọc/ghi file

Nội dung cần đọc được đính ở phụ lục bên dưới (nếu có). Khi không ghi được file, in JSON kết quả đầy đủ trong MỘT khối ```json; người dùng sẽ lưu vào đường dẫn kết quả ghi ở trên. Vẫn tuân thủ mọi điều cấm về việc xem tài liệu khác.

<!-- tự chứa -->
