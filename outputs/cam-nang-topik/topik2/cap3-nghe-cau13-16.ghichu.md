# Ghi chú duyệt: Chọn nội dung giống (Nghe 13–16) · TOPIK II cấp 3

Tệp: `cap3-nghe-cau13-16.json` → `cap3-nghe-cau13-16.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-nghe.md` |
| Câu 1–20 phát 1 lần | [CHUẨN], [ĐỀ-ÂM] (`03-topik2-nghe.md` mục A1) |
| Cấp 3 = 120/300; Nghe khoảng 40/100 = 20 câu (chia đều ba phần) | `03-topik2-nghe.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc câu 1–20, bù bằng 21–50 hoặc Đọc, Viết | `03-topik2-nghe.md` mục A4 (Miwiz suy, không phải quy định); cấp tính theo tổng điểm [CHUẨN] (`00-muc-luc-va-nguon.md`) |
| Năng lực cần có | [TC-NIIED] (`03-topik2-nghe.md` mục A3, cấp 3; cấp 4 cho bản tin) |
| Số lượt, độ dài chữ Hàn, độ dài phương án, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik2-nghe.md` (giới hạn và đòn bẩy độ khó của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược của họ, ghi trong ngoặc ở bảng giải |
| Công thức các bước, mẹo | Miwiz soạn, dựa trên `03-topik2-nghe.md` mục E1–E7 ([TT], [GV-SRK], [WEB] là nguồn B–C) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Luyện mỗi ngày | `03-topik2-nghe.md` mục C1: chép chính tả, đọc đuổi [NC-SH] (nghiên cứu trên người học tiếng Anh), ôn giãn cách [NC-GD] |
| Lộ trình, 45–60 phút mỗi ngày, tuần | `03-topik2-nghe.md` mục B2 (gợi ý của Miwiz, không phải quy định) |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; kiểm bằng `kiem_bai.py` (trần cấp 3) |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi` |
| Họ nhiễu C1–C8 | [TK họ C] |
| Bốn loại bài cố định 13–16 | `design-guide/pbt/topik2-nghe.md` (khung cố định); cột "hay hỏi chi tiết gì" Miwiz soạn |
| "Phương án thường theo thứ tự bài nghe" | Kinh nghiệm người thi [TT], không phải quy định, cần duyệt |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 매장: KRDICT trả về "mai táng", "chôn giấu" trước. Bài dùng "cửa hàng (gian hàng)".
- 무료: có mục "vô vị, tẻ nhạt". Bài dùng "miễn phí".
- 지하: có mục "âm phủ", "ngầm". Bài dùng "tầng hầm".
- 나누다: KRDICT "chia, phân chia". Bài thêm "chia sẻ", Miwiz soạn.
- 고객: KRDICT "khách hàng".

## Điểm cần người duyệt xem

- Câu mẫu 1 ③: người nữ chưa học; gắn C1/C2 (việc của người nam gán cho người nữ).
- Câu mẫu 2: thông báo dùng 하니 (-으니, 3급). Người duyệt xem 많이 이용해 주시기 바랍니다 có tự nhiên trong thông báo siêu thị không.
- Câu mẫu 3 (bản tin hỏa hoạn, không có người bị thương): chọn để luyện bẫy trái nội dung. Chủ đề sự cố không có thương vong, hợp danh mục cấm của `chung.md`.
- Câu mẫu 3 ③: "30분 만에" tính từ lúc nào không rõ (từ khi cháy hay khi lính cứu hỏa đến); phương án giữ nguyên cụm của bài nên không lệch.
- Câu mẫu 4 ①: 나눠 드립니다 → 나누어 준다 (đổi kính ngữ).
- Vị trí đáp án: ④, ②, ③, ①. Bài nghe 105, 86, 94, 108 chữ (giới hạn 80–171). Phương án trung bình 13.5, 12.8, 12.2, 13.5 chữ.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 여자: 민수 씨, 요즘 수영을 배운다고 들었어요. / 남자: 네, 회사 근처 수영장에서 한 달 전부터 배우고 있어요. 처음에는 물이 무서웠는데 지금은 괜찮아요. / 여자: 저도 배우고 싶은데 아침 수업은 일찍 일어나야 해서 힘들 것 같아요. / 남자: 거기는 저녁 수업도 있어요. 제가 시간표를 알아봐 줄게요. || ① 남자는 수영을 배운 지 일 년이 됐다. ② 남자는 지금도 물을 무서워한다. ③ 여자는 아침 수영 수업을 듣고 있다. ④ 이 수영장에는 저녁 수업도 있다.
2. 여자: 고객 여러분께 안내 말씀 드리겠습니다. 오늘 저녁 7시부터 지하 1층 식품 매장에서 과일 할인 행사를 합니다. 사과, 딸기 등 모든 과일을 30퍼센트 할인해 드립니다. 할인 행사는 오늘 하루만 하니 많이 이용해 주시기 바랍니다. || ① 할인 행사는 이틀 동안 열린다. ② 과일을 평소보다 싸게 살 수 있다. ③ 할인 행사는 1층 매장에서 한다. ④ 매장의 모든 물건을 할인해서 판다.
3. 남자: 어제 오후 세 시쯤 한 아파트 주차장에서 불이 났습니다. 불은 주차장에 세워 둔 차에서 시작됐습니다. 소방관들이 빨리 도착해서 30분 만에 불을 껐습니다. 다친 사람은 없었지만 차 세 대가 탔습니다. 경찰은 불이 난 원인을 조사하고 있습니다. || ① 이 불 때문에 다친 사람이 있다. ② 불은 아파트 안에서 시작됐다. ③ 주차장의 불은 30분 만에 꺼졌다. ④ 경찰은 불이 난 원인을 알아냈다.
4. 여자: 사장님, 이 빵집은 아침 일찍 문을 연다고 들었는데요. / 남자: 네, 출근하는 손님들을 위해서 아침 6시에 문을 엽니다. 처음에는 손님이 별로 없었는데 지금은 아침마다 줄을 서서 기다리는 분들도 있습니다. 빵은 매일 아침 직접 만들고, 그날 남은 빵은 저녁에 이웃들에게 나눠 드립니다. || ① 남은 빵은 이웃에게 나누어 준다. ② 처음부터 이 빵집에는 손님이 많았다. ③ 이 빵집은 저녁 6시에 문을 연다. ④ 남자는 다른 가게에서 빵을 사 온다.
5. 수영을 배운다고 들었어요.
6. 손님들을 위해서 일찍 문을 엽니다.
7. 늦지 않도록 미리 오세요.
8. 주차장에 세워 둔 차
9. 처음에는 무서웠는데 지금은 괜찮아요.
10. 남자: 한 달 전부터 배우고 있어요.
11. 여자는 수영을 배우고 있다.
12. 남자: 거기는 저녁 수업도 있어요.
13. 남자는 저녁 수업을 듣는다.
14. 다친 사람은 없었습니다.
15. 이 불 때문에 다친 사람이 있다.
16. 아침 6시에 문을 엽니다.
17. 이 빵집은 주말에 쉰다.
18. 지하 1층 식품 매장에서
19. 할인 행사는 1층에서 한다.
20. 과일을 30퍼센트 할인해 드립니다.
21. 모든 물건을 할인한다.
22. 원인을 조사하고 있습니다.
23. 경찰은 원인을 알아냈다.
24. 운동을 시작한 후에 잠을 잘 자요.
25. 잠을 잘 자서 운동을 시작했다.

## Lưu ý chung

- Kiểm cấp từ bằng `kiem_bai.py` với `tran_tu_vung: 3`: không có từ cấp 4 trở lên trong câu mẫu và bảng. Ngữ pháp trong câu mẫu đã đối chiếu `nikl-ngu-phap-cap.tsv` bằng tay: chỉ dùng mục 1–3급 (tránh -는대요, -더니, -어야지요, 에 따르면, -는 바람에 vì là 4급).
- Bộ thẻ đề xuất 21 thẻ = số dòng các bảng từ, câu chốt, ngữ pháp + số câu mẫu. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
