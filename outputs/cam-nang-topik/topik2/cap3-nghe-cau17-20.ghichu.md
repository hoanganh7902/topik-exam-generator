# Ghi chú duyệt: Chọn ý chính (Nghe 17–20) · TOPIK II cấp 3

Tệp: `cap3-nghe-cau17-20.json` → `cap3-nghe-cau17-20.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 2 cảnh báo.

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
| Họ nhiễu D1–D5 | [TK họ D] |
| Câu chốt -는 게 좋겠다, -어야 하다, -을 필요가 있다 | `03-topik2-nghe.md` mục E7; thêm -는다고 생각하다, -으면 좋겠다 (Miwiz soạn) |
| "Câu trước -거든요 thường là ý chính" | Miwiz soạn, cần duyệt |

## Cảnh báo kiểm máy còn giữ

- 당연: Kiwi tách 당연하다 thành gốc 당연 + 하다; 당연하다 có trong danh mục (3급). Giữ.
- 간단: Kiwi tách 간단하다 thành 간단 + 하다; 간단하다 có trong danh mục (2급). Giữ.

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 고민: KRDICT "sự lo lắng, sự khổ tâm". Bài ghi "sự lo nghĩ, trăn trở", Miwiz soạn.
- 편: KRDICT nhiều mục; bài dùng -는 편이다 "thuộc loại" trong bảng ngữ pháp.
- 사실: dùng nghĩa phó từ "thật ra".
- 직접: KRDICT "trực tiếp". Bài thêm "tự mình".

## Điểm cần người duyệt xem

- Câu mẫu 1 ②: viết dạng -어야 한다, trong khi người nam nói -는 게 좋아요 (mức nhẹ hơn). Người duyệt xem có bị coi là mạnh hơn ý người nam không.
- Câu mẫu 2: người nữ dùng 당연한 거 아니에요? Người duyệt xem tự nhiên không.
- Câu mẫu 3 ①: "lớp miễn phí" là chi tiết trong câu hỏi của người nữ; gắn D5.
- Câu mẫu 3 dài 130 chữ (giới hạn 87–167).
- Vị trí đáp án: ②, ④, ③. Hội thoại 126, 103, 130 chữ. Phương án trung bình 15.8, 17.0, 16.8 chữ (giới hạn 12–21.2).

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 여자: 민수 씨, 저 노트북 새로 샀어요. 전에 쓰던 게 너무 느려져서요. / 남자: 고장 난 것도 아닌데 바로 새로 샀어요? 저는 느려지면 먼저 수리를 받아 보는 편이에요. 간단하게 고치면 몇 년은 더 쓸 수 있거든요. / 여자: 그래도 수리하는 데 돈이 꽤 들잖아요. / 남자: 새로 사는 것보다는 훨씬 적게 들어요. 바꾸기 전에 고칠 수 있는지 먼저 알아보는 게 좋아요. || ① 느려진 노트북은 바로 바꾸는 것이 좋다. ② 바꾸기 전에 고칠 수 있는지 알아봐야 한다. ③ 노트북을 고치는 데에는 돈이 많이 든다. ④ 노트북은 오래 쓰면 느려지게 된다.
2. 남자: 요즘 아이가 숙제할 때 옆에서 답을 알려 주는 부모가 많은 것 같아요. / 여자: 아이가 모르는 걸 부모가 가르쳐 주는 건 당연한 거 아니에요? / 남자: 물론 도와줄 수는 있어요. 하지만 처음부터 답을 알려 주면 아이가 생각할 기회가 없어요. 아이가 혼자 고민해 봐야 실력이 늘거든요. || ① 부모는 아이의 숙제를 도와주면 안 된다. ② 아이가 모르는 것은 부모가 가르쳐 줘야 한다. ③ 숙제가 많으면 아이가 생각할 시간이 없다. ④ 아이에게 스스로 생각할 기회를 줘야 한다.
3. 여자: 선생님, 동네에서 무료 요리 교실을 열고 계시는데요. 어떻게 시작하게 되셨어요? / 남자: 혼자 사는 사람들이 바빠서 라면이나 빵으로 식사하는 걸 자주 봤어요. 그런데 요리는 생각보다 어렵지 않아요. 간단한 요리 몇 가지만 배워 두면 집에서도 건강하게 먹을 수 있거든요. 그래서 저는 누구나 간단한 요리는 배워 두는 게 좋다고 생각해요. || ① 요리 교실은 돈을 받지 않고 열어야 한다. ② 혼자 사는 사람들은 바빠서 식사를 잘 못 한다. ③ 간단한 요리는 누구나 배워 두는 것이 좋다. ④ 요리를 잘하려면 오랫동안 배워야 한다.
4. 바꾸기 전에 먼저 알아보는 게 좋아요.
5. 아이에게 생각할 시간을 줘야 해요.
6. 가끔은 쉴 필요가 있어요.
7. 누구나 배워 두는 게 좋다고 생각해요.
8. 아이가 혼자 해 봤으면 좋겠어요.
9. 저는 먼저 고쳐 보는 편이에요.
10. 혼자 고민해 봐야 실력이 늘어요.
11. 수리하는 데 돈이 들잖아요.
12. 몇 년은 더 쓸 수 있거든요.
13. 바로 사는 대신에 먼저 고쳐 보세요.
14. 남자: 혼자 사는 사람들이 빵으로 식사하는 걸 자주 봤어요. ... 누구나 배워 두는 게 좋다고 생각해요.
15. 혼자 사는 사람들은 식사를 잘 못 한다.
16. 여자: 수리하는 데 돈이 꽤 들잖아요.
17. 고치는 데에는 돈이 많이 든다.
18. 남자: 요리는 생각보다 어렵지 않아요.
19. 요리를 잘하려면 오래 배워야 한다.
20. 남자: 물론 도와줄 수는 있어요. 하지만 처음부터 답을 알려 주면...
21. 부모는 숙제를 도와주면 안 된다.
22. 남자: 간단하게 고치면 몇 년은 더 쓸 수 있거든요.
23. 노트북은 오래 쓰면 느려진다.

## Lưu ý chung

- Kiểm cấp từ bằng `kiem_bai.py` với `tran_tu_vung: 3`: không có từ cấp 4 trở lên trong câu mẫu và bảng. Ngữ pháp trong câu mẫu đã đối chiếu `nikl-ngu-phap-cap.tsv` bằng tay: chỉ dùng mục 1–3급 (tránh -는대요, -더니, -어야지요, 에 따르면, -는 바람에 vì là 4급).
- Bộ thẻ đề xuất 25 thẻ = số dòng các bảng từ, câu chốt, ngữ pháp + số câu mẫu. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
