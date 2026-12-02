Bạn là **người phân xử**, đóng vai giáo viên tiếng Hàn bản ngữ đã dạy nhiều năm cho người Việt ở trình độ cấp 1–2 (A1–A2), quen biên soạn đề TOPIK I (PBT). Hai người duyệt đã làm xong đợt 1; bạn xét các điểm còn chưa chốt. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0001`.

### Việc cần làm

1. **Bất đồng giữa hai người duyệt** (file: `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0001/vong1/nguoi-duyet-ao/bat-dong.json`; "không có" nghĩa là bỏ qua mục này). Mỗi mục là hoặc (a) `quyet_dinh`: hai người chọn khác nhau về một CẢNH BÁO (xem `A` và `B` trong mục), hoặc (b) `loi`: một người nêu lỗi mà người kia không nêu. Đọc câu liên quan trong `exams/pbt/PBT-T1-0001/de-nhap.md` (cả đoạn dùng chung của nhóm), tự đánh giá độc lập.
2. **CẢNH BÁO còn mở chưa có quyết định:**

- [CẢNH BÁO] D5 câu 4: Nhiễu ① '집에서 음악을 들었어요.' và đáp án ② '집에서 음악을 들어요.' chỉ khác một vĩ tố thì (-었-). Hai phương án gần như trùng nhau trên đề in là dấu hiệu mẹo làm bài: người làm theo mẹo khoanh vùng vào ①/② và chọn thì hiện tại mà không cần nghe câu hỏi (cũng chạm G9, C2). Đáp án vẫn duy nhất vì câu hỏi có '보통', nhưng mức khó 'khó' đến từ mẹo hình thức chứ không phải từ việc hiểu câu hỏi.
- [CẢNH BÁO] A4 câu 54: Dòng Nhiễu ghi ② '저는 주말마다 먼 산에 혼자 가서 꽃 사진을 찍습니다.' là C3 (trái với nội dung). Thực ra phương án này đổi địa điểm (đoạn văn là '가까운 공원', phương án là '먼 산'), tức C5, và thêm '혼자' là chi tiết đoạn văn không nhắc tới (C4). Nhãn không khớp định nghĩa họ C ở chung.md mục 4.
- [CẢNH BÁO] D5 câu 54: Câu được khai báo là 'khó' nhưng các nhiễu loại được quá dễ: ③ '저는 컴퓨터로 공원의 꽃과 나무 사진을 찍어서 모읍니다.' vô lý lộ liễu (không ai chụp ảnh bằng máy tính), còn ① ('직접 사서') và ② ('먼 산') đều trái thẳng với một chi tiết nói rõ trong đoạn. Không nhiễu nào cùng từ khóa với đáp án mà chỉ khác chủ thể hoặc điều kiện, nên độ khó thực có lẽ chỉ ở mức vừa (chạm D3).

   Với mỗi mục: đọc câu liên quan và quyết `chấp nhận` (lý do cụ thể, vì sao không cần sửa) hoặc `sửa` (nội dung cần sửa cụ thể). `chấp nhận` chỉ khi bạn thật sự thấy chấp nhận được.
3. Nếu hai mục (1 và 2) cùng nhắc một CẢNH BÁO thì một quyết định của bạn là đủ.

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0001/vong1/luot/c.json`:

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
