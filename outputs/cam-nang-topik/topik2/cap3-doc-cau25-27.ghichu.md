# Ghi chú duyệt: Hiểu tiêu đề bài báo (Đọc 25–27) · TOPIK II cấp 3

Tệp: `cap3-doc-cau25-27.json` → `cap3-doc-cau25-27.html`. Kết quả `kiem_bai.py` (chạy ngày 2026-12-18):

```
== cap3-doc-cau25-27.json: ĐẠT (0 lỗi, 7 cảnh báo) · từ trên cấp đã giải nghĩa: 급증 (4급), 더위 (4급)
  CB  Từ không có trong danh mục NIKL: 껑충 trong «Từ chỉ tăng giảm (급증, 껑충, 주춤) · từ dùng »
  CB  Từ không có trong danh mục NIKL: 주춤 trong «Từ chỉ tăng giảm (급증, 껑충, 주춤) · từ dùng »
  CB  Từ không có trong danh mục NIKL: 빨간불 trong «Từ chỉ tăng giảm (급증, 껑충, 주춤) · từ dùng »
  CB  Từ không có trong danh mục NIKL: 청신호 trong «Từ chỉ tăng giảm (급증, 껑충, 주춤) · từ dùng »
  CB  Từ không có trong danh mục NIKL: 불티나다 trong «불티나다»
  CB  Từ không có trong danh mục NIKL: 누리 trong «Lộ trình cấp 3:  lộ trình 8 tuần của cấp»
  CB  Từ không có trong danh mục NIKL: 학당 trong «Lộ trình cấp 3:  lộ trình 8 tuần của cấp»
```

