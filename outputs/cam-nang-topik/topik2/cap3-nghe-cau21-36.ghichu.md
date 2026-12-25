# Ghi chú duyệt: Nghe một đoạn, trả lời hai câu hỏi (Nghe 21–36) · TOPIK II cấp 3

Tệp: `cap3-nghe-cau21-36.json` → `cap3-nghe-cau21-36.html`. Kết quả `kiem_bai.py` (trần từ vựng 4):

```
== cap3-nghe-cau21-36.json: ĐẠT (0 lỗi, 1 cảnh báo) · từ trên cấp đã giải nghĩa: 온라인 (4급), 운영 (4급), 이용자 (4급), 인정 (4급), 비판 (4급), 상대 (4급), 세금 (4급)
  CB  Từ không có trong danh mục NIKL: 겉모양 trong «여자:  사장님께서는 모양이 예쁘지 않은 채소만 모아서 팔고  . 이 일»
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

- 겉모양: không có trong danh mục NIKL (từ ghép 겉 + 모양, đều dễ). Giữ.
- Từ cấp 4 đã có trong bảng từ vựng kèm nghĩa: 온라인, 운영, 이용자, 인정, 비판, 상대, 세금.

## Nghĩa KRDICT bị lệch hoặc Miwiz chọn (cần duyệt)

- 농사: KRDICT "việc trồng trọt, việc canh tác". Bài ghi "việc làm nông" (Miwiz soạn).
- 상대: KRDICT "đối mặt, đối tượng; đối phương". Bài ghi "đối phương, người kia".
- 인정: KRDICT có hai mục (tình người / sự thừa nhận); bài dùng mục "sự thừa nhận, công nhận".
- 조사: KRDICT có nhiều mục đồng âm (điếu văn, trợ từ); bài dùng "sự điều tra", thêm "khảo sát" (Miwiz soạn).

## Điểm cần người duyệt xem

- Câu 22 ④ "여자는 회의를 한 달에 한 번 하자고 했다": bẫy đổi số dựa trên 주간 회의 (họp tuần). Người duyệt xem có bị hiểu nhầm với "다음 달부터" không.
- Câu 32 ④ "늦게까지 일할 직원들을 걱정하고 있다": gắn K4. Người nam nhắc tuyển thêm nhân viên như một khoản chi phí, không tỏ lo cho họ.
- Câu 31 ① "이용 시간을 늘리면 안 된다": gắn D3 (người nam không phản đối, chỉ muốn thử trước). Có thể coi là D4 (quá mạnh).
- Bảng bẫy: hai dòng E3 (câu 27) và B6 (câu 23, 29, 35) chỉ mô tả bằng tiếng Việt, không có câu mẫu tương ứng; bài chỉ có câu mẫu cho 21–22, 25–26, 31–32.
- "Phép tính: đúng 15 câu trong 1–20 thì cần thêm khoảng 5 câu" là phép tính từ con số 20 câu (chia đều), không phải quy định.
- Độ dài: 21–22 189 chữ (163–194), phương án TB 15.2 / 14.5 (13.5–16); 25–26 221 chữ (208–282), 18.5 / 17.5 (15–20); 31–32 232 chữ (203–251), 19.0 / 17.8 (12.8–22.8). Đếm bằng script, không tính nhãn 여자/남자.
- Đáp án: 21 ③, 22 ①, 25 ②, 26 ④, 31 ④, 32 ①.

## Lưu ý chung

- Bộ thẻ đề xuất 25 thẻ = 15 từ + 7 ngữ pháp + 3 câu mẫu (cùng cách đếm với bài 17–20). Chưa tạo thẻ.
- Đáp án do Miwiz tự giải lại; chưa có người giải mù độc lập, chưa có giáo viên bản ngữ duyệt. Chưa đăng Miwiz.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án câu 1 | phương án câu 2`; các dòng sau là câu ví dụ trong bảng ngữ pháp, bảng bẫy.

