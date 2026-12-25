# Ghi chú duyệt: Chọn câu nói tiếp theo (Nghe 4–8) · TOPIK II cấp 4

Tệp: `cap4-nghe-cau4-8.json` → `cap4-nghe-cau4-8.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo (`tran_tu_vung: 4`).

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-nghe.md` |
| Câu 1–20 phát 1 lần | [CHUẨN], [ĐỀ-ÂM] (`03-topik2-nghe.md` mục A1) |
| Cấp 4 = 150/300; Nghe khoảng 50/100 = 25 câu đúng (chia đều ba phần) | `03-topik2-nghe.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc: câu 1–20, thêm khoảng 5 câu trong 21–36; nhóm 37–50 chưa cần chắc hết | `03-topik2-nghe.md` mục A4 (Miwiz suy, không phải quy định); cấp tính theo tổng điểm [CHUẨN] |
| Năng lực cần có | [TC-NIIED] (`03-topik2-nghe.md` mục A3, cấp 4) |
| Số lượt, độ dài chữ Hàn, độ dài phương án, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik2-nghe.md` (giới hạn và đòn bẩy độ khó của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược của họ, ghi trong ngoặc ở bảng giải |
| Công thức các bước, mẹo | Miwiz soạn, dựa trên `03-topik2-nghe.md` mục E1–E7 ([TT], [GV-SRK], [WEB] là nguồn B–C) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Luyện mỗi ngày | `03-topik2-nghe.md` mục C1: chép chính tả, đọc đuổi [NC-SH] (nghiên cứu trên người học tiếng Anh), ôn giãn cách [NC-GD] |
| Lộ trình, 45–60 phút mỗi ngày, tuần 2 (câu 1–12 dồn một lượt), tuần 6–7 hai đề mỗi tuần | `03-topik2-nghe.md` mục B2 (gợi ý của Miwiz, không phải quy định) |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ vựng kiểm bằng `kiem_bai.py` (trần 4) |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; chủ đề đã tránh trùng bài cấp 3 trở xuống |

## Nghĩa KRDICT lệch, thiếu hoặc từ đã thay (cần duyệt)

- 서운하다: KRDICT "tiếc rẻ, tiếc nuối"; bài dùng "buồn (vì người khác không như mong)", Miwiz soạn.
- 신경: KRDICT mục 1 "dây thần kinh", mục 2 "thần kinh, đầu óc"; bài dùng "sự quan tâm, bận tâm" trong cụm 신경 쓰다, Miwiz soạn.
- 눈치: KRDICT "sự tinh ý"; bài thêm "nhìn sắc mặt".
- 글쎄요: KRDICT "để xem đã"; bài ghi "hừm, chưa chắc (né tránh)".
- 붕대 (5급), -는 탓에 (탓 5급) đã bỏ vì vượt trần 4; ví dụ -는 줄 알다 thay cho -는 탓에.

## Ngữ pháp (đối chiếu tay với `nikl-ngu-phap-cap.tsv`; script không kiểm cấp ngữ pháp)

- -는 바람에, -는 줄 알다, -는대요, -던데요, -을걸요: 4급. -거든요, -잖아요: 3급.
- Không dùng ngữ pháp từ 6급 (đã tránh -는다는, -자는 và các dạng định ngữ trích dẫn). Ngữ pháp 5급 không xuất hiện trong câu mẫu.

## Điểm cần người duyệt xem

- Mẫu 2: người nữ từ chối bằng cách kể lịch bận. Cần người duyệt xác nhận ④ là câu duy nhất hợp ngụ ý; ① coi như nhận lời, ② sai thì (đám cưới chưa diễn ra), ③ sai vai.
- Mẫu 3: ① suy từ "글쎄요 + -던데요" là kết quả không tốt. Phương án ① khá tế nhị, nên người duyệt đọc kỹ để chắc không có phương án nào khác cũng hợp.
- Mẫu 1: câu "어디 다쳤어요?" rồi người nam trả lời nguyên nhân, nên câu đáp ② "저런, 많이 아팠겠어요" nối tiếp.
- Độ dài lời thoại nghe được: 37, 62, 37 chữ (giới hạn 32–75, 3 lượt). Phương án trung bình 13,2; 14,2; 13,2 chữ (giới hạn 8,8–15,2).
- Vị trí đáp án: ②, ④, ①.
- -던데요 và -을걸요 xếp 4급 theo mục -던데1 và -을걸 trong tệp NIKL (mục D3 của cẩm nang tổng ghi 3급 cho -던데요; tệp NIKL có cả -던데2 3급 nghĩa cảm thán).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 여자: 민수 씨, 팔은 왜 그래요? 어디 다쳤어요? / 남자: 어제 비가 오는 바람에 길이 미끄러워서 넘어졌거든요. / 여자: ________ || ① 비가 와서 길이 미끄러웠겠어요. ② 저런, 많이 아팠겠어요. 병원에는 가 봤어요? ③ 저도 어제 비를 맞고 집에 갔어요. ④ 약은 약국에서 사면 돼요.
2. 남자: 수미 씨, 이번 주말에 이사하는데 혹시 시간 되면 좀 도와줄 수 있어요? / 여자: 이번 주말요? 토요일에는 친구 결혼식에 가야 하고 일요일에는 부모님이 올라오신대요. / 남자: ________ || ① 그럼 토요일 아침에 일찍 오세요. ② 친구 결혼식은 즐거웠겠어요. ③ 일요일에는 제가 이사를 도와 드릴게요. ④ 그럼 힘들겠네요. 다른 분께 부탁할게요.
3. 여자: 김 대리님은 이번 승진 시험에 합격하셨겠지요? / 남자: 글쎄요. 어제 보니까 얼굴이 별로 안 좋던데요. / 여자: ________ || ① 그럼 시험 이야기는 하지 않는 게 좋겠네요. ② 정말 잘됐네요. 축하해야겠어요. ③ 저도 어제 얼굴이 안 좋았어요. ④ 시험은 다음 달에 볼 거래요.
4. 저런, 많이 아팠겠어요. 병원에는 가 봤어요?
5. 그럼 어렵겠네요. 다른 사람한테 부탁해 볼게요.
6. 그럼 시험 이야기는 하지 않는 게 좋겠네요.
7. 잘하기는요. 아직 부족해요.
8. 아, 맞다. 깜빡했어요. 다음에 가요.
9. 괜찮아요. 저도 방금 왔어요.
10. 비가 오는 바람에 넘어졌어요.
11. 합격한 줄 알았는데 아니었어요.
12. 부모님이 올라오신대요.
13. 얼굴이 별로 안 좋던데요.
14. 지금 가면 사람이 많을걸요.
15. 길이 미끄러워서 넘어졌거든요.
16. 내일은 쉬는 날이잖아요.
17. 남자: 비가 오는 바람에 길이 미끄러워서 넘어졌거든요.
18. 여자: 토요일에는 결혼식, 일요일에는 부모님이 오신대요.
19. 친구 결혼식에 가야 하고
20. 남자: 어제 보니까 얼굴이 별로 안 좋던데요.
21. 남자: 어제 넘어졌거든요.

## Lưu ý chung

- Bộ thẻ đề xuất 21 thẻ = số dòng các bảng từ, đọc số hoặc câu chốt, ngữ pháp + số câu mẫu. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
