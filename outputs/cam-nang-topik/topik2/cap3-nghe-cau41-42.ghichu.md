# Ghi chú duyệt: Bài giảng (Nghe 41–42) · TOPIK II cấp 3

Tệp: `cap3-nghe-cau41-42.json` → `cap3-nghe-cau41-42.html`. Kết quả `kiem_bai.py` (trần từ vựng 4):

```
== cap3-nghe-cau41-42.json: ĐẠT (0 lỗi, 5 cảnh báo) · từ trên cấp đã giải nghĩa: 실험 (4급), 절반 (4급), 기본 (4급), 원리 (4급), 짐작 (4급), 목구멍 (4급)
  CB  Từ không có trong danh mục NIKL: 혀끝 trong «혀끝: đầu lưỡi»
  CB  Từ không có trong danh mục NIKL: 익히 trong «익히다»
  CB  Từ không có trong danh mục NIKL: 심리학자 trong «여자:  여러분, 오늘 새로 배운 단어를 일주일 뒤에도 기억할 수 있을까»
  CB  Từ không có trong danh mục NIKL: 뒷부분 trong «남자:  여러분, 'ㄱ'을 소리 내 보십시오. 혀의 뒷부분이 목구멍을 막»
  CB  Từ không có trong danh mục NIKL: 윗니 trong «남자:  여러분, 'ㄱ'을 소리 내 보십시오. 혀의 뒷부분이 목구멍을 막»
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

- 혀끝, 뒷부분, 윗니, 심리학자: từ ghép không có trong danh mục NIKL, các thành phần đều cấp thấp. Giữ.
- 익히: Kiwi tách 익히다 trong ô bảng. 익히다 có trong KRDICT (trung cấp). Giữ.
- Từ cấp 4 đã có trong bảng: 실험, 절반, 기본, 원리, 짐작, 목구멍.

## Nghĩa KRDICT bị lệch hoặc Miwiz chọn (cần duyệt)

- 익히다: KRDICT có hai mục (làm chín / làm cho quen). Bài dùng mục "làm cho quen", thêm "học thuộc" (Miwiz soạn).
- 기본: KRDICT "cái gốc, cái cơ bản". Bài ghi "cơ bản".
- 실험: KRDICT "thực nghiệm; thí nghiệm". Bài ghi "thí nghiệm".

## Kiểm nội dung (cần người duyệt)

- Mẫu 1 (trí nhớ): thí nghiệm "quên hơn một nửa sau một ngày, học lại thì quên chậm dần" viết theo hướng thí nghiệm đường cong quên nổi tiếng trong tâm lý học, không nêu tên người. "Ôn khi bắt đầu quên thì nhớ chắc hơn" là cách nói đơn giản cho người học. Không có số liệu chính xác.
- Mẫu 2 (chữ Hàn): ㄱ (lưỡi chặn cổ họng), ㅁ (miệng), ㅅ (răng), ㅇ (cổ họng), thêm nét khi âm mạnh hơn (ㄱ → ㅋ, ㄴ → ㄷ) theo cách giải thích phổ biến của 훈민정음 해례. **ㄴ: bài viết "đầu lưỡi chạm phía sau răng trên"** vì 잇몸 (lợi) là từ 5급; cách giải thích gốc là đầu lưỡi chạm lợi trên (舌附上腭). Người duyệt xem có chấp nhận cách nói đơn giản này không.
- Mẫu 2 tránh từ 자음 (5급), dùng 기본 글자, 글자.

## Điểm cần người duyệt xem

- Câu 41 mẫu 1 ①: chi tiết gần đúng ("대부분" so với "절반 이상"), gắn D1.
- Câu 41 mẫu 1 ④: gắn D6 (ý của một ví dụ: học dồn trước ngày thi).
- Câu 42 mẫu 1 ②: gắn C4 (bài không nói đối tượng thí nghiệm).
- Độ dài: mẫu 1 240 chữ, mẫu 2 225 chữ (224–292); phương án TB 20.8 / 20.8 và 18.2 / 18.0 (15–21.2).
- Đáp án: mẫu 1: 41 ②, 42 ③; mẫu 2: 41 ③, 42 ④.

## Lưu ý chung

- Bộ thẻ đề xuất 20 thẻ = 12 từ + 6 ngữ pháp + 2 câu mẫu. Chưa tạo thẻ.
- Chưa có giải mù độc lập, chưa có giáo viên bản ngữ duyệt. Chưa đăng Miwiz.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án câu 1 | phương án câu 2`; các dòng sau là câu ví dụ trong bảng ngữ pháp, bảng bẫy.

