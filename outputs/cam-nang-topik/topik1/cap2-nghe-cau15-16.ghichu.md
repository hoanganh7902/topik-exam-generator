# Ghi chú duyệt: Chọn tranh (Nghe 15–16) · TOPIK I cấp 2

Tệp: `cap2-nghe-cau15-16.json` → `cap2-nghe-cau15-16.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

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
| Bẫy | [TK họ J] (`design-guide/pbt/chung.md` mục 4); mỗi phương án sai gắn một chiến lược của họ |
| Bảng trạng thái, hành động, vị trí | Động từ, danh từ cấp ≤ 2 trong [NIKL], chưa có trong bài cấp 1. Cột "Tranh thường vẽ" Miwiz soạn |
| "Tranh vẽ lúc hai người đang nói" | Miwiz suy từ mô tả dạng câu (hội thoại 2 lượt về một tình huống, `design-guide`). Chưa có nguồn chính thức, cần duyệt |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- 사이: KRDICT nghĩa đầu "khoảng cách". Bài dùng "ở giữa" (vị trí). Miwiz soạn.
- 건너다: KRDICT "sang". Bài ghi "băng qua". Miwiz soạn.
- 열리다: KRDICT có hai mục (kết trái; được mở ra). Bài dùng "mở ra".

## Điểm cần người duyệt xem

- Câu mẫu 1 ①: cửa sổ đã đóng là cảnh sau lời nói. Giải là việc xong thay việc sắp làm, dựa trên nguyên tắc tranh vẽ lúc đang nói. Cần người duyệt xác nhận nguyên tắc này.
- Câu mẫu 3 ①: người nam chỉ ghế, người nữ cầm giày. Không có tranh người nữ đang ngồi thử giày để tránh hai đáp án.
- Câu mẫu 2 người nam dùng 쓰고 가세요 (cầm ô đi), người nữ dùng 가져올게요 (mang trả). Xem có tự nhiên hơn nếu dùng 갖다 줄게요 không (chưa dùng vì chưa kiểm cấp).
- Mô tả tranh bằng chữ tiếng Việt, không có ảnh.
- Vị trí đáp án: ②, ④, ①. Độ dài 24, 27, 21 chữ (giới hạn 18–34).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 여자: 민수 씨, 창문이 열려 있어요. 좀 닫아 주세요. / 남자: 네, 지금 닫을게요. || ① Tranh: cửa sổ đóng, người nam ngồi đọc sách, người nữ đứng bên cạnh ② Tranh: cửa sổ mở, người nữ chỉ tay về phía cửa sổ, người nam đứng dậy đi về phía cửa sổ ③ Tranh: cửa sổ mở, người nữ đang tự đóng cửa sổ, người nam ngồi nhìn ④ Tranh: cửa ra vào mở, người nam đang đóng cửa ra vào
2. 남자: 비가 많이 오네요. 이 우산 쓰고 가세요. / 여자: 고마워요. 내일 꼭 가져올게요. || ① Tranh: trời mưa, ở cửa một tòa nhà, người nữ đưa ô cho người nam ② Tranh: trời nắng, ở cửa một tòa nhà, người nam đưa ô cho người nữ ③ Tranh: trời mưa, người nam và người nữ đi chung một chiếc ô trên đường ④ Tranh: trời mưa, ở cửa một tòa nhà, người nam đưa ô cho người nữ
3. 여자: 이 신발 좀 신어 봐도 돼요? / 남자: 네, 여기 앉아서 신어 보세요. || ① Tranh: ở cửa hàng giày, người nam chỉ vào một chiếc ghế, người nữ cầm một chiếc giày ② Tranh: ở cửa hàng giày, người nữ đưa tiền cho người nam ③ Tranh: ở cửa hàng quần áo, người nữ cầm một chiếc áo ướm trước gương ④ Tranh: ở cửa hàng giày, người nam ngồi trên ghế thử giày, người nữ đứng nhìn
4. 문이 열려 있어요.
5. 창문을 열고 있어요.
6. 창문이 열려 있어요.
7. 쓰레기는 제가 버릴게요.
8. 사진 좀 찍어 주세요.
9. 음악을 들으면서 걸어요.
10. 이 모자 써 보세요.
11. 여기에서 뛰지 마세요.
12. 여자: 제가 사진을 찍어 줄게요.
13. 이 모자 좀 써 보세요.
14. 이 계단으로 내려가세요.

## Lưu ý chung

- Bài cấp 2 là bài riêng: không chép câu mẫu của bài cấp 1 (đã đối chiếu bằng script, chỉ trùng câu lệnh chuẩn và câu xã giao cố định nêu ở trên nếu có).
- Bộ thẻ đề xuất 23 thẻ = số dòng bảng từ vựng + số dòng bảng ngữ pháp + số câu mẫu (mỗi câu hỏi một thẻ). Chưa tạo thẻ.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
