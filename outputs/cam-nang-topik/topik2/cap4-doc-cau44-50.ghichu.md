# Ghi chú duyệt: Đọc đoạn nghị luận (Đọc 44–50) · TOPIK II cấp 4

Tệp: `cap4-doc-cau44-50.json` → `cap4-doc-cau44-50.html`. Kết quả `kiem_bai.py` (chạy ngày 2026-12-23):

```
== cap4-doc-cau44-50.json: ĐẠT (0 lỗi, 4 cảnh báo) · từ trên cấp đã giải nghĩa: 출력 (5급), 생물 (5급), 곤충 (5급), 예전 (5급), 종 (5급)
  CB  Từ không có trong danh mục NIKL: 밤하늘 trong «밤하늘»
  CB  Từ không có trong danh mục NIKL: 밝기 trong «밤에도 환한 도시의 불빛은 안전하고 편리하다. 그러나 필요 이상으로 밝은»
  CB  Từ không có trong danh mục NIKL: 누리 trong «Lộ trình cấp 4:  lộ trình 8 tuần của cấp»
  CB  Từ không có trong danh mục NIKL: 학당 trong «Lộ trình cấp 4:  lộ trình 8 tuần của cấp»
```

Cảnh báo giữ lại và lý do: 밤하늘, 밝기 là danh từ ghép (밤 + 하늘, 밝다 + -기) ngoài danh mục NIKL, đã giải nghĩa; 누리, 학당 là tên nền tảng. Từ cấp 5 (곤충, 생물, 재개발, 정, 예전, 출력) đã giải nghĩa trong bảng từ. Đã tránh 허물다, 임대료, 감당 (6급), 옥상.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm, Đọc đánh số lại từ 1 | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-doc.md` |
| Cấp 4 = 150/300; Đọc khoảng 50/100 = 25 câu (chia đều ba phần) | `04-topik2-doc.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc câu 1–24 và 32–38 | `04-topik2-doc.md` mục A4 (Miwiz suy, không phải quy định); 1–24 tối đa 48 điểm, 32–38 tối đa 14 điểm, tính từ [CHUẨN] |
| Chia giờ (1–18 khoảng 15 phút; 19–41 khoảng 30; 42–50 khoảng 20; kiểm phiếu 5) | `04-topik2-doc.md` mục F1 (gợi ý Miwiz theo [ĐO]); thời gian mỗi bài trong bài là phép chia của Miwiz |
| "Cách lấy thêm điểm", thứ tự làm câu | Miwiz soạn, ghi rõ là gợi ý, không phải quy định |
| Năng lực cần có, mức cấp của loại văn bản | [TC-NIIED] (`04-topik2-doc.md` mục A3, D2) |
| Độ dài văn bản, độ dài phương án, tỉ lệ từ cấp 1–2, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik2-doc.md` (giới hạn và đòn bẩy độ khó của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược của họ, ghi mã trong ngoặc ở bảng giải |
| Công thức các bước, mẹo | Miwiz soạn, dựa trên `04-topik2-doc.md` mục E ([TK], [TT], [WEB]) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Luyện mỗi ngày | `04-topik2-doc.md` mục C1, C2; ôn giãn cách [NC-GD] |
| Lộ trình tuần | `04-topik2-doc.md` mục B (cột cấp 4: tuần 5 câu 25–27 và 32–38; các nhóm còn lại không có tuần riêng, Miwiz suy: luyện thêm tuần 6–7); gợi ý, không phải quy định |
| Đề để luyện, giáo trình miễn phí | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz; 누리-세종학당 theo `04-topik2-doc.md` mục C3. Không dẫn tài liệu khác. Nhắc dùng AI chỉ để soát lỗi sau khi tự làm và cấm mang thiết bị AI vào phòng thi (`04` mục F2) |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; tên người, nơi chốn, tác phẩm hư cấu |
| Trần từ vựng 5 | Giao việc: tran_tu_vung 5; mọi từ 5급 trong câu mẫu có trong bảng từ kèm nghĩa (script kiểm) |
| Họ phương án nhiễu | [TK] `chung.md` mục 4 (họ L, F, C, D, H, K, E tùy nhóm) |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 곤충, 생물, 가로등, 불빛, 방해, 일으키다, 얕다, 재개발, 단골, 마련하다, 월세, 예전, 출력하다, 대책, 특수, 한꺼번에: khớp KRDICT.
- 정: KRDICT có nhiều mục; bài chọn 'tình cảm gắn bó' (이웃의 정).

## Điểm cần người duyệt xem

- Bài A (ánh sáng ban đêm, thay chủ đề dịch vụ đăng ký): câu 44 ③ khớp câu sau 사람에게는 편리한 도구이지만 다른 생물에게는 방해이기 때문이다; ① đúng một vế, ② dùng từ 밤하늘, ④ ngược. Câu 45 ④ bao cả hai tác hại; ② quá hẹp, ③ quá mạnh. Cần người duyệt xác nhận ①②④ ở câu 44 không thể bị cãi là đúng. Tác hại của ánh sáng ban đêm với giấc ngủ, côn trùng và chim là nhận định phổ biến, không trích nghiên cứu; cần xác minh nếu muốn nêu sâu hơn.
- Bài B (재개발): 46 ④ lo ngại + đòi biện pháp; ② quá mạnh vì đã có 물론 ... 아니다. Đề tài xã hội có tranh luận nhưng bài trình bày hai mặt; người duyệt xác nhận không thiên vị.
- Bài C (전자 영수증): câu 'giấy in hóa đơn xử lý đặc biệt nên khó tái chế' chỉ viết dưới dạng 알려져 있다 (được biết là); cần xác minh nếu muốn dùng làm sự thật; có thể thay bằng ý khác nếu không chắc. Người duyệt xác nhận 49 ① là đáp án duy nhất và 49 ③ (종이 값) không thể bị cãi.
- Độ dài: 285, 312, 332 chữ Hàn (giới hạn 258–304, 244–372, 297–373); số câu 9, 9, 11. 

## Ngữ pháp trong câu mẫu

-을수록 (4급), -는 반면 (3급), -어야만, -도록 (3급), -다고 알려져 있다, -기를 바라다. Đã tránh -자는 và -다는: 'không cần giữ nguyên' viết thành 그대로 두어도 좋다고 말하는 것은 아니다.

## Số đo của câu mẫu

- Đoạn/tiêu đề 밤에도 환한 도시의 불빛은 안전하고 편리하다. 그러…: 285 chữ Hàn; phương án [13, 16, 23, 15], trung bình 16.8
- Phương án 45. 윗글의 주제로 가장 알맞은 것을 고르십시오.…: [21, 24, 23, 27], trung bình 23.8
- Đoạn/tiêu đề 도시가 낡아 가면서 오래된 건물을 없애고 새 건물을…: 312 chữ Hàn; phương án [17, 21, 25, 24], trung bình 21.8
- Phương án 47. 윗글의 내용과 같은 것을 고르십시오.…: [23, 22, 19, 21], trung bình 21.2
- Đoạn/tiêu đề 가게에서 물건을 사면 종이 영수증을 받는 일이 많다…: 332 chữ Hàn; phương án [20, 22, 26, 22], trung bình 22.5
- Phương án 49. ( )에 들어갈 말로 가장 알맞은 것을 고르십시…: [14, 10, 14, 15], trung bình 13.2
- Phương án 50. 윗글의 내용과 같은 것을 고르십시오.…: [19, 21, 20, 25], trung bình 21.2

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `văn bản [câu hỏi] || phương án`; các dòng còn lại là câu, cụm ví dụ trong bảng.

1. 불빛이 밝을수록 별이 잘 안 보인다.
2. 반면 전자 영수증은 종이를 쓰지 않는다.
3. 요청해야만 보내 준다.
4. 계속 장사할 수 있도록 방법을 마련한다.
5. 다시 쓰기 어렵다고 알려져 있다.
6. 바꾸기를 바란다.
7. 밤에도 환한 도시의 불빛은 안전하고 편리하다. 그러나 필요 이상으로 밝은 불빛은 우리가 생각하지 못한 문제를 일으킨다. 밤하늘의 별이 잘 보이지 않게 되는 것은 그중 하나일 뿐이다. 사람이 잠들어야 할 시간에 창문으로 강한 불빛이 들어오면 잠이 얕아져서 건강에 나쁜 영향을 줄 수 있다. 밤에 활동하는 곤충이나 새도 불빛 때문에 길을 잃거나 먹이를 찾기 어려워진다. 이런 곤충이 줄어들면 그 곤충을 먹고 사는 다른 동물에게도 영향이 이어진다. 더 큰 문제는 이런 피해가 눈에 잘 띄지 않아서 사람들이 불빛을 문제로 느끼지 못하는 것이다. 이런 불빛은 ( ). 사람에게는 편리한 도구이지만 다른 생물에게는 생활을 방해하는 것이기 때문이다. 따라서 가로등과 간판의 밝기를 꼭 필요한 만큼으로 줄이는 노력이 필요하다. [44. ( )에 들어갈 말로 가장 알맞은 것을 고르십시오.] || ① 사람의 잠에만 나쁜 영향을 준다 ② 밤하늘을 보는 사람에게만 문제가 된다 ③ 사람에게는 도움이 되지만 다른 생물에게는 피해를 준다 ④ 밝을수록 모든 생물에게 도움이 된다
8. 45. 윗글의 주제로 가장 알맞은 것을 고르십시오. || ① 밤에도 환한 불빛은 안전하고 편리해서 꼭 필요하다. ② 도시의 불빛을 줄여서 밤하늘의 별을 다시 볼 수 있어야 한다. ③ 곤충과 새를 보호하려면 도시의 가로등을 모두 꺼야 한다. ④ 불빛이 사람과 다른 생물에게 주는 피해를 알고 밝기를 줄여야 한다.
9. 도시가 낡아 가면서 오래된 건물을 없애고 새 건물을 짓는 재개발 사업이 이어지고 있다. 새 건물이 들어서면 길이 넓어지고 사는 곳도 깨끗해져서 많은 사람에게 이익이 된다. 그러나 재개발이 끝난 뒤에는 오래된 골목에서 수십 년 동안 장사를 해 온 작은 가게들이 대부분 사라진다. 새 건물의 월세가 크게 올라서 예전처럼 장사를 계속할 수 없기 때문이다. 가게가 사라지면 그 가게를 찾던 단골과 이웃 사이에 쌓인 정도 함께 사라진다. 새로 들어오는 가게는 대부분 이름이 알려진 큰 가게여서 거리의 모습이 어디나 비슷해진다. 한 동네에 오랫동안 쌓인 분위기는 돈을 써도 다시 만들어 내기 어렵다. 물론 낡은 건물을 그대로 두어도 좋다고 말하는 것은 아니다. 다만 재개발을 계획할 때부터 기존 가게가 계속 장사할 수 있도록 일정 기간 월세를 올리지 못하게 하는 방법을 함께 마련해야 한다. [46. 윗글에 나타난 필자의 태도로 가장 알맞은 것을 고르십시오.] || ① 재개발이 주는 이익을 높이 평가하고 있다. ② 재개발을 하지 못하게 막아야 한다고 주장하고 있다. ③ 작은 가게 주인들이 변화에 늦게 적응하는 것을 비판하고 있다. ④ 재개발 뒤에 사라지는 것을 걱정하며 대책을 요구하고 있다.
10. 47. 윗글의 내용과 같은 것을 고르십시오. || ① 오랜 시간 쌓인 동네의 분위기는 돈으로 되살리기 어렵다. ② 오래된 가게들은 재개발이 끝난 뒤에도 대부분 남는다. ③ 새 건물이 들어서면 사는 곳이 더 지저분해진다. ④ 새 건물에서는 작은 가게도 월세 걱정 없이 장사한다.
11. 가게에서 물건을 사면 종이 영수증을 받는 일이 많다. 하지만 영수증을 받자마자 가방 속에 넣어 두었다가 나중에 한꺼번에 버리는 사람이 대부분이다. 한 번 쓰고 버려지는 영수증이 하루에도 엄청나게 많이 나오는 것이다. 영수증을 만드는 데에는 종이와 에너지가 들고, 특수한 처리를 한 종이라서 일반 종이처럼 다시 쓰기가 어렵다고 알려져 있다. 반면 휴대 전화로 받는 전자 영수증은 종이를 쓰지 않으니 그만큼 비용과 쓰레기를 줄일 수 있다. 필요할 때 검색해서 찾아볼 수 있어서 영수증을 잃어버릴 걱정도 없다. 휴대 전화에 저장된 영수증은 물건을 바꾸거나 돌려줄 때에도 그대로 보여 줄 수 있다. 그런데 아직도 많은 가게에서는 손님이 따로 요청해야만 전자 영수증을 보내 준다. 물론 종이 영수증이 꼭 필요한 사람도 있다. 그런 사람에게만 따로 출력해 주면 ( ) 것이다. 가게들이 전자 영수증을 먼저 보내 주는 방식으로 바꾸기를 바란다. [48. 윗글을 쓴 목적으로 가장 알맞은 것을 고르십시오.] || ① 종이 영수증을 만드는 데 드는 비용을 알리기 위해 ② 휴대 전화로 영수증을 검색하는 방법을 설명하기 위해 ③ 전자 영수증을 먼저 보내 주는 방식으로 바꿀 것을 제안하기 위해 ④ 영수증을 쉽게 버리는 손님들의 태도를 비판하기 위해
12. 49. ( )에 들어갈 말로 가장 알맞은 것을 고르십시오. || ① 버려지는 종이의 양이 크게 줄어들 ② 손님이 훨씬 더 불편해질 ③ 가게에서 쓰는 종이의 값이 올라갈 ④ 영수증을 잃어버리는 일이 더 많아질
13. 50. 윗글의 내용과 같은 것을 고르십시오. || ① 종이 영수증은 쓴 뒤에 대부분 다시 쓰이고 있다. ② 전자 영수증은 검색을 할 수 없어서 잃어버리기 쉽다. ③ 전자 영수증을 받으면 종이 영수증은 받을 수 없다. ④ 많은 가게에서는 손님이 요청해야만 전자 영수증을 보내 준다.

## Lưu ý chung

- Bộ thẻ đề xuất ghi ở khối cuối bài; chưa tạo bộ thẻ, chưa đăng Miwiz.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt.
- Mục tiêu cấp 4 viết theo mục A2, A4 của cẩm nang tổng: ghi rõ câu cần chắc, nhóm này cấp 4 chỉ cần lấy một phần, không hứa đỗ hay điểm số.
