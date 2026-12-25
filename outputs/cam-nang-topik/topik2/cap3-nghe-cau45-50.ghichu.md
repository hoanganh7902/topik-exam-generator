# Ghi chú duyệt: Bài giảng và thái độ người nói (Nghe 45–50) · TOPIK II cấp 3

Tệp: `cap3-nghe-cau45-50.json` → `cap3-nghe-cau45-50.html`. Kết quả `kiem_bai.py` (trần từ vựng 4):

```
== cap3-nghe-cau45-50.json: ĐẠT (0 lỗi, 4 cảnh báo) · từ trên cấp đã giải nghĩa: 지적 (4급), 요구 (4급), 비판 (4급), 개선 (4급), 한계 (4급), 강조 (4급), 가치 (4급), 단계 (4급), 아예 (4급), 기록 (4급), 빗물 (4급), 쇠 (4급), 주장 (4급)
  CB  Từ không có trong danh mục NIKL: 아쉬워하다 trong «기록이 일부만 남은 것을 아쉬워하고 있다.»
  CB  Từ không có trong danh mục NIKL: 뜨거워지다 trong «여자:  여름에 도시가 주변 지역보다 더 더운 이유는 무엇일까요? 도시에»
  CB  Từ không có trong danh mục NIKL: 구체 trong «구체적인 예를 들어 지붕 정원의 효과를 설명하고 있다.»
  CB  Từ không có trong danh mục NIKL: 그전 trong «남자:  조선 시대에는 농사가 나라의 가장 큰 일이었기 때문에 비가 얼마»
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

- 아쉬워하다, 뜨거워지다: dạng phái sinh của 아쉽다, 뜨겁다 (cấp thấp). Giữ.
- 구체(적): không có trong danh mục NIKL; cụm 구체적인 예를 들다 là phương án cách nói hay gặp. Giữ.
- 그전: từ ghép dễ. Giữ.
- Từ cấp 4 đã có trong bảng: 지적, 요구, 비판, 개선, 한계, 강조, 가치, 단계, 아예, 기록, 빗물, 쇠, 주장.

## Nghĩa KRDICT bị lệch hoặc Miwiz chọn (cần duyệt)

- 지적: dùng mục trung cấp "sự chỉ ra; sự chỉ trích" (có mục đồng âm "hiểu biết").
- 주장: dùng mục trung cấp "chủ trương"; bài thêm "khẳng định" (Miwiz soạn).
- 아예: KRDICT "trước, từ đầu; hoàn toàn, tuyệt nhiên". Bài ghi "hẳn, hoàn toàn".
- 쇠: KRDICT "sắt; kim loại". Bài ghi "sắt, kim loại".
- 포기: dùng mục "sự từ bỏ" (có mục đồng âm "cây, củ").

## Kiểm nội dung (cần người duyệt)

- Mẫu 1: số liệu mái nhà (hơn 50 độ, khoảng 30 độ sau khi làm vườn) là ví dụ một tòa nhà hư cấu, đúng hướng với hiệu ứng đã biết; không phải số đo thật. Dùng 지붕 thay 옥상 (6급); với mái bằng, người Hàn thường nói 옥상.
- Mẫu 3: 측우기 năm 1441, làm bằng sắt; trước đó đào đất xem nước ngấm sâu bao nhiêu; gửi cùng cỡ tới các địa phương, ghi chép cùng cách; một phần ghi chép còn lại dùng nghiên cứu khí hậu. Viết "여러 지방" thay vì "전국", không so với châu Âu, không nói "hàng trăm năm" để tránh nói quá.
- Ngữ pháp 4급: -는지 (trong lời giảng), -으며 (trong phương án 48 ③); đã giải thích ở bảng ngữ pháp.

## Điểm cần người duyệt xem

- Câu 46 hỏi cách nói (말하는 방식); câu 48, 50 hỏi thái độ (태도), để người học thấy cả hai cách hỏi.
- Câu 46 ③ "다른 학자의 연구 결과를 소개하고 있다": gắn K5. Người giảng có so sánh trước/sau của một tòa nhà; phương án đúng ① nói "đưa ví dụ cụ thể".
- Câu 48 ① "장점만 강조하고 있다": gắn K2; ② "강하게 반대하고 있다": gắn K1; ④: gắn K3 (thời gian chờ là chuyện người dẫn nhắc).
- Câu 50 ① "측우기를 만든 방법의 한계를 지적하고 있다": gắn K1; giới hạn trong bài là của cách đào đất trước đó. ③ "아쉬워하고 있다": gắn K4.
- Câu 47 ④: gắn C8 (đề xuất thành việc đã có).
- Độ dài: 45–46 238 chữ (220–303), 47–48 265 chữ (228–321), 49–50 261 chữ (237–308); phương án TB 17.8 / 19.2, 18.2 / 19.5, 16.5 / 19.5.
- Đáp án: 45 ④, 46 ①, 47 ②, 48 ③, 49 ②, 50 ④.

## Lưu ý chung

- Bộ thẻ đề xuất 32 thẻ = 17 từ + 6 ngữ pháp + 6 phương án thái độ + 3 câu mẫu. Chưa tạo thẻ.
- Chưa có giải mù độc lập, chưa có giáo viên bản ngữ duyệt. Chưa đăng Miwiz.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án câu 1 | phương án câu 2`; các dòng sau là câu ví dụ trong bảng ngữ pháp, bảng bẫy.

