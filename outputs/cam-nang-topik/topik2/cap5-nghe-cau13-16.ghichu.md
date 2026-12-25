# Ghi chú duyệt: Chọn nội dung giống (Nghe 13–16) · TOPIK II cấp 5

Tệp: `cap5-nghe-cau13-16.json` → `cap5-nghe-cau13-16.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo (`tran_tu_vung: 6`).

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-nghe.md` |
| Câu 1–20 phát 1 lần | [CHUẨN], [ĐỀ-ÂM] (`03-topik2-nghe.md` mục A1) |
| Cấp 5 = 190/300; Nghe khoảng 64/100 = 32 câu đúng (chia đều ba phần) | `03-topik2-nghe.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc: câu 1–36 phần lớn; sai tối đa 2 câu ở 1–20 thì cần thêm khoảng 14 câu trong 21–50 (số học từ 32 − 18) | `03-topik2-nghe.md` mục A4 và B2 (Miwiz suy, không phải quy định); cấp tính theo tổng điểm [CHUẨN] |
| Năng lực cần có | [TC-NIIED] (`03-topik2-nghe.md` mục A3, cấp 5) |
| Số lượt, độ dài chữ Hàn, độ dài phương án, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik2-nghe.md` (giới hạn và đòn bẩy độ khó của nhóm) |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4; mỗi phương án sai gắn một chiến lược của họ, ghi trong ngoặc ở bảng giải |
| Công thức các bước, mẹo | Miwiz soạn, dựa trên `03-topik2-nghe.md` mục E1–E7 ([TT], [GV-SRK], [WEB] là nguồn B–C) |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Luyện mỗi ngày | `03-topik2-nghe.md` mục C1: chép chính tả, đọc đuổi [NC-SH] (nghiên cứu trên người học tiếng Anh), ôn giãn cách [NC-GD] |
| Lộ trình, 45–60 phút mỗi ngày, tuần 2 (câu 1–20 dồn một lượt, sai tối đa 2 câu), tuần 6–7 hai đề mỗi tuần | `03-topik2-nghe.md` mục B2 (gợi ý của Miwiz, không phải quy định) |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; từ vựng kiểm bằng `kiem_bai.py` (trần 6) |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; chủ đề đã tránh trùng bài cấp 3, cấp 4 (grep trong `topik2/*.json`) |

## Nghĩa KRDICT lệch, thiếu hoặc từ đã thay (cần duyệt)

- 폭염 (6급) vượt cấp 5, trong trần 6, đã ghi trong bảng từ vựng; KRDICT "sự nóng bức, oi ả"; bài ghi "đợt nắng nóng gay gắt".
- 동반: KRDICT mục 2 lệch; bài dùng mục 1 "đi cùng". 지점: dùng mục 1 "chi nhánh". 차량 không dùng. 송금: "sự chuyển tiền". 회비: "hội phí". 검토: "xem xét".
- 화상, 서점, 단골, 재택근무, 쉼터, 경로당, 주민센터 (ngoài NIKL hoặc trùng chủ đề bài cũ) đã bỏ. 단골손님, 영업시간, 길어지다 đã thay.

## Ngữ pháp (đối chiếu tay với `nikl-ngu-phap-cap.tsv`; script không kiểm cấp ngữ pháp)

- -는 데다가, -더라고요, -는 동시에, -는 가운데: 5급. -는다면서요: 4급. -기로 하다: 2급.
- Không dùng ngữ pháp 6급.

## Điểm cần người duyệt xem

- Câu 13 (hội thoại): ② là đáp án nói lại; ①, ③, ④ đổi thì, đổi giờ, đổi số. Đây là hội thoại tự soạn về hội cựu sinh viên, không có người thật.
- Câu 14 (thông báo): tên 생활박물관 là hư cấu. ④ nói lại 동반 입장이 제한되다. Cần xác nhận "제한이 있다" không bị coi là "cấm hẳn".
- Câu 15 (bản tin): tên cơ quan và số liệu (30 + 20 = 50) hư cấu, cần người duyệt xác nhận phép cộng 서른 + 스무 tự nhiên với người nghe. Bản tin không nêu tên thật của cấp hành chính.
- Câu 16 (phỏng vấn): hư cấu về một nhóm chạy bộ.
- Độ dài trung bình phương án của câu 14 là 19,5 chữ, sát giới hạn trên 19,8.
- Độ dài bài nghe 148, 132, 138, 118 chữ Hàn (giới hạn 80–171); độ dài trung bình phương án 18,5; 19,5; 17,2; 16,0 (giới hạn 11,2–19,8).
- Vị trí đáp án: ②, ④, ①, ③.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng ngữ pháp.

