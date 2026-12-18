# Ghi chú duyệt: Nghe một đoạn, trả lời hai câu hỏi (Nghe 25–30) · TOPIK I cấp 2

Tệp: `cap2-nghe-cau25-30.json` → `cap2-nghe-cau25-30.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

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
| Bẫy | [TK họ E, B, C] (`design-guide/pbt/chung.md` mục 4); mỗi phương án sai gắn một chiến lược của họ |
| Mục "Vì sao cần nhóm này": đúng 13 câu ở 1–16 = 43–46 điểm; cần 24–27 điểm ở 17–30 | Miwiz tính từ bảng điểm [CHUẨN]: câu 17–30 có 11 câu 3 điểm và 3 câu 4 điểm (45 điểm); 24 điểm cần ít nhất 7 câu, 27 điểm cần tối đa 9 câu 3 điểm |
| Bảng từ của thông báo, mục đích, lý do | Từ cấp ≤ 2 trong [NIKL]; cột "Gặp ở đâu" Miwiz soạn |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- 그만두다: KRDICT "bỏ dở, từ bỏ". Bài ghi "thôi, nghỉ (việc)" theo bối cảnh. Miwiz soạn.
- 정도: KRDICT "mức độ". Bài ghi "khoảng" (dùng sau số: 한 달 정도). Miwiz soạn.
- 사장님: KRDICT "giám đốc (của cửa hàng hoặc công ty)". Bài ghi "chủ cửa hàng, giám đốc".
- 평소: KRDICT "thường khi, thường ngày". Bài ghi "lúc bình thường".
- 들어 있다: cụm, KRDICT không có mục riêng. Nghĩa do Miwiz soạn.

## Điểm cần người duyệt xem

- Thông báo câu mẫu 1: viết 새 책상과 의자로 바꿉니다 (lặp từ) vì 새것 không có trong danh mục. Đã bỏ câu xin lỗi 불편을 드려서 죄송합니다 vì bộ tách từ đọc 죄송 là từ ngoài danh mục. Người duyệt xem thông báo còn tự nhiên không.
- Câu 25 ④ 일 층에서 책을 빌려 주려고: giải là chi tiết phụ (E5). Xem có ai cãi là một mục đích của thông báo không.
- Câu 27 ② 여자의 새 아르바이트 자리: người nữ chưa nhận việc, chỉ đang tìm. Xem cách nói này có hợp không.
- Câu 28 ③ 여자는 내일 카페에 가 봅니다 (đáp án là hôm nay). Đã tránh 주말 vì không biết hôm nay có phải cuối tuần.
- Câu 29: hội thoại không nói thẳng "đến để gửi", người nữ nói 소포를 보내고 싶어요 ngay lượt đầu. Đáp án ④ 동생에게 소포를 보내려고.
- Độ dài: thông báo 118 chữ (giới hạn 117–141); hội thoại 27–28 152 chữ, 6 lượt (135–196); hội thoại 29–30 176 chữ, 6 lượt (171–230). Phương án trung bình: câu 25 12,0; câu 26 15,8; câu 27 9,3; câu 28 15,5; câu 29 12,0; câu 30 13,0 chữ.
- Vị trí đáp án: 25 ①, 26 ③, 27 ②, 28 ④, 29 ④, 30 ②.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 여자: 도서관을 이용하시는 여러분, 안녕하십니까? 다음 주 월요일부터 수요일까지 삼 층의 책상과 의자를 새 책상과 의자로 바꿉니다. 그동안 삼 층에는 아무도 들어갈 수 없습니다. 하지만 일 층에서는 평소처럼 책을 빌리고 돌려줄 수 있습니다. 목요일부터는 삼 층도 다시 이용할 수 있습니다. 감사합니다. || 25. 여자가 왜 이 이야기를 하고 있는지 고르십시오. || ① 삼 층을 쓸 수 없는 날을 알려 주려고 ② 새 책상과 의자를 팔려고 ③ 도서관 이용 방법을 물어보려고 ④ 일 층에서 책을 빌려 주려고
2. 26. 들은 내용과 같은 것을 고르십시오. || ① 삼 층은 목요일까지 이용할 수 없습니다. ② 책상을 바꾸는 동안에는 책을 빌릴 수 없습니다. ③ 일 층에서 책을 돌려줄 수 있습니다. ④ 도서관은 다음 주에 문을 닫습니다.
3. 남자: 수미 씨, 요즘 주말에 아르바이트를 해요? / 여자: 아니요, 지난달에 그만뒀어요. 학교에서 너무 멀어서 힘들었어요. / 남자: 그럼 우리 학교 앞 카페는 어때요? 주말에 일할 사람을 찾는 것 같아요. / 여자: 정말요? 그런데 저는 카페에서 일한 적이 없어요. / 남자: 괜찮아요. 처음에는 사장님이 친절하게 가르쳐 줘요. 일도 어렵지 않아요. 제 친구도 거기에서 일했어요. / 여자: 그래요? 그럼 오늘 수업이 끝나고 한번 가 볼게요. 고마워요. || 27. 두 사람이 무엇에 대해 이야기를 하고 있는지 고르십시오. || ① 학교까지 가는 방법 ② 여자의 새 아르바이트 자리 ③ 카페 사장님의 성격 ④ 오늘 수업이 끝나는 시간
4. 28. 들은 내용과 같은 것을 고르십시오. || ① 여자는 지금 주말에 아르바이트를 합니다. ② 남자는 카페에서 일한 적이 없습니다. ③ 여자는 내일 카페에 가 봅니다. ④ 남자의 친구는 학교 앞 카페에서 일했습니다.
5. 남자: 어서 오세요. 무슨 일로 오셨어요? / 여자: 베트남에 있는 동생한테 소포를 보내고 싶어요. 동생 생일이 다음 주 금요일이에요. / 남자: 네, 이 종이에 동생 이름하고 주소를 써 주세요. 상자 안에 뭐가 들어 있어요? / 여자: 한국 화장품하고 옷이 들어 있어요. 금요일 전에 도착할 수 있어요? / 남자: 배로 보내면 한 달 정도 걸리고, 비행기로 보내면 일주일 정도 걸려요. 비행기로 보내면 이만 오천 원이에요. / 여자: 조금 비싸지만 생일 전에 받아야 돼요. 비행기로 보내 주세요. 카드로 계산해도 돼요? || 29. 여자가 이곳에 온 이유를 고르십시오. || ① 동생에게 줄 선물을 사려고 ② 동생이 보낸 소포를 찾으려고 ③ 베트남에 가는 비행기 표를 사려고 ④ 동생에게 소포를 보내려고
6. 30. 들은 내용과 같은 것을 고르십시오. || ① 여자는 소포를 배로 보냅니다. ② 동생의 생일은 다음 주입니다. ③ 상자 안에는 책이 들어 있습니다. ④ 비행기로 보내면 한 달 정도 걸립니다.
7. 시간을 알려 주려고 전화했어요.
8. 책상을 바꾸는 동안에 못 들어가요.
9. 일 층은 평소처럼 문을 엽니다.
10. 카페에서 일한 적이 없어요.
11. 일할 사람을 찾는 것 같아요.
12. 수업이 끝나고 가 볼게요.
13. 비행기로 보내면 빨라요.
14. 동생한테 소포를 보내고 싶어요.
15. 삼 층에는 들어갈 수 없습니다.
16. 일 층에서는 책을 빌릴 수 있습니다.
17. 사장님이 친절하게 가르쳐 줘요.
18. 배로 보내면 한 달, 비행기로 보내면 일주일 정도 걸려요.
19. 비행기로 보내면 한 달 정도 걸립니다.
20. 카페는 일할 사람을 찾았습니다.

## Lưu ý chung

- Bài cấp 2 là bài riêng: không chép câu mẫu của bài cấp 1 (đã đối chiếu bằng script, chỉ trùng câu lệnh chuẩn và câu xã giao cố định nêu ở trên nếu có).
- Bộ thẻ đề xuất 24 thẻ = số dòng bảng từ vựng + số dòng bảng ngữ pháp + số câu mẫu (mỗi câu hỏi một thẻ). Chưa tạo thẻ.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