1. 여자: 부장님, 다음 달부터 주간 회의를 온라인으로 하면 어떨까요? 다른 층 직원들은 회의실까지 오는 데 시간이 걸리잖아요. / 남자: 그 방법도 생각해 봤어요. 그런데 지난번에 온라인으로 회의했을 때 몇 사람만 계속 말하고 다른 사람들은 의견을 거의 내지 않았어요. / 여자: 그건 처음이라서 그랬을 거예요. 몇 번 하면 익숙해질 거예요. / 남자: 글쎄요. 저는 회의는 얼굴을 보면서 하는 게 좋다고 생각해요. 서로 얼굴을 봐야 편하게 의견을 낼 수 있거든요. 대신 회의 시간을 한 시간에서 삼십 분으로 줄여 봅시다. || ① 회의 시간을 줄이는 것이 가장 중요하다. ② 온라인 회의를 하면 시간을 아낄 수 있다. ③ 회의는 얼굴을 보면서 하는 것이 좋다. ④ 회의에서는 몇 사람만 말해도 된다. | ① 온라인 회의 때 의견이 적게 나왔다. ② 남자는 온라인 회의를 한 적이 없다. ③ 여자가 회의 시간을 줄이자고 했다. ④ 여자는 회의를 한 달에 한 번 하자고 했다.
2. 여자: 사장님께서는 모양이 예쁘지 않은 채소만 모아서 팔고 계시는데요. 이 일을 어떻게 시작하시게 되었어요? / 남자: 제가 농사를 지어 보니까 모양이 조금 달라서 팔지 못하고 버리는 채소가 생각보다 많았어요. 크기가 작거나 모양이 고르지 않아도 맛과 영양은 다른 채소와 똑같거든요. 그래서 근처 마을에서 이런 채소를 모아 시장 가격보다 30% 정도 싸게 팔기 시작했어요. 처음에는 사는 사람이 거의 없었는데 지금은 한 달에 천 명 넘게 주문을 하세요. 저는 채소를 고를 때 겉모양보다 맛과 신선함을 먼저 봐야 한다고 생각해요. 그래야 버려지는 음식도 줄일 수 있으니까요. || ① 채소는 시장보다 인터넷에서 사는 것이 좋다. ② 채소는 겉모양보다 맛과 신선함을 보고 골라야 한다. ③ 모양이 예쁜 채소가 맛과 영양도 더 좋다. ④ 농사를 지으면 팔지 못하는 채소가 많이 생긴다. | ① 이 가게는 채소를 시장 가격보다 50% 싸게 판다. ② 남자는 채소 가게를 하다가 농사를 시작했다. ③ 크기가 작은 채소는 영양이 조금 부족하다. ④ 처음보다 지금 채소를 사는 사람이 많아졌다.
3. 여자: 요즘 퇴근 후에 도서관을 이용하고 싶어 하는 직장인이 많은데요. 공공 도서관을 밤 열한 시까지 여는 것에 대해 어떻게 생각하십니까? / 남자: 이용하는 사람들에게는 편리하겠지요. 하지만 늦게까지 문을 열면 직원을 더 뽑아야 하고 전기 요금도 많이 듭니다. 먼저 밤에 도서관을 이용할 사람의 수를 조사해 봐야 합니다. / 여자: 그래도 시민들이 낸 세금으로 운영하는 시설인데 시민들이 원하는 시간에 문을 여는 게 맞지 않을까요? / 남자: 그 말씀도 맞습니다. 그래서 저는 모든 도서관이 아니라 이용자가 많은 몇 곳에서 먼저 늦게까지 열어 보면 좋겠습니다. 이용하는 사람이 많으면 그때 늘려도 늦지 않습니다. || ① 공공 도서관의 이용 시간을 늘리면 안 된다. ② 직장인을 위해 모든 도서관을 늦게까지 열어야 한다. ③ 도서관을 늦게까지 열면 전기 요금이 많이 든다. ④ 몇 곳에서 먼저 운영해 본 뒤에 늘리는 것이 좋다. | ① 상대의 의견을 일부 인정하면서 다른 방법을 제안하고 있다. ② 상대의 의견에 모두 찬성하고 있다. ③ 도서관 운영 방식을 강하게 비판하고 있다. ④ 늦게까지 일할 직원들을 걱정하고 있다.
4. 회의실까지 시간이 걸리잖아요.
5. 맛은 똑같거든요.
6. 얼굴을 봐야 의견을 낼 수 있어요.
7. 크기가 작아도 맛은 같아요.
8. 대신 회의 시간을 줄여 봅시다.
9. 먼저 열어 보면 좋겠습니다.
10. 제안하고 있다.
11. 온라인 회의를 하면 시간을 아낄 수 있다.
12. 도서관을 늦게까지 열면 전기 요금이 많이 든다.
13. 모양이 예쁜 채소가 맛과 영양도 더 좋다.
14. 여자가 회의 시간을 줄이자고 했다.
15. 시장 가격보다 50% 싸게 판다.
16. 채소 가게를 하다가 농사를 시작했다.
17. 상대의 의견에 모두 찬성하고 있다.
18. 도서관 운영 방식을 강하게 비판하고 있다.
