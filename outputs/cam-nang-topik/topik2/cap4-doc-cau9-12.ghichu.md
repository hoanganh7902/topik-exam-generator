# Ghi chú duyệt: Chọn nội dung giống (Đọc 9–12) · TOPIK II cấp 4

Tệp: `cap4-doc-cau9-12.json` → `cap4-doc-cau9-12.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm, Đọc đánh số lại từ 1 | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-doc.md` |
| Cấp 4 = 150/300; Đọc khoảng 50/100 = 25 câu (chia đều ba phần) | `04-topik2-doc.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc câu 1–24, thêm câu 32–38 | `04-topik2-doc.md` mục A4 (Miwiz suy, không phải quy định); cấp tính theo tổng điểm [CHUẨN] |
| Chia giờ | `04-topik2-doc.md` mục F1 (gợi ý Miwiz theo [ĐO]); 1–18 khoảng 15 phút |
| Năng lực cần có | [TC-NIIED] (`04-topik2-doc.md` mục A3, cấp 4) |
| Độ dài văn bản, độ dài phương án, tỉ lệ từ cấp 1–2 | [ĐO] `design-guide/pbt/topik2-doc.md` (giới hạn của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một họ nhiễu, ghi trong ngoặc ở bảng giải |
| Công thức các bước, mẹo | Miwiz soạn, dựa trên `04-topik2-doc.md` mục E ([TK], [TT], [WEB]) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Luyện mỗi ngày, lộ trình tuần | `04-topik2-doc.md` mục B, C1, C2 (gợi ý của Miwiz, không phải quy định); ôn giãn cách [NC-GD] |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; tên người, địa danh hư cấu |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 기부, 비율, 증가, 감소, 응답, 현금, 불만, 기대: nghĩa theo KRDICT, rút gọn.
- 응답: bài ghi "trả lời (khảo sát)", Miwiz soạn theo ngữ cảnh.

## Điểm cần người duyệt xem

- Số liệu bảng câu mẫu 2 là ví dụ hư cấu của Miwiz (mỗi cột cộng 100), đã ghi trong bài; không phải thống kê thật.
- Câu mẫu 1: 푸른시 và các số liệu là hư cấu. Đáp án ② "일부는 ... 기부된다" nói lại 10% ... 기부합니다; người duyệt xem ② có bị cãi là chưa đủ không.
- Câu mẫu 3 ③ "지금은 ... 한 시간이다": loại vì 다음 달부터 mới là một giờ; người duyệt xem "지금" có bị hiểu mơ hồ không.
- Câu mẫu 2: bảng đã kiểm: 35+30+10+8+17=100; 30+38+8+12+12=100.
- Đã đổi 장터 (KRDICT mức cao, ngoài NIKL) thành 시장 (1급) để khỏi cảnh báo. Vị trí đáp án: ②, ③, ①.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `văn bản || phương án`; các dòng sau là câu ví dụ trong bảng.

1.  푸른시 중고 시장 / ◎ 날짜: 11월 5일(토)~6일(일) 오전 10시~오후 4시 / ◎ 장소: 시청 앞 공원 (비가 오면 시청 체육관) / ◎ 판매 신청: 10월 25일까지 홈페이지에서 / ◎ 판매할 수 있는 것: 옷, 책, 장난감 / ※ 새 제품은 판매할 수 없습니다. / ※ 판매한 돈의 10%는 어려운 이웃을 돕는 데 기부합니다. || ① 비가 오면 시장는 열리지 않는다. ② 판매한 돈의 일부는 어려운 이웃에게 기부된다. ③ 시장에서 새 제품을 팔 수 있다. ④ 판매하려면 행사 날 현장에서 신청해야 한다.
2.  위 그래프의 내용과 같은 것을 고르십시오. || ① 2013년에는 교통비 비율이 문화·여가 비율보다 낮았다. ② 2023년에는 식비 비율이 가장 높다. ③ 문화·여가 비율은 2013년에 비하여 높아졌다. ④ 집세 비율은 십 년 동안 낮아졌다.
3.  푸른시는 다음 달부터 버스를 갈아탈 때 요금을 할인해 주는 시간을 30분에서 1시간으로 늘린다. 지금까지는 갈아타는 시간이 30분을 넘으면 요금을 다시 내야 해서 시민들의 불만이 많았다. 시는 대중교통을 이용하는 사람이 늘어 도로가 덜 막힐 것으로 기대하고 있다. 다만 현금으로 요금을 내면 할인을 받을 수 없다. || ① 지금까지는 갈아타는 시간이 30분을 넘으면 요금을 다시 내야 했다. ② 현금으로 요금을 낼 때도 할인을 받을 수 있다. ③ 지금은 요금을 할인해 주는 시간이 한 시간이다. ④ 이번에 도로가 덜 막히게 되어 시민들의 불만이 줄었다.
4. 2013년에 비하여 식비가 줄었다.
5. 나이에 따라 쓰는 돈이 다르다.
6. 신청하지 않는 한 참가할 수 없다.
7. 도로가 덜 막힐 것으로 기대한다.
8. 조사한 결과 걷는 사람이 많았다.

## Lưu ý chung

- Ngữ pháp câu mẫu ≤ 4급 (đối chiếu bằng tay): 에 비하여 (4급) ở đáp án câu mẫu 2; -으면, -ㄹ 것으로, -는 데 (≤3급).
- Bộ thẻ đề xuất 20 thẻ = 12 từ + 5 ngữ pháp + 3 câu mẫu.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
