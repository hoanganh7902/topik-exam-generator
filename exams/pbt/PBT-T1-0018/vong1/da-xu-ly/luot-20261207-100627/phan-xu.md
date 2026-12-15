Bạn là **người phân xử**, đóng vai giáo viên tiếng Hàn bản ngữ đã dạy nhiều năm cho người Việt ở trình độ cấp 1–2 (A1–A2), quen biên soạn đề TOPIK I (PBT). Hai người duyệt đã làm xong đợt 1; bạn xét các điểm còn chưa chốt. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0018`.

### Việc cần làm

1. **Bất đồng giữa hai người duyệt** (file: `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0018/vong1/nguoi-duyet-ao/bat-dong.json`; "không có" nghĩa là bỏ qua mục này). Mỗi mục là hoặc (a) `quyet_dinh`: hai người chọn khác nhau về một CẢNH BÁO (xem `A` và `B` trong mục), hoặc (b) `loi`: một người nêu lỗi mà người kia không nêu. Đọc câu liên quan trong `exams/pbt/PBT-T1-0018/de-nhap.md` (cả đoạn dùng chung của nhóm), tự đánh giá độc lập.
2. **CẢNH BÁO còn mở chưa có quyết định:**

- [CẢNH BÁO] A2 câu 8: Hội thoại "저는 매일 여기에서 운동해요. / 저도요. 기계가 많아서 좋아요.": phương án ① 공원 vẫn bảo vệ được vì công viên ở Hàn có nhiều dụng cụ tập (운동 기구), từ khóa duy nhất là "기계" không loại hẳn được công viên.
- [CẢNH BÁO] A8 câu 34: Logic nội tại: "우산이 없습니다. 제가 친구( ) 우산을 줍니다." Câu đầu nói (người nói) không có ô, câu sau lại đưa ô cho bạn: mâu thuẫn; người học dễ hiểu "우산이 없다" là của người nói. Đáp án 에게 vẫn xác định được.
- [CẢNH BÁO] A2 câu 45: Câu cuối "그래서 따뜻한 차를 만들어 주었습니다." lược chủ ngữ, ngay sau câu có chủ đề "동생은 ...". Phương án ② "동생이 저에게 차를 만들어 주었습니다" có thể bị hiểu là khớp (chủ đề 동생 kéo sang câu sau); đáp án ③ chỉ suy ra bằng logic (em bị đau họng nên mình pha trà).
- [CẢNH BÁO] D7 câu 50: Phương án ② của câu 50 "불을 켜도 길이 무서웠습니다" chứa nguyên từ "무서웠습니다" là đáp án của câu 49, nên người làm bài nhìn câu 50 là suy ra được đáp án câu 49 (D7).
- [CẢNH BÁO] A2 câu 53: Chỗ trống ㉠ giữa "바다가 파랗게 보였습니다. ( ㉠ ) 점심을 먹을 때 갑자기 비가 왔습니다." Phương án ② "그리고" vẫn đặt được (liệt kê/nối tiếp), chỉ "갑자기" gợi đối lập, nên có thể bảo vệ như đáp án thứ hai.
- [CẢNH BÁO] A8 câu 56: Đáp án ② "날씨가 추워지면 해의 빛이 적어집니다" tạo quan hệ nhân quả sai thực tế (lạnh làm ánh nắng ít đi). Đoạn văn chỉ nói song song "날씨가 추워지고 해의 빛이 적어집니다". Đáp án đúng nên là câu không dạy sai kiến thức. Ghi chú thêm (câu 55-56): "잎 안에 있는 노란색과 빨간색이 보이기 시작합니다" hơi đơn giản hóa (màu đỏ phần lớn được tạo ra vào mùa thu).
- [CẢNH BÁO] A5 câu 57: (가) "아버지와 자전거를 배웠습니다": với 배우다 phải dùng người dạy là "께/에게"; "와" nghĩa là học cùng với bố, không khớp (라) "아버지께서 뒤에서 잡아 주셔서" (bố dạy). Dạy người học cách diễn đạt dễ hiểu sai.

   Với mỗi mục: đọc câu liên quan và quyết `chấp nhận` (lý do cụ thể, vì sao không cần sửa) hoặc `sửa` (nội dung cần sửa cụ thể). `chấp nhận` chỉ khi bạn thật sự thấy chấp nhận được.
3. Nếu hai mục (1 và 2) cùng nhắc một CẢNH BÁO thì một quyết định của bạn là đủ.

### Quy tắc hiệu chỉnh (người dùng chốt 2026-12-02, sau khi bộ evals chạy không hội tụ ở đề thử đầu tiên)

1. **Mục cứng và mục mềm.** Mục **cứng** (quyết `sửa` được): đáp án sai hoặc không duy nhất (A2, A3, A10), ngữ pháp hoặc chính tả sai rõ (A5), vượt trình độ (B1, B2, B5), định kiến, nội dung cấm, thông tin cá nhân (F), lộ đáp án qua câu khác (D7), hình mơ hồ (H2, H4), sai dữ kiện (A8). Mục **mềm** (quyết `sửa` chỉ được ghi nhận, không chặn; ghi nội dung nên sửa ở trường `sua`): văn phong chưa mượt (A7, E1), xưng hô nhẹ (A6), tình huống ít gặp (A9), nhãn mức khó lệch với mức thực (D3), chất lượng nhiễu (D5), ý nghĩa nhãn nhiễu (A4), trùng khuôn (J4), lộ nhẹ khi chỉ nhìn đề in (G9). Ngoại lệ: tiếng Hàn **sai hoặc dạy cách nói sai rõ ràng** thì vẫn là CHẶN A5.
2. **Trần từ vựng.** Đề TOPIK I (PBT) bị giới hạn trần từ vựng (cấp 1–2 (A1–A2)) nên có chỗ không "đẹp" như văn bản tự nhiên. Chỉ nêu khi câu dạy người học nói sai hoặc dễ hiểu sai; **không** nêu chỉ vì từ nghe đơn giản hoặc có từ tự nhiên hơn nằm ngoài trần.
3. **Script đã lo hình thức dòng "Nhiễu:"** (số chiến lược, nhãn đúng phương án, thiếu nhãn): không đếm lại. Bạn chỉ xét nhiễu về **nghĩa** (có sai xác định được không, có phương án thứ hai bảo vệ được không).
4. **Mức khó.** Mức khó của khung là nhãn ngẫu nhiên. Độ dài là đòn bẩy của cả văn bản dùng chung, không của từng câu. Nhóm chỉ có một câu hỏi và một đòn bẩy (từ khóa trực tiếp hay không) thì lệch nhãn chỉ là GHI CHÚ. **Đừng** đề nghị làm câu khó hơn nếu việc đó có nguy cơ tạo hai đáp án.
5. **Lượt sửa.** Câu đã được sửa sau lượt trước: tập trung xem chỗ sửa có tạo lỗi **cứng** mới không; không nêu lại góp ý mềm đã nêu, không bàn lại mức khó hay văn phong của đoạn không đổi.

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0018/vong1/luot/c.json`:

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
