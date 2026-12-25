# Ghi chú duyệt: Chọn câu nói tiếp theo (Nghe 4–8) · TOPIK II cấp 6

Tệp: `cap6-nghe-cau4-8.json` → `cap6-nghe-cau4-8.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 1 cảnh báo (`tran_tu_vung: 6`).

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-nghe.md` |
| Câu 1–20 phát 1 lần | [CHUẨN], [ĐỀ-ÂM] (`03-topik2-nghe.md` mục A1) |
| Cấp 6 = 230/300; Nghe khoảng 78/100 = 39 câu đúng (chia đều ba phần) | `03-topik2-nghe.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc: cả đề; không sai câu nào ở 1–20 thì cần thêm khoảng 19 câu trong 21–50 (39 − 20), tức 16 câu của 21–36 và ít nhất 3 câu của 37–50 | `03-topik2-nghe.md` mục A4 và B2 (Miwiz suy, không phải quy định); số học từ A2 |
| Năng lực cần có | [TC-NIIED] (`03-topik2-nghe.md` mục A3, cấp 6); bài chỉ nói nhóm này là hội thoại đời thường, không hứa đỗ |
| Số lượt, độ dài chữ Hàn, độ dài phương án, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik2-nghe.md` |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4 (họ A); mỗi phương án sai gắn một chiến lược của họ, ghi trong ngoặc |
| Công thức, mẹo | Miwiz soạn, dựa trên `03-topik2-nghe.md` mục E |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Luyện mỗi ngày | `03-topik2-nghe.md` mục C1 |
| Lộ trình cấp 6 (tuần 2 không sai câu nào; tuần 6–7 hai đề mỗi tuần, ổn định 39 câu; tuần 7 tranh luận và bài giảng có ghi chú) | `03-topik2-nghe.md` mục B2 (gợi ý của Miwiz, không phải quy định) |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; kiểm bằng `kiem_bai.py` (trần 6) |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; chủ đề đã grep trong `topik2/*.json` để tránh trùng cấp 3–5 và các bài cấp 6 khác |

## Cảnh báo giữ lại

- 간과하다: kiwipiepy tách thành 간과 + 하다 nên báo "không có trong danh mục". Từ nguyên dạng 간과하다 là mục 6급 trong danh mục NIKL, là từ nội dung thật của bảng từ vựng, nên giữ.

## Nghĩa KRDICT lệch hoặc tự viết (cần duyệt)

- 간과하다: KRDICT "xem sơ qua, xem lướt"; bài ghi "bỏ qua, xem lướt mà không để ý" (Miwiz soạn, cần duyệt).
- 납득: KRDICT "sự tiếp thu"; bài ghi "sự hiểu và chấp nhận" (Miwiz soạn). 난감하다: KRDICT "nan giải"; bài ghi "khó xử, bí" (Miwiz soạn).
- 맞장구: dùng mục 1 "sự tán đồng"; bài ghi "sự hưởng ứng, tán thành lời người kia". 아깝다: KRDICT "tiếc, tiếc rẻ"; bài ghi "tiếc (vì suýt được)" (Miwiz soạn).
- 우선순위, 대안, 오류, 검토, 바로잡다, 위로, 빠듯하다 theo KRDICT, rút gọn.
- Tất cả từ trên cấp 6 không có; không có từ ngoài danh mục ngoài 간과.

## Ngữ pháp (đối chiếu tay với `nikl-ngu-phap-cap.tsv`; script không kiểm cấp ngữ pháp)

- -는 마당에, -기 짝이 없다, -는 한이 있어도, -을 바에(는): 6급. -는 바람에: 4급. -을 만하다: 5급. Không dùng ngữ pháp trên 6급.
- -는 마당에 và -을 바에는: bảng NIKL ghi dạng "-는 마당에", "-을 바에"; thêm "는" trong -을 바에는 để khớp cách nói thường gặp (cần giáo viên bản ngữ xác nhận).

