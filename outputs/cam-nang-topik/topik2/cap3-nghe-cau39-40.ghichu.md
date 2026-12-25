# Ghi chú duyệt: Đối thoại chuyên đề (Nghe 39–40) · TOPIK II cấp 3

Tệp: `cap3-nghe-cau39-40.json` → `cap3-nghe-cau39-40.html`. Kết quả `kiem_bai.py` (trần từ vựng 4):

```
== cap3-nghe-cau39-40.json: ĐẠT (0 lỗi, 1 cảnh báo) · từ trên cấp đã giải nghĩa: 제도 (4급), 넓히다 (4급), 단독 (4급), 주택 (4급), 다만 (4급)
  CB  Từ không có trong danh mục NIKL: 앱 trong «여자:  올해 축제에는 외국인 관광객이 작년보다 두 배나 많이 왔군요. »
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

- 앱: không có trong danh mục NIKL (từ mượn thông dụng). Giữ, vì ứng dụng hướng dẫn là chi tiết cần cho câu mẫu.
- Từ cấp 4 đã có trong bảng: 제도, 넓히다, 단독 (주택), 다만.

## Nghĩa KRDICT bị lệch hoặc Miwiz chọn (cần duyệt)

- 다만: KRDICT (phó từ) "duy, chỉ, riêng". Bài ghi "chỉ có điều" cho cách dùng đầu câu nối ý (Miwiz soạn).
- 단독 주택: KRDICT 단독 "đơn lập, riêng biệt" (ví dụ 단독 주택). Bài ghi "nhà riêng".
- 숙소: KRDICT "chỗ trọ". Bài ghi "chỗ ở".
- 통역: KRDICT "thông dịch". Bài ghi "sự phiên dịch".

## Điểm cần người duyệt xem

- Câu 39 hỏi nội dung **trước** đoạn. Phương án sai dùng N5 (nội dung nằm trong đoạn) và một phương án đổi kết quả câu nhắc lại của người dẫn (mẫu 1 ②: gắn C3; mẫu 2 ③: gắn C5). Họ N không có chiến lược "đổi kết quả câu nhắc lại", nên Miwiz mượn C3, C5; tránh dùng phương án "không được nhắc" vì với câu hỏi "trước đoạn" không chứng minh được là sai.
- Bài chỉ có câu mẫu cách hỏi 전 (trước); cách hỏi 뒤 (sau) có trong bảng dạng câu và một ô mẹo, chưa có câu mẫu.
- Câu 40 mẫu 1 ②: gắn C8 (kế hoạch tháng sau thành việc đã có).
- Ngữ pháp người dẫn `-었다고 들었습니다`: ghi 3급 theo mục -는다고3 (trích dẫn) của NIKL.
- Độ dài: mẫu 1 229 chữ, mẫu 2 248 chữ (224–283); phương án TB 18.0 / 19.0 và 17.2 / 17.8 (14.2–23).
- Đáp án: mẫu 1: 39 ③, 40 ④; mẫu 2: 39 ①, 40 ②.

## Lưu ý chung

- Chính sách rác thải và lễ hội là hư cấu, không gắn địa danh thật.
- Bộ thẻ đề xuất 20 thẻ = 12 từ + 6 ngữ pháp + 2 câu mẫu. Chưa tạo thẻ.
- Chưa có giải mù độc lập, chưa có giáo viên bản ngữ duyệt. Chưa đăng Miwiz.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án câu 1 | phương án câu 2`; các dòng sau là câu ví dụ trong bảng ngữ pháp, bảng bẫy.

