# Ghi chú duyệt: Sắp xếp câu (Đọc 57–58) · TOPIK I cấp 2

Tệp: `cap2-doc-cau57-58.json` → `cap2-doc-cau57-58.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

Bài riêng cho người nhắm cấp 2: không chép bài cấp 1, không dùng lại câu mẫu cấp 1 (đã đối chiếu với `cap1-doc-*.json` cùng dạng).

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, mốc 140/200, câu lệnh, bản đồ dạng câu | [CHUẨN] (`standard/pbt/PBT-standard.md` mục 2, 3, 4) |
| Đọc khoảng 70 điểm, 25–30 câu; chắc 31–48, lấy thêm ở 49–70 | `02-topik1-doc.md` mục A2, A4 (tính từ [CHUẨN]); 31–48 = 45 điểm, 49–70 = 55 điểm, tính từ bảng điểm |
| Năng lực cấp 2 | [TC-NIIED] (`02-topik1-doc.md` mục A3) |
| Loại văn bản, độ dài chữ Hàn, độ dài phương án, đòn bẩy độ khó | [ĐO] (`design-guide/pbt/topik1-doc.md`) |
| Công thức các bước, cặp dễ nhầm, bảng nói lại | Miwiz soạn, dựa trên `02-topik1-doc.md` mục E1–E9 |
| Lộ trình cấp 2, chia giờ | `02-topik1-doc.md` mục B2, F1 (gợi ý của Miwiz, không phải quy định) |
| Luyện mỗi ngày | `02-topik1-doc.md` mục C1, C2: [WEB], [NC-GD] |
| Cấp từ vựng, ngữ pháp | [NIKL] (`du-lieu/nikl-tu-vung-cap.tsv`, `nikl-ngu-phap-cap.tsv`). Từ: `kiem_bai.py`. Ngữ pháp: quét thêm bằng regex mọi mẫu 3급 trở lên (-어지다, -어 드리다, -으려면, -으면 좋겠다, -은 다음에, -어도 ngoài -어도 되다, -는지, -던, 대신, 위해...): chỉ còn trong câu lệnh chuẩn của đề |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Đề để luyện | [NIIED-ĐỀ], đề luyện Miwiz |
| Câu mẫu, đoạn văn, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở đề thật |
| Bẫy | [TK họ G] (G1, G2, G3, G4) (`design-guide/pbt/chung.md` mục 4) |
| Nhãn (가)(나)(다)(라) | Theo dạng đề thật, `design-guide/pbt/topik1-doc.md` |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- Không có mục lệch trong các từ đã tra (그곳, 이곳, 그때, 이런, 그런, 마지막).

## Điểm cần người duyệt xem

- Câu mẫu 1: bản đầu có phương án (나)-(가)-(라)-(다); đã bỏ vì 'vào công ty Hàn → 그래서 đi học tiếng Hàn' có thể bảo vệ được. Người duyệt xem 3 phương án sai hiện tại.
- Câu mẫu 2: thứ tự (다)-(라)-(가)-(나) không có trong phương án vì 그래서 sau câu 'quán mới mở' có thể chấp nhận.
- Câu mẫu 3: (가) có 먼저, xem có bị coi là câu mở được không; bài loại vì chưa biết làm việc gì.
- Độ dài (không tính nhãn): 90, 78, 93 chữ Hàn (khung 63–95).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `đoạn || phương án`; dòng chỉ có `|| ...` là câu hỏi thứ hai của cùng đoạn. Các dòng khác là câu ví dụ trong bảng và phương án bẫy.

1. 주말에 운동하기로 했습니다.
2. 그 후에 친구와 자주 만나게 되었습니다.
3. 길이 막혔기 때문입니다.
4. 학원에 다닌 지 한 달이 되었습니다.
5. 사람들이 줄을 서 있습니다.
6. 저도 그곳에 간 적이 있습니다.
7. (가) 그래서 퇴근 후에 한국어 학원에 다니기로 했습니다. (나) 저는 작년에 한국 회사에 들어갔습니다. (다) 학원에 다닌 지 세 달이 되었는데 지금은 회의 내용을 거의 다 이해합니다. (라) 그런데 회사 사람들의 말이 빨라서 잘 이해하지 못했습니다. || ① (나)-(다)-(라)-(가) ② (다)-(나)-(라)-(가) ③ (나)-(라)-(가)-(다) ④ (다)-(라)-(가)-(나)
8. (가) 그 식당은 음식이 맛있고 값도 쌉니다. (나) 저도 그 줄에서 이십 분 동안 기다린 적이 있습니다. (다) 우리 회사 앞에 작은 식당이 새로 생겼습니다. (라) 그래서 점심시간마다 그 식당 앞에 사람들이 줄을 서 있습니다. || ① (가)-(다)-(라)-(나) ② (다)-(가)-(라)-(나) ③ (다)-(가)-(나)-(라) ④ (가)-(라)-(다)-(나)
9. (가) 먼저 상자에 선물을 넣고 상자를 잘 닫았습니다. (나) 저는 지난주에 외국에 사는 친구에게 처음으로 소포를 보냈습니다. (다) 마지막으로 돈을 내고 우체국 직원에게 상자를 주었습니다. (라) 그다음에 상자 위에 친구의 주소와 전화번호를 썼습니다. || ① (나)-(가)-(라)-(다) ② (나)-(라)-(가)-(다) ③ (가)-(나)-(라)-(다) ④ (가)-(다)-(라)-(나)