## Điểm cần người duyệt xem

- Câu mẫu 1: ③ đúng. Cần xác nhận ① (giải thích lý do doanh thu giảm) không bị coi là lời đáp hợp lý: bảng cho thấy tăng, nên ① dựng trên điều sai. ② từ chối sửa dù chữ và bảng mâu thuẫn.
- Câu mẫu 2: ① đúng. ③ ("나도 받았는데 좋더라") không an ủi; cần xác nhận không ai coi là câu đáp tự nhiên. ④ xúi xin nâng điểm, không chính đáng.
- Câu mẫu 3: ④ đúng. ① là lời người nam khuyên (sai vai) và cần xác nhận không bị coi là lời nhờ hợp lý của người nữ. ③ trái với "쉽지 않네요".
- Lượt cuối bỏ trống nên độ dài tính trên hai lượt đầu: 60, 60, 61 chữ Hàn (giới hạn 32–75); độ dài trung bình phương án 12,75; 13,75; 13,0 (giới hạn 8,8–15,2). Câu mẫu 1 và 2 cùng 60 chữ.
- Vị trí đáp án: ③, ①, ④.
- Chức năng ba câu mẫu khác nhau (nhận lỗi, an ủi, đáp câu hỏi kèm lời nhờ). Cấp 6 "khó hơn" chủ yếu ở độ gián tiếp và phương án dựng trên điều sai; chưa tăng độ dài vượt khung.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

1. 남자: 팀장님, 어제 보낸 보고서 검토해 보셨습니까? / 여자: 네, 봤어요. 삼 분기 매출이 줄었다고 쓰셨는데 표를 보면 오히려 늘었더라고요. 읽는 사람이 헷갈릴 만해요. / 남자: ________ || ① 줄어든 이유부터 설명드릴게요. ② 글이 맞으니 그대로 올려도 돼요. ③ 표에 맞춰 바로잡겠습니다. ④ 어제 보고서는 아직 못 보냈습니다.
2. 여자: 장학금 발표 났다던데 아직 안 봤어? 나는 네 결과가 제일 궁금했는데. / 남자: 응, 방금 봤는데 내 이름은 없더라. 학점이 조금 모자라는 바람에 순위에서 밀렸나 봐. / 여자: ________ || ① 아깝다. 열심히 했으니 다음엔 될 거야. ② 잘됐다. 이제 시험 걱정 없겠네. ③ 그 장학금은 나도 받았는데 좋더라. ④ 교수님께 점수를 올려 달라고 하자.
3. 여자: 금요일에 거래처 앞에서 발표해야 하는데 자료를 영어로 바꾸는 일이 쉽지 않네요. / 남자: 발표가 사흘 앞인 마당에 분량도 꽤 많겠네요. 언제까지 끝내셔야 해요? / 여자: ________ || ① 많으면 다른 분께 맡겨 보세요. ② 금요일 발표는 안 하기로 했어요. ③ 번역은 이미 다 끝내 놓았어요. ④ 수요일까지요. 번역만 봐 주시겠어요?
4. 마감이 내일인 마당에 자료도 안 왔어요. / 민망하기 짝이 없네요. / 밤을 새우는 한이 있어도 끝낼게요. / 후회할 바에는 지금 말하세요. / 학점이 모자라는 바람에 밀렸어요. / 헷갈릴 만해요.
5. 표에 맞춰 바로잡겠습니다. / 아깝다. 다음엔 될 거야. / 수요일까지요. 번역만 봐 주시겠어요? / 이번에는 어렵겠네요. 다음에 꼭 같이 가요. / 도와주셔서 감사합니다. 나머지는 제가 하겠습니다. / 죄송합니다. 지금 바로 교환해 드리겠습니다.

## Lưu ý chung

- Bộ thẻ đề xuất = 12 dòng từ + 6 dòng ngữ pháp + 3 câu mẫu = 21. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