1. 여자: 여러분, 오늘 새로 배운 단어를 일주일 뒤에도 기억할 수 있을까요? 한 심리학자가 실험을 해 보니 사람들은 새로 배운 내용의 절반 이상을 하루 만에 잊어버렸습니다. 그런데 같은 내용을 다시 공부하면 잊어버리는 속도가 점점 느려졌습니다. 한 번에 세 시간 동안 공부하는 것보다 하루 뒤, 일주일 뒤, 한 달 뒤에 나누어서 다시 보는 것이 훨씬 오래 기억에 남습니다. 잊어버리기 시작할 때 다시 보면 기억이 더 단단해지기 때문입니다. 시험 전날 밤에 외운 내용이 시험이 끝나면 금방 사라지는 것도 이런 이유입니다. 그러니까 오래 기억하려면 한 번에 많이 공부하기보다 시간을 나누어서 여러 번 복습해야 합니다. || ① 사람들은 새로 배운 내용을 하루 만에 대부분 잊어버린다. ② 오래 기억하려면 시간을 나누어 여러 번 복습해야 한다. ③ 공부는 한 번에 오래 하는 것이 효과가 크다. ④ 시험 전날에는 새로운 내용을 외우지 않는 것이 좋다. | ① 같은 내용을 다시 공부해도 잊어버리는 속도는 같다. ② 이 실험은 시험 준비를 하는 학생들만 대상으로 했다. ③ 잊어버리기 시작할 때 복습하면 기억이 더 단단해진다. ④ 하루에 세 시간씩 공부하면 기억이 오래 남는다.
2. 남자: 여러분, 'ㄱ'을 소리 내 보십시오. 혀의 뒷부분이 목구멍을 막지요? 'ㄱ'은 바로 이때의 혀 모양을 보고 만든 글자입니다. 'ㄴ'은 혀끝이 윗니 뒤쪽에 닿는 모양, 'ㅁ'은 입의 모양, 'ㅅ'은 이의 모양, 'ㅇ'은 목구멍의 모양을 보고 만들었습니다. 한글은 이렇게 소리를 낼 때의 모양을 보고 다섯 개의 기본 글자를 만들었습니다. 그리고 소리가 세지면 이 기본 글자에 선을 하나씩 더했습니다. 'ㄱ'에 선을 하나 더하면 'ㅋ'이 되고, 'ㄴ'에 선을 더하면 'ㄷ'이 되는 것처럼요. 그래서 글자의 모양만 보아도 소리가 나는 곳을 짐작할 수 있습니다. 한글을 처음 배우는 외국인들도 이 원리를 알면 글자를 훨씬 쉽고 빨리 익힐 수 있습니다. || ① 외국인에게 한글은 배우기 어려운 글자이다. ② 'ㄱ'에 선을 하나 더하면 'ㅋ'이 된다. ③ 한글의 기본 글자는 소리를 낼 때의 모양을 보고 만들었다. ④ 한글을 빨리 익히려면 소리를 크게 내서 읽어야 한다. | ① 한글의 기본 글자는 모두 일곱 개이다. ② 'ㅁ'은 이의 모양을 보고 만든 글자이다. ③ 글자의 모양으로는 소리가 나는 곳을 알기 어렵다. ④ 소리가 세지면 기본 글자에 선을 더해서 글자를 만들었다.
3. 실험을 해 보니 금방 잊어버렸습니다.
4. 속도가 느려졌습니다.
5. 오래 기억하려면 복습해야 합니다.
6. 기억이 단단해지기 때문입니다.
7. 'ㅋ'이 되는 것처럼요.
8. 기억할 수 있을까요?
9. 여자: 새로 배운 내용의 절반 이상을 하루 만에 잊어버렸습니다.
10. 사람들은 새로 배운 내용을 하루 만에 대부분 잊어버린다.
11. 여자: 시험 전날 밤에 외운 내용은 ... 금방 사라집니다.
12. 시험 전날에는 새로운 내용을 외우지 않는 것이 좋다.
13. 여자: 한 번에 많이 공부하기보다 ... 여러 번 복습해야 합니다.
14. 공부는 한 번에 오래 하는 것이 효과가 크다.
15. 남자: 'ㅁ'은 입의 모양, 'ㅅ'은 이의 모양
16. 'ㅁ'은 이의 모양을 보고 만든 글자이다.
17. 남자: 다섯 개의 기본 글자
18. 한글의 기본 글자는 모두 일곱 개이다.
19. 여자: 한 번에 세 시간 동안 공부하는 것보다
20. 하루에 세 시간씩 공부하면 기억이 오래 남는다.
21. 잊어버리기 시작할 때 다시 보면 기억이 더 단단해지기 때문입니다 → ③
22. 소리가 세지면 기본 글자에 선을 하나씩 더했습니다 → ④