1. 여자: 박 과장님, 이번 졸업 동창회가 다음 달로 미뤄졌다면서요? / 남자: 네, 원래는 이번 달 말에 하기로 했는데 예약한 식당이 문을 닫는 데다가 참석하기 어렵다는 동창이 많아서 미루기로 했어요. 새 날짜는 다음 달 둘째 주 토요일이에요. / 여자: 그럼 회비는 언제까지 내야 하나요? / 남자: 모임 한 주 전까지 내시면 돼요. 대신 해외에 사는 동창은 송금이 오래 걸리니까 이번 달 안에 미리 보내 주면 좋겠어요. || ① 동창회는 원래 계획대로 이번 달 말에 열린다. ② 해외에 사는 동창은 이번 달 안에 회비를 미리 보내는 것이 좋다. ③ 회비는 모임 하루 전까지 내면 된다. ④ 새 모임 날짜는 다음 달 첫째 주 토요일이다.
2. 여자: 생활박물관을 찾아 주신 관람객 여러분께 안내 말씀 드립니다. 이번 달부터 매주 금요일에는 박물관을 밤 아홉 시까지 열어 야간 관람을 운영합니다. 야간 관람은 홈페이지에서 하루 전까지 예약하신 분만 입장하실 수 있으며, 오후 여섯 시 이후에는 어린이 동반 입장이 제한됩니다. 자세한 내용은 안내 창구에 문의해 주시기 바랍니다. || ① 야간 관람은 매주 토요일마다 운영된다. ② 야간 관람은 현장에서 표를 사면 바로 입장할 수 있다. ③ 안내 창구에서 야간 관람 예약을 받는다. ④ 오후 여섯 시 이후에는 어린이와 함께 입장하는 데 제한이 있다.
3. 남자: 폭염이 계속되는 가운데 한 구청이 낮 동안 쉴 수 있는 시원한 공간을 늘리기로 했습니다. 지금까지는 구청이 운영하는 건물 서른 곳이 휴식 공간으로 쓰였는데, 이번에는 도서관과 은행 지점 스무 곳이 새로 더해집니다. 새 공간은 다음 주부터 문을 열고, 구청은 시원한 물과 안내 직원을 두는 동시에 밤 아홉 시까지 운영하는 방안도 검토하고 있습니다. || ① 시원한 휴식 공간이 모두 쉰 곳으로 늘어난다. ② 새 공간은 이번 달 말부터 문을 연다. ③ 밤 아홉 시까지 여는 방안은 이미 시행되고 있다. ④ 도서관은 이미 휴식 공간으로 쓰이고 있었다.
4. 여자: 회장님은 동네 달리기 모임을 이끌고 계신데요. 어떻게 시작하셨어요? / 남자: 혼자 달릴 때는 사흘을 못 넘기고 그만두곤 했어요. 그래서 이웃 몇 분과 매주 토요일 아침에 같이 뛰기로 했더니 처음에는 네 명이던 모임이 지금은 서른 명이 넘습니다. 같이 뛰는 날에는 혼자 뛸 때보다 거리가 두 배쯤 늘더라고요. || ① 회장은 혼자 달릴 때도 오래 계속했다. ② 달리기 모임은 한 달에 한 번 열린다. ③ 같이 뛰는 날에는 혼자일 때보다 더 많이 달린다. ④ 모임은 처음부터 서른 명이 넘게 모였다.
5. 비싼 데다가 멀어서 안 가요.
6. 손님이 그렇게 말하더라고요.
7. 물을 두는 동시에 직원도 배치합니다.
8. 더위가 계속되는 가운데 행사가 열렸습니다.
9. 이사 간다면서요?
10. 화요일에 하기로 했어요.

## Lưu ý chung

- Bộ thẻ đề xuất = số dòng các bảng từ, câu chốt hoặc đọc số (nếu có), ngữ pháp + số câu mẫu. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
