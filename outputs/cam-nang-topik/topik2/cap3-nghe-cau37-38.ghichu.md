# Ghi chú duyệt: Chương trình giáo dưỡng (Nghe 37–38) · TOPIK II cấp 3

Tệp: `cap3-nghe-cau37-38.json` → `cap3-nghe-cau37-38.html`. Kết quả `kiem_bai.py` (trần từ vựng 4):

```
== cap3-nghe-cau37-38.json: ĐẠT (0 lỗi, 0 cảnh báo) · từ trên cấp đã giải nghĩa: 교양 (4급), 오히려 (4급)
```

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Số câu, mỗi câu 2 điểm, câu 21–50 phát 2 lần | [CHUẨN] `standard/pbt/PBT-standard.md`; `03-topik2-nghe.md` mục A1 |
| Câu lệnh, câu giới thiệu, loại câu hỏi từng câu, số lượt, độ dài chữ Hàn, độ dài phương án, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik2-nghe.md` mục của nhóm; câu lệnh chép nguyên văn |
| Cấp 3 = 120/300; Nghe khoảng 40/100 = 20 câu (chia đều) | `03-topik2-nghe.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc (cấp 3: câu 1–20; câu 37–50 thuộc vùng cần chắc của cấp 6) | `03-topik2-nghe.md` mục A4 (Miwiz suy, không phải quy định) |
| Năng lực cần có | [TC-NIIED] `03-topik2-nghe.md` mục A3 |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược của họ, ghi trong ngoặc ở bảng giải |
| Lần nghe 1 nắm ý, lần nghe 2 xác nhận; không để trống | [TT] `03-topik2-nghe.md` mục E1. Chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Công thức các bước, kinh nghiệm, mẹo | Miwiz soạn, dựa trên `03-topik2-nghe.md` mục E8–E9 ([TT], [WEB], [UDEMY] là nguồn B–C) |
| Ghi chú 3 dòng (ý chính, ví dụ, kết luận) | `03-topik2-nghe.md` mục C1 (ghi cho cấp 5–6); bài này đưa xuống cho người nhắm cấp 3 làm quen, là gợi ý của Miwiz |
| Luyện mỗi ngày: chép chính tả, đọc đuổi, ôn giãn cách, sổ lỗi | `03-topik2-nghe.md` mục C1, C2 ([NC-SH], [NC-GD]) |
| Lộ trình, 45–60 phút mỗi ngày | `03-topik2-nghe.md` mục B2 (gợi ý của Miwiz) |
| Đề để luyện, nghe ngoài đề | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz; nguồn ngoài đề chỉ nêu loại (kênh chính thức của đài, trường) theo mục C3 |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py` |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi` |

## Ngữ pháp trong câu mẫu

- Đã tránh `-는다는 / -다는 / -자는 / -이라는` (dạng định ngữ trích dẫn) vì danh mục NIKL xếp **6급**; thay bằng `-는다고 하는`, `-으면 좋겠다` hoặc tách câu.
- Câu lệnh chuẩn chứa 대담, 강연, 다큐멘터리 (5급) được giữ nguyên văn. Để `kiem_bai.py` không tính các từ này, câu giới thiệu đặt chung với câu hỏi (chuỗi có 고르십시오) trong trường `hoi`, nên trên trang câu giới thiệu hiện ngay trên câu hỏi, sau lời thoại.
## Cảnh báo kiểm máy còn giữ

- Không còn cảnh báo ngoài hai từ cấp 4 đã có trong bảng từ vựng: 교양, 오히려.

## Nghĩa KRDICT bị lệch hoặc Miwiz chọn (cần duyệt)

- 교양: KRDICT "học thức, tri thức, kiến thức chung". Bài ghi "học thức, kiến thức chung"; tên dạng "chương trình giáo dưỡng" theo cách gọi trong `03-topik2-nghe.md` mục D2.
- 맑다: KRDICT "trong; trong xanh". Bài thêm "tỉnh táo" cho cụm 머리가 맑아지다 (Miwiz soạn).
- 주의: dùng mục "sự chú ý, sự lưu ý" (có mục đồng âm "chủ nghĩa").

## Điểm cần người duyệt xem

- Ngữ pháp `-기 쉽다`, `-는 경우` không có trong danh mục ngữ pháp NIKL (là cụm từ vựng + ngữ pháp); bảng không ghi cấp.
- Nội dung giấc ngủ trưa (20 phút, trước 3 giờ chiều) là lời khuyên phổ biến, viết cho câu mẫu; dòng nguồn ghi "chỉ để luyện nghe, không thay lời khuyên y tế". Người duyệt xem có cần bỏ con số không.
- Câu 37 mẫu 2 ① "첫 달이 무료인 서비스에는 가입하지 않는 것이 좋다": gắn D4 (quá mạnh).
- Câu 37 mẫu 2 ③: gắn D5 (dùng từ của câu hỏi người dẫn). Người dẫn không nói "tiện hơn", nên không phải D2.
- Độ dài: mẫu 1 203 chữ, mẫu 2 206 chữ (195–268); phương án TB 19.5 / 18.2 và 21.5 / 18.5 (17.2–22.2).
- Đáp án: mẫu 1: 37 ①, 38 ②; mẫu 2: 37 ④, 38 ③.

