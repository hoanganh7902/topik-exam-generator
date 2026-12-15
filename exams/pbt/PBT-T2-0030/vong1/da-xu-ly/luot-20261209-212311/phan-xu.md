Bạn là **người phân xử**, đóng vai giáo viên tiếng Hàn bản ngữ đã dạy nhiều năm cho người Việt ở trình độ cấp 3–6 (B1–C2), quen biên soạn đề TOPIK II (PBT). Hai người duyệt đã làm xong đợt 1; bạn xét các điểm còn chưa chốt. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T2-0030`.

### Việc cần làm

1. **Bất đồng giữa hai người duyệt** (file: `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T2-0030/vong1/nguoi-duyet-ao/bat-dong.json`; "không có" nghĩa là bỏ qua mục này). Mỗi mục là hoặc (a) `quyet_dinh`: hai người chọn khác nhau về một CẢNH BÁO (xem `A` và `B` trong mục), hoặc (b) `loi`: một người nêu lỗi mà người kia không nêu. Đọc câu liên quan trong `exams/pbt/PBT-T2-0030/de-nhap.md` (cả đoạn dùng chung của nhóm), tự đánh giá độc lập.
2. **CẢNH BÁO còn mở chưa có quyết định:**

- [CẢNH BÁO] D7 câu 30: Các phương án của câu 30 lộ đáp án câu 29: ② "벽은 말리기 전에 종이를 붙인다", ③ "종이는 아래에서 위로 붙인다" đều nói rõ nghề là dán giấy lên tường, trùng đáp án 29 ③ "벽에 종이를 붙이는 사람" (thí sinh nhìn cả hai câu cùng lúc).
- [CẢNH BÁO] A5 câu 43: Kịch bản 43–44: "망원경은 아주 멀리 있어서 어두운 별의 빛을 모아 크게 보여 주는 도구입니다." Chủ ngữ của "멀리 있어서" là 망원경, nên câu nói kính thiên văn ở rất xa, sai nghĩa (ý đúng là ngôi sao ở xa). Người nghe dễ hiểu sai. Câu sau "이렇게 모은 빛을 크게 만들어 보면" cũng hơi gượng.
- [CẢNH BÁO] A3 câu 55: giải độc lập khớp đáp án nhưng người giải thấy có phương án thứ hai cũng đúng được. ④ 채로 (심은 채로) chọn; 'ở trạng thái đã trồng' hơi gượng, ③ 대로 không hợp
- [CẢNH BÁO] A2 câu 69: Sắp xếp (나)-(가)-(라)-(다) (③) so với nhiễu ① (나)-(가)-(다)-(라): sau ví dụ (가) "헌 청바지는 ... 다시 태어난다", câu (다) "게다가 버려지는 천을 다시 쓰니 쓰레기도 줄일 수 있다" rồi (라) "이렇게 만든 물건은 세상에 하나뿐..." vẫn đọc được: (라) vẫn chỉ được vật làm từ (가), và "게다가" có thể cộng thêm vào lợi ích ngầm của (가). Chỉ "쓰레기도" gợi (다) là lợi ích thứ hai nên ③ tốt hơn, nhưng ① chưa bị loại hẳn.
- [CẢNH BÁO] A3 câu 69: giải độc lập khớp đáp án nhưng người giải thấy có phương án thứ hai cũng đúng được. ③ (나-라 sau 가); ① (나)-(가)-(다)-(라) cũng bảo vệ được, vì 라 '이렇게 만든 물건' có thể nối sau 다
- [CẢNH BÁO] D7 câu 91: Đoạn câu 91 gần như lặp lại đáp án mẫu câu 52 ㉠㉡: "플라스틱은 파도와 햇빛에 부서져...", "작은 물고기가 먹이로 착각해 먹고... 먹이사슬을 따라 올라간다" trong khi 52 là "햇빛과 파도... 작은 물고기가 이를 먹이로 착각해... 먹이 사슬을 따라 (큰 물고기와 사람에게까지 전해진다)". Thí sinh làm cả hai phần có thể chép ý từ 91 sang 52; đồng thời là trùng ý trong cùng đề (J4).

   Với mỗi mục: đọc câu liên quan và quyết `chấp nhận` (lý do cụ thể, vì sao không cần sửa) hoặc `sửa` (nội dung cần sửa cụ thể). `chấp nhận` chỉ khi bạn thật sự thấy chấp nhận được.
3. Nếu hai mục (1 và 2) cùng nhắc một CẢNH BÁO thì một quyết định của bạn là đủ.

### Quy tắc hiệu chỉnh (người dùng chốt 2026-12-02, sau khi bộ evals chạy không hội tụ ở đề thử đầu tiên)

1. **Mục cứng và mục mềm.** Mục **cứng** (quyết `sửa` được): đáp án sai hoặc không duy nhất (A2, A3, A10), ngữ pháp hoặc chính tả sai rõ (A5), vượt trình độ (B1, B2, B5), định kiến, nội dung cấm, thông tin cá nhân (F), lộ đáp án qua câu khác (D7), hình mơ hồ (H2, H4), sai dữ kiện (A8). Mục **mềm** (quyết `sửa` chỉ được ghi nhận, không chặn; ghi nội dung nên sửa ở trường `sua`): văn phong chưa mượt (A7, E1), xưng hô nhẹ (A6), tình huống ít gặp (A9), nhãn mức khó lệch với mức thực (D3), chất lượng nhiễu (D5), ý nghĩa nhãn nhiễu (A4), trùng khuôn (J4), lộ nhẹ khi chỉ nhìn đề in (G9). Ngoại lệ: tiếng Hàn **sai hoặc dạy cách nói sai rõ ràng** thì vẫn là CHẶN A5.
2. **Trần từ vựng.** Đề TOPIK II (PBT) bị giới hạn trần từ vựng (cấp 3–6 (B1–C2)) nên có chỗ không "đẹp" như văn bản tự nhiên. Chỉ nêu khi câu dạy người học nói sai hoặc dễ hiểu sai; **không** nêu chỉ vì từ nghe đơn giản hoặc có từ tự nhiên hơn nằm ngoài trần.
3. **Script đã lo hình thức dòng "Nhiễu:"** (số chiến lược, nhãn đúng phương án, thiếu nhãn): không đếm lại. Bạn chỉ xét nhiễu về **nghĩa** (có sai xác định được không, có phương án thứ hai bảo vệ được không).
4. **Mức khó.** Mức khó của khung là nhãn ngẫu nhiên. Độ dài là đòn bẩy của cả văn bản dùng chung, không của từng câu. Nhóm chỉ có một câu hỏi và một đòn bẩy (từ khóa trực tiếp hay không) thì lệch nhãn chỉ là GHI CHÚ. **Đừng** đề nghị làm câu khó hơn nếu việc đó có nguy cơ tạo hai đáp án.
5. **Lượt sửa.** Câu đã được sửa sau lượt trước: tập trung xem chỗ sửa có tạo lỗi **cứng** mới không; không nêu lại góp ý mềm đã nêu, không bàn lại mức khó hay văn phong của đoạn không đổi.

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T2-0030/vong1/luot/c.json`:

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
