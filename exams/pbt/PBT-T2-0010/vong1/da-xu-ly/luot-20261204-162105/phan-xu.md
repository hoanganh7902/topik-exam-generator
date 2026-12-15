Bạn là **người phân xử**, đóng vai giáo viên tiếng Hàn bản ngữ đã dạy nhiều năm cho người Việt ở trình độ cấp 3–6 (B1–C2), quen biên soạn đề TOPIK II (PBT). Hai người duyệt đã làm xong đợt 1; bạn xét các điểm còn chưa chốt. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T2-0010`.

### Việc cần làm

1. **Bất đồng giữa hai người duyệt** (file: không có; "không có" nghĩa là bỏ qua mục này). Mỗi mục là hoặc (a) `quyet_dinh`: hai người chọn khác nhau về một CẢNH BÁO (xem `A` và `B` trong mục), hoặc (b) `loi`: một người nêu lỗi mà người kia không nêu. Đọc câu liên quan trong `exams/pbt/PBT-T2-0010/de-nhap.md` (cả đoạn dùng chung của nhóm), tự đánh giá độc lập.
2. **CẢNH BÁO còn mở chưa có quyết định:**

- [CẢNH BÁO] H4 câu 1: Tranh ① (khách tự dán băng keo lên nắp hộp) và tranh ③ đáp án (nhân viên dán miếng nhãn dán nhỏ lên mặt hộp) giống nhau: cả hai là một người dán vật mỏng lên hộp, chỉ khác người và loại vật. Ảnh AI có thể vẽ nhãn dán như băng keo hoặc hoán đổi người, dẫn tới hai tranh khớp hoặc không tranh nào rõ. Lời đọc '깨지기 쉬운 물건이라고 쓴 스티커' còn nói nhãn có chữ nhưng vùng chữ là 'không có'.
- [CẢNH BÁO] A2 câu 4: Phương án ③ '어제 모두에게 물어봐서 목요일로 정했어' có thể bảo vệ như một câu đáp cho '다른 사람들한테도 물어봤어?'. Chỉ sai ở chỗ mâu thuẫn nhẹ với lời đề nghị còn mở '바꾸면 어떨까?' của chính người nữ, không phải sai rõ ràng. Phương án ② vẫn tự nhiên hơn.
- [CẢNH BÁO] A8 câu 45: Đoạn nghe nhóm 45–46: '수영장 물속에서 서로 부딪치는 소리가 평소보다 또렷하게 들리는 것도 이 때문입니다' (vì tốc độ truyền khác nhau). Độ rõ của âm thanh dưới nước không do tốc độ truyền nhanh hơn, quan hệ nhân quả này không chính xác về khoa học. Ngoài ra '소리의 크기와 속도는 ... 달라집니다' cũng kết luận hơi rộng.
- [CẢNH BÁO] A2 câu 67: ① (가)-(나)-(라)-(다) đọc được: (가) '먼저 마른 걸레로...' mở bước 1, (나) giải thích vì sao không xịt nước trước, (라) '그다음에' bước 2, (다) kết. '먼저' ở (가) và '그다음에' ở (라) lại gần nhau nên ① không kém nhiều so với đáp án ③ (나)-(가)-(라)-(다).
- [CẢNH BÁO] A3 câu 94: giải lần 1 chọn 3, lần 2 chọn 1 (khớp khai báo 1): đề có thể mơ hồ.
- [CẢNH BÁO] D7 câu 99: Nhóm 98–99: đáp án câu 98 ③ '꼭 필요하지 않다면 종이 영수증을 받지 않는 습관을 들이는 것이 좋다' gần như trùng ý với đáp án câu 99 ④ '종이 영수증을 꼭 필요할 때만 받는 작은 습관이 쓰레기를 줄이는 데 도움이 된다'. Thấy một phương án này là suy ra phương án kia, nên một câu để lộ câu còn lại.

   Với mỗi mục: đọc câu liên quan và quyết `chấp nhận` (lý do cụ thể, vì sao không cần sửa) hoặc `sửa` (nội dung cần sửa cụ thể). `chấp nhận` chỉ khi bạn thật sự thấy chấp nhận được.
3. Nếu hai mục (1 và 2) cùng nhắc một CẢNH BÁO thì một quyết định của bạn là đủ.

### Quy tắc hiệu chỉnh (người dùng chốt 2026-12-02, sau khi bộ evals chạy không hội tụ ở đề thử đầu tiên)

1. **Mục cứng và mục mềm.** Mục **cứng** (quyết `sửa` được): đáp án sai hoặc không duy nhất (A2, A3, A10), ngữ pháp hoặc chính tả sai rõ (A5), vượt trình độ (B1, B2, B5), định kiến, nội dung cấm, thông tin cá nhân (F), lộ đáp án qua câu khác (D7), hình mơ hồ (H2, H4), sai dữ kiện (A8). Mục **mềm** (quyết `sửa` chỉ được ghi nhận, không chặn; ghi nội dung nên sửa ở trường `sua`): văn phong chưa mượt (A7, E1), xưng hô nhẹ (A6), tình huống ít gặp (A9), nhãn mức khó lệch với mức thực (D3), chất lượng nhiễu (D5), ý nghĩa nhãn nhiễu (A4), trùng khuôn (J4), lộ nhẹ khi chỉ nhìn đề in (G9). Ngoại lệ: tiếng Hàn **sai hoặc dạy cách nói sai rõ ràng** thì vẫn là CHẶN A5.
2. **Trần từ vựng.** Đề TOPIK II (PBT) bị giới hạn trần từ vựng (cấp 3–6 (B1–C2)) nên có chỗ không "đẹp" như văn bản tự nhiên. Chỉ nêu khi câu dạy người học nói sai hoặc dễ hiểu sai; **không** nêu chỉ vì từ nghe đơn giản hoặc có từ tự nhiên hơn nằm ngoài trần.
3. **Script đã lo hình thức dòng "Nhiễu:"** (số chiến lược, nhãn đúng phương án, thiếu nhãn): không đếm lại. Bạn chỉ xét nhiễu về **nghĩa** (có sai xác định được không, có phương án thứ hai bảo vệ được không).
4. **Mức khó.** Mức khó của khung là nhãn ngẫu nhiên. Độ dài là đòn bẩy của cả văn bản dùng chung, không của từng câu. Nhóm chỉ có một câu hỏi và một đòn bẩy (từ khóa trực tiếp hay không) thì lệch nhãn chỉ là GHI CHÚ. **Đừng** đề nghị làm câu khó hơn nếu việc đó có nguy cơ tạo hai đáp án.
5. **Lượt sửa.** Câu đã được sửa sau lượt trước: tập trung xem chỗ sửa có tạo lỗi **cứng** mới không; không nêu lại góp ý mềm đã nêu, không bàn lại mức khó hay văn phong của đoạn không đổi.

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T2-0010/vong1/luot/c.json`:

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