## Lưu ý chung

- Bộ thẻ đề xuất 20 thẻ = 12 từ + 6 ngữ pháp + 2 câu mẫu. Chưa tạo thẻ.
- Chưa có giải mù độc lập, chưa có giáo viên bản ngữ duyệt. Chưa đăng Miwiz.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án câu 1 | phương án câu 2`; các dòng sau là câu ví dụ trong bảng ngữ pháp, bảng bẫy.

1. 남자: 점심을 먹고 나면 졸릴 때가 많은데요. 낮잠을 자면 밤에 잠이 잘 안 온다고 하는 사람도 있습니다. 낮잠, 자도 괜찮을까요? / 여자: 네, 낮잠은 방법만 잘 지키면 오히려 도움이 됩니다. 오후에 20분 정도 짧게 자면 머리가 맑아지고 일에 더 집중할 수 있습니다. 문제는 한 시간 넘게 오래 자는 경우입니다. 이렇게 오래 자면 깊은 잠에 빠져서 일어난 뒤에도 몸이 무겁고, 밤에 잠이 잘 오지 않을 수 있습니다. 또 오후 세 시가 지나서 자는 낮잠도 밤잠을 방해할 수 있습니다. 그러니까 낮잠은 오후 세 시 전에, 20분 정도만 짧게 자는 것이 좋습니다. || ① 낮잠은 이른 오후에 20분 정도만 자는 것이 좋다. ② 밤에 잠을 잘 자려면 낮잠을 자지 않는 것이 좋다. ③ 점심을 먹은 후에 졸린 것은 건강에 문제가 있기 때문이다. ④ 낮잠을 오래 자면 일어난 뒤에도 몸이 무겁다. | ① 낮잠은 40분 정도 자는 것이 가장 좋다. ② 오후 세 시가 지나서 자는 낮잠은 밤잠을 방해할 수 있다. ③ 남자는 매일 점심을 먹고 한 시간씩 낮잠을 잔다. ④ 낮잠을 짧게 자면 일에 집중하기가 더 어렵다.
2. 남자: 요즘은 음악이나 영화를 매달 돈을 내고 이용하는 서비스가 많은데요. 이런 서비스를 이용할 때 주의할 점이 있을까요? / 여자: 네, 이런 서비스는 첫 달은 무료인 경우가 많아서 가볍게 가입했다가 잊어버리기 쉽습니다. 무료 기간이 끝나면 매달 돈이 자동으로 나가는데, 금액이 크지 않아서 모르고 지나가는 거지요. 제가 상담한 분들 가운데에도 이런 서비스를 다섯 개 넘게 이용하면서 실제로는 한두 개만 쓰는 분이 많았습니다. 그래서 한 달에 한 번은 카드로 나간 돈을 확인하고, 쓰지 않는 서비스는 바로 정리하는 것이 좋습니다. || ① 첫 달이 무료인 서비스에는 가입하지 않는 것이 좋다. ② 금액이 크지 않은 서비스는 신경 쓰지 않아도 된다. ③ 음악이나 영화는 매달 돈을 내고 이용하는 것이 편하다. ④ 매달 한 번은 확인해서 쓰지 않는 서비스를 정리해야 한다. | ① 이런 서비스는 모두 첫 달이 무료이다. ② 여자는 이런 서비스를 다섯 개 넘게 이용하고 있다. ③ 무료 기간이 끝나면 매달 돈이 자동으로 나가게 된다. ④ 금액이 커서 돈이 나가는 것을 쉽게 알 수 있다.
3. 그러니까 · 그래서 · 따라서 + -는 것이 좋습니다 · -어야 합니다 · -을 필요가 있습니다
4. 잘 자려면 낮잠을 짧게 자야 해요.
5. 가입했다가 잊어버렸어요.
6. 머리가 맑아져요.
7. 잠이 안 온다고 해요.
8. 잊어버리기 쉬워요.
9. 오래 자는 경우가 문제예요.
10. 여자: 이렇게 오래 자면 ... 일어난 뒤에도 몸이 무겁고
11. 낮잠을 오래 자면 일어난 뒤에도 몸이 무겁다.
12. 여자: 낮잠은 방법만 잘 지키면 오히려 도움이 됩니다.
13. 밤에 잠을 잘 자려면 낮잠을 자지 않는 것이 좋다.
14. 여자: 쓰지 않는 서비스는 바로 정리하는 것이 좋습니다.
15. 첫 달이 무료인 서비스에는 가입하지 않는 것이 좋다.
16. 여자: 20분 정도 짧게 자면
17. 낮잠은 40분 정도 자는 것이 가장 좋다.
18. 여자: 제가 상담한 분들 가운데에도 ... 다섯 개 넘게 이용하면서
19. 여자는 이런 서비스를 다섯 개 넘게 이용하고 있다.
20. 여자: 첫 달은 무료인 경우가 많아서
21. 이런 서비스는 모두 첫 달이 무료이다.
22. 오후 세 시가 지나서 자는 낮잠도 밤잠을 방해할 수 있습니다 → ②
23. 무료 기간이 끝나면 매달 돈이 자동으로 나가는데 → ③
