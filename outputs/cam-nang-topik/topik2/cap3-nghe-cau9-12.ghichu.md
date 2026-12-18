# Ghi chú duyệt: Chọn hành động tiếp theo (Nghe 9–12) · TOPIK II cấp 3

Tệp: `cap3-nghe-cau9-12.json` → `cap3-nghe-cau9-12.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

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
| Họ nhiễu N1–N4 | [TK họ N]; dòng "việc làm sau, không phải ngay sau" là cách dùng N4 cho câu có -은 다음에, Miwiz soạn |
| -을게요 báo việc sắp làm; bẫy việc đã xong, của người khác, bị từ chối | [GV-SRK] (`03-topik2-nghe.md` mục E5) |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 취소: KRDICT "sự hủy bỏ". Bài ghi "sự hủy".
- 확인: KRDICT "sự xác nhận". Bài thêm "kiểm tra", Miwiz soạn.
- 접수: như bài câu 1–2, bỏ mục "tịch thu".
- 예매: KRDICT "sự đặt mua trước". Bài ghi "mua vé trước".

## Điểm cần người duyệt xem

- Câu mẫu 2 ③ (작은 바지를 산다): nhiễu khá yếu; giữ để đủ 4 phương án, người duyệt có thể thay.
- Câu mẫu 2: lượt cuối nói 카드를 꺼낼게요; đáp án 가방에서 카드를 꺼낸다. Không có phương án "đưa thẻ cho người nam" để tránh hai đáp án.
- Câu mẫu 3 ③ (내일 날씨를 알아본다): sai vì người nữ đã nghe dự báo. Có người có thể cãi là vẫn xem lại thời tiết; nhưng hội thoại không nhắc việc này và kết luận là mua vé.
- Bảng ngữ pháp: -자마자 "không dùng thì quá khứ ở vế trước" là quy tắc chung, cần duyệt.
- Vị trí đáp án: ③, ②, ④. Hội thoại 94, 99, 101 chữ (giới hạn 64–126). Phương án trung bình 7.5, 8.2, 8.5 chữ (giới hạn 5.2–9.2).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 남자: 수미 씨, 오후 회의 자료는 준비됐어요? / 여자: 네, 자료는 다 만들어 놨어요. 이제 복사만 하면 돼요. / 남자: 그런데 우리 층 복사기가 고장 나서 지금 수리하는 중이에요. / 여자: 그래요? 그럼 3층 사무실에 가서 복사해 올게요. / 남자: 네, 그동안 저는 회의실을 정리해 놓을게요. || ① 회의 자료를 만든다. ② 회의실을 정리한다. ③ 3층 사무실에 간다. ④ 복사기를 고친다.
2. 여자: 어제 이 바지를 샀는데 좀 작아서요. 큰 것으로 바꿀 수 있어요? / 남자: 네, 바꿔 드릴게요. 영수증 가지고 오셨어요? / 여자: 아, 영수증을 집에 두고 왔어요. 다시 가져와야 할까요? / 남자: 카드로 사셨으면 그 카드만 있어도 됩니다. / 여자: 다행이네요. 잠깐만요, 가방에서 카드를 꺼낼게요. || ① 영수증을 가지러 간다. ② 가방에서 카드를 꺼낸다. ③ 작은 바지를 산다. ④ 바지를 바꿔 준다.
3. 남자: 수미 씨, 내일 등산 가는 거 잊지 않았지요? / 여자: 그럼요. 그런데 내일 비가 많이 온다고 해서 걱정이에요. / 남자: 저도 들었어요. 그럼 등산하는 대신에 미술관에 가는 게 어때요? / 여자: 좋아요. 제가 지금 바로 미술관 표를 예매할게요. / 남자: 고마워요. 저는 다른 친구들한테 연락해 볼게요. || ① 등산 가방을 싼다. ② 친구들에게 연락한다. ③ 내일 날씨를 알아본다. ④ 미술관 표를 예매한다.
4. 신청하다 → 신청서를 낸다
5. 식당을 예약한다 · 표를 예매한다
6. 날짜를 확인한다
7. 병원에서 접수를 한다
8. 서류를 제출한다
9. 친구에게 연락한다
10. 회의실을 정리한다
11. 가격을 알아본다
12. 가방에서 카드를 꺼낸다
13. 제가 지금 표를 예매할게요.
14. 자료는 다 만들어 놨어요.
15. 등산하는 대신에 미술관에 가요.
16. 제가 연락할 테니까 표를 사 주세요.
17. 밥을 먹은 다음에 가요.
18. 지금 은행에 가야겠어요.
19. 회의가 끝나자마자 연락할게요.
20. 여자: 자료는 다 만들어 놨어요.
21. 자료를 만든다.
22. 남자: 저는 친구들한테 연락해 볼게요.
23. 친구들에게 연락한다.
24. 등산 가방을 싼다.
25. 여자: 카드를 꺼낼게요.
26. 다른 가게에 간다.
27. 여자: 복사한 다음에 회의실에 갈게요.
28. 회의실에 간다.

## Lưu ý chung

- Kiểm cấp từ bằng `kiem_bai.py` với `tran_tu_vung: 3`: không có từ cấp 4 trở lên trong câu mẫu và bảng. Ngữ pháp trong câu mẫu đã đối chiếu `nikl-ngu-phap-cap.tsv` bằng tay: chỉ dùng mục 1–3급 (tránh -는대요, -더니, -어야지요, 에 따르면, -는 바람에 vì là 4급).
- Bộ thẻ đề xuất 22 thẻ = số dòng các bảng từ, câu chốt, ngữ pháp + số câu mẫu. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
