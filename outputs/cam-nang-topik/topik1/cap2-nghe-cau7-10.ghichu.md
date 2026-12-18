# Ghi chú duyệt: Chọn nơi chốn (Nghe 7–10) · TOPIK I cấp 2

Tệp: `cap2-nghe-cau7-10.json` → `cap2-nghe-cau7-10.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, mốc 140/200, câu lệnh, dạng câu | [CHUẨN] `standard/pbt/PBT-standard.md` mục 2–4 |
| Nghe khoảng 70 điểm, 20–23 câu đúng | `01-topik1-nghe.md` mục A2 (chia đều hai phần, tính từ bảng điểm [CHUẨN]) |
| Câu 1–16 cộng 55 điểm; thiếu 15 điểm so với 70 | Tính từ bảng điểm [CHUẨN]: 7 câu 4 điểm + 9 câu 3 điểm = 55 |
| Năng lực cần có | [TC-NIIED] (`01-topik1-nghe.md` mục A3, cấp 2) |
| Số lượt thoại, độ dài chữ Hàn, độ dài phương án, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik1-nghe.md` (giới hạn và đòn bẩy độ khó của nhóm) |
| Số lần nghe (2 lần) | [ĐỀ-ÂM] |
| Công thức các bước | Miwiz soạn, dựa trên `01-topik1-nghe.md` mục E2–E8 |
| Đọc trước phương án, không để trống | [TT] (`01-topik1-nghe.md` mục E1), kinh nghiệm, không phải quy định |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; kiểm bằng `kiem_bai.py` |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Luyện mỗi ngày | `01-topik1-nghe.md` mục C1: chép chính tả, đọc đuổi [NC-SH] (nghiên cứu trên người học tiếng Anh), ôn giãn cách [NC-GD] |
| Lộ trình, 45 phút mỗi ngày | `01-topik1-nghe.md` mục B3 (gợi ý của Miwiz, không phải quy định) |
| Đề để luyện | [NIIED-ĐỀ], đề luyện Miwiz |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi` |
| Bẫy | [TK họ B] (`design-guide/pbt/chung.md` mục 4); mỗi phương án sai gắn một chiến lược của họ |
| Bảng nơi chốn cấp 2 | Danh từ nơi chốn cấp ≤ 2 trong [NIKL]; chọn nơi chưa có trong bảng của bài cấp 1. Cột "Cấp" lấy từ danh mục |
| Từ khóa hay nghe của từng nơi | Miwiz soạn, cần duyệt |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- 미술관: KRDICT "nhà triển lãm mỹ thuật". Bài ghi "phòng trưng bày tranh, bảo tàng mỹ thuật". Miwiz soạn.
- 빵집: KRDICT "cửa hàng bánh mỳ". Bài ghi "tiệm bánh". Miwiz soạn.
- 터미널: KRDICT "ga, bến xe". Bài ghi "bến xe khách". Miwiz soạn.

## Điểm cần người duyệt xem

- Câu mẫu 2: từ khóa 세탁해서 nói thẳng, độ khó chủ yếu nằm ở 찾다 nhiều nghĩa. Người duyệt xem câu 세탁해서 모레 드릴게요 có tự nhiên không (드리다 là 1급, không dùng -어 드리다 vì là 3급).
- Câu mẫu 2 ④ 우체국: giải là 찾다 nhiều nghĩa (nhận bưu kiện). Xem có quá xa không.
- Câu mẫu 3 ① 정류장: giải là nơi cùng đuôi -장 và cùng nhóm. Xe buýt dừng ở đây nhưng không thu tiền đỗ; xem có ai cãi được không.
- Bẫy "Nơi cùng đuôi": 수영장 / 운동장 gần âm ở đuôi, không gần âm cả từ. Xem tên bẫy có đúng không.
- Không dùng 백화점 làm nhiễu ở câu mẫu 1, 2 vì trung tâm thương mại có thể có quầy hoa, quầy giặt, dễ thành hai đáp án.
- Vị trí đáp án: ③, ②, ④. Độ dài 24, 22, 21 chữ (giới hạn 19–27); phương án trung bình 2,0; 2,8; 3,0 chữ (giới hạn 2–3,8).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 남자: 생일 선물로 장미를 사고 싶은데요. / 여자: 이 빨간 장미는 어떠세요? || ① 빵집 ② 공원 ③ 꽃집 ④ 서점
2. 남자: 이 양복을 언제 찾을 수 있어요? / 여자: 세탁해서 모레 드릴게요. || ① 은행 ② 세탁소 ③ 옷 가게 ④ 우체국
3. 남자: 여기에 차를 세워도 돼요? / 여자: 네, 한 시간에 삼천 원이에요. || ① 정류장 ② 기차역 ③ 매표소 ④ 주차장
4. 머리를 짧게 잘라 주세요.
5. 이 구두 신어 봐도 돼요?
6. 이 빵으로 할게요.
7. 소포를 보내고 싶은데요.
8. 영수증이 있으면 교환할 수 있어요.
9. 열 시에 출발하는 기차가 있어요?
10. 열 시에 출발하는 기차표 있어요?
11. 이 옷을 작은 사이즈로 바꿔 주세요.
12. 여기에서는 수영복을 꼭 입으세요.
13. 동물원에 가는 버스는 몇 번이에요?

## Lưu ý chung

- Bài cấp 2 là bài riêng: không chép câu mẫu của bài cấp 1 (đã đối chiếu bằng script, chỉ trùng câu lệnh chuẩn và câu xã giao cố định nêu ở trên nếu có).
- Bộ thẻ đề xuất 23 thẻ = số dòng bảng từ vựng + số dòng bảng ngữ pháp + số câu mẫu (mỗi câu hỏi một thẻ). Chưa tạo thẻ.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
