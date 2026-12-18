# Ghi chú duyệt: Chọn đồ thị (Nghe 3) · TOPIK II cấp 3

Tệp: `cap3-nghe-cau3.json` → `cap3-nghe-cau3.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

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
| Họ nhiễu J5 | [TK họ J5]; các kiểu sai (xu hướng, thứ hạng, số, đảo nhóm, mức tăng) là cách Miwiz chia nhỏ J5 |
| "Bốn đồ thị có thể nói về một hoặc hai nội dung của bản tin" | Miwiz viết thận trọng từ `design-guide` ("4 đồ thị hoặc bảng"), không khẳng định khuôn cố định |
| Bản tin là năng lực cấp 4 | [TC-NIIED] (`03-topik2-nghe.md` mục A3) |
| Bảng đọc số | Miwiz soạn |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 조사: mục đầu KRDICT là "điếu văn", "trợ từ". Bài dùng "sự điều tra, khảo sát".
- 대상: KRDICT trả về "đại doanh nhân", "giải nhất" trước. Bài dùng "đối tượng".
- 성인: có mục "thánh nhân". Bài dùng "người trưởng thành".
- 이상: nhiều mục (lý tưởng, bất thường). Bài dùng "trở lên".
- 배 (두 배): KRDICT xếp nghĩa "lần, gấp" ở mục cao cấp; NIKL xếp 배 cấp 1 (theo nghĩa khác). Bài ghi "gấp đôi" cho cụm 두 배.
- 다음으로: KRDICT có 다음 "tiếp theo"; nghĩa cụm "tiếp theo là" Miwiz soạn.

## Điểm cần người duyệt xem

- Từ cấp 4 hay gặp trong bản tin thật (감소, 비율, 응답, 순위, 절반, 그래프 trong lời đọc, 에 따르면, 에 비해) bị trần cấp 3 chặn nên không đưa vào bài; bài chỉ nói chung là có từ cấp 4. Người duyệt cân nhắc có nên nâng trần lên 4 cho riêng bảng từ của bài này không (cần đồng ý trước).
- Câu mẫu 1: bản tin 121 chữ, sát trần 126. 4 đồ thị: ①② cùng tiêu đề, ③④ cùng tiêu đề; ③④ đều sai thứ hạng nên chỉ ② đúng.
- Câu mẫu 2: ③ đúng; ① đổi số 운동/아르바이트, ② đổi hạng 1.
- Câu mẫu 3: dùng bảng thay đồ thị (design-guide cho phép "đồ thị hoặc bảng"). ① đúng.
- Vị trí đáp án: ②, ③, ①. Độ dài 121, 89, 97 chữ.
- Số liệu trong câu mẫu là số giả định, không phải thống kê thật.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 남자: 혼자 영화를 보는 사람이 꾸준히 늘고 있습니다. 성인 천 명에게 물어본 결과, 혼자 영화를 본 적이 있는 사람은 2015년 20퍼센트에서 2020년 35퍼센트, 2025년 50퍼센트로 늘었습니다. 이유로는 '보고 싶은 영화를 마음대로 고를 수 있어서'가 가장 많았고, 다음으로 '시간을 맞추지 않아도 돼서', '영화에 집중할 수 있어서' 순이었습니다. || ① Đồ thị đường «혼자 영화를 본 적이 있는 사람»: 2015 20% → 2020 35% → 2025 30% ② Đồ thị đường «혼자 영화를 본 적이 있는 사람»: 2015 20% → 2020 35% → 2025 50% ③ Đồ thị cột «혼자 영화를 보는 이유»: 1. 시간을 맞추지 않아도 돼서 · 2. 영화를 마음대로 고를 수 있어서 · 3. 영화에 집중할 수 있어서 ④ Đồ thị cột «혼자 영화를 보는 이유»: 1. 영화를 마음대로 고를 수 있어서 · 2. 영화에 집중할 수 있어서 · 3. 시간을 맞추지 않아도 돼서
2. 여자: 대학생 오백 명에게 방학에 가장 하고 싶은 일을 물어본 결과, '여행'이 45퍼센트로 가장 많았고, 다음으로 '아르바이트'가 30퍼센트, '운동'이 15퍼센트였습니다. 방학에 여행을 간 학생도 5년 전 20퍼센트에서 올해 40퍼센트로 두 배 늘었습니다. || ① Đồ thị tròn «방학에 가장 하고 싶은 일»: 여행 45% · 운동 30% · 아르바이트 15% · 기타 10% ② Đồ thị tròn «방학에 가장 하고 싶은 일»: 아르바이트 45% · 여행 30% · 운동 15% · 기타 10% ③ Đồ thị cột «방학에 여행을 간 학생»: 5년 전 20% · 올해 40% ④ Đồ thị cột «방학에 여행을 간 학생»: 5년 전 40% · 올해 20%
3. 남자: 직장인 천 명에게 점심시간에 주로 무엇을 하는지 조사했습니다. 그 결과, 남성은 '운동'이라고 대답한 사람이 가장 많은 반면, 여성은 '산책'이라고 대답한 사람이 가장 많았습니다. 점심시간에 낮잠을 잔다는 사람은 남녀 모두 10퍼센트 정도였습니다. || ① Bảng «점심시간에 하는 일 1위»: 남성 운동 · 여성 산책 ② Bảng «점심시간에 하는 일 1위»: 남성 산책 · 여성 운동 ③ Bảng «점심시간에 하는 일 1위»: 남성 운동 · 여성 운동 ④ Đồ thị cột «점심시간에 낮잠을 자는 사람»: 남성 10% · 여성 30%
4. 사십오 퍼센트
5. 이천이십오 년
6. 육십만 명
7. 직장인에게 물어본 결과
8. 남성은 늘어난 반면 여성은 줄었습니다.
9. 혼자 사는 사람이 많아졌습니다.
10. 손님이 꾸준히 늘어 왔습니다.
11. 운동을 한다고 대답했습니다.
12. 20퍼센트에서 40퍼센트로 늘었습니다.
13. 꾸준히 늘었습니다.
14. '여행'이 가장 많았고, 다음으로 '운동'...
15. 45퍼센트로 가장 많았습니다.
16. 두 배로 늘었습니다.

## Lưu ý chung

- Kiểm cấp từ bằng `kiem_bai.py` với `tran_tu_vung: 3`: không có từ cấp 4 trở lên trong câu mẫu và bảng. Ngữ pháp trong câu mẫu đã đối chiếu `nikl-ngu-phap-cap.tsv` bằng tay: chỉ dùng mục 1–3급 (tránh -는대요, -더니, -어야지요, 에 따르면, -는 바람에 vì là 4급).
- Bộ thẻ đề xuất 28 thẻ = số dòng các bảng từ, câu chốt, ngữ pháp + số câu mẫu. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
