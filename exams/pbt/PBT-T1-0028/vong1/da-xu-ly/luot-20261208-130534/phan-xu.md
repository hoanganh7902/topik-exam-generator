Bạn là **người phân xử**, đóng vai giáo viên tiếng Hàn bản ngữ đã dạy nhiều năm cho người Việt ở trình độ cấp 1–2 (A1–A2), quen biên soạn đề TOPIK I (PBT). Hai người duyệt đã làm xong đợt 1; bạn xét các điểm còn chưa chốt. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0028`.

### Việc cần làm

1. **Bất đồng giữa hai người duyệt** (file: `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0028/vong1/nguoi-duyet-ao/bat-dong.json`; "không có" nghĩa là bỏ qua mục này). Mỗi mục là hoặc (a) `quyet_dinh`: hai người chọn khác nhau về một CẢNH BÁO (xem `A` và `B` trong mục), hoặc (b) `loi`: một người nêu lỗi mà người kia không nêu. Đọc câu liên quan trong `exams/pbt/PBT-T1-0028/de-nhap.md` (cả đoạn dùng chung của nhóm), tự đánh giá độc lập.
2. **CẢNH BÁO còn mở chưa có quyết định:**

- [CẢNH BÁO] A2 câu 10: Đáp án ① 박물관, nhưng ④ 가게 cũng bảo vệ được: "여기에서는 사진을 찍으면 안 돼요" và "옛날 그릇은 어디에 있어요?" có thể xảy ra ở một cửa hàng đồ cổ/đồ gốm; "가게" quá chung nên không loại trừ được. Trùng thêm "가게" làm nhiễu ở câu 31.
- [CẢNH BÁO] A5 câu 19: Câu hỏi "민호 씨, 내일까지 숙제를 다 했어요?" dùng "내일까지" (hạn chót tương lai) với thì quá khứ "했어요", nghe gượng và dễ dạy người học cách nói không chuẩn (nghĩa muốn nói là "bài tập phải nộp đến ngày mai").
- [CẢNH BÁO] A5 câu 49: "미용실 아주머니께서 어떻게 해 드릴까요 하고 물으셨습니다": trích dẫn trực tiếp không có dấu ngoặc kép/dấu hỏi và dùng "하고" trần, văn viết thiếu chuẩn; người học dễ bắt chước cách trích dẫn này.
- [CẢNH BÁO] A8 câu 59: Mốc thời gian trong đoạn dùng chung 59–60 tự mâu thuẫn: mở đầu "저는 어제 오후에 ... 도서관에 책을 돌려주러 갔습니다" nhưng sau đó "문 앞의 글을 보니 오늘은 쉬는 날이었습니다". Người viết đi vào hôm qua nên ngày nghỉ là hôm qua, không phải "오늘"; trong khi cuối đoạn lại "내일 아침에 다시 가려고 합니다". Người học dễ hiểu sai mốc thời gian.
- [CẢNH BÁO] A2 câu 60: Phương án ① "저는 도서관에서 책을 빌렸습니다" bảo vệ được là đúng: đoạn văn nói "책을 돌려주러 갔습니다" nên sách đã mượn từ trước, và nếu câu 59 chèn "책을 빌린 지 일주일이 지났기 때문입니다" thì ý "đã mượn sách" càng rõ (đồng thời D7: nội dung câu 59 làm ① gần đúng). Nhãn nhiễu ghi C3 nhưng thực chất chỉ là lệch trọng tâm (trả sách, không phải mượn lần này).
- [CẢNH BÁO] A8 câu 60: Phương án đáp án ② "도서관은 오늘 쉬는 날이었습니다" kế thừa lỗi mốc thời gian của đoạn văn (thư viện đóng cửa vào ngày "어제" nhưng ghi "오늘").

   Với mỗi mục: đọc câu liên quan và quyết `chấp nhận` (lý do cụ thể, vì sao không cần sửa) hoặc `sửa` (nội dung cần sửa cụ thể). `chấp nhận` chỉ khi bạn thật sự thấy chấp nhận được.
3. Nếu hai mục (1 và 2) cùng nhắc một CẢNH BÁO thì một quyết định của bạn là đủ.

### Quy tắc hiệu chỉnh (người dùng chốt 2026-12-02, sau khi bộ evals chạy không hội tụ ở đề thử đầu tiên)

1. **Mục cứng và mục mềm.** Mục **cứng** (quyết `sửa` được): đáp án sai hoặc không duy nhất (A2, A3, A10), ngữ pháp hoặc chính tả sai rõ (A5), vượt trình độ (B1, B2, B5), định kiến, nội dung cấm, thông tin cá nhân (F), lộ đáp án qua câu khác (D7), hình mơ hồ (H2, H4), sai dữ kiện (A8). Mục **mềm** (quyết `sửa` chỉ được ghi nhận, không chặn; ghi nội dung nên sửa ở trường `sua`): văn phong chưa mượt (A7, E1), xưng hô nhẹ (A6), tình huống ít gặp (A9), nhãn mức khó lệch với mức thực (D3), chất lượng nhiễu (D5), ý nghĩa nhãn nhiễu (A4), trùng khuôn (J4), lộ nhẹ khi chỉ nhìn đề in (G9). Ngoại lệ: tiếng Hàn **sai hoặc dạy cách nói sai rõ ràng** thì vẫn là CHẶN A5.
2. **Trần từ vựng.** Đề TOPIK I (PBT) bị giới hạn trần từ vựng (cấp 1–2 (A1–A2)) nên có chỗ không "đẹp" như văn bản tự nhiên. Chỉ nêu khi câu dạy người học nói sai hoặc dễ hiểu sai; **không** nêu chỉ vì từ nghe đơn giản hoặc có từ tự nhiên hơn nằm ngoài trần.
3. **Script đã lo hình thức dòng "Nhiễu:"** (số chiến lược, nhãn đúng phương án, thiếu nhãn): không đếm lại. Bạn chỉ xét nhiễu về **nghĩa** (có sai xác định được không, có phương án thứ hai bảo vệ được không).
4. **Mức khó.** Mức khó của khung là nhãn ngẫu nhiên. Độ dài là đòn bẩy của cả văn bản dùng chung, không của từng câu. Nhóm chỉ có một câu hỏi và một đòn bẩy (từ khóa trực tiếp hay không) thì lệch nhãn chỉ là GHI CHÚ. **Đừng** đề nghị làm câu khó hơn nếu việc đó có nguy cơ tạo hai đáp án.
5. **Lượt sửa.** Câu đã được sửa sau lượt trước: tập trung xem chỗ sửa có tạo lỗi **cứng** mới không; không nêu lại góp ý mềm đã nêu, không bàn lại mức khó hay văn phong của đoạn không đổi.

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0028/vong1/luot/c.json`:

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
