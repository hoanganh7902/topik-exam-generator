# Ghi chú duyệt: Phim tài liệu (Nghe 43–44) · TOPIK II cấp 3

Tệp: `cap3-nghe-cau43-44.json` → `cap3-nghe-cau43-44.html`. Kết quả `kiem_bai.py` (trần từ vựng 4):

```
== cap3-nghe-cau43-44.json: ĐẠT (0 lỗi, 4 cảnh báo) · từ trên cấp đã giải nghĩa: 흙 (4급), 드나들다 (4급), 숨 (4급), 새다 (4급)
  CB  Từ không có trong danh mục NIKL: 꿀벌 trong «Câu 43 có phương án ngắn, đối tượng thườ»
  CB  Từ không có trong danh mục NIKL: 옹기 trong «Câu 43 có phương án ngắn, đối tượng thườ»
  CB  Từ không có trong danh mục NIKL: 벌집 trong «꿀벌이 벌집으로 돌아온다.»
  CB  Từ không có trong danh mục NIKL: 시골집 trong «남자: 시골집 마당 한쪽에 크고 작은 그릇들이 모여 있다.»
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

- 꿀벌, 벌집, 옹기, 시골집: không có trong danh mục NIKL. 꿀벌, 옹기 là đối tượng của phim, phải có; 벌집, 시골집 là từ ghép dễ. Giữ.
- Từ cấp 4 đã có trong bảng: 흙, 드나들다, 숨, 새다.

## Nghĩa KRDICT bị lệch hoặc Miwiz chọn (cần duyệt)

- 동료: KRDICT "đồng liêu, đồng nghiệp". Bài thêm "bạn cùng nhóm" cho cách dùng với loài ong (Miwiz soạn).
- 기준: KRDICT "tiêu chuẩn". Bài thêm "mốc" cho cụm 해를 기준으로.
- 숨: KRDICT "sự hít thở". Bài ghi "hơi thở".
- 새다: dùng mục "rỉ, dột, xì" (có mục đồng âm "hửng sáng").

## Kiểm nội dung (cần người duyệt)

- Ong mật: gần thì nhảy vòng tròn, xa thì nhảy số 8; hướng của đoạn lắc chỉ hướng hoa so với mặt trời; thời gian lắc dài thì hoa xa. Đây là mô tả phổ biến của điệu nhảy ong. Bài viết ong mới "bay tới gần đó rồi tìm hoa" để không nói quá.
- 옹기: nung nhiệt cao, lỗ rất nhỏ cho khí qua, nước không rỉ, chôn chum kim chi xuống đất qua mùa đông. Là cách giải thích phổ biến về đồ gốm 옹기, viết đơn giản.
- Ngữ pháp 4급 dùng trong lời thuyết minh: -으며, -을수록; đã giải thích ở bảng ngữ pháp.

## Điểm cần người duyệt xem

- Câu 43 mẫu 2 ④ "음식을 보관하는 옹기의 특징": người duyệt xem có quá rộng không (bài cũng nói cách làm). Ba phương án còn lại sai rõ.
- Câu 44 hỏi theo khung "~에 대한 설명으로 맞는 것을 고르십시오" (design-guide: ~로/으로 맞는 것을 고르십시오).
- Độ dài: mẫu 1 244 chữ, mẫu 2 245 chữ (239–292); phương án TB 11.0 / 17.2 và 10.5 / 13.2 (8.8–23.2).
- Đáp án: mẫu 1: 43 ②, 44 ④; mẫu 2: 43 ④, 44 ②.

## Lưu ý chung

- Bộ thẻ đề xuất 20 thẻ = 12 từ + 6 ngữ pháp + 2 câu mẫu. Chưa tạo thẻ.
- Chưa có giải mù độc lập, chưa có giáo viên bản ngữ duyệt. Chưa đăng Miwiz.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án câu 1 | phương án câu 2`; các dòng sau là câu ví dụ trong bảng ngữ pháp, bảng bẫy.

