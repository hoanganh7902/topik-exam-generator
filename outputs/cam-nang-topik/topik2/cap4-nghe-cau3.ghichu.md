# Ghi chú duyệt: Chọn đồ thị (Nghe 3) · TOPIK II cấp 4

Tệp: `cap4-nghe-cau3.json` → `cap4-nghe-cau3.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo (`tran_tu_vung: 4`).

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

- 순위: KRDICT chỉ có "trật tự" (vị trí xếp theo tiêu chuẩn); bài dùng "thứ hạng", Miwiz soạn.
- 물가 và 통계, 평균, 비율, 응답, 절반, 감소, 취업, 자격증, 결제, 차이: nghĩa KRDICT khớp, bài rút gọn.
- 꼽다: KRDICT mục 2 "vạch ra, đưa ra"; bài ghi "chọn ra, kể ra".
- 직무 (6급), 응답자 (5급), 수치 (5급) đã tránh vì vượt trần 4; mục "일해 본 경험" thay cho 직무 경험.
- "에 따르면" thuộc mục 에 따라 (4급) của danh mục NIKL; công cụ kiểm tách thành 따르다 + 급 nên ghi "(cấp 4)" thay vì "(4급)" ở hai ô ngữ pháp 에 따르면 và 에 비해.

## Ngữ pháp (đối chiếu tay với `nikl-ngu-phap-cap.tsv`; script không kiểm cấp ngữ pháp)

- 에 따르면 (에 따라), 에 비해 (에 비하여), -더니, -으며: 4급. -는 반면: 3급.
- Không dùng ngữ pháp từ 6급 (đã tránh -는다는, -자는 và các dạng định ngữ trích dẫn). Ngữ pháp 5급 không xuất hiện trong câu mẫu.

## Điểm cần người duyệt xem

- Số liệu nhất quán: mẫu 1 (60 → 40 → 20, 절반 của 40 là 20; 휴대 전화 10 → 45); mẫu 2 (38 + 27 + 20 + 15 = 100); mẫu 3 (180 − 40 = 140, 150 − 70 = 80). Số liệu là ví dụ hư cấu, không dẫn nguồn thật.
- Mẫu 1: bản tin có hai nội dung (tiền mặt, điện thoại). Chỉ đồ thị ③ khớp; đồ thị về điện thoại (②) đã làm sai số để không có hai đáp án.
- Mẫu 2: ④ loại vì bản tin nói 2 năm trước 30%, năm nay 38%.
- Độ dài 105, 101, 71 chữ (giới hạn 38–126, 1 lượt).
- Vị trí đáp án: ③, ①, ④.
- Đồ thị tả bằng chữ và số, không có ảnh.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 남자: 현금 대신 휴대 전화나 카드로 결제하는 사람이 늘고 있습니다. 성인 천 명에게 물어본 결과, 현금을 가장 자주 쓴다는 응답은 2015년 60퍼센트에서 2020년 40퍼센트로 감소했고, 2025년에는 2020년의 절반인 20퍼센트였습니다. 반면 휴대 전화 결제는 2015년 10퍼센트에서 2025년 45퍼센트로 증가했습니다. || ① Đồ thị đường «현금을 가장 자주 쓰는 사람의 비율»: 2015 60% → 2020 20% → 2025 40% ② Đồ thị đường «휴대 전화로 결제하는 사람의 비율»: 2015 45% → 2025 10% ③ Đồ thị đường «현금을 가장 자주 쓰는 사람의 비율»: 2015 60% → 2020 40% → 2025 20% ④ Đồ thị cột «현금을 가장 자주 쓰는 사람의 비율»: 2015 60% · 2020 40% · 2025 30%
2. 여자: 취업을 준비하는 대학생 팔백 명에게 가장 필요한 것이 무엇인지 물어본 결과, '일해 본 경험'이라는 응답이 38퍼센트로 가장 많았습니다. 다음으로 '자격증'이 27퍼센트, '외국어 점수'가 20퍼센트 순이었습니다. '일해 본 경험'은 2년 전 조사의 30퍼센트보다 늘어났습니다. || ① Đồ thị tròn «취업 준비에 가장 필요한 것»: 일해 본 경험 38% · 자격증 27% · 외국어 점수 20% · 기타 15% ② Đồ thị tròn «취업 준비에 가장 필요한 것»: 자격증 38% · 일해 본 경험 27% · 외국어 점수 20% · 기타 15% ③ Đồ thị tròn «취업 준비에 가장 필요한 것»: 일해 본 경험 38% · 외국어 점수 27% · 자격증 20% · 기타 15% ④ Đồ thị cột «'일해 본 경험'이라고 답한 비율»: 2년 전 38% · 올해 30%
3. 남자: 통계에 따르면 하루 평균 집안일 시간은 10년 전 남성이 40분, 여성이 180분이었습니다. 올해는 남성이 70분으로 늘어난 반면 여성은 150분으로 줄어, 남녀의 차이가 140분에서 80분으로 감소했습니다. || ① Đồ thị cột «하루 평균 집안일 시간»: 10년 전 남 40분 · 여 150분 / 올해 남 70분 · 여 180분 ② Đồ thị cột «하루 평균 집안일 시간»: 10년 전 남 70분 · 여 180분 / 올해 남 40분 · 여 150분 ③ Đồ thị cột «하루 평균 집안일 시간»: 10년 전 남 40분 · 여 180분 / 올해 남 70분 · 여 180분 ④ Đồ thị cột «하루 평균 집안일 시간»: 10년 전 남 40분 · 여 180분 / 올해 남 70분 · 여 150분
4. 통계에 따르면 현금 사용이 줄었습니다.
5. 10년 전에 비해 집안일 시간이 늘었습니다.
6. 남성은 늘어난 반면 여성은 줄었습니다.
7. 꾸준히 줄더니 올해는 절반이 되었습니다.
8. 현금은 감소하며 카드는 증가했습니다.
9. 60퍼센트에서 40퍼센트로 줄었습니다.
10. 2020년 40퍼센트에서 2025년 20퍼센트로 감소했습니다.
11. 휴대 전화 결제는 10퍼센트에서 45퍼센트로 증가했습니다.
12. '일해 본 경험'이 가장 많았고 다음으로 '자격증'...
13. 2020년의 절반인 20퍼센트
14. 여성은 150분으로 줄었습니다.

## Lưu ý chung

- Bộ thẻ đề xuất 27 thẻ = số dòng các bảng từ, đọc số hoặc câu chốt, ngữ pháp + số câu mẫu. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
