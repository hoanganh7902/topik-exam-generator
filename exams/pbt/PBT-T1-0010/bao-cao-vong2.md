# Báo cáo evals vòng 2 (phần máy): PBT-T1-0010

Ngày: 2026-12-04

## Kết luận: ĐẠT phần máy | CHẶN 0 | CẢNH BÁO 2 | ghi chú 8

Phần máy chỉ kiểm các điều đo được. Các mục ở cuối báo cáo cần người hoặc hệ thống ngoài; chưa tính là đạt.

| Mục | Mức | Kết quả |
|---|---|---|
| M2 | CẢNH BÁO | tổng thời lượng 38.0 phút, ngoài khoảng 40–42.5 phút |
| U1 | CẢNH BÁO | chưa kiểm trên Miwiz (chưa có vong2/u1-*.json; chạy exam-u1-lesson.spec.ts và deck-exam-verify.spec.ts) |
| M10 | GHI CHÚ | đáp án và điểm của 70 câu trong dap-an.pdf khớp khung.tsv |
| M10 | GHI CHÚ | script Nghe đủ 30 câu |
| M3 | GHI CHÚ | âm lượng trong khoảng ở cả 31 tệp (trung bình -24 đến -18 dB) |
| M6 | GHI CHÚ | cả 12 hình đúng kích thước khối [HÌNH] và hệ RGB |
| M8 | GHI CHÚ | 40_ilijeong.png: OCR khớp thấp ở 2 dòng (목요일 / 저녁 7시 / 영어 수업; 일요일 / 오후 5시 / 가족 식사). Chữ do code vẽ từ bản nháp nên đúng theo cách dựng; OCR nhiễu khi lẫn chữ Latin |
| M8 | GHI CHÚ | 41_menyu.png: OCR khớp thấp ở 4 dòng (커피 4,000원; 차 3,500원; 주스 5,000원; 오전 10시 전에는 커피 3,000원). Chữ do code vẽ từ bản nháp nên đúng theo cách dựng; OCR nhiễu khi lẫn chữ Latin |
| M8 | GHI CHÚ | 63_munja.png: OCR khớp thấp ở 1 dòng (태오). Chữ do code vẽ từ bản nháp nên đúng theo cách dựng; OCR nhiễu khi lẫn chữ Latin |
| M9 | GHI CHÚ | đề in 15 trang, đủ 70 câu, đủ phương án, không lọt chữ ghi chú soạn |

## Chưa kiểm bằng máy (cần người hoặc hệ thống ngoài)

- M5: nghe lại từ khó phát âm, đồng âm; chuông và nhạc đúng vị trí (cần nghe bằng tai).
- M7: tranh loại A đúng một tranh khớp lời đọc, chi tiết cần đo vẽ đúng (cần xem từng tranh).
- U2: bài học và bộ thẻ khớp đề về nội dung giảng dạy (cần người xem). U1 (kiểm tự động trên Miwiz) nằm ở bảng trên.
- U3: dữ liệu làm bài thật (độ khó thực, độ phân biệt, nhiễu bị chọn bất thường), chỉ có khi đủ lượt làm.
