# Ghi chú duyệt: Chèn câu (Đọc 59–60) · TOPIK I cấp 2

Tệp: `cap2-doc-cau59-60.json` → `cap2-doc-cau59-60.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo. Câu chèn nằm trong ô câu hỏi (bộ kiểm bỏ qua dòng có 고르십시오) nên đã chép lại vào bảng giải để bộ kiểm quét từ vựng.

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
| Bẫy | [TK họ H] (H1, H2, H3), [TK họ C] (`design-guide/pbt/chung.md` mục 4) |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- Không có mục lệch trong các từ đã tra (그곳, 그때, 왜냐하면).

## Điểm cần người duyệt xem

- Câu mẫu 1: vị trí ㉡ bị loại vì 그곳 trỏ 호찌민. Bản đầu có 한국에 오기 전에 ở câu 3 khiến 그곳 có thể trỏ 한국; đã bỏ cụm này. Người duyệt xem lại.
- Câu mẫu 1: 호찌민, 강원도 là tên riêng (bộ kiểm không xét tên riêng).
- Câu mẫu 2: vị trí ㉠ bị loại vì câu 'đã sang Hàn Quốc' không cần lý do không nói được tiếng.
- Câu mẫu 1 câu 60 ①: 간 적이 있습니다 nói lại một chuyến đi đã kể.
- Độ dài: 110, 117 chữ Hàn (khung 99–158).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `đoạn || phương án`; dòng chỉ có `|| ...` là câu hỏi thứ hai của cùng đoạn. Các dòng khác là câu ví dụ trong bảng và phương án bẫy.

1. 말을 할 수 없었기 때문입니다.
2. 저는 눈을 본 적이 없었습니다.
3. 어렸을 때 바다 옆에서 살았습니다.
4. 그 후에 한국어를 좋아하게 되었습니다.
5. 친구가 사진을 찍어 주었습니다.
6. 저는 베트남 호찌민에서 태어나고 자랐습니다. ( ㉠ ) 호찌민은 일 년 동안 날씨가 덥습니다. 그래서 저는 눈을 본 적이 없었습니다. ( ㉡ ) 작년 겨울에 저는 한국 친구들과 같이 강원도로 여행을 갔습니다. ( ㉢ ) 그 눈은 정말 하얗고 예뻤습니다. ( ㉣ ) 다음 겨울에도 친구들과 같이 강원도에 가고 싶습니다. [câu chèn: 그곳에서 처음으로 눈을 봤습니다.] || ① ㉠ ② ㉡ ③ ㉢ ④ ㉣
7. || ① 저는 친구들과 강원도에 간 적이 있습니다. ② 호찌민은 겨울에 눈이 많이 옵니다. ③ 저는 한국에서 태어났습니다. ④ 저는 다음 겨울에 혼자 강원도에 갑니다.
8. 저는 작년 가을에 한국에 왔습니다. ( ㉠ ) 처음에는 한국 생활이 아주 힘들었습니다. ( ㉡ ) 그래서 저는 매일 저녁 한국어 공부를 했습니다. 요즘은 한국 친구도 생기고 한국 생활이 재미있습니다. ( ㉢ ) 지난주에는 친구와 같이 처음으로 노래방에도 갔습니다. ( ㉣ ) 다음에는 한국 친구들을 우리 집에 초대하고 싶습니다. [câu chèn: 왜냐하면 한국어를 잘 몰라서 하고 싶은 말을 할 수 없었기 때문입니다.] || ① ㉠ ② ㉡ ③ ㉢ ④ ㉣
9. || ① 저는 올해 봄에 한국에 왔습니다. ② 저는 지금도 한국 생활이 힘듭니다. ③ 저는 저녁마다 한국어를 공부했습니다. ④ 저는 친구와 노래방에 자주 갑니다.
