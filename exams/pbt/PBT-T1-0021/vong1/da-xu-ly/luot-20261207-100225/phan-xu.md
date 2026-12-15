Bạn là **người phân xử**, đóng vai giáo viên tiếng Hàn bản ngữ đã dạy nhiều năm cho người Việt ở trình độ cấp 1–2 (A1–A2), quen biên soạn đề TOPIK I (PBT). Hai người duyệt đã làm xong đợt 1; bạn xét các điểm còn chưa chốt. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0021`.

### Việc cần làm

1. **Bất đồng giữa hai người duyệt** (file: không có; "không có" nghĩa là bỏ qua mục này). Mỗi mục là hoặc (a) `quyet_dinh`: hai người chọn khác nhau về một CẢNH BÁO (xem `A` và `B` trong mục), hoặc (b) `loi`: một người nêu lỗi mà người kia không nêu. Đọc câu liên quan trong `exams/pbt/PBT-T1-0021/de-nhap.md` (cả đoạn dùng chung của nhóm), tự đánh giá độc lập.
2. **CẢNH BÁO còn mở chưa có quyết định:**

- [CẢNH BÁO] A2 câu 6: Lời đọc "어젯밤에 위층에서 소리가 너무 커서 잠을 못 잤어요." không nói rõ người nghe là người ở tầng trên. Phương án ② "푹 쉬세요." là lời an ủi hoàn toàn tự nhiên nếu người nghe chỉ là bạn hoặc đồng nghiệp, nên có thể bảo vệ được như đáp án thứ hai. Đáp án ① chỉ đúng khi người nghe là người gây ồn.
- [CẢNH BÁO] A2 câu 11: Hội thoại về ngày vứt rác: "쓰레기는 화요일에 버려요. / 병은 따로 모아서 목요일에 버리세요." Hai ngày được nhắc rõ, nên ② "요일" có thể bảo vệ như chủ đề (lịch vứt rác theo thứ). Đáp án ① "쓰레기" chỉ hơn ở chỗ đây là đối tượng của hành động. Nhãn "B4" của chính nhiễu cũng thừa nhận ② bám vào chi tiết có trong lời đọc.
- [CẢNH BÁO] A3 câu 11: giải lần 1 chọn 2, lần 2 chọn 1 (khớp khai báo 1): đề có thể mơ hồ.
- [CẢNH BÁO] A2 câu 19: Phương án ① "여자가 등산 모임에 갑니다." Người nữ nói "저도 가고 싶어요", người nam đáp "돈은 필요 없어요. 점심만 가지고 오세요." Câu đáp này như lời mời, nên có thể hiểu là người nữ sẽ đi. Nhãn "C1 đảo chủ thể" khiến ① không còn rõ là sai.
- [CẢNH BÁO] D7 câu 25: Phương án đúng của câu 25 ④ "물을 쓸 수 없는 시간을 안내하려고" gần như trùng nội dung với phương án đúng của câu 26 ① "수요일 오후에는 건물 안에서 물을 쓸 수 없습니다." Chỉ nhìn đề in, đọc hai câu cùng nhau là đoán được cả hai đáp án.
- [CẢNH BÁO] A2 câu 53: Chỗ trống "벽에 공을 ( ㉠ ) 소리 내어 수를 셌습니다". Câu "매일 아침 ... 공을 치면 소리 내어 수를 셌습니다" dùng -(으)면 theo nghĩa thói quen "mỗi khi đánh bóng thì đếm", nghĩa này chấp nhận được trong tiếng Hàn. Nên ① "치면" có thể bảo vệ như đáp án thứ hai, không chỉ là sai thì (nhãn F2).
- [CẢNH BÁO] A3 câu 65: giải độc lập khớp đáp án nhưng người giải thấy có phương án thứ hai cũng đúng được. phương án 2 (쓰면) cũng ghép được về ngữ pháp, nhưng '쓰니까 조심해야' hợp hơn

   Với mỗi mục: đọc câu liên quan và quyết `chấp nhận` (lý do cụ thể, vì sao không cần sửa) hoặc `sửa` (nội dung cần sửa cụ thể). `chấp nhận` chỉ khi bạn thật sự thấy chấp nhận được.
3. Nếu hai mục (1 và 2) cùng nhắc một CẢNH BÁO thì một quyết định của bạn là đủ.

### Quy tắc hiệu chỉnh (người dùng chốt 2026-12-02, sau khi bộ evals chạy không hội tụ ở đề thử đầu tiên)

1. **Mục cứng và mục mềm.** Mục **cứng** (quyết `sửa` được): đáp án sai hoặc không duy nhất (A2, A3, A10), ngữ pháp hoặc chính tả sai rõ (A5), vượt trình độ (B1, B2, B5), định kiến, nội dung cấm, thông tin cá nhân (F), lộ đáp án qua câu khác (D7), hình mơ hồ (H2, H4), sai dữ kiện (A8). Mục **mềm** (quyết `sửa` chỉ được ghi nhận, không chặn; ghi nội dung nên sửa ở trường `sua`): văn phong chưa mượt (A7, E1), xưng hô nhẹ (A6), tình huống ít gặp (A9), nhãn mức khó lệch với mức thực (D3), chất lượng nhiễu (D5), ý nghĩa nhãn nhiễu (A4), trùng khuôn (J4), lộ nhẹ khi chỉ nhìn đề in (G9). Ngoại lệ: tiếng Hàn **sai hoặc dạy cách nói sai rõ ràng** thì vẫn là CHẶN A5.
2. **Trần từ vựng.** Đề TOPIK I (PBT) bị giới hạn trần từ vựng (cấp 1–2 (A1–A2)) nên có chỗ không "đẹp" như văn bản tự nhiên. Chỉ nêu khi câu dạy người học nói sai hoặc dễ hiểu sai; **không** nêu chỉ vì từ nghe đơn giản hoặc có từ tự nhiên hơn nằm ngoài trần.
3. **Script đã lo hình thức dòng "Nhiễu:"** (số chiến lược, nhãn đúng phương án, thiếu nhãn): không đếm lại. Bạn chỉ xét nhiễu về **nghĩa** (có sai xác định được không, có phương án thứ hai bảo vệ được không).
4. **Mức khó.** Mức khó của khung là nhãn ngẫu nhiên. Độ dài là đòn bẩy của cả văn bản dùng chung, không của từng câu. Nhóm chỉ có một câu hỏi và một đòn bẩy (từ khóa trực tiếp hay không) thì lệch nhãn chỉ là GHI CHÚ. **Đừng** đề nghị làm câu khó hơn nếu việc đó có nguy cơ tạo hai đáp án.
5. **Lượt sửa.** Câu đã được sửa sau lượt trước: tập trung xem chỗ sửa có tạo lỗi **cứng** mới không; không nêu lại góp ý mềm đã nêu, không bàn lại mức khó hay văn phong của đoạn không đổi.

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0021/vong1/luot/c.json`:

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
