Bạn là **người phân xử**, đóng vai giáo viên tiếng Hàn bản ngữ đã dạy nhiều năm cho người Việt ở trình độ cấp 1–2 (A1–A2), quen biên soạn đề TOPIK I (PBT). Hai người duyệt đã làm xong đợt 1; bạn xét các điểm còn chưa chốt. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0030`.

### Việc cần làm

1. **Bất đồng giữa hai người duyệt** (file: `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0030/vong1/nguoi-duyet-ao/bat-dong.json`; "không có" nghĩa là bỏ qua mục này). Mỗi mục là hoặc (a) `quyet_dinh`: hai người chọn khác nhau về một CẢNH BÁO (xem `A` và `B` trong mục), hoặc (b) `loi`: một người nêu lỗi mà người kia không nêu. Đọc câu liên quan trong `exams/pbt/PBT-T1-0030/de-nhap.md` (cả đoạn dùng chung của nhóm), tự đánh giá độc lập.
2. **CẢNH BÁO còn mở chưa có quyết định:**

- [CẢNH BÁO] A2 câu 7: Phương án ④ 시장 ("nơi mua bán đồ") vẫn có thể bán giày và thử giày: "그럼 이 큰 신발을 신어 보세요". Hội thoại không có từ khóa loại trừ chợ, nên ④ có thể bảo vệ được.
- [CẢNH BÁO] A8 câu 22: Người nữ tự mâu thuẫn: "저는 이틀에 한 번이 좋아요" (cách một ngày, khoảng 3-4 lần/tuần) rồi "회의는 짧게 하고 일주일에 두 번만 하면...". Hai tần suất khác nhau, làm ý chính hơi nhòe.
- [CẢNH BÁO] A5 câu 23: "길에 큰 표를 세우면": 표 (vé/dấu) không dùng với 세우다 để chỉ biển báo; cách nói đúng là 표지판/안내판. Ngoài ra ② "운전하는 사람들은 규칙을 안 지켜요" là lời chính người nữ nói ("운전하는 사람들이 잘 지키지 않아요"), nên nhãn nhiễu D4 hơi yếu, dễ gây tranh cãi nhưng đáp án ③ vẫn là ý chính (đề xuất).
- [CẢNH BÁO] A2 câu 31: Đoạn "사과는 빨간색입니다. 바나나는 노란색입니다." chứa hai danh từ 사과, 바나나 trùng đúng với <보기> ("사과입니다. 바나나입니다." = 과일). Người học nhìn <보기> rất dễ chọn ① 과일, và ① cũng bảo vệ được là "nói về trái cây". Đáp án ③ 색 không hoàn toàn duy nhất.
- [CẢNH BÁO] A3 câu 51: giải độc lập khớp đáp án nhưng người giải thấy có phương án thứ hai cũng đúng được. chọn ② 그리고 (bổ sung đặc điểm); ① 하지만 cũng đọc được vì nghĩa không đối lập rõ
- [CẢNH BÁO] A2 câu 56: Phương án ③ "방에 사람이 있어도 불을 꺼야 합니다" không bị đoạn văn bác trực tiếp: đoạn không nói "chỉ tắt khi ra khỏi phòng", và câu 3 ("낮에는 창문 옆에서 책을 읽으면 불이 필요 없습니다") còn gợi ý ban ngày có người trong phòng vẫn có thể tắt đèn. Nhãn nhiễu "trái với câu 2" chưa chắc.
- [CẢNH BÁO] A2 câu 57: Phương án ② (라)-(다)-(가)-(나) đọc vẫn mạch lạc: "서류를 만들어야 했습니다. 그래서 사람들이 밤까지 남아서 도와주었습니다. 그런데 컴퓨터가 고장 나서 다시 해야 했습니다. 덕분에 서류를 다 만들었고". Chỉ có từ "다시" và "덕분에" gợi ý ④, nên ② bảo vệ được ở mức nào đó.
- [CẢNH BÁO] A2 câu 64: Phương án ① "9월 10일에도 물을 쓸 수 있습니다" đúng một phần: thông báo chỉ cắt nước 9 giờ sáng đến 5 giờ chiều, trước 9 giờ và sau 5 giờ ngày 10/9 vẫn dùng được nước.

   Với mỗi mục: đọc câu liên quan và quyết `chấp nhận` (lý do cụ thể, vì sao không cần sửa) hoặc `sửa` (nội dung cần sửa cụ thể). `chấp nhận` chỉ khi bạn thật sự thấy chấp nhận được.
3. Nếu hai mục (1 và 2) cùng nhắc một CẢNH BÁO thì một quyết định của bạn là đủ.

### Quy tắc hiệu chỉnh (người dùng chốt 2026-12-02, sau khi bộ evals chạy không hội tụ ở đề thử đầu tiên)

1. **Mục cứng và mục mềm.** Mục **cứng** (quyết `sửa` được): đáp án sai hoặc không duy nhất (A2, A3, A10), ngữ pháp hoặc chính tả sai rõ (A5), vượt trình độ (B1, B2, B5), định kiến, nội dung cấm, thông tin cá nhân (F), lộ đáp án qua câu khác (D7), hình mơ hồ (H2, H4), sai dữ kiện (A8). Mục **mềm** (quyết `sửa` chỉ được ghi nhận, không chặn; ghi nội dung nên sửa ở trường `sua`): văn phong chưa mượt (A7, E1), xưng hô nhẹ (A6), tình huống ít gặp (A9), nhãn mức khó lệch với mức thực (D3), chất lượng nhiễu (D5), ý nghĩa nhãn nhiễu (A4), trùng khuôn (J4), lộ nhẹ khi chỉ nhìn đề in (G9). Ngoại lệ: tiếng Hàn **sai hoặc dạy cách nói sai rõ ràng** thì vẫn là CHẶN A5.
2. **Trần từ vựng.** Đề TOPIK I (PBT) bị giới hạn trần từ vựng (cấp 1–2 (A1–A2)) nên có chỗ không "đẹp" như văn bản tự nhiên. Chỉ nêu khi câu dạy người học nói sai hoặc dễ hiểu sai; **không** nêu chỉ vì từ nghe đơn giản hoặc có từ tự nhiên hơn nằm ngoài trần.
3. **Script đã lo hình thức dòng "Nhiễu:"** (số chiến lược, nhãn đúng phương án, thiếu nhãn): không đếm lại. Bạn chỉ xét nhiễu về **nghĩa** (có sai xác định được không, có phương án thứ hai bảo vệ được không).
4. **Mức khó.** Mức khó của khung là nhãn ngẫu nhiên. Độ dài là đòn bẩy của cả văn bản dùng chung, không của từng câu. Nhóm chỉ có một câu hỏi và một đòn bẩy (từ khóa trực tiếp hay không) thì lệch nhãn chỉ là GHI CHÚ. **Đừng** đề nghị làm câu khó hơn nếu việc đó có nguy cơ tạo hai đáp án.
5. **Lượt sửa.** Câu đã được sửa sau lượt trước: tập trung xem chỗ sửa có tạo lỗi **cứng** mới không; không nêu lại góp ý mềm đã nêu, không bàn lại mức khó hay văn phong của đoạn không đổi.

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0030/vong1/luot/c.json`:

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