1. 여자: 네, 음식물 쓰레기를 버린 만큼 돈을 내는 제도를 시작하고 나서 쓰레기 양이 많이 줄었군요. 그런데 처음에는 이 제도를 불편해하는 주민도 많았다고 들었습니다. / 남자: 네, 처음에는 불편하다고 하는 주민이 많았습니다. 카드를 대고 쓰레기를 버려야 하니까 시간도 더 걸리고 방법도 낯설었지요. 그래서 시에서는 아파트마다 직원을 보내서 이용 방법을 알려 드리고, 기계 옆에 그림으로 된 안내문도 붙였습니다. 지금은 대부분의 주민들이 익숙해져서 불만도 많이 줄었고, 쓰레기를 버리는 시간도 짧아졌습니다. 다음 달부터는 이 제도를 단독 주택이 많은 동네에도 넓혀 갈 계획입니다. || ① 주민들은 처음에 새 제도를 불편해했다. ② 새 제도를 시작한 뒤에도 쓰레기 양은 그대로였다. ③ 새 제도를 시작한 뒤 음식물 쓰레기가 줄었다. ④ 다음 달부터 이 제도를 다른 동네에도 넓힌다. | ① 이 제도는 처음부터 주민들이 쉽게 이용했다. ② 단독 주택이 많은 동네에서도 이미 이 제도를 쓰고 있다. ③ 직원들이 주민 대신 쓰레기를 버려 준다. ④ 시에서는 기계 옆에 그림으로 된 안내문을 붙였다.
2. 여자: 올해 축제에는 외국인 관광객이 작년보다 두 배나 많이 왔군요. 이렇게 많은 관광객이 찾아온 이유는 무엇이라고 보십니까? / 남자: 가장 큰 이유는 언어 문제를 해결했기 때문이라고 생각합니다. 작년까지는 안내문이 한국어로만 되어 있어서 외국인 관광객들이 행사 내용을 잘 몰랐습니다. 그래서 올해는 영어, 중국어, 베트남어로 된 안내 앱을 만들고, 행사장마다 통역을 도와주는 대학생들을 두었습니다. 또 외국인들이 직접 김치를 만들어 볼 수 있는 체험 행사도 처음으로 열었는데, 이 행사는 축제 기간 동안 매일 예약이 다 찼습니다. 다만 숙소가 부족해서 불편했다고 하는 관광객도 있어서 내년에는 이 부분을 준비하려고 합니다. || ① 올해 축제에 온 외국인 관광객이 크게 늘었다. ② 외국인 관광객을 위한 안내 앱을 만들었다. ③ 외국인 관광객이 작년의 세 배로 늘었다. ④ 내년에는 관광객을 위한 숙소를 더 준비한다. | ① 작년에는 안내문이 여러 언어로 되어 있었다. ② 김치 만들기 체험 행사는 올해 처음 열렸다. ③ 통역은 행사장에서 일하는 직원들이 맡았다. ④ 관광객들은 축제 숙소에 대해 모두 만족했다.
3. 버린 만큼 돈을 내요.
4. 제도를 시작하고 나서 쓰레기가 줄었어요.
5. 관광객이 두 배로 늘었군요.
6. 불편해하는 주민도 많았다고 들었습니다.
7. 다른 동네로 넓혀 갈 계획입니다.
8. 가장 큰 이유라고 봅니다.
9. 남자: 다음 달부터는 이 제도를 ... 넓혀 갈 계획입니다.
10. 다음 달부터 이 제도를 다른 동네에도 넓힌다.
11. 여자: 외국인 관광객이 작년보다 두 배나 많이 왔군요.
12. 외국인 관광객이 작년의 세 배로 늘었다.
13. 남자: 처음에는 불편하다고 하는 주민이 많았습니다.
14. 이 제도는 처음부터 주민들이 쉽게 이용했다.
15. 남자: 다음 달부터는 ... 넓혀 갈 계획입니다.
16. 단독 주택이 많은 동네에서도 이미 이 제도를 쓰고 있다.
17. 남자: 아파트마다 직원을 보내서 이용 방법을 알려 드리고
18. 직원들이 주민 대신 쓰레기를 버려 준다.
19. 남자: 통역을 도와주는 대학생들을 두었습니다.
20. 통역은 행사장 직원들이 맡았다.
21. 기계 옆에 그림으로 된 안내문도 붙였습니다 → ④
22. 체험 행사도 처음으로 열었는데 → ②
