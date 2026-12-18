# Ghi chú duyệt: Đọc đoạn văn, trả lời hai câu hỏi (Đọc 49–70) · TOPIK I cấp 2

Tệp: `cap2-doc-cau49-70.json` → `cap2-doc-cau49-70.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

Bài riêng cho người nhắm cấp 2: không chép bài cấp 1, không dùng lại câu mẫu cấp 1 (đã đối chiếu với `cap1-doc-*.json` cùng dạng).

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, mốc 140/200, câu lệnh, bản đồ dạng câu | [CHUẨN] (`standard/pbt/PBT-standard.md` mục 2, 3, 4) |
| Đọc khoảng 70 điểm, 25–30 câu; chắc 31–48, lấy thêm ở 49–70 | `02-topik1-doc.md` mục A2, A4 (tính từ [CHUẨN]); 31–48 = 45 điểm, 49–70 = 55 điểm, tính từ bảng điểm |
| Năng lực cấp 2 | [TC-NIIED] (`02-topik1-doc.md` mục A3) |
| Loại văn bản, độ dài chữ Hàn, độ dài phương án, đòn bẩy độ khó | [ĐO] (`design-guide/pbt/topik1-doc.md`) |
| Công thức các bước, cặp dễ nhầm, bảng nói lại | Miwiz soạn, dựa trên `02-topik1-doc.md` mục E1–E9 |
| Lộ trình cấp 2, chia giờ | `02-topik1-doc.md` mục B2, F1 (gợi ý của Miwiz, không phải quy định) |
| Luyện mỗi ngày | `02-topik1-doc.md` mục C1, C2: [WEB], [NC-GD] |
| Cấp từ vựng, ngữ pháp | [NIKL] (`du-lieu/nikl-tu-vung-cap.tsv`, `nikl-ngu-phap-cap.tsv`). Từ: `kiem_bai.py`. Ngữ pháp: quét thêm bằng regex mọi mẫu 3급 trở lên (-어지다, -어 드리다, -으려면, -으면 좋겠다, -은 다음에, -어도 ngoài -어도 되다, -는지, -던, 대신, 위해...): chỉ còn trong câu lệnh chuẩn của đề |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Đề để luyện | [NIIED-ĐỀ], đề luyện Miwiz |
| Câu mẫu, đoạn văn, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở đề thật |
| Bảng 9 nhóm, câu lệnh câu hỏi thứ hai | [CHUẨN], `design-guide/pbt/topik1-doc.md` mục "Câu 49–56, 61–62, 65–70" và "Câu 63–64" |
| Ba loại chỗ trống ㉠ | `design-guide/pbt/topik1-doc.md` |
| Bẫy | [TK họ F, C, B, E] (`design-guide/pbt/chung.md` mục 4) |
| Từ nối cấp 2 (그러나, 또는, 왜냐하면, 그러므로) | [NIKL] từ vựng 2급 |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- Không có mục lệch trong các từ đã tra (그러나, 그러므로, 왜냐하면, 또는).

## Điểm cần người duyệt xem

- Độ dài đoạn (chỉ tính đoạn, chưa tính câu hỏi): câu mẫu 1: 140 chữ (kiểu 61–62, khung 100–146); câu mẫu 2: 124 (kiểu 65–66, khung 124–148, chạm sàn); câu mẫu 3: 149 (kiểu 69–70, khung 135–151).
- Câu mẫu 1 câu 1: 매운 음식을 먹으면 배가 아팠기 때문입니다: -으면 với vế sau quá khứ chỉ thói quen. Xem có tự nhiên không.
- Câu mẫu 2 câu 1: 그런데 là đáp án duy nhất vì 그러나, 하지만 không có trong phương án.
- Câu mẫu 3 câu 1: cụm vị ngữ ① 다음 날 할머니께 과일을 드렸습니다. Xem ③ 떡을 돌려주었습니다 có thể bị hiểu là lịch sự không.
- Câu mẫu 3 câu 2: ③ 사이가 좋습니다 suy từ 가족처럼 지냅니다 (câu hỏi điều biết được).
- Câu mẫu 4: câu 63 ④ 물어보려고 là bẫy mục đích gần nghĩa (họ E4).
- Bài cấp 1 cùng dạng đã có câu mẫu kiểu 49–50, 51–52, 63–64; bài này dùng kiểu 61–62, 65–66, 69–70, 63–64 với văn bản khác.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `đoạn || phương án`; dòng chỉ có `|| ...` là câu hỏi thứ hai của cùng đoạn. Các dòng khác là câu ví dụ trong bảng và phương án bẫy.

1. 쉬는 날에는 청소하거나 빨래를 합니다.
2. 시장에 갔는데 문을 닫았습니다.
3. 우유를 마시면 배가 아팠습니다.
4. 노래를 부르면서 요리를 합니다.
5. 숙제를 하다가 잠이 들었습니다.
6. 늦게 일어났기 때문입니다.
7. 아이가 잘 자게 불을 껐습니다.
8. 제가 요리하는 동안 동생은 청소를 했습니다.
9. 한국에 처음 왔을 때 힘들었습니다.
10. 택시를 타고 싶었습니다. ( 그러므로 ) 돈이 없었습니다.
11. 매운 음식을 ( 먹으려고 ) 배가 아팠습니다.
12. 너무 고마워서 ( 인사도 하지 않았습니다 ).
13. 저는 일 년 전부터 한국 회사에서 일하고 있습니다. 회사 사람들은 모두 친절하고 일도 재미있습니다. 그런데 처음에는 점심시간이 힘들었습니다. 매운 음식을 ( ㉠ ) 배가 아팠기 때문입니다. 그래서 한 달 동안 혼자 빵을 먹었습니다. 어느 날 회사 선배가 맵지 않은 음식을 만드는 식당을 알려 주었습니다. 지금은 회사 사람들과 같이 그 식당에서 점심을 먹습니다. || ① 먹지만 ② 먹거나 ③ 먹으면 ④ 먹으려고
14. || ① 저는 회사 일이 재미없습니다. ② 선배가 저에게 식당을 알려 주었습니다. ③ 저는 지금도 혼자 빵을 먹습니다. ④ 회사 사람들은 매운 음식을 싫어합니다.
15. 추석은 한국의 큰 명절입니다. 추석에는 많은 사람들이 고향에 가서 가족들을 만납니다. 그래서 추석 하루 전에는 길이 많이 막힙니다. 가족들은 같이 송편을 만들고 맛있는 음식을 먹습니다. ( ㉠ ) 요즘은 고향에 가지 않고 여행을 가는 사람들도 많습니다. 부모님이 서울에 사는 아들이나 딸의 집에 오는 가족도 있습니다. || ① 그래서 ② 그러면 ③ 그런데 ④ 왜냐하면
16. || ① 추석에 여행을 가는 사람도 있습니다. ② 추석 하루 전에는 길이 막히지 않습니다. ③ 추석에는 모든 사람이 고향에 갑니다. ④ 가족들은 추석에 송편을 사서 먹습니다.
17. 저는 지난봄에 새 아파트로 이사했습니다. 처음에는 이웃 사람들을 잘 몰랐습니다. 그래서 엘리베이터에서 만나면 인사만 했습니다. 어느 날 옆집 할머니께서 우리 집에 떡을 가지고 오셨습니다. 저는 너무 고마워서 ( ㉠ ). 그 후에 할머니와 자주 이야기를 하게 되었습니다. 할머니께서는 저에게 맛있는 음식을 만드는 방법도 가르쳐 주셨습니다. 지금은 할머니와 가족처럼 지냅니다. || ① 다음 날 할머니께 과일을 드렸습니다 ② 할머니 집에 가지 않았습니다 ③ 떡을 할머니께 다시 돌려주었습니다 ④ 엘리베이터에서 인사만 했습니다
18. || ① 저는 이사 오기 전부터 할머니를 알았습니다. ② 할머니께서는 떡을 사러 우리 집에 오셨습니다. ③ 저는 지금 옆집 할머니와 사이가 좋습니다. ④ 할머니께서는 옆집에 혼자 사십니다.
19. 이번 주 모임 장소 안내: 한국어 공부 모임 여러분, 안녕하세요. 이번 주 금요일 모임은 3층 교실이 아니라 학교 앞 '하나 카페'에서 합니다. 3층 교실에서 다른 행사가 있기 때문입니다. 시간은 전과 같이 저녁 일곱 시입니다. 음료수는 카페에서 사야 합니다. 김민수 || ① 모임 시간을 바꾸려고 ② 모임 장소를 알려 주려고 ③ 카페 음료수를 소개하려고 ④ 모임에 올 사람을 물어보려고
20. || ① 모임은 금요일 아침에 합니다. ② 카페에서 음료수를 무료로 줍니다. ③ 이번 주에는 3층 교실에서 행사가 있습니다. ④ 모임 시간이 일곱 시에서 여덟 시로 바뀌었습니다.
