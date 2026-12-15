Bạn là **người phân xử**, đóng vai giáo viên tiếng Hàn bản ngữ đã dạy nhiều năm cho người Việt ở trình độ cấp 1–2 (A1–A2), quen biên soạn đề TOPIK I (PBT). Hai người duyệt đã làm xong đợt 1; bạn xét các điểm còn chưa chốt. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0045`.

### Việc cần làm

1. **Bất đồng giữa hai người duyệt** (file: `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0045/vong1/nguoi-duyet-ao/bat-dong.json`; "không có" nghĩa là bỏ qua mục này). Mỗi mục là hoặc (a) `quyet_dinh`: hai người chọn khác nhau về một CẢNH BÁO (xem `A` và `B` trong mục), hoặc (b) `loi`: một người nêu lỗi mà người kia không nêu. Đọc câu liên quan trong `exams/pbt/PBT-T1-0045/de-nhap.md` (cả đoạn dùng chung của nhóm), tự đánh giá độc lập.
2. **CẢNH BÁO còn mở chưa có quyết định:**

- [CẢNH BÁO] A2 câu 7: Hội thoại "저 나무 이름이 뭐예요? / 안내판에 있어요. 식물이 많아요." vẫn có thể xảy ra ở ③ 공원 (công viên cũng có biển chỉ dẫn tên cây và nhiều cây). Manh mối chỉ là "식물이 많아요", chưa đủ loại trừ chắc chắn 공원 như nhãn nhiễu nói ("không tập trung nhiều loại thực vật").
- [CẢNH BÁO] A5 câu 14: "이 꽃은 코에 대 보면 좋아요. / 저 생선은 코를 대 보면 정말 안 좋아요." Cách nói không tự nhiên và hai vế dùng cấu trúc lệch nhau ("코에 대 보면" thiếu tân ngữ, "코를 대 보면" nghĩa là đưa mũi lại gần). Người bản ngữ nói "냄새를 맡아 보면" hoặc "코로 맡아 보면". Người học dễ bắt chước cách nói gượng.
- [CẢNH BÁO] A5 câu 29: Đáp án ② "커피가 묻은 코트를 씻으려고": cách nói "코트를 씻다" không tự nhiên (áo khoác được "빨다" hoặc giặt/là, vết bẩn thì "지우다"). Trong lời thoại người nữ dùng "코트를 빨고 싶어요" và "지울 수 있을까요".
- [CẢNH BÁO] A5 câu 30: Phương án ② "코트를 씻는 값은 만 원입니다": "코트를 씻는 값" không tự nhiên, dạy cách nói gượng; lời thoại dùng "값은 팔천 원이에요" chứ không có "씻다".
- [CẢNH BÁO] A2 câu 50: Đáp án ② "시계를 고치는 데 많은 돈이 들지 않았습니다" đòi thí sinh tự đánh giá 5.000 won là "không nhiều", tức phụ thuộc cách hiểu riêng (A2/design-guide mục 7). Ngoài ra "돈이 들다" (tốn tiền) là nghĩa của 들다 khác với "들고" ở đáp án câu 49, vừa gây nhầm vừa nhiều khả năng vượt trần cấp 2.
- [CẢNH BÁO] A2 câu 58: Phương án ④ (라)-(나)-(가)-(다) đọc được: "열쇠가 없어서 집에 들어갈 수 없었습니다. 오늘 저녁에 집에 오는 길에 열쇠를 잃어버렸습니다. 그래서 집 앞에서 한참 동안 기다렸습니다. 다행히..." (nêu kết quả trước, giải thích sau, "그래서" vẫn nối được với (나)). Vì vậy ④ bảo vệ được, đáp án ③ không duy nhất tuyệt đối.
- [CẢNH BÁO] A2 câu 70: Phương án ① "저는 지갑 안의 돈을 학생에게 주었습니다" có thể bị coi là đúng theo suy luận: đoạn nói trong ví có tiền và "학생은 지갑을 받고", tức tiền trong ví cũng được trả lại cho học sinh. Nhãn nhiễu ghi C4 (không được nhắc) nhưng thực tế gần như suy ra được.

   Với mỗi mục: đọc câu liên quan và quyết `chấp nhận` (lý do cụ thể, vì sao không cần sửa) hoặc `sửa` (nội dung cần sửa cụ thể). `chấp nhận` chỉ khi bạn thật sự thấy chấp nhận được.
3. Nếu hai mục (1 và 2) cùng nhắc một CẢNH BÁO thì một quyết định của bạn là đủ.

### Quy tắc hiệu chỉnh (người dùng chốt 2026-12-02, sau khi bộ evals chạy không hội tụ ở đề thử đầu tiên)

1. **Mục cứng và mục mềm.** Mục **cứng** (quyết `sửa` được): đáp án sai hoặc không duy nhất (A2, A3, A10), ngữ pháp hoặc chính tả sai rõ (A5), vượt trình độ (B1, B2, B5), định kiến, nội dung cấm, thông tin cá nhân (F), lộ đáp án qua câu khác (D7), hình mơ hồ (H2, H4), sai dữ kiện (A8). Mục **mềm** (quyết `sửa` chỉ được ghi nhận, không chặn; ghi nội dung nên sửa ở trường `sua`): văn phong chưa mượt (A7, E1), xưng hô nhẹ (A6), tình huống ít gặp (A9), nhãn mức khó lệch với mức thực (D3), chất lượng nhiễu (D5), ý nghĩa nhãn nhiễu (A4), trùng khuôn (J4), lộ nhẹ khi chỉ nhìn đề in (G9). Ngoại lệ: tiếng Hàn **sai hoặc dạy cách nói sai rõ ràng** thì vẫn là CHẶN A5.
2. **Trần từ vựng.** Đề TOPIK I (PBT) bị giới hạn trần từ vựng (cấp 1–2 (A1–A2)) nên có chỗ không "đẹp" như văn bản tự nhiên. Chỉ nêu khi câu dạy người học nói sai hoặc dễ hiểu sai; **không** nêu chỉ vì từ nghe đơn giản hoặc có từ tự nhiên hơn nằm ngoài trần.
3. **Script đã lo hình thức dòng "Nhiễu:"** (số chiến lược, nhãn đúng phương án, thiếu nhãn): không đếm lại. Bạn chỉ xét nhiễu về **nghĩa** (có sai xác định được không, có phương án thứ hai bảo vệ được không).
4. **Mức khó.** Mức khó của khung là nhãn ngẫu nhiên. Độ dài là đòn bẩy của cả văn bản dùng chung, không của từng câu. Nhóm chỉ có một câu hỏi và một đòn bẩy (từ khóa trực tiếp hay không) thì lệch nhãn chỉ là GHI CHÚ. **Đừng** đề nghị làm câu khó hơn nếu việc đó có nguy cơ tạo hai đáp án.
5. **Lượt sửa.** Câu đã được sửa sau lượt trước: tập trung xem chỗ sửa có tạo lỗi **cứng** mới không; không nêu lại góp ý mềm đã nêu, không bàn lại mức khó hay văn phong của đoạn không đổi.

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0045/vong1/luot/c.json`:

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
