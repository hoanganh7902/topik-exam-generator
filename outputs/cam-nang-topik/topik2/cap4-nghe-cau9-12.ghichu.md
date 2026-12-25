# Ghi chú duyệt: Chọn hành động tiếp theo (Nghe 9–12) · TOPIK II cấp 4

Tệp: `cap4-nghe-cau9-12.json` → `cap4-nghe-cau9-12.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo (`tran_tu_vung: 4`).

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

- 물가: KRDICT có mục "bờ nước" và "vật giá"; bài dùng "giá cả hàng hóa nói chung".
- 부담: KRDICT 4 mục; bài dùng "gánh nặng, áp lực".
- 수선: KRDICT mục đầu "sự rối rít"; bài dùng mục 2 "việc sửa quần áo".
- 찾다: bài dùng nghĩa "rút (tiền)" (mục 4 của KRDICT là lấy lại, nhận lại).
- 축의금, 요금제, 수선집, 자기소개서 (ngoài danh mục NIKL) đã thay bằng 봉투에 돈, 요금 방식, 옷 수선하는 가게, 자기소개.

## Ngữ pháp (đối chiếu tay với `nikl-ngu-phap-cap.tsv`; script không kiểm cấp ngữ pháp)

- -는 대로, -는 김에: 4급. -기로 하다: 2급. -을 테니까, -어야겠다, -는 대신에, -는 모양이다: 3급.
- Không dùng ngữ pháp từ 6급 (đã tránh -는다는, -자는 và các dạng định ngữ trích dẫn). Ngữ pháp 5급 không xuất hiện trong câu mẫu.

## Điểm cần người duyệt xem

- Mẫu 1: 4 lượt, 123 chữ (giới hạn 64–126, sát mức trên). Hành động cuối: rút tiền ở ngân hàng; "봉투에 돈을 넣는다" là việc sau (bẫy).
- Mẫu 2: 5 lượt, 107 chữ. Người nữ bác đề xuất 선풍기; đáp án so sánh cước. Phương án "에어컨을 끄고 잔다" và "전기 회사에 전화한다" là nhiễu không được nhắc (N4).
- Mẫu 3: 5 lượt, 112 chữ, kết thúc ở lượt của người nam. Việc của người nữ suy từ "옷 수선하는 가게에 가 볼까요?" và "그래요" của người nam.
- Phương án trung bình 8,5; 7,5; 7,8 chữ (giới hạn 5,2–9,2).
- Vị trí đáp án: ④, ①, ②.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 남자: 다음 달 동료 결혼식에 가지요? 선물은 뭘로 할 거예요? / 여자: 작년에는 선물을 샀는데 물가가 올라서 부담돼요. 봉투에 돈을 넣을까 해요. / 남자: 다른 사람들이 얼마를 내는지 알아보는 게 좋겠어요. 제가 과장님께 여쭤볼까요? / 여자: 아니에요, 어제 직원한테 물어봤어요. 모두 팔만 원 정도 낸대요. 은행에 들러서 현금부터 찾아 올게요. || ① 선물을 사러 간다. ② 과장님께 여쭤본다. ③ 직원들에게 물어본다. ④ 은행에서 현금을 찾는다.
2. 여자: 이번 달 전기 요금이 너무 많이 나왔어요. 에어컨을 많이 쓴 모양이에요. / 남자: 그럼 에어컨 대신 선풍기를 켜 보는 건 어때요? / 여자: 그래도 너무 더울 때는 어쩔 수 없잖아요. / 남자: 다음 달부터 새로운 요금 방식이 생긴대요. 지금 확인해 보면 어때요? / 여자: 그래요? 그럼 지금 휴대 전화로 비교해 볼게요. || ① 요금을 비교한다. ② 선풍기를 켠다. ③ 에어컨을 끄고 잔다. ④ 전기 회사에 전화한다.
3. 남자: 내일 면접인데 준비는 다 했어요? / 여자: 자기소개는 읽어 봤는데 아직 입을 옷을 못 골랐어요. 정장 단추가 떨어졌거든요. / 남자: 지금 세탁소에 맡기면 오늘 안에 안 될 텐데요. / 여자: 그럼 옷 수선하는 가게에 가 볼까요? 단추만 달면 금방 해 줄 거예요. / 남자: 그래요. 그동안 저는 면접 질문 정리해 놓은 걸 보내 줄게요. || ① 세탁소에 맡긴다. ② 정장 단추를 달러 간다. ③ 질문을 정리한다. ④ 자기소개를 읽는다.
4. 도착하는 대로 연락할게요.
5. 은행에 가는 김에 현금도 찾아 올게요.
6. 봉투에 돈을 넣기로 했어요.
7. 제가 연락할 테니까 표를 사 주세요.
8. 지금 은행에 가야겠어요.
9. 에어컨 대신에 선풍기를 켜요.
10. 요금이 많이 나온 모양이에요.
11. 여자: 어제 직원한테 물어봤어요.
12. 남자: 제가 과장님께 여쭤볼까요?
13. 남자: 선풍기를 켜고 지내 보는 건 어때요? 여자: 그래도 어쩔 수 없잖아요.
14. 여자: 휴대 전화로 비교해 볼게요.
15. 여자: 은행에 들러서 현금부터 찾아 올게요.

## Lưu ý chung

- Bộ thẻ đề xuất 22 thẻ = số dòng các bảng từ, đọc số hoặc câu chốt, ngữ pháp + số câu mẫu. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
