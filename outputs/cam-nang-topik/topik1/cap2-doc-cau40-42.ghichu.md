# Ghi chú duyệt: Chọn nội dung không đúng (Đọc 40–42) · TOPIK I cấp 2

Tệp: `cap2-doc-cau40-42.json` → `cap2-doc-cau40-42.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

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
| Bẫy | [TK họ I] (I1–I5) (`design-guide/pbt/chung.md` mục 4) |
| Bảng 8 cách nói lại | Miwiz soạn |
| Loại văn bản quảng cáo, thông báo | [TC-NIIED] cấp 2: quảng cáo, thông báo đơn giản; loại hình ở [ĐO] |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- 평일: KRDICT nghĩa 1 "thường ngày, mọi khi". Bài dùng "ngày thường (thứ hai đến thứ sáu)" vì trên thông báo đối lập với 주말, Miwiz soạn.
- 무료: KRDICT ghi "Không có phí". Bài ghi "miễn phí".
- 행사: KRDICT "sự kiện, buổi lễ...". Bài ghi "sự kiện".

## Điểm cần người duyệt xem

- Văn bản 40–42 trong đề là hình; bài ghi bằng chữ trong khối doan.
- Câu mẫu 1 ①: 5월 1일 ~ 5월 7일 tính là 일주일 (7 ngày, tính cả hai đầu).
- Câu mẫu 2 ④: văn bản ghi 가지고 오십시오, phương án đổi góc nhìn thành 가지고 가야 합니다. Xem có tự nhiên không.
- Câu mẫu 2: dòng 가격: 무료 trên tờ thông báo lớp học; tiếng Hàn thật hay ghi 수업료: 무료 nhưng 수업료 không có trong danh mục cấp 1–2.
- Bảng nói lại: 평일 = 월요일부터 금요일까지 chưa tính ngày lễ rơi vào ngày thường.
- Tên 행복 빵집, 주말 사진 교실, 시민 문화 센터 là tên hư cấu.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `đoạn || phương án`; dòng chỉ có `|| ...` là câu hỏi thứ hai của cùng đoạn. Các dòng khác là câu ví dụ trong bảng và phương án bẫy.

1. 회원만 이용할 수 있습니다.
2. 케이크를 사면 커피를 드립니다.
3. 토요일마다 수업이 있습니다.
4. 들어갈 때 표를 보여 주십시오.
5. 여기에서 사진을 찍어도 됩니다.
6. 안에서 음식을 먹지 마십시오.
7. 자리를 정리해 주십시오.
8. 토요일에도 문을 엽니다.
9. 입구 앞에서 만납니다.
10. 어린이는 오천 원을 냅니다.
11. 어른도 싸게 살 수 있습니다.
12. 주차장이 있습니다.
13. 행복 빵집 행사: • 기간: 5월 1일 ~ 5월 7일 • 모든 빵 20% 할인 • 케이크를 사면 커피 한 잔 무료 • 평일 오전 8시 ~ 오후 9시 (주말은 오후 6시까지) || ① 일주일 동안 빵을 싸게 살 수 있습니다. ② 케이크를 사면 커피를 마실 수 있습니다. ③ 토요일에도 밤 아홉 시까지 문을 엽니다. ④ 평일에는 아침 여덟 시에 문을 엽니다.
14. 주말 사진 교실: • 날짜: 매주 토요일 오전 10시 ~ 12시 • 장소: 시민 문화 센터 3층 • 가격: 무료 • 6월 10일까지 전화로 신청하십시오. • 카메라를 가지고 오십시오. || ① 돈을 내고 수업을 들어야 합니다. ② 토요일마다 수업이 있습니다. ③ 센터 3층에서 수업을 합니다. ④ 카메라를 가지고 가야 합니다.
15. 열차표: • 서울 → 부산 • 10월 3일 (토) • 출발 09:30 → 도착 12:10 • 어른 1명 · 59,800원 || ① 이 사람은 아침에 서울에서 출발합니다. ② 어린이 한 명이 기차를 탑니다. ③ 열두 시 십 분에 부산에 도착합니다. ④ 이 사람은 토요일에 기차를 탑니다.
