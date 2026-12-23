# Độ dài đoạn và cơ cấu chỗ trống ㉠: TOPIK I Đọc câu 49–70

Áp dụng cho đề từ **PBT-T1-0088** trở đi (người dùng duyệt 2026-12-23, sau phản hồi "đề khó"). Đề cũ hơn giữ quy tắc cũ.
Script `skill/scripts/b5_check_doc_t1.py` (mục D11) đọc thẳng bảng dưới đây: sửa bảng là sửa kiểm.
Nguồn: 8 kỳ thật 41, 47, 52, 60, 64, 83, 91, 96 (bốn kỳ sau chép tay từ ảnh PDF, xem `skill/scripts/b5_nap_ngoai_mau.py`);
dựng lại bảng bằng `python3 skill/scripts/b5_kiem_chung_de_that.py --bang-doan`.

## 1. Độ dài đoạn theo từng câu

"Độ dài" của một câu = số chữ Hàn của đoạn văn dùng chung của nhóm cộng câu hỏi của chính câu đó (câu thứ hai của nhóm tính lại đoạn dùng chung;
câu 57–58 chỉ tính bốn câu (가)–(라)). Câu 63–64 là văn bản dạng hình nên không đo.

Đo trên 10 đề T1 gần nhất của mình (0078–0087): đoạn dài hơn đề thật ở mọi vị trí, trung bình +13% đến +42%, trong khi đề thật rất ổn định giữa các kỳ
(độ lệch 3–15%). Nên máy kiểm CHẶN theo hai tầng:

- **Từng câu:** độ dài > **1,30 ×** trung bình của bảng (đề thật cao nhất 1,26 ×).
- **Gộp:** trung bình tỉ lệ (độ dài / trung bình bảng) trên các câu đã viết, khi có từ 8 câu trở lên: > **1,15** nếu dưới 10 câu, > **1,12** nếu từ 10 câu
  (đề thật so với 7 kỳ còn lại: 0,92–1,10; đề mình 1,13–1,20).

Mục tiêu khi soạn: bám trung bình của bảng, lệch không quá khoảng ±10% mỗi câu.

| Câu | TB thật (8 kỳ: 41, 47, 52, 60, 64, 83, 91, 96) | Nhỏ nhất | Lớn nhất |
|---|---|---|---|
| 49 | 110.1 | 100 | 125 |
| 50 | 104.6 | 91 | 122 |
| 51 | 115.2 | 94 | 145 |
| 52 | 118.4 | 99 | 145 |
| 53 | 119.8 | 110 | 134 |
| 54 | 114.2 | 107 | 125 |
| 55 | 127.2 | 103 | 156 |
| 56 | 121.8 | 94 | 153 |
| 57 | 79.0 | 59 | 93 |
| 58 | 84.5 | 72 | 95 |
| 59 | 135.5 | 104 | 158 |
| 60 | 112.0 | 97 | 135 |
| 61 | 133.1 | 109 | 146 |
| 62 | 127.6 | 100 | 144 |
| 65 | 142.2 | 128 | 151 |
| 66 | 136.8 | 124 | 148 |
| 67 | 139.2 | 131 | 156 |
| 68 | 133.8 | 125 | 153 |
| 69 | 162.4 | 135 | 203 |
| 70 | 164.9 | 139 | 203 |

## 2. Cơ cấu chỗ trống ㉠ của 8 nhóm (49, 51, 53, 55, 61, 65, 67, 69)

Phân loại 4 phương án của câu hỏi ㉠:
- **liên từ:** cả 4 phương án là liên từ (그래서, 그러나, 그리고, 그러면, 하지만, 그런데, 그렇지만, 그래도...);
- **vĩ tố:** cùng một gốc từ, khác vĩ tố nối (먹지만 / 먹거나 / 먹는 데 / 먹으면); máy nhận khi 4 phương án chung ít nhất 2 âm tiết đầu, hoặc 3 trong 4 chung 2 âm tiết đầu, hoặc cả 4 chung âm tiết đầu và mỗi phương án không quá 6 âm tiết (gốc một âm tiết);
- **cụm:** còn lại (cụm vị ngữ hoặc cụm từ có nội dung khác nhau).

Đề thật (8 kỳ, 8 chỗ mỗi kỳ): **cụm 4–7, vĩ tố 0–4, liên từ 0–1** (liên từ có đúng 1 ở 7/8 kỳ, riêng kỳ 96 không có).
Đề mình trước đây (10 đề): cụm 3–8, liên từ chỉ 1/10 đề (đề thật 7/8 kỳ), ba đề toàn cụm.
Máy kiểm CHẶN khi đủ 8 chỗ mà cơ cấu ngoài ba khoảng trên; chỉ GHI CHÚ khi không có liên từ nào (vì kỳ 96 cũng không có).
