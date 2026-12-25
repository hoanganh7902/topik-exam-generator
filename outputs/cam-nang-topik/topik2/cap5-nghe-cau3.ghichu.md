# Ghi chú duyệt: Chọn đồ thị (Nghe 3) · TOPIK II cấp 5

Tệp: `cap5-nghe-cau3.json` → `cap5-nghe-cau3.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo (`tran_tu_vung: 6`).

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

- Số liệu trong cả ba câu mẫu là số tự đặt (hư cấu), đã ghi rõ trong ô cách dùng. Không nêu nghiên cứu hay tên cơ quan thật.
- 순위: KRDICT "trật tự" lệch; bài ghi "thứ hạng" (Miwiz soạn). 가구: KRDICT có hai mục đồng âm, bài dùng "hộ gia đình" (mục 1 của 가구 고급), ghi chú không phải đồ nội thất.
- 응답: KRDICT "sự ứng đáp, sự trả lời"; bài ghi "sự trả lời (phiếu hỏi)". 수치: dùng mục "chỉ số, con số" (không phải "sự hổ thẹn").
- 부담: dùng mục 3 "gánh nặng" (KRDICT 4 mục). 돌보다: "chăm sóc, trông nom" (KRDICT). 후기 (KRDICT "tái bút" lệch với nghĩa review) đã bỏ khỏi bài.
- 차지하다 (không có trong NIKL) đã thay bằng cách nói 비율은; 병원비 (từ ghép) đã thay bằng 병원 비용 để không có cảnh báo.

## Ngữ pháp (đối chiếu tay với `nikl-ngu-phap-cap.tsv`; script không kiểm cấp ngữ pháp)

- -는 가운데, 에 관한, -기만 하다: 5급. 에 따르면, 에 비해: 4급. -는 반면: 3급. N에서 N으로: trợ từ cấp 1.
- -는 반면 (줄어든 반면) xuất hiện trong câu mẫu 3. 에 따르면 chỉ nằm ở ví dụ ngữ pháp và công thức, không nằm trong lời bản tin.

## Điểm cần người duyệt xem

- Câu mẫu 1: phương án ③ giữ đúng ba số nhưng dời cả trục năm; ④ đảo chiều. Cần xác nhận người học có coi lệch mốc năm là khác biệt đủ rõ.
- Câu mẫu 2: ④ là đồ thị cột của chỉ số khác (병원 비용 qua hai mốc) và đảo hai mốc; được coi là sai vì bản tin nói tăng từ 25% lên 40%.
- Câu mẫu 3: 3분의 1 của 12 là 4 (đúng); ① chỉ còn 8 nên sai phép chia; ③ đổi chiều nhóm 60대.
- Phép so sánh "두 배 가까이" ở câu 1: 34 so với 18 (hai lần là 36), nên 34 là gần chứ chưa tới; không có phương án nào nằm lẫn với ngưỡng này.
- Độ dài bản tin 93, 110, 91 chữ Hàn (giới hạn 38–126).
- Vị trí đáp án: ①, ②, ④.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng ngữ pháp.

1. 남자: 혼자 사는 가구가 꾸준히 늘어나는 가운데, 한 도시에서 이천 가구를 대상으로 가구 형태를 조사했습니다. 전체 가구에서 혼자 사는 가구의 비율은 2010년 18퍼센트에서 2015년 25퍼센트로 올랐고, 2020년에는 34퍼센트로 2010년에 비해 두 배 가까이 되었습니다. || ① Đồ thị đường «혼자 사는 가구의 비율»: 2010 18% → 2015 25% → 2020 34% ② Đồ thị đường «혼자 사는 가구의 비율»: 2010 18% → 2015 34% → 2020 25% ③ Đồ thị đường «혼자 사는 가구의 비율»: 2015 18% → 2020 25% → 2025 34% ④ Đồ thị cột «혼자 사는 가구의 비율»: 2010 34% · 2015 25% · 2020 18%
2. 여자: 동물을 키우는 생활에 관한 조사 결과입니다. 집에서 동물을 키우는 성인 천이백 명에게 가장 부담스러운 것을 물었더니 '병원 비용'이 40퍼센트로 가장 많았고, 다음으로 '돌볼 시간'이 30퍼센트, '먹이 값'이 20퍼센트 순이었습니다. '병원 비용'은 3년 전 조사의 25퍼센트보다 늘어난 수치입니다. || ① Đồ thị tròn «키우는 데 가장 부담스러운 것»: 돌볼 시간 40% · 병원 비용 30% · 먹이 값 20% · 기타 10% ② Đồ thị tròn «키우는 데 가장 부담스러운 것»: 병원 비용 40% · 돌볼 시간 30% · 먹이 값 20% · 기타 10% ③ Đồ thị tròn «키우는 데 가장 부담스러운 것»: 병원 비용 40% · 먹이 값 30% · 돌볼 시간 20% · 기타 10% ④ Đồ thị cột «'병원 비용'를 가장 부담스러워하는 사람의 비율»: 3년 전 40% · 올해 25%
3. 남자: 종이 신문으로 뉴스를 보는 사람의 비율을 연령별로 조사했습니다. 20대와 60대 각각 오백 명이 응답했습니다. 20대는 5년 전 12퍼센트에서 올해 4퍼센트로 3분의 1로 줄어든 반면, 60대는 5년 전 52퍼센트에서 올해 58퍼센트로 줄지 않고 늘기만 했습니다. || ① Bảng «종이 신문으로 뉴스를 보는 사람의 비율»: 20대 5년 전 12% · 올해 8% / 60대 5년 전 52% · 올해 58% ② Bảng «종이 신문으로 뉴스를 보는 사람의 비율»: 20대 5년 전 4% · 올해 12% / 60대 5년 전 58% · 올해 52% ③ Bảng «종이 신문으로 뉴스를 보는 사람의 비율»: 20대 5년 전 12% · 올해 4% / 60대 5년 전 52% · 올해 46% ④ Bảng «종이 신문으로 뉴스를 보는 사람의 비율»: 20대 5년 전 12% · 올해 4% / 60대 5년 전 52% · 올해 58%
4. 물가가 오르는 가운데 소비가 줄었습니다.
5. 독서에 관한 조사 결과입니다.
6. 수치가 늘기만 했습니다.
7. 조사에 따르면 이용자가 늘었습니다.
8. 작년에 비해 두 배 늘었습니다.
9. 남성은 줄어든 반면 여성은 늘었습니다.
10. 20퍼센트에서 34퍼센트로 올랐습니다.

## Lưu ý chung

- Bộ thẻ đề xuất = số dòng các bảng từ, câu chốt hoặc đọc số (nếu có), ngữ pháp + số câu mẫu. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
