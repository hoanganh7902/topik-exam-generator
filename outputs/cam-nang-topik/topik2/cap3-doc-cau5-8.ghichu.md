# Ghi chú duyệt: Đọc quảng cáo, thông báo (Đọc 5–8) · TOPIK II cấp 3

Tệp: `cap3-doc-cau5-8.json` → `cap3-doc-cau5-8.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 1 cảnh báo giữ lại: 펴지다 (bị động của 펴다 2급; Kiwi tách thành một mục, danh mục chỉ có 펴다). Trước đó có cảnh báo 비옷 (không có trong danh mục NIKL, từ thông dụng); bản kiem_bai hiện tại không còn báo.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm, Đọc đánh số lại từ 1 | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-doc.md` |
| Cấp 3 = 120/300; Đọc khoảng 40/100 = 20 câu (chia đều ba phần) | `04-topik2-doc.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc câu 1–18, thêm vài câu 19–24 | `04-topik2-doc.md` mục A4 (Miwiz suy, không phải quy định); cấp tính theo tổng điểm [CHUẨN] |
| Chia giờ (1–18 khoảng 15 phút; 19–41 khoảng 30 phút) | `04-topik2-doc.md` mục F1 (gợi ý Miwiz theo [ĐO]) |
| Năng lực cần có | [TC-NIIED] (`04-topik2-doc.md` mục A3) |
| Độ dài văn bản, độ dài phương án, tỉ lệ từ cấp 1–2, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik2-doc.md` (giới hạn và đòn bẩy độ khó của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược của họ, ghi trong ngoặc ở bảng giải |
| Công thức các bước, mẹo | Miwiz soạn, dựa trên `04-topik2-doc.md` mục E ([TK], [TT], [WEB]) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Luyện mỗi ngày | `04-topik2-doc.md` mục C1, C2; ôn giãn cách [NC-GD] |
| Lộ trình tuần | `04-topik2-doc.md` mục B (gợi ý của Miwiz, không phải quy định) |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; tên người, địa danh hư cấu |
| Loại văn bản câu 5–7 quảng cáo, câu 8 thông báo; phương án là danh từ 2–4 chữ | [CHUẨN] khung `design-guide/pbt/topik2-doc.md` |
| Họ B1–B4 | [TK họ B] |


## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 주의 사항: bài ghi "điều cần lưu ý".
- 모집: KRDICT "chiêu mộ, tuyển dụng, tuyển sinh"; bài ghi "tuyển, chiêu mộ".
- 펴다: bài ghi "mở ra, giương (ô)", Miwiz soạn theo ngữ cảnh ô.
- 요금: bài ghi "cước phí, tiền phí".

## Điểm cần người duyệt xem

- Câu mẫu 1: 비옷 (áo mưa) là nhiễu B1. Dòng 버튼을 누르면 한 번에 펴집니다 là dòng loại áo mưa; người duyệt xem có loại ô hoặc áo mưa nào làm người học cãi được không.
- Câu mẫu 2: đáp án 전기 절약; 요금 안내 là B4, 제품 소개 gắn B2 (lấy từ 에어컨). Câu quảng cáo có dấu ! trong tiếng Hàn (khẩu hiệu), không vi phạm quy tắc dấu chấm than tiếng Việt.
- Câu mẫu 3: thông báo máy bán vé; đáp án 이용 순서. Người duyệt xem 이용 순서 hay 이용 방법 tự nhiên hơn; cả hai không cùng có mặt trong phương án nên không có hai đáp án.
- Câu mẫu 3 ③ 교환 방법 gắn B1 (cùng nhóm thông báo dịch vụ khách hàng).
- Trong đề thật văn bản là hình; bài ghi bằng chữ trong khối đoạn.
- Vị trí đáp án: ③, ②, ①.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `văn bản || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 이용 방법
2. 주의 사항
3. 하지 마십시오, -으면 안 됩니다
4. 다른 물건으로 바꾸다, 영수증
5. 돈을 돌려 드립니다
6. 아끼다, 줄이다, 끄다
7. 참가할 사람, 신청하세요
8. 날짜, 장소, 할인, 선물
9. 버튼을 누르면 펴집니다.
10. 늦지 않도록 와 주십시오.
11. 사진을 찍으면 안 됩니다.
12. 집까지 배달해 드립니다.
13. 카드를 넣으십시오.
14. 버튼을 누르면 한 번에 펴집니다.
15. 접으면 작은 가방에도 들어갑니다.
16. 에어컨 온도는 1도 높게
17. 여름 생활
18. 작은 습관이 전기 요금을 줄입니다.
19. 요금 안내
20. 갑자기 비가 와도 걱정 없어요. / 버튼을 누르면 한 번에 펴집니다. / 접으면 작은 가방에도 들어갑니다. || ① 가방 ② 비옷 ③ 우산 ④ 날씨
21. Gạch: 비가 와도, 버튼을 누르면 펴집니다, 접으면 가방에 들어갑니다
22. 쓰지 않는 방의 불은 끄고 / 에어컨 온도는 1도 높게! / 작은 습관이 전기 요금을 줄입니다. || ① 요금 안내 ② 전기 절약 ③ 여름 생활 ④ 제품 소개
23. Gạch: 불은 끄고, 온도는 1도 높게, 전기 요금을 줄입니다
24. 1. 가고 싶은 역을 누르십시오. / 2. 필요한 표의 수를 누르십시오. / 3. 돈을 넣고 표와 영수증을 받으십시오. || ① 이용 순서 ② 장소 안내 ③ 교환 방법 ④ 요금 안내

## Lưu ý chung

- Ngữ pháp trong văn bản mẫu 1–3급 (-어도, -으면, -어지다, -고, -으십시오). Đã thay "필요한지" (-는지, 4급) bằng "필요한 표의 수".
- Bộ thẻ đề xuất 20 thẻ. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
