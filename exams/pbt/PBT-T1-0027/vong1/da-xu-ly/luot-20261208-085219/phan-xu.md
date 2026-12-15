Bạn là **người phân xử**, đóng vai giáo viên tiếng Hàn bản ngữ đã dạy nhiều năm cho người Việt ở trình độ cấp 1–2 (A1–A2), quen biên soạn đề TOPIK I (PBT). Hai người duyệt đã làm xong đợt 1; bạn xét các điểm còn chưa chốt. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0027`.

### Việc cần làm

1. **Bất đồng giữa hai người duyệt** (file: `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0027/vong1/nguoi-duyet-ao/bat-dong.json`; "không có" nghĩa là bỏ qua mục này). Mỗi mục là hoặc (a) `quyet_dinh`: hai người chọn khác nhau về một CẢNH BÁO (xem `A` và `B` trong mục), hoặc (b) `loi`: một người nêu lỗi mà người kia không nêu. Đọc câu liên quan trong `exams/pbt/PBT-T1-0027/de-nhap.md` (cả đoạn dùng chung của nhóm), tự đánh giá độc lập.
2. **CẢNH BÁO còn mở chưa có quyết định:**

- [CẢNH BÁO] A2 câu 8: Lời thoại "바퀴에 바람이 없어요. / 여기에 놓으세요. 금방 넣어 드릴게요." không nêu "자전거". "바퀴에 바람 넣다" cũng là việc quen thuộc ở ② 주유소 (bơm lốp xe hơi); chỉ "놓으세요" (đặt vật xuống) gợi xe đạp, khá mong manh nên ② có thể bảo vệ được.
- [CẢNH BÁO] A3 câu 8: giải độc lập khớp đáp án nhưng người giải thấy có phương án thứ hai cũng đúng được. Chọn 4 (tiệm xe đạp, bơm hơi bánh xe). Phương án 2 (trạm xăng) cũng bảo vệ được vì ở đó cũng bơm hơi lốp.
- [CẢNH BÁO] H2 câu 15: Lời nam cuối là câu hỏi "카드도 같이 넣어 드릴까요?" (thiệp chưa được bỏ vào). Tranh ④ (bó hoa đã gói giấy trắng đặt trên quầy, không có thiệp, khách đưa tiền) lại khớp đúng thời điểm của câu hỏi (hoa đã gói, chưa có thiệp); đáp án ① mô tả hành động đang cài thiệp, tức là sau khi khách đồng ý. Hai tranh ①/④ cùng bảo vệ được tùy cách hiểu thời điểm.
- [CẢNH BÁO] A2 câu 36: "주말에 동물원( ) 갔습니다." Đáp án ③ 에 đúng chuẩn, nhưng phương án ① 을 ("동물원을 갔습니다") là cách nói rất phổ biến của người bản ngữ với 가다, nên có thể bị coi là hai đáp án đúng.
- [CẢNH BÁO] A2 câu 57: Thứ tự ① (나)-(가)-(라)-(다) bảo vệ được: (나) quyết định dọn tủ, (가) "그래서" tặng quần áo không mặc, (라) "하지만 옷이 너무 많아서 힘들었습니다", (다) "이제 ...깨끗해서". Không có chỉ dẫn bắt buộc (가) phải đứng sau (라); (다) đứng sau (라) vẫn đọc trôi nếu hiểu "이제" là kết quả chung.
- [CẢNH BÁO] A8 câu 58: Logic thời gian mâu thuẫn: (나) "다음 주 토요일이 동생의 생일입니다" (sinh nhật ở tương lai) nhưng (가) "장갑을 샀습니다" và (라) "장갑을 주니까 동생이 기뻐했습니다" kể quà đã tặng, em đã vui (quá khứ).
- [CẢNH BÁO] A10 câu 61: Căn cứ chọn ① "사과 하나를 더 주셨습니다" yếu: sau chỗ trống chỉ có "저는 그 사과가 정말 맛있어서 두 개를 더 먹었습니다". Nhiễu ② (nói giá đắt hơn) không bị câu sau loại trừ rõ vì quả táo vẫn có thể ngon; nhận xét "더 먹었습니다" chỉ gợi ý gián tiếp việc được cho thêm.

   Với mỗi mục: đọc câu liên quan và quyết `chấp nhận` (lý do cụ thể, vì sao không cần sửa) hoặc `sửa` (nội dung cần sửa cụ thể). `chấp nhận` chỉ khi bạn thật sự thấy chấp nhận được.
3. Nếu hai mục (1 và 2) cùng nhắc một CẢNH BÁO thì một quyết định của bạn là đủ.

### Quy tắc hiệu chỉnh (người dùng chốt 2026-12-02, sau khi bộ evals chạy không hội tụ ở đề thử đầu tiên)

1. **Mục cứng và mục mềm.** Mục **cứng** (quyết `sửa` được): đáp án sai hoặc không duy nhất (A2, A3, A10), ngữ pháp hoặc chính tả sai rõ (A5), vượt trình độ (B1, B2, B5), định kiến, nội dung cấm, thông tin cá nhân (F), lộ đáp án qua câu khác (D7), hình mơ hồ (H2, H4), sai dữ kiện (A8). Mục **mềm** (quyết `sửa` chỉ được ghi nhận, không chặn; ghi nội dung nên sửa ở trường `sua`): văn phong chưa mượt (A7, E1), xưng hô nhẹ (A6), tình huống ít gặp (A9), nhãn mức khó lệch với mức thực (D3), chất lượng nhiễu (D5), ý nghĩa nhãn nhiễu (A4), trùng khuôn (J4), lộ nhẹ khi chỉ nhìn đề in (G9). Ngoại lệ: tiếng Hàn **sai hoặc dạy cách nói sai rõ ràng** thì vẫn là CHẶN A5.
2. **Trần từ vựng.** Đề TOPIK I (PBT) bị giới hạn trần từ vựng (cấp 1–2 (A1–A2)) nên có chỗ không "đẹp" như văn bản tự nhiên. Chỉ nêu khi câu dạy người học nói sai hoặc dễ hiểu sai; **không** nêu chỉ vì từ nghe đơn giản hoặc có từ tự nhiên hơn nằm ngoài trần.
3. **Script đã lo hình thức dòng "Nhiễu:"** (số chiến lược, nhãn đúng phương án, thiếu nhãn): không đếm lại. Bạn chỉ xét nhiễu về **nghĩa** (có sai xác định được không, có phương án thứ hai bảo vệ được không).
4. **Mức khó.** Mức khó của khung là nhãn ngẫu nhiên. Độ dài là đòn bẩy của cả văn bản dùng chung, không của từng câu. Nhóm chỉ có một câu hỏi và một đòn bẩy (từ khóa trực tiếp hay không) thì lệch nhãn chỉ là GHI CHÚ. **Đừng** đề nghị làm câu khó hơn nếu việc đó có nguy cơ tạo hai đáp án.
5. **Lượt sửa.** Câu đã được sửa sau lượt trước: tập trung xem chỗ sửa có tạo lỗi **cứng** mới không; không nêu lại góp ý mềm đã nêu, không bàn lại mức khó hay văn phong của đoạn không đổi.

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0027/vong1/luot/c.json`:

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
