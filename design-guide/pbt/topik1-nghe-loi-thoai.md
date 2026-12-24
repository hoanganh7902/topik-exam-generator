# Độ dài lời thoại: TOPIK I Nghe câu 17–29

Áp dụng cho đề từ **PBT-T1-0088** trở đi (người dùng duyệt 2026-12-24, sau khi đo cho thấy lời thoại câu 17–30 của đề mình dài hơn đề thật 2–39% và tổng thời lượng Nghe vượt đề thật).
Script `skill/scripts/b5_check_nghe_t1.py` (mục D10) đọc thẳng bảng dưới đây: sửa bảng là sửa kiểm.
Nguồn: 8 kỳ thật 41, 47, 52, 60, 64, 83, 91, 96 (bốn kỳ sau chép tay từ ảnh PDF, xem `skill/scripts/b5_nap_ngoai_mau.py`);
dựng lại bảng bằng `python3 skill/scripts/b5_kiem_chung_de_that.py --bang-loi-thoai`.

## 1. Cách đếm

"Độ dài" = số chữ Hàn của **một đoạn lời thoại**, không tính nhãn người nói (남자, 여자) và chú thích trong ngoặc như (전화 목소리), (딩동댕).
Có 11 đoạn khác nhau: câu 17, 18, 19, 20, 21, 22, 23, 24, 25, 27, 29. Câu 26, 28, 30 dùng chung đoạn của câu đứng trước nên không đếm riêng.

## 2. Giới hạn (CHẶN)

- **Từng đoạn:** trong khoảng [**sàn**, **trần**]; trần = lớn nhất của đề thật × 1,15, sàn = nhỏ nhất × 0,70 (làm tròn xuống).
  Bỏ lần lượt từng kỳ thật rồi tính lại từ 7 kỳ còn lại: không đoạn nào của kỳ bị bỏ vượt trần hay thấp hơn sàn (0/88 mỗi loại; sàn ×0,85 từng chặn nhầm 3/88 nên đã hạ xuống 0,70).
- **Tổng 11 đoạn** (khi đã viết đủ): tối đa **1250** chữ Hàn. Đề thật 914–1184 (trung bình 1018; kỳ 41 dài nhất, 7 kỳ còn lại 914–1096); đề mình 0078–0087 là 1158–1282.
- Mục tiêu khi soạn: **bám trung bình của bảng**, lệch không quá khoảng ±15% mỗi đoạn. Chỉ có trần và sàn mới bị máy chặn.

Giới hạn "nội dung X–Y chữ Hàn" ở từng nhóm trong `topik1-nghe.md` cho các nhóm 17–30 lấy từ chính bảng này (sàn thấp nhất – trần cao nhất của nhóm).

## 3. Bảng đề thật

| Câu | TB thật (8 kỳ: 41, 47, 52, 60, 64, 83, 91, 96) | Nhỏ nhất | Lớn nhất |
|---|---|---|---|
| 17 | 49.0 | 35 | 65 |
| 18 | 65.0 | 41 | 86 |
| 19 | 69.6 | 47 | 93 |
| 20 | 69.9 | 42 | 86 |
| 21 | 73.2 | 61 | 80 |
| 22 | 80.9 | 58 | 106 |
| 23 | 77.9 | 57 | 103 |
| 24 | 90.1 | 76 | 117 |
| 25 | 112.1 | 106 | 119 |
| 27 | 135.4 | 105 | 162 |
| 29 | 194.5 | 159 | 227 |

Câu 22–24 và 27–30 là các câu có số lượt cố định ở đề thật: 17 có 3 lượt; 18–24 có 4 lượt; 25 là một người nói; 27 và 29 có 6 lượt (đúng ở cả 8 kỳ).
