# Báo cáo evals vòng 2 (phần máy): PBT-T1-0002

Ngày: 2026-12-03

## Kết luận: ĐẠT phần máy | CHẶN 0 | CẢNH BÁO 1 | ghi chú 7

Phần máy chỉ kiểm các điều đo được. Các mục ở cuối báo cáo cần người hoặc hệ thống ngoài; chưa tính là đạt.

| Mục | Mức | Kết quả |
|---|---|---|
| M2 | CẢNH BÁO | tổng thời lượng 42.6 phút, ngoài khoảng 40–42.5 phút |
| M10 | GHI CHÚ | đáp án và điểm của 70 câu trong dap-an.pdf khớp khung.tsv |
| M10 | GHI CHÚ | script Nghe đủ 30 câu |
| M3 | GHI CHÚ | âm lượng trong khoảng ở cả 31 tệp (trung bình -24 đến -19 dB) |
| M4 | GHI CHÚ | ASR khớp kịch bản ở cả 31 tệp đã phiên âm (ngưỡng khớp bigram trung bình ≥ 0,6) |
| M6 | GHI CHÚ | cả 12 hình đúng kích thước khối [HÌNH] và hệ RGB |
| M8 | GHI CHÚ | 42_gia.png: OCR khớp thấp ở 4 dòng (공책 한 권 2,000원; 연필 한 개 500원; 가방 15,000원; 5,000원 이상 사면 선물을 드립니). Chữ do code vẽ từ bản nháp nên đúng theo cách dựng; OCR nhiễu khi lẫn chữ Latin |
| M9 | GHI CHÚ | đề in 15 trang, đủ 70 câu, đủ phương án, không lọt chữ ghi chú soạn |

## Chưa kiểm bằng máy (cần người hoặc hệ thống ngoài)

- M5: nghe lại từ khó phát âm, đồng âm; chuông và nhạc đúng vị trí (cần nghe bằng tai).
- M7: tranh loại A đúng một tranh khớp lời đọc, chi tiết cần đo vẽ đúng (cần xem từng tranh).
- U1, U2: đề, audio, ảnh, bài học và bộ thẻ trên Miwiz mở và hiển thị đúng (cần công cụ hoặc người thử Miwiz).
- U3: dữ liệu làm bài thật (độ khó thực, độ phân biệt, nhiễu bị chọn bất thường), chỉ có khi đủ lượt làm.

## Bổ sung kiểm tay (2026-12-03, ngoài script)

- M4: ASR khớp kịch bản ở cả 31 tệp.
- M7: xem 8 tranh câu 15–16 sau khi tạo: mỗi câu đúng một tranh khớp lời đọc (câu 15 là ②, câu 16 là ④), chi tiết cần đo đúng; câu 16 tranh ① đã đổi thành quần dài để không trùng màu áo.
- U1: trên Miwiz, `deck-exam-verify.spec.ts` kiểm 70/70 thẻ đạt (câu hỏi, đáp án, loại thẻ, audio, ảnh khớp dữ liệu); bài học mở được, PDF hiển thị, 2/10 tệp đính kèm, 2 bộ thẻ.
- Chưa làm: M5 (nghe bằng tai), U2, U3.