Cảnh báo giữ lại và lý do: 껑충, 주춤, 빨간불, 청신호, 불티나다 là từ tiêu đề báo ngoài danh mục NIKL (lấy từ `04-topik2-doc.md` mục D5; design-guide cho phép tối đa 3 từ ngoài kho mỗi câu, mỗi tiêu đề mẫu chỉ có 1). 누리, 학당 là tên nền tảng 누리-세종학당, không phải câu ví dụ. Hai từ 4급 trong trần, đã giải nghĩa: 급증, 더위.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm, Đọc đánh số lại từ 1 | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-doc.md` |
| Cấp 3 = 120/300; Đọc khoảng 40/100 = 20 câu (chia đều ba phần) | `04-topik2-doc.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc câu 1–18; nhóm 25–50 cấp 3 không cần chắc hết | `04-topik2-doc.md` mục A4 (Miwiz suy, không phải quy định); 1–18 tối đa 36 điểm tính từ [CHUẨN] |
| Chia giờ (1–18 khoảng 15 phút; 19–41 khoảng 30; 42–50 khoảng 20; kiểm phiếu 5) | `04-topik2-doc.md` mục F1 (gợi ý Miwiz theo [ĐO]); thời gian mỗi câu trong bài là phép chia của Miwiz |
| "Cách lấy thêm điểm", câu nên làm trước | Miwiz soạn, ghi rõ là gợi ý, không phải quy định |
| Năng lực cần có, mức cấp của loại văn bản | [TC-NIIED] (`04-topik2-doc.md` mục A3, D2) |
| Độ dài văn bản, độ dài phương án, tỉ lệ từ cấp 1–2, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik2-doc.md` (giới hạn và đòn bẩy độ khó của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược của họ, ghi mã trong ngoặc ở bảng giải |
| Công thức các bước, mẹo | Miwiz soạn, dựa trên `04-topik2-doc.md` mục E ([TK], [TT], [WEB]) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Luyện mỗi ngày | `04-topik2-doc.md` mục C1, C2; ôn giãn cách [NC-GD] |
| Lộ trình tuần | `04-topik2-doc.md` mục B (cột cấp 3 không có tuần riêng cho câu 25–50; Miwiz suy: luyện thêm tuần 6–7); gợi ý, không phải quy định |
| Đề để luyện, giáo trình miễn phí | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz; 누리-세종학당 theo `04-topik2-doc.md` mục C3. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ kiểm bằng `kiem_bai.py`, ngữ pháp đối chiếu bằng tay |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; tên người, nơi chốn, tác phẩm hư cấu |
| Trần từ vựng 4 | Giao việc: tran_tu_vung 4; mọi từ 4급 trong câu mẫu có trong bảng từ kèm nghĩa (script kiểm) |
| Từ hay gặp ở tiêu đề báo | `04-topik2-doc.md` mục D5 (Miwiz biên soạn, cần duyệt); đã bỏ 뚝 vì là 5급, vượt trần 4 |
| Đọc báo là năng lực cấp 4 (thông tin chính) và cấp 5 (phần lớn bài báo) | [TC-NIIED] (`04-topik2-doc.md` mục A3) |
| Họ L (L1–L4) | [TK] `chung.md` mục 4 |
| Cách tiêu đề rút gọn (bỏ đuôi câu, dấu phẩy, dấu ‘ ’) | Miwiz soạn từ `04-topik2-doc.md` mục E9 và design-guide (cách nén: ẩn dụ, lược bỏ, cụm danh từ, dấu câu đặc biệt) |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 주춤: KRDICT chỉ có nghĩa "e ngại, chần chừ" (động tác). Nghĩa tiêu đề "chững lại, đang tăng thì dừng hoặc giảm" do Miwiz soạn theo D5.
- 몸살: KRDICT chỉ có nghĩa gốc "đau nhức toàn thân". Nghĩa bóng "quá tải, khốn đốn" theo D5, Miwiz soạn.
- 껑충: KRDICT "nhảy vọt" (ví dụ 가격이 껑충 뛰다); bài ghi "tăng vọt (số, giá, lượng bán)".
- 빨간불, 청신호: KRDICT có cả nghĩa gốc (đèn đỏ, đèn xanh) và nghĩa bóng; bài ghi cả hai.
- 불티나다, 급증, 급감: khớp KRDICT.
- Cột "Viết lại thành" (갑자기 많이 늘다, 너무 바빠서 힘들다...) do Miwiz soạn.

## Điểm cần người duyệt xem

- Câu 26: đáp án ④ diễn giải 주춤 thành 손님이 줄었다. Nghĩa sát của 주춤 là "chững lại"; Miwiz chọn 줄다 theo cách diễn giải thường gặp. Người duyệt xác nhận cách nói này và xác nhận không phương án nào khác đọc được thành "chững lại".
- Câu 25 ② (올해는 여름 더위가 다른 해보다 일찍 시작되었다) và câu 26 ① (주말 동안 많은 비가 내릴 것으로 보인다) là bẫy L1: đúng một phần của tiêu đề. Người duyệt xác nhận "가장 잘 설명한 것" loại được hai câu này.
- Câu 27 ① hiểu 몸살 theo nghĩa gốc (L3); ③ đảo nhân quả (L4).
- Câu 26 ③ ghép hai chiến lược (đảo chiều tăng giảm và 비가 와도), ghi một mã L4.
- Đã tránh -다는 (NIKL xếp -는다는 ở 6급): đổi "비가 온다는 소식" thành "많은 비가 내릴 것으로 보인다".
- Độ dài: tiêu đề 12, 14, 12 chữ Hàn (giới hạn 11–24); phương án trung bình 20,75, 20,25, 21,75 chữ (giới hạn 20–28,5). Ba lĩnh vực: thời tiết và mua bán, văn hóa giải trí, y tế xã hội. Vị trí đáp án: 25 ③, 26 ④, 27 ②.
- Tiêu đề là tin giả định, không phải tin thật; nguồn cuối bài đã ghi rõ.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `văn bản [câu hỏi] || phương án`; các dòng còn lại là câu, cụm ví dụ trong bảng.

1. 급증
2. 갑자기 많이 늘다
3. 급감
4. 갑자기 많이 줄다
5. 껑충
6. 크게 늘다, 크게 오르다
7. 주춤
8. 줄다, 늘지 않다
9. 불티나다
10. 아주 잘 팔리다
11. 몸살
12. 너무 바빠서 힘들다
13. 빨간불
14. 문제가 생길 수 있다
15. 청신호
16. 좋아질 것 같다
17. 더위
18. 판매
19. 독감
20. 놀이공원
21. 비 소식에 손님이 줄었다.
22. 환자가 많아져서 병원이 바쁘다.
23. 손님이 많아졌다.
24. 비가 온다고 해서 집에 있었다.
25. 문을 닫기로 했다.
26. 이른 더위에 선풍기 판매 ‘껑충’
27. 올해는 더위가 일찍 시작되었다.
28. 주말 비 소식에 놀이공원 손님 ‘주춤’
29. 놀이공원이 문을 닫기로 했다.
30. 동네 병원 ‘몸살’
31. 병원 의사들이 몸이 아프다.
32. 독감 환자 급증, 동네 병원 ‘몸살’
33. 병원이 부족해서 환자가 늘고 있다.
34. 25. 이른 더위에 선풍기 판매 ‘껑충’ || ① 더위 때문에 선풍기 값이 갑자기 크게 오르고 있다. ② 올해는 여름 더위가 다른 해보다 일찍 시작되었다. ③ 더위가 일찍 찾아와서 선풍기가 아주 많이 팔리고 있다. ④ 선풍기가 잘 팔리지 않아서 가게들이 걱정하고 있다.
35. 26. 주말 비 소식에 놀이공원 손님 ‘주춤’ || ① 주말 동안 많은 비가 내릴 것으로 보인다. ② 비 때문에 놀이공원이 주말 동안 문을 닫기로 했다. ③ 비가 와도 주말에 놀이공원을 찾는 손님이 크게 늘었다. ④ 주말에 비가 온다고 해서 놀이공원을 찾는 손님이 줄었다.
36. 27. 독감 환자 급증, 동네 병원 ‘몸살’ || ① 독감에 걸려서 몸이 아픈 동네 병원 의사들이 많아졌다. ② 독감 환자가 갑자기 많아져서 동네 병원들이 아주 바쁘다. ③ 동네 병원이 부족해서 독감에 걸리는 환자가 늘고 있다. ④ 독감 환자를 위해 동네에 새 병원이 더 생기고 있다.

## Lưu ý chung

- Ngữ pháp trong phương án: -어서, -어지다 (3급), -는다고 해서 (3급), -기로 하다, -고 있다, -을 것으로 보이다. Không dùng ngữ pháp 4급 trở lên.
- Bộ thẻ đề xuất 20 thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa tạo bộ thẻ. Chưa đăng Miwiz.
