# Ghi chú duyệt: Chọn nội dung giống (Đọc 9–12) · TOPIK II cấp 5

Tệp: `cap5-doc-cau9-12.json` → `cap5-doc-cau9-12.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo; từ trên cấp đã giải nghĩa: 자가 (자가용 chia thành 자가 + 용; 자가용 là 3급 trong danh mục, nằm trong bảng biểu đồ).

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-doc.md` |
| Cấp 5 = 190/300; Đọc khoảng 64/100 = 32 câu trên 50 (chia đều ba phần) | `04-topik2-doc.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc (câu 1–41 phần lớn) | `04-topik2-doc.md` mục A4 (Miwiz suy, không phải quy định) |
| Chia giờ | `04-topik2-doc.md` mục F1 (gợi ý Miwiz theo [ĐO]) |
| Năng lực cần có | [TC-NIIED] (`04-topik2-doc.md` mục A3, cấp 5) |
| Độ dài văn bản, độ dài phương án, tỉ lệ từ cấp 1–2 | [ĐO] `design-guide/pbt/topik2-doc.md` (giới hạn của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một họ nhiễu, ghi trong ngoặc ở bảng giải |
| Lộ trình tuần, luyện mỗi ngày | `04-topik2-doc.md` mục B, C1 (gợi ý của Miwiz, không phải quy định); cấp 5 tuần 2 dồn câu 1–24 |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; tên người, địa danh hư cấu |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 도보 (5급), 공유 (5급), 지정, 추가, 비율, 감소: nghĩa theo KRDICT, rút gọn; 공유 chọn mục "sự chia sẻ, dùng chung".
- 참가자 (5급): KRDICT không có mục riêng 참가자, nghĩa "người tham gia" Miwiz ghép từ 참가 + 자.
- 이용 요금, 지정된 장소: ghép từ mục từ có sẵn.

## Điểm cần người duyệt xem

- Số liệu biểu đồ (52/33/10/5 và 46/30/19/5; mỗi cột cộng 100) là ví dụ của Miwiz, không phải thống kê thật; bài đã ghi rõ.
- Câu mẫu 3 là bài báo hư cấu về thành phố 푸른시 (tên hư cấu), số 40퍼센트 là ví dụ.
- Câu mẫu 2 ① "두 배 가까이": 10 → 19 gần gấp đôi; xin xác nhận người học bản ngữ đồng ý cách nói.
- Câu mẫu 3 ④ nói lại ở dạng "더 싸게 낼 수 있게 될 예정이다"; ② "이미 늘렸다" loại vì chỉ là kế hoạch (늘리는 동시에 ... 계획이다).
- Câu mẫu 1 ④: thông báo không nói gì về cuộc thi, nên loại; xin xác nhận không ai cãi là đúng.
- Vị trí đáp án: ③, ①, ④. Độ dài bài báo câu mẫu 3 khoảng 129 chữ Hàn (giới hạn 141).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

1.  푸른시 시민 합창 모임 회원 모집 / ◎ 모집 대상 ... / ◎ 신청 ... 방문 신청만 가능 / ◎ 연습: 매주 화요일, 목요일 저녁 7시~9시 || ① 인터넷 신청 ② 초등학생 ③ 일주일에 두 번 ④ 합창 대회
2.  직장인의 출근 방법 비율 (%) 표 || ① 자전거나 걸어서 출근하는 사람의 비율은 십 년 사이에 두 배 가까이 늘었다 ...
3.  푸른시는 공유 자전거를 지정된 장소가 아닌 곳에 세워 두면 추가 요금을 받기로 했다. ... || ① 지정된 장소에 반납해도 추가 요금을 내야 한다 ... ④ 규칙을 지킨 이용자는 다음 달 이용 요금을 더 싸게 낼 수 있게 될 예정이다

## Lưu ý chung

- Ngữ pháp cấp 5 lấy từ danh mục NIKL (5급): đã đối chiếu từng mục trong bảng. Không dùng ngữ pháp cấp 7 trở lên (không có) và không có mục cấp 6 trong câu mẫu.
- Ngữ pháp cấp 5 trong bài: -는 가운데, -는 동시에, -는데도; -는 반면 (3급), 에 따르면 (4급, 에 따라), 에 비하여 (4급) nhắc lại. Bảng ghi "~에 따르면" để máy kiểm không tách mảnh 에.
- Bộ thẻ đề xuất 20 thẻ = 12 từ + 5 ngữ pháp + 3 câu mẫu (bảng có 6 mục ngữ pháp; thẻ lấy 5 mục cấp 5 và 4).
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