1. 남자: 꽃이 가득 핀 언덕에서 꿀을 찾은 꿀벌 한 마리가 벌집으로 돌아온다. 그리고 다른 꿀벌들 앞에서 몸을 흔들며 춤을 추기 시작한다. 이 춤은 동료들에게 꽃이 있는 곳을 알려 주는 말과 같다. 꿀벌은 말을 할 수 없지만 춤으로 서로 이야기를 나누는 것이다. 꽃이 가까이 있으면 동그랗게 원을 그리며 돌고, 멀리 있으면 숫자 8 모양으로 움직인다. 이때 꿀벌이 몸을 흔들며 움직이는 방향은 해를 기준으로 한 꽃의 방향을 가리킨다. 그리고 몸을 흔드는 시간이 길수록 꽃까지의 거리가 멀다. 춤을 본 꿀벌들은 한 번도 가 본 적이 없는 곳이지만 그 근처까지 날아가서 꽃을 찾는다. 작은 꿀벌들은 이렇게 춤으로 정보를 나누며 함께 산다. || ① 꿀벌이 벌집을 짓는 과정 ② 꿀벌이 춤으로 정보를 전하는 방법 ③ 꽃이 피는 시기와 장소 ④ 꿀벌이 좋아하는 꽃의 종류 | ① 꽃이 멀리 있으면 동그랗게 원을 그리며 돈다. ② 몸을 흔드는 시간이 짧을수록 꽃까지의 거리가 멀다. ③ 꿀벌은 하루에 한 번만 춤을 춘다. ④ 춤을 추는 방향으로 꽃이 있는 쪽을 알린다.
2. 남자: 시골집 마당 한쪽에 크고 작은 그릇들이 모여 있다. 김치와 된장, 간장 같은 음식을 담아 두던 이 그릇을 '옹기'라고 부른다. 옹기는 흙으로 모양을 만든 뒤 높은 온도의 불에 구워 만든다. 겉으로 보기에는 구멍이 없어 보이지만 옹기에는 눈에 보이지 않는 아주 작은 구멍이 많다. 이 구멍으로 공기가 드나들기 때문에 옹기를 '숨 쉬는 그릇'이라고도 한다. 물은 밖으로 새지 않고 공기만 통하니, 안에 담긴 음식이 천천히 익고 오래 두어도 쉽게 상하지 않는다. 냉장고가 없던 옛날, 사람들은 이 그릇 덕분에 겨울 동안 먹을 음식을 오래 보관할 수 있었다. 특히 김치를 담은 옹기는 땅에 묻어 두어서 겨울에도 알맞은 온도를 지킬 수 있었다. || ① 김치를 맛있게 만드는 방법 ② 그릇을 만드는 흙의 종류 ③ 시골집 마당의 옛 모습 ④ 음식을 보관하는 옹기의 특징 | ① 낮은 온도의 불에 구워 만든다. ② 눈에 보이지 않는 작은 구멍이 많다. ③ 물이 밖으로 조금씩 새어 나온다. ④ 요즘에도 냉장고 대신 많이 쓰인다.
3. 꿀벌이 벌집으로 돌아온다.
4. 음식을 담아 두던 그릇
5. '숨 쉬는 그릇'이라고도 한다.
6. 구멍이 없어 보이지만
7. 몸을 흔들며 춤을 춘다.
8. 시간이 길수록 거리가 멀다.
9. 남자: 꿀벌 한 마리가 벌집으로 돌아온다.
10. 꿀벌이 벌집을 짓는 과정
11. 남자: 시골집 마당 한쪽에 크고 작은 그릇들이 모여 있다.
12. 시골집 마당의 옛 모습
13. 남자: 꽃이 가득 핀 언덕에서
14. 꿀벌이 좋아하는 꽃의 종류
15. 남자: 가까이 있으면 동그랗게 원을 그리며 돌고, 멀리 있으면 숫자 8 모양으로
16. 꽃이 멀리 있으면 원을 그리며 돈다.
17. 남자: 높은 온도의 불에 구워 만든다.
18. 낮은 온도의 불에 구워 만든다.
19. 남자: 냉장고가 없던 옛날
20. 요즘에도 냉장고 대신 많이 쓰인다.
21. 움직이는 방향은 ... 꽃의 방향을 가리킨다 → ④
22. 눈에 보이지 않는 아주 작은 구멍이 많다 → ②
