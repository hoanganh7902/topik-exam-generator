# Ghi chú duyệt: Chọn ý chính (Nghe 22–24) · TOPIK I cấp 2

Tệp: `cap2-nghe-cau22-24.json` → `cap2-nghe-cau22-24.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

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
| Bẫy | [TK họ D] (`design-guide/pbt/chung.md` mục 4); mỗi phương án sai gắn một chiến lược của họ |
| Mục "Vì sao cần nhóm này": đúng 13 câu ở 1–16 = 43–46 điểm; cần 24–27 điểm ở 17–30 | Miwiz tính từ bảng điểm [CHUẨN]: câu 17–30 có 11 câu 3 điểm và 3 câu 4 điểm (45 điểm); 24 điểm cần ít nhất 7 câu, 27 điểm cần tối đa 9 câu 3 điểm |
| Câu chốt -는 것이 좋다 | `01-topik1-nghe.md` mục E7 |
| Bảng từ báo ý kiến | Miwiz soạn, cột "Báo hiệu gì" là nhận xét của Miwiz, cần duyệt |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- 편하다: KRDICT "thoải mái". Bài ghi "tiện" (nghĩa dùng cho cách làm). Miwiz soạn.
- 걱정: KRDICT "nỗi lo". Bài ghi "sự lo lắng".
- 글쎄요: KRDICT "để xem đã..., xem nào". Bài ghi "ừm, để xem". Cùng nghĩa.
- Mẫu -는 게 어때요?: không phải mục riêng trong danh mục NIKL; ghép từ -는 것 (2급) và 어떻다 (1급). Ghi để người duyệt biết.

## Điểm cần người duyệt xem

- Câu mẫu 1 ② 잠을 많이 자야 됩니다: người nữ lo chuyện ngủ nhưng không nói phải ngủ nhiều. Xem có ai cãi là ý chính không.
- Câu mẫu 2: người nữ nói 부모님은 ... 좋아하시는 것 같아요 (ý kiến chung). Đáp án ② là lời khuyên; phương án không có mẫu -는 것 같다 nên không lộ.
- Câu mẫu 3: lượt cuối là của người nam (than mệt). Đáp án ở lượt 3. Đây là đòn bẩy "suy từ lý do" và vị trí câu chốt, theo design-guide.
- Vị trí đáp án: ④, ②, ①. Độ dài 74, 94, 90 chữ (giới hạn 65–129), 4 lượt; phương án trung bình 14,2; 13,8; 14,8 chữ (giới hạn 12,2–15,8).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 남자: 수미 씨, 저는 요즘 밤에 잠을 잘 못 자요. / 여자: 자기 전에 휴대폰을 오래 보지요? / 남자: 네, 침대에서 한 시간 정도 휴대폰으로 영화를 봐요. / 여자: 그러면 잠이 잘 안 와요. 자기 전에는 휴대폰을 안 보는 것이 좋아요. || ① 밤에 영화를 보면 재미있습니다. ② 잠을 많이 자야 됩니다. ③ 휴대폰으로 영화를 보는 것이 좋습니다. ④ 자기 전에는 휴대폰을 보지 않는 것이 좋습니다.
2. 남자: 어머니 생신 선물을 샀어요. 축하 메시지는 휴대폰으로 보내려고 해요. / 여자: 선물하고 같이 손으로 쓴 편지를 드리는 게 어때요? / 남자: 편지는 쓰기가 좀 어려워요. 무슨 말을 써야 돼요? / 여자: 길게 안 써도 돼요. 부모님은 직접 쓴 편지를 더 좋아하시는 것 같아요. || ① 편지는 길게 써야 합니다. ② 직접 쓴 편지를 드리는 것이 좋습니다. ③ 메시지는 휴대폰으로 보내는 것이 편합니다. ④ 생신 선물은 빨리 사야 합니다.
3. 여자: 민수 씨, 요즘 엘리베이터를 안 타고 계단으로 다녀요? / 남자: 네, 운동할 시간이 없어서 계단으로 걸어서 올라가요. / 여자: 좋은 생각이에요. 바쁠 때는 이렇게 생활 속에서 조금씩 운동하는 것이 좋아요. / 남자: 그런데 칠 층까지 올라가면 너무 힘들어요. || ① 생활 속에서 조금씩 운동하는 것이 좋습니다. ② 계단으로 다니면 너무 힘듭니다. ③ 운동은 시간을 정해서 해야 합니다. ④ 엘리베이터를 타는 것이 편합니다.
4. 아침을 먹는 것이 좋아요.
5. 같이 가는 게 어때요?
6. 집에서 먹는 게 더 좋은 것 같아요.
7. 너무 늦게 자지 마세요.
8. 길게 안 써도 돼요.
9. 건강에 좋기 때문에 걸어서 가요.
10. 운동을 하면 잠이 잘 와요.
11. 여자: 회사가 가까워서 저는 걸어서 다녀요. 걷는 것이 건강에 좋아요.
12. 회사가 가깝습니다.
13. 남자: 메시지가 편해요.
14. 여자: 저는 직접 만나서 이야기하는 것이 좋아요.
15. 메시지로 이야기하는 것이 편합니다.
16. 여자: 비싼 선물보다 마음이 더 중요해요.
17. 비싼 선물을 해야 합니다.
18. 여자: 아침을 먹고, 일찍 자고, 조금씩 걸어요. 이렇게 생활하는 것이 건강에 좋아요.
19. 아침을 꼭 먹어야 합니다.
20. 여자: 휴대폰을 오래 보면 눈이 아파요.
21. 눈이 아프면 병원에 가야 합니다.

## Lưu ý chung

- Bài cấp 2 là bài riêng: không chép câu mẫu của bài cấp 1 (đã đối chiếu bằng script, chỉ trùng câu lệnh chuẩn và câu xã giao cố định nêu ở trên nếu có).
- Bộ thẻ đề xuất 22 thẻ = số dòng bảng từ vựng + số dòng bảng ngữ pháp + số câu mẫu (mỗi câu hỏi một thẻ). Chưa tạo thẻ.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
