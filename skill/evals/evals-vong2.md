# Evals vòng 2: kiểm bài hoàn chỉnh, một lượt duy nhất

Trạng thái: **phần máy đã có script `skill/scripts/b9_check_media.py` (M1, M2, M3, M4 ASR, M6, M8, M9, M10; chạy trên PBT-T1-0001 ngày 2026-12-02, báo cáo `bao-cao-vong2.md`).** Các mục cần người hoặc hệ thống ngoài (M5, M7, U1 đến U3) chưa làm. Vòng 1 (`evals-vong1.md`) chỉ kiểm bản nháp văn bản. Vòng 2 chạy **một lần**, sau khi mọi thứ đã tạo xong: audio, ảnh, PDF và bài học cùng bộ thẻ trên Miwiz (bước 7 đến 10). Không tách trước/sau upload.

Vai trò và cách chạy dùng lại khung của vòng 1 (`skill/evals/vai/`): máy kiểm trước, các vai mô hình hoặc người chạy cùng một đợt, một báo cáo duy nhất, lỗi quay lại bước tương ứng (nội dung về bước 4, media về bước 7, ghép về bước 8). Chỉ tạo lại media của câu bị sửa.

## Mục kiểm (một lượt)

| Mã | Kiểm gì | Ai |
|---|---|---|
| M1 | Đủ tệp audio (31 hoặc 51), đúng tên, MP3 44,1 kHz stereo 128 kbps (media-standard 1.8) | script (ffprobe) |
| M2 | Thời lượng từng tệp và tổng so với ước lượng G6 của vòng 1; chênh quá 2 phút so với thời gian làm bài thì CẢNH BÁO; dùng số đo thật hiệu chỉnh hằng số G6 | script |
| M3 | Âm lượng trung bình và đỉnh trong khoảng media-standard 1.8; không cắt cụt hoặc im lặng bất thường | script |
| M4 | Nội dung đọc khớp kịch bản: phiên âm lại bằng ASR (faster-whisper) so với `[VOICE]`; số, giờ, giá đọc đúng | script + mô hình |
| M5 | Từ khó phát âm, đồng âm; chuông và nhạc đúng vị trí | người nghe |
| M6 | Ảnh đúng kích thước, tỷ lệ, đuôi PNG; ảnh AI vẽ không có chữ ngoài lớp chữ | script |
| M7 | Ảnh loại A: đúng một tranh khớp lời đọc, chi tiết cần đo vẽ đúng (AI hay vẽ sai chi tiết) | mô hình thị giác + người xem |
| M8 | Ảnh có chữ (loại B, C, D): lớp chữ khớp từng ký tự với bản nháp, đọc rõ ở 300 ppi | OCR + người xem |
| M9 | PDF đề: đủ câu, đánh số, đúng mẫu, ảnh không vỡ; đáp án, script Nghe, barem khớp bản nháp đã duyệt | script + người xem |
| U1 | Trên Miwiz: bài học (tiêu đề, chế độ hiển thị, trang PDF, tài liệu đính kèm tải về đúng dung lượng, đủ hai bộ thẻ) và từng thẻ (câu hỏi, đáp án, loại thẻ, audio tải về đúng dung lượng, ảnh hiển thị và đúng nội dung hình, đúng thứ tự) | **tự động**: `exam-u1-lesson.spec.ts` và `deck-exam-verify.spec.ts` ghi `vong2/u1-*.json`, `b9_check_media.py` gộp vào báo cáo |
| U2 | Bài học và bộ thẻ khớp đề (từ vựng, ngữ pháp rút từ đúng câu) | người xem |
| U3 | Dữ liệu làm bài thật (độ khó thực, độ phân biệt, nhiễu bị chọn bất thường): thay các ước lượng D3, D4, D9 của vòng 1; chỉ có khi đủ lượt làm, báo cáo sau, không chặn | thống kê |

## Điều kiện bắt đầu viết script

1. Bước 7 (tạo audio, ảnh) có công cụ chạy được (hiện chưa có script audio; ảnh dùng skill `nano-banana`).
2. Biết có công cụ nào đọc được dữ liệu Miwiz hay không (hiện chưa xác định).
