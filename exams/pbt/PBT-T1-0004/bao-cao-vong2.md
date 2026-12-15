# Báo cáo evals vòng 2 (phần máy): PBT-T1-0004

Ngày: 2026-12-03

## Kết luận: ĐẠT phần máy | CHẶN 0 | CẢNH BÁO 3 | ghi chú 9

Phần máy chỉ kiểm các điều đo được. Các mục ở cuối báo cáo cần người hoặc hệ thống ngoài; chưa tính là đạt.

| Mục | Mức | Kết quả |
|---|---|---|
| M2 | CẢNH BÁO | tổng thời lượng 42.6 phút, ngoài khoảng 40–42.5 phút |
| M6 | CẢNH BÁO | 16_4.png: OCR thấy chữ Hàn trong tranh (아아아); cần xem có lọt chữ không |
| U1 | CẢNH BÁO | chưa kiểm trên Miwiz (chưa có vong2/u1-*.json; chạy exam-u1-lesson.spec.ts và deck-exam-verify.spec.ts) |
| M10 | GHI CHÚ | đáp án và điểm của 70 câu trong dap-an.pdf khớp khung.tsv |
| M10 | GHI CHÚ | script Nghe đủ 30 câu |
| M3 | GHI CHÚ | âm lượng trong khoảng ở cả 31 tệp (trung bình -24 đến -19 dB) |
| M6 | GHI CHÚ | cả 12 hình đúng kích thước khối [HÌNH] và hệ RGB |
| M8 | GHI CHÚ | 40_gicha.png: OCR khớp thấp ở 1 dòng (자리 : 5호차 12번). Chữ do code vẽ từ bản nháp nên đúng theo cách dựng; OCR nhiễu khi lẫn chữ Latin |
| M8 | GHI CHÚ | 41_nalssi.png: OCR khớp thấp ở 4 dòng (월요일 / 맑음 / 20도; 화요일 / 비 / 17도; 수요일 / 흐림 / 18도; 목요일 / 맑음 / 22도). Chữ do code vẽ từ bản nháp nên đúng theo cách dựng; OCR nhiễu khi lẫn chữ Latin |
| M8 | GHI CHÚ | 42_iljeong.png: OCR khớp thấp ở 1 dòng (월요일 / 오전 10시 / 한국어 수). Chữ do code vẽ từ bản nháp nên đúng theo cách dựng; OCR nhiễu khi lẫn chữ Latin |
| M8 | GHI CHÚ | 63_munja.png: OCR khớp thấp ở 1 dòng (수미). Chữ do code vẽ từ bản nháp nên đúng theo cách dựng; OCR nhiễu khi lẫn chữ Latin |
| M9 | GHI CHÚ | đề in 15 trang, đủ 70 câu, đủ phương án, không lọt chữ ghi chú soạn |

## Chưa kiểm bằng máy (cần người hoặc hệ thống ngoài)

- M5: nghe lại từ khó phát âm, đồng âm; chuông và nhạc đúng vị trí (cần nghe bằng tai).
- M7: tranh loại A đúng một tranh khớp lời đọc, chi tiết cần đo vẽ đúng (cần xem từng tranh).
- U2: bài học và bộ thẻ khớp đề về nội dung giảng dạy (cần người xem). U1 (kiểm tự động trên Miwiz) nằm ở bảng trên.
- U3: dữ liệu làm bài thật (độ khó thực, độ phân biệt, nhiễu bị chọn bất thường), chỉ có khi đủ lượt làm.
