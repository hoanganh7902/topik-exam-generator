# Ghi chú duyệt: Chọn câu nói tiếp theo (Nghe 4–8) · TOPIK II cấp 3

Tệp: `cap3-nghe-cau4-8.json` → `cap3-nghe-cau4-8.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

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
| Họ nhiễu A1, A3–A7 | [TK họ A] |
| Bảng chức năng lượt nói → câu đáp | Miwiz soạn, dựa trên mục "chức năng giao tiếp" của `design-guide` |
| Ngữ pháp D3 | `03-topik2-nghe.md` mục D3 (-잖아요, -거든요, -을 텐데, 3급) và [NIKL] cho -기는요, -을 테니까, -어야겠-, -던데요 (3급) |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 다행: KRDICT "sự may mắn bất ngờ". Bài dùng 다행이다 "may quá, thật may", Miwiz soạn.
- 속상하다: KRDICT "buồn lòng, buồn phiền". Bài thêm "bực bội", Miwiz soạn.
- 떨리다: KRDICT "run rẩy". Bài ghi "run, hồi hộp" (nghĩa trong ngữ cảnh phát biểu), Miwiz soạn.
- 걱정: KRDICT có nghĩa thứ hai "sự quở trách". Bài dùng "nỗi lo".
- 혹시: KRDICT có 4 nghĩa. Bài dùng nghĩa hỏi dè dặt "không biết có phải".
- 아쉽다: KRDICT "tiếc rẻ", "đáng tiếc". Bài ghi "tiếc".

## Điểm cần người duyệt xem

- Câu mẫu 1 ③ (그럼 일을 일찍 끝내서 다행이에요): sai vì việc chưa xong. Người duyệt xem có cách hiểu nào thành đúng không.
- Câu mẫu 2 ① (그래요? 저는 전혀 몰랐어요.): đáp án dựa trên hàm ý động viên. Xem có tự nhiên với người bản ngữ không.
- Câu mẫu 3: người nam dùng 돕기로 했잖아요, giả định người nữ đã biết. Đáp án 아, 그랬지요 khớp hàm ý này.
- Câu mẫu 3 ① bỏ qua lời từ chối; gắn A4 (sai chức năng).
- Bảng chức năng: một vài ví dụ (잘하기는요. 아직 부족해요.) tương tự ví dụ ngữ pháp, chấp nhận lặp.
- Vị trí đáp án: ④, ①, ②. Hội thoại 35, 33, 36 chữ (giới hạn 32–75, đều ngắn). Phương án trung bình 14.2, 11.5, 14.5 chữ.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 남자: 수미 씨, 요즘 매일 밤늦게까지 회사에 있네요. / 여자: 네, 다음 주까지 끝내야 하는 일이 있거든요. / 남자: ________ || ① 저는 다음 주에 회사에 있을 거예요. ② 회사가 집에서 가까워서 좋겠어요. ③ 그럼 일을 일찍 끝내서 다행이에요. ④ 그렇게 늦게까지 일하면 힘들 텐데요.
2. 여자: 민수 씨, 오늘 발표 정말 잘하던데요. / 남자: 잘하기는요. 너무 떨려서 몇 번이나 실수했어요. / 여자: ________ || ① 그래요? 저는 전혀 몰랐어요. ② 실수를 안 해서 정말 다행이에요. ③ 발표는 언제 하기로 했어요? ④ 발표 자료를 잃어버렸군요.
3. 여자: 이번 토요일에 같이 바다에 갈래요? / 남자: 가고 싶은데 토요일에는 동생 이사를 돕기로 했잖아요. / 여자: ________ || ① 그럼 토요일 아침에 바다로 출발해요. ② 아, 그랬지요. 그럼 다음 주에 가요. ③ 동생이 이사를 도와줘서 고마웠어요. ④ 네, 저도 지난 토요일에 바다에 갔어요.
4. 그래도 좀 쉬면서 하세요.
5. 잘하기는요. 아직 부족해요.
6. 미안해요. 그날은 약속이 있거든요.
7. 그럼 다음 주에 가요.
8. 네, 제가 해 드릴게요.
9. 괜찮아요. 저도 방금 왔어요.
10. 다음 주까지 끝내야 하는 일이 있거든요.
11. 토요일에 동생 이사를 돕기로 했잖아요.
12. 늦게까지 일하면 힘들 텐데요.
13. 잘하기는요. 아직 멀었어요.
14. 제가 연락할 테니까 기다리세요.
15. 우산을 하나 사야겠어요.
16. 발표 정말 잘하던데요.
17. 여자: 이 식당은 늘 사람이 많네요.
18. 네, 사람이 정말 좋네요.
19. 남자: 시험에 떨어져서 너무 속상해요.
20. 축하해요. 정말 잘됐네요.
21. 여자: 내일 같이 등산 갈래요?
22. 네, 어제 정말 재미있었어요.
23. 남자: 이 서류 좀 복사해 줄 수 있어요?
24. 서류가 생각보다 두껍네요.
25. 여자: 우산을 안 가져왔어요. 남자: 제 우산을 같이 써요.
26. 여자: 저는 우산을 안 가져왔어요.

## Lưu ý chung

- Kiểm cấp từ bằng `kiem_bai.py` với `tran_tu_vung: 3`: không có từ cấp 4 trở lên trong câu mẫu và bảng. Ngữ pháp trong câu mẫu đã đối chiếu `nikl-ngu-phap-cap.tsv` bằng tay: chỉ dùng mục 1–3급 (tránh -는대요, -더니, -어야지요, 에 따르면, -는 바람에 vì là 4급).
- Bộ thẻ đề xuất 21 thẻ = số dòng các bảng từ, câu chốt, ngữ pháp + số câu mẫu. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
