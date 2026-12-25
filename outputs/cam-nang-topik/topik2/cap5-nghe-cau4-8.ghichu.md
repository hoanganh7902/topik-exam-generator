# Ghi chú duyệt: Chọn câu nói tiếp theo (Nghe 4–8) · TOPIK II cấp 5

Tệp: `cap5-nghe-cau4-8.json` → `cap5-nghe-cau4-8.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo (`tran_tu_vung: 6`).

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

- 민망하다: KRDICT mục 1 là "trắc ẩn" (ái ngại), lệch; bài dùng mục 2 "ngượng, ngại ngùng". 눈치채다: KRDICT "để mắt" lệch; bài ghi "nhận ra (ý ngầm, tâm trạng) của người khác" (Miwiz soạn, cần duyệt). 서운하다: KRDICT "tiếc rẻ, tiếc nuối"; bài ghi "buồn lòng, thấy tiếc (vì người kia không như mong)" (Miwiz soạn).
- 엉뚱하다: dùng mục 3 "không liên quan". 번거롭다: KRDICT "rắc rối, phiền hà". 항의: KRDICT "sự phản kháng, sự phản đối"; bài ghi "sự khiếu nại, phản đối". 조절: KRDICT "sự điều tiết"; bài ghi "sự điều chỉnh".
- 눈치채다 (6급) và 민망하다 (6급) vượt cấp 5, trong trần 6, đã ghi trong bảng từ vựng kèm nghĩa.
- 스팸, 시스템 (từ ngoại lai): 스팸 đã bỏ; 시스템 có trong danh mục NIKL nên giữ. 걸로, 찬바람 đã đổi để hết cảnh báo.

## Ngữ pháp (đối chiếu tay với `nikl-ngu-phap-cap.tsv`; script không kiểm cấp ngữ pháp)

- -는데도, -는 데다가: 5급. -다니요: danh mục NIKL có hai mục (4급 -다니1 gồm -다니요 và 5급 -다니1 cảm thán); bài ghi 4급 (nhắc lại). -는 바람에: 4급. -거든요, -기도 하다: 3급.
- Không dùng ngữ pháp 6급.

## Điểm cần người duyệt xem

- Câu mẫu 1: ② đúng. ③ (người khách xin lỗi nhân viên) sai vai, ④ (ăn xong) sai tình huống. Cần xác nhận ① không bị coi là lời đáp tự nhiên của khách đang bực.
- Câu mẫu 2: ④ đúng (gợi ý bằng than lạnh, đáp bằng việc đóng cửa sổ). Cần xác nhận ③ (nói chuyện cảm cúm) rõ ràng lạc đề.
- Câu mẫu 3: ① đúng. ④ (hủy đơn) tự thêm ý người nam chưa nói. Cần xác nhận câu "엉뚱한 곳으로 갔는지 제가 찾아볼게요" tự nhiên khi nói về thư thất lạc.
- Lượt cuối bỏ trống nên độ dài tính trên hai lượt đầu.
- Độ dài lời thoại (không tính chỗ trống) 74, 68, 73 chữ Hàn (giới hạn 32–75); độ dài trung bình phương án 12,5; 12,0; 13,2 chữ (giới hạn 8,8–15,2).
- Vị trí đáp án: ②, ④, ①.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng ngữ pháp.

1. 여자: 저기요, 주문한 지 삼십 분이 넘었는데도 음식이 나오지 않네요. 옆 테이블은 벌써 나왔는데요. / 남자: 죄송합니다. 주문이 주방에 전달되지 않는 바람에 늦어졌습니다. 지금 만들어 드리겠습니다. / 여자: ________ || ① 네, 삼십 분 넘게 기다렸어요. ② 그럼 빨리 되는 것부터 주시겠어요? ③ 제가 늦게 주문해서 죄송해요. ④ 주문한 음식은 벌써 다 먹었어요.
2. 여자: 회의가 생각보다 길어졌네요. 오전부터 계속 앉아 있었으니 다들 힘드시지요? / 남자: 힘든 건 괜찮은데 창가 자리에 차가운 바람이 바로 닿는 데다가 옷도 얇게 입고 와서 좀 춥네요. / 여자: ________ || ① 네, 바람이 불어서 일하기 좋지요. ② 그럼 창문을 더 활짝 열까요? ③ 저도 어제 감기에 걸렸어요. ④ 아, 몰랐네요. 창문부터 닫을게요.
3. 여자: 지난주에 신청서를 내셨다고 하셨는데 저희 쪽 시스템에는 접수된 기록이 없네요. 날짜를 잘못 보셨나요? / 남자: 보냈는데도 접수가 안 됐다니요? 분명히 지난주 목요일에 메일로 보냈거든요. / 여자: ________ || ① 엉뚱한 곳으로 갔는지 제가 찾아볼게요. ② 네, 접수된 기록이 없네요. ③ 제가 목요일에 메일을 보냈어요. ④ 그럼 이번 신청은 취소하겠습니다.
4. 약을 먹었는데도 열이 안 내려요.
5. 바람이 센 데다가 옷도 얇아요.
6. 벌써 끝났다니요?
7. 연락이 안 오는 바람에 늦었어요.
8. 분명히 보냈거든요.
9. 메일이 늦게 오기도 해요.

## Lưu ý chung

- Bộ thẻ đề xuất = số dòng các bảng từ, câu chốt hoặc đọc số (nếu có), ngữ pháp + số câu mẫu. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
