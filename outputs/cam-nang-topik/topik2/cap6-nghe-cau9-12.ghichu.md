# Ghi chú duyệt: Chọn hành động tiếp theo (Nghe 9–12) · TOPIK II cấp 6

Tệp: `cap6-nghe-cau9-12.json` → `cap6-nghe-cau9-12.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo (`tran_tu_vung: 6`).

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, câu lệnh, số câu, mỗi câu 2 điểm | [CHUẨN] `standard/pbt/PBT-standard.md`; câu lệnh chép nguyên văn từ `design-guide/pbt/topik2-nghe.md` |
| Câu 1–20 phát 1 lần | [CHUẨN], [ĐỀ-ÂM] (`03-topik2-nghe.md` mục A1) |
| Cấp 6 = 230/300; Nghe khoảng 78/100 = 39 câu đúng (chia đều ba phần) | `03-topik2-nghe.md` mục A2, tính từ bảng điểm [CHUẨN] |
| Vùng cần chắc: cả đề; không sai câu nào ở 1–20 thì cần thêm khoảng 19 câu trong 21–50 (39 − 20), tức 16 câu của 21–36 và ít nhất 3 câu của 37–50 | `03-topik2-nghe.md` mục A4 và B2 (Miwiz suy, không phải quy định); số học từ A2 |
| Năng lực cần có | [TC-NIIED] (`03-topik2-nghe.md` mục A3, cấp 6); bài chỉ nói nhóm này là hội thoại đời thường, không hứa đỗ |
| Số lượt, độ dài chữ Hàn, độ dài phương án, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik2-nghe.md` |
| Bẫy | [TK] `design-guide/pbt/chung.md` mục 4 (họ N); mỗi phương án sai gắn một chiến lược của họ, ghi trong ngoặc |
| Công thức, mẹo | Miwiz soạn, dựa trên `03-topik2-nghe.md` mục E |
| Không để trống | [TT]; chỉ nói ô bỏ trống chắc chắn 0 điểm, không nói về trừ điểm câu sai |
| Luyện mỗi ngày | `03-topik2-nghe.md` mục C1 |
| Lộ trình cấp 6 (tuần 2 không sai câu nào; tuần 6–7 hai đề mỗi tuần, ổn định 39 câu; tuần 7 tranh luận và bài giảng có ghi chú) | `03-topik2-nghe.md` mục B2 (gợi ý của Miwiz, không phải quy định) |
| Đề để luyện | [NIIED-ĐỀ] topik.go.kr, đề luyện Miwiz. Không dẫn tài liệu khác |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; kiểm bằng `kiem_bai.py` (trần 6) |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi`; chủ đề đã grep trong `topik2/*.json` để tránh trùng cấp 3–5 và các bài cấp 6 khác |

## Nghĩa KRDICT lệch hoặc tự viết (cần duyệt)

- 휴학: bài ghi "sự bảo lưu việc học, nghỉ học tạm thời" (Miwiz soạn nếu KRDICT thiếu hoặc lệch; cần duyệt). 맡다: bài ghi "nhận phụ trách" (mục nghĩa này của KRDICT, rút gọn).
- 서명 "chữ ký, việc ký tên"; 마감 chọn nghĩa "hạn chót" (mục 2). 겹치다 chọn nghĩa "bị trùng lặp" (mục 1). 연수: KRDICT "sự đào tạo, sự rèn luyện"; bài ghi "sự đào tạo, khóa tập huấn". 상담: "sự tư vấn".
- 복사: chọn nghĩa "photo, sao chụp" (mục 2). 알레르기: "dị ứng". 송별회: "tiệc chia tay". 빠듯하다, 서두르다: theo KRDICT, rút gọn.
- Không có từ trên cấp 6; không còn từ ngoài danh mục (đã thay 사본, 동의서, 펜, 새기다 để hết cảnh báo).

## Ngữ pháp (đối chiếu tay với `nikl-ngu-phap-cap.tsv`; script không kiểm cấp ngữ pháp)

- -자니, -는 마당에, -을 바에(는): 6급. -는 데다가, -는 이상: 5급. -어 놓다: 3급. Không dùng ngữ pháp trên 6급.
- -자니: danh mục NIKL có ba mục -자니; bài dùng nghĩa "định ... thì (lại thấy)" như trong 거기까지 가자니 시간이 빠듯해요. Nghĩa này là Miwiz diễn giải từ mục "đề nghị/khuyên nhủ làm căn cứ phán đoán", cần giáo viên bản ngữ xác nhận.

## Điểm cần người duyệt xem

- Câu mẫu 1: ① đúng, suy từ "바로 기숙사로 다녀올게요" (không nói thẳng "복사"). ② máy văn phòng hỏng; ③ nam từ chối nhận ảnh; ④ chữ ký đã có. Cần xác nhận "기숙사 복사실에 간다" đủ rõ so với ②.
- Câu mẫu 2: ④ đúng. Cần xác nhận người nam giao "팀원들 쪽" cho người nữ đủ rõ để suy ra việc "nhờ đồng nghiệp viết" thay vì "làm thiệp". Cần xác nhận ① (đặt quán) không bị hiểu là còn phải làm; lượt 2 người nữ đã nói "해 놨어요".
- Câu mẫu 3: ② đúng; ③ là việc làm sau (이따). ① bị từ chối vì 연수 và về muộn.
- Độ dài lời thoại 121, 114, 115 chữ Hàn (giới hạn 64–126); độ dài trung bình phương án 8,25; 8,5; 8,75 (giới hạn 5,2–9,2).
- Vị trí đáp án: ①, ④, ②.
- Chủ đề: trường học (bảo lưu), công sở (tiệc chia tay), trường học (tư vấn phụ huynh); đã grep không trùng bài cấp 3–5 (cấp 3 nghe 9–12 có chủ đề nộp hồ sơ/ hóa đơn khác).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

1. 여자: 휴학 신청서 내러 왔어요. 어머니 서명은 받아 왔고요. / 남자: 학생증 복사도 필요한데 사무실 복사기가 고장이에요. 기숙사 복사실을 쓰세요. / 여자: 거기까지 가자니 빠듯한데, 학생증을 사진으로 찍어 메일로 내면 안 될까요? / 남자: 종이로만 받아요. 마감이 오늘인 마당에 서두르셔야 해요. / 여자: 알겠어요. 바로 기숙사로 다녀올게요. || ① 기숙사 복사실에 간다. ② 사무실 복사기를 쓴다. ③ 사진을 메일로 보낸다. ④ 서명을 받는다.
2. 남자: 박 과장님 송별회 준비는 어떻게 돼 가요? 식당은 예약했어요? / 여자: 금요일 저녁으로 해 놨어요. 이제 선물만 정하면 돼요. / 남자: 꽃다발은 어때요? / 여자: 과장님이 알레르기가 있으셔서 곤란해요. 선물은 차라리 팀원들 글로 카드를 만들까 해요. / 남자: 좋겠네요. 저는 다른 부서에 연락할 테니 팀원들 쪽은 맡아 주세요. || ① 식당을 예약한다. ② 꽃다발을 주문한다. ③ 다른 부서에 연락한다. ④ 팀원에게 글을 부탁한다.
3. 여자: 학부모 상담 일정표에서 수요일 오후에 두 분이 겹쳐요. / 남자: 한 분께 목요일로 옮겨 달라고 해 보면 어때요? / 여자: 목요일은 연수가 있는 데다가 늦게 끝나서 어려워요. 차라리 상담을 오 분씩 줄이려고요. / 남자: 좋겠네요. 다만 미리 알려 드려야 할 텐데요. / 여자: 맞아요. 일정표는 이따 고치고 두 분께 전화부터 드릴게요. || ① 목요일에 상담을 잡는다. ② 학부모께 전화한다. ③ 일정표를 수정한다. ④ 연수 자료를 준비한다.
4. 거기까지 가자니 시간이 빠듯해요. / 마감이 오늘인 마당에 미룰 수 없어요. / 늦을 바에는 처음부터 다른 걸 고를래요. / 멀 뿐 아니라 비싼 데다가 좁아요. / 일정이 있는 이상 갈 수 없어요. / 서명은 받아 놨어요.

## Lưu ý chung

- Bộ thẻ đề xuất = 12 dòng từ + 6 dòng ngữ pháp + 3 câu mẫu = 21. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
