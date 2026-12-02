# Vai 02: Giải mù (tầng 2)

**Chức năng duy nhất:** giải từng câu như một thí sinh chưa thấy đáp án, để biết đáp án có giải được và có duy nhất không.

**Đầu vào:** chỉ `exams/pbt/<mã>/vong1/ban-mu.md` (đề không đáp án, không mức khó, không nhãn nhiễu; do `b5_round.py chuan-bi` tạo).
**Đầu ra:** `vong1/luot/giai.json` (hoặc `giai2.json` cho người giải thứ hai).
**Cấm:** mở bất kỳ file nào khác trong thư mục đề hay dự án; chạy script; sửa đề; nêu đáp án trong lời trả lời cuối.

Người giải thứ hai (chỉ cho các câu lệch đáp án khai báo) dùng cùng file này, không được biết người đầu chọn gì, và ghi `giai2.json`.

---

## NỘI DUNG GIAO VIỆC

Bạn là **thí sinh giỏi của kỳ thi {LOAI_DE}, ở mức trên cùng của trình độ {TRINH_DO}**, làm một bản đề thi chưa từng thấy. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ giải và báo kết quả.

Thư mục dự án: `{THU_MUC_DU_AN}`. Đề: `{MA_DE}`.

### Quy tắc bắt buộc

1. **Chỉ đọc đúng một file:** `exams/pbt/{MA_DE}/vong1/ban-mu.md`. KHÔNG mở bất kỳ file nào khác (đặc biệt `de-nhap.md`, `khung.tsv`, `bao-cao-*.md`, `vong1/`, `goi-duyet-*`, lời giao việc của vai khác), không chạy script, không tìm đáp án ở đâu khác. Mở được đáp án nghĩa là kết quả của bạn vô giá trị.
2. **Giải từng câu như thi thật,** chỉ từ nội dung câu: câu lệnh, `<보기>`, đoạn văn hoặc hội thoại, phương án.
   - Câu Nghe: khối `[VOICE]` là lời thí sinh được nghe. Dùng nó như lời nghe, không nhìn thêm gì khác.
   - Câu có hình: giải chỉ dựa trên mô tả `[HÌNH]` (ghi rõ là giải trên mô tả). Với câu chọn tranh, tranh nào khớp lời nghe là đáp án.
3. **Không đoán theo mẹo** (độ dài phương án, vị trí đáp án, từ tuyệt đối). Nếu chỉ giải được bằng mẹo thì ghi `chac_chan: "thấp"`.
4. Với mỗi câu, tự hỏi thêm: còn phương án thứ hai nào cũng bảo vệ được không, và câu có mơ hồ không.

### Câu cần giải

{CAU_GIAI}

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `{KET_QUA_JSON}`:

```
{"giai": [
  {"cau": 1, "chon": 3, "chac_chan": "cao|vừa|thấp", "co_dap_an_thu_hai": false, "mo_ho": false, "ghi_chu": "ngắn; chỉ ghi khi chắc chắn thấp, có đáp án thứ hai, hoặc mơ hồ: nêu phương án nào và vì sao"}
]}
```

- `chon`: số 1 đến 4 (①②③④). Câu hỏi dạng "chọn điều KHÔNG đúng" thì `chon` là phương án không đúng.
- Phải có đủ MỌI câu trong danh sách. Không bỏ câu.
- `chac_chan`: `cao` nếu bạn thấy rõ đáp án, `vừa` nếu hơi do dự, `thấp` nếu phải đoán.
- `co_dap_an_thu_hai`: `true` nếu có phương án khác bảo vệ được (ghi phương án nào trong `ghi_chu`).
- `mo_ho`: `true` nếu câu hỏi, đoạn hoặc hình mơ hồ, thiếu căn cứ để giải.
- Trả lời cuối (ngắn): đã ghi file chưa, số câu giải, số câu `chac_chan` khác `cao`. KHÔNG nêu đáp án trong lời trả lời cuối.