1. 여자: 여름에 도시가 주변 지역보다 더 더운 이유는 무엇일까요? 도시에는 햇빛을 받아 뜨거워지는 건물과 도로가 많기 때문입니다. 그래서 요즘 많은 도시에서 건물 지붕 위에 풀과 나무를 심어 정원을 만들고 있습니다. 한 건물의 예를 보겠습니다. 지붕에 정원을 만들기 전에는 한여름 오후에 지붕 바닥의 온도가 50도가 넘었습니다. 그런데 정원을 만든 뒤에는 같은 시간에 30도 정도로 내려갔습니다. 지붕이 덜 뜨거워지니까 건물 안도 시원해져서 에어컨을 켜는 시간도 줄었습니다. 물론 처음에 정원을 만드는 데에는 돈이 듭니다. 하지만 전기 요금이 적게 나오는 것까지 생각하면 충분히 해 볼 가치가 있습니다. || ① 도시는 주변 지역보다 여름에 더 시원하다. ② 정원을 만든 뒤 지붕 온도가 50도로 내려갔다. ③ 지붕에 정원을 만드는 데에는 돈이 들지 않는다. ④ 지붕에 정원을 만들면 건물 안도 시원해진다. | ① 구체적인 예를 들어 지붕 정원의 효과를 설명하고 있다. ② 지붕 정원의 문제를 들어 반대 의견을 말하고 있다. ③ 다른 학자의 연구 결과를 소개하고 있다. ④ 지붕 정원이 늘어나지 않는 것을 걱정하고 있다.
2. 여자: 요즘 식당이나 카페에서 직원 대신 주문 기계를 두는 곳이 크게 늘었습니다. 손님들은 기다리는 시간이 줄어서 좋아한다고 하는데요. 교수님께서는 어떻게 보십니까? / 남자: 주문이 빨라지고 가게는 사람을 덜 써도 되니까 분명히 장점이 있습니다. 문제는 이 기계를 쓰기 어려운 분들입니다. 화면의 글씨가 작고 단계가 많아서 노인들은 주문하다가 포기하는 경우가 적지 않습니다. 뒤에 줄이 길면 마음이 급해져서 더 어렵고요. 이런 일이 반복되면 이분들은 아예 그 가게에 가지 않게 됩니다. 기계가 늘어나는 것은 막을 수 없겠지만, 글씨를 크게 볼 수 있는 화면을 따로 만들거나 직원을 부를 수 있는 버튼을 다는 등 누구나 쉽게 쓸 수 있도록 바꾸는 노력이 함께 이루어져야 합니다. || ① 주문 기계를 두는 가게가 줄고 있다. ② 기계로 주문하다가 포기하는 노인들이 있다. ③ 남자는 주문 기계를 모두 없애야 한다고 생각한다. ④ 대부분의 가게에는 직원을 부르는 버튼이 이미 있다. | ① 주문 기계의 장점만 강조하고 있다. ② 기계가 늘어나는 것을 강하게 반대하고 있다. ③ 주문 기계 사용의 어려움을 지적하며 개선을 요구하고 있다. ④ 손님들이 기다리는 시간에 대해 불만을 나타내고 있다.
3. 남자: 조선 시대에는 농사가 나라의 가장 큰 일이었기 때문에 비가 얼마나 왔는지 아는 것이 매우 중요했습니다. 그전에는 비가 온 뒤에 땅을 파서 빗물이 들어간 깊이를 쟀습니다. 그런데 땅이 젖는 정도가 곳마다 달라서 정확하지 않았습니다. 그래서 1441년에 쇠로 만든 통에 빗물을 받아 그 깊이를 재는 '측우기'를 만들었습니다. 방법은 단순해 보이지만, 같은 크기의 측우기를 여러 지방에 보내서 같은 방법으로 비의 양을 재서 기록하게 했습니다. 바로 이 점에 큰 의미가 있습니다. 이렇게 남긴 기록 가운데 일부는 지금도 남아 있어서 과거의 날씨를 연구하는 데 쓰이고 있습니다. 저는 측우기가 자료를 꾸준히 모으고 기록하는 과학적인 태도를 잘 보여 준다고 생각합니다. || ① 측우기는 나무로 만든 통이었다. ② 측우기를 만들기 전에는 땅을 파서 비의 양을 쟀다. ③ 측우기는 한 곳에만 두고 비의 양을 쟀다. ④ 측우기로 남긴 기록은 지금 모두 사라졌다. | ① 측우기를 만든 방법의 한계를 지적하고 있다. ② 옛날 방법으로 비의 양을 다시 재야 한다고 주장하고 있다. ③ 측우기 기록이 일부만 남은 것을 아쉬워하고 있다. ④ 측우기가 가진 의미를 높이 평가하고 있다.
4. 한 건물의 예를 보겠습니다, 예를 들면
5. 문제는 ..., ... 경우가 적지 않습니다
6. 의미가 있습니다, 잘 보여 준다고 생각합니다
7. 하지만 ... 정확하지 않았습니다
8. 같은 방법으로 기록하게 했습니다.
9. 단순해 보이지만 의미가 큽니다.
10. 누구나 쓸 수 있도록 바꿔야 합니다.
11. 잘 보여 준다고 생각합니다.
12. 비가 얼마나 왔는지 알아야 했습니다.
13. 문제를 지적하며 개선을 요구하고 있다.
14. 여자: 30도 정도로 내려갔습니다.
15. 정원을 만든 뒤 지붕 온도가 50도로 내려갔다.
16. 남자: ... 버튼을 다는 등 ... 바꾸는 노력이 함께 이루어져야 합니다.
17. 대부분의 가게에는 직원을 부르는 버튼이 이미 있다.
18. 남자: 기계가 늘어나는 것은 막을 수 없겠지만
19. 기계가 늘어나는 것을 강하게 반대하고 있다.
20. 남자: 분명히 장점이 있습니다. 문제는 ...
21. 주문 기계의 장점만 강조하고 있다.
22. 여자: 한 건물의 예를 보겠습니다.
23. 다른 학자의 연구 결과를 소개하고 있다.
24. 남자: 기록 가운데 일부는 지금도 남아 있어서
25. 기록이 일부만 남은 것을 아쉬워하고 있다.
26. 건물 안도 시원해져서 에어컨을 켜는 시간도 줄었습니다 → ④
27. 노인들은 주문하다가 포기하는 경우가 적지 않습니다 → ②
28. 그전에는 비가 온 뒤에 땅을 파서 빗물이 들어간 깊이를 쟀습니다 → ②
