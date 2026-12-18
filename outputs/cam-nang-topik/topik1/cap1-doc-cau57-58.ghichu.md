# Ghi chú duyệt: Sắp xếp câu (Đọc 57–58) · TOPIK I cấp 1

Tệp: `cap1-doc-cau57-58.json` → `cap1-doc-cau57-58.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, mốc 80/200, câu lệnh, bản đồ dạng câu | [CHUẨN] (`standard/pbt/PBT-standard.md` mục 3, 4) |
| Đọc khoảng 40 điểm, 14–20 câu, vùng nên chắc 31–48 | `02-topik1-doc.md` mục A2, A4 (tính từ [CHUẨN]) |
| Năng lực cần có | [TC-NIIED] (`02-topik1-doc.md` mục A3) |
| Loại văn bản, độ dài chữ Hàn, độ dài phương án, đòn bẩy độ khó | [ĐO] (`design-guide/pbt/topik1-doc.md`) |
| Công thức các bước | Miwiz soạn, dựa trên `02-topik1-doc.md` mục E1–E9 |
| Bẫy | [TK họ G] (G1–G4) (`design-guide/pbt/chung.md` mục 4) |
| Chia giờ | `02-topik1-doc.md` mục F1 (gợi ý của Miwiz, không phải quy định) |
| Lộ trình | `02-topik1-doc.md` mục B: không có tuần riêng trong lộ trình cấp 1 (B1); cấp 2 tuần 4 |
| Cấp từ vựng, ngữ pháp | [NIKL] (`du-lieu/nikl-tu-vung-cap.tsv`, `nikl-ngu-phap-cap.tsv`; kiểm bằng `kiem_bai.py` và quét thêm mọi đuôi định ngữ, đuôi nối: chỉ có mục 1급) |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Luyện mỗi ngày | `02-topik1-doc.md` mục C1, C2: [WEB], [NC-GD] |
| Đề để luyện | [NIIED-ĐỀ], đề luyện Miwiz |
| Câu mẫu, đoạn văn, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở đề thật |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- Cột "câu đứng trước phải có" của bảng từ nối là Miwiz soạn từ nghĩa KRDICT.

## Điểm cần người duyệt xem

- Nhãn câu viết bằng ký tự ㈎ ㈏ ㈐ ㈑ (Unicode chữ Hàn trong ngoặc) thay cho (가)(나)(다)(라): bộ tách từ đọc "(가)" trong chuỗi phương án thành từ 가 (5급) và chặn bài. Hình dạng hiển thị giống đề thật; người duyệt kiểm phông chữ trên Miwiz (web, Android, iOS) có hiện đúng không.
- Câu mẫu 1: phương án ② (㈏-㈐-㈎-㈑) là nhiễu đảo cặp; xem có bảo vệ được không (nhận thuốc trước khi đi bệnh viện là vô lý).
- Câu mẫu 2 dài 64 chữ, gần mức thấp của giới hạn 63–95.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `đoạn || phương án`; dòng chỉ có `|| ...` là câu hỏi thứ hai của cùng đoạn. Các dòng khác là câu ví dụ trong bảng và phương án bẫy.

1. 자기 전에 샤워를 합니다.
2. 밥을 먹은 후에 산책을 합니다.
3. 약을 먹고 잤습니다.
4. 집에 돌아와서 쉬었습니다.
5. 어제 많이 아팠습니다.
6. ㈎ 그래서 오늘 아침에 친구와 같이 병원에 갔습니다. ㈏ 저는 어제 저녁부터 머리가 많이 아팠습니다. ㈐ 병원에서 약을 받고 집에 돌아왔습니다. ㈑ 약을 먹고 잠을 자서 지금은 괜찮습니다. || ① ㈎-㈏-㈐-㈑ ② ㈏-㈐-㈎-㈑ ③ ㈏-㈎-㈐-㈑ ④ ㈎-㈐-㈏-㈑
7. ㈎ 그 가게는 옷이 싸고 예쁩니다. ㈏ 그래서 저는 주말에 자주 그 가게에 갑니다. ㈐ 우리 집 근처에 옷 가게가 하나 있습니다. ㈑ 어제도 거기에서 친구와 같이 치마를 샀습니다. || ① ㈎-㈐-㈏-㈑ ② ㈐-㈎-㈏-㈑ ③ ㈐-㈏-㈎-㈑ ④ ㈎-㈏-㈐-㈑
