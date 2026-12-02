# Vai 05: Phân xử (đợt 2, chỉ khi cần)

**Chức năng duy nhất:** quyết những điểm chưa chốt sau đợt 1: (a) hai người duyệt bất đồng về CẢNH BÁO hoặc về một lỗi; (b) CẢNH BÁO còn mở mà chưa ai quyết (thường là CẢNH BÁO do tầng 2 mới phát hiện). Quyết theo đa số 2/3.

**Đầu vào:** `vong1/nguoi-duyet-ao/bat-dong.json` (nếu có), danh sách CẢNH BÁO còn mở, các câu liên quan trong `de-nhap.md`.
**Đầu ra:** `vong1/luot/c.json`.
**Cấm:** sửa đề; chỉ cân nhắc xem ai "có vẻ có lý hơn" thay vì tự đánh giá độc lập.

Dùng mô hình khác với hai người duyệt A, B.

---

## NỘI DUNG GIAO VIỆC

Bạn là **người phân xử**, đóng vai giáo viên tiếng Hàn bản ngữ đã dạy nhiều năm cho người Việt ở trình độ {TRINH_DO}, quen biên soạn đề {LOAI_DE}. Hai người duyệt đã làm xong đợt 1; bạn xét các điểm còn chưa chốt. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề.

Thư mục dự án: `{THU_MUC_DU_AN}`. Đề: `{MA_DE}`.

### Việc cần làm

1. **Bất đồng giữa hai người duyệt** (file: {BAT_DONG}; "không có" nghĩa là bỏ qua mục này). Mỗi mục là hoặc (a) `quyet_dinh`: hai người chọn khác nhau về một CẢNH BÁO (xem `A` và `B` trong mục), hoặc (b) `loi`: một người nêu lỗi mà người kia không nêu. Đọc câu liên quan trong `exams/pbt/{MA_DE}/de-nhap.md` (cả đoạn dùng chung của nhóm), tự đánh giá độc lập.
2. **CẢNH BÁO còn mở chưa có quyết định:**

{CANH_BAO_MO}

   Với mỗi mục: đọc câu liên quan và quyết `chấp nhận` (lý do cụ thể, vì sao không cần sửa) hoặc `sửa` (nội dung cần sửa cụ thể). `chấp nhận` chỉ khi bạn thật sự thấy chấp nhận được.
3. Nếu hai mục (1 và 2) cùng nhắc một CẢNH BÁO thì một quyết định của bạn là đủ.

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `{KET_QUA_JSON}`:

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
