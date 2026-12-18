# Ghi chú duyệt: Chọn tranh (Nghe 1–2) · TOPIK II cấp 3

Tệp: `cap3-nghe-cau1-2.json` → `cap3-nghe-cau1-2.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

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
| Họ nhiễu J1–J4 | [TK họ J] |
| Bảng từ vựng, cột "Tranh thường vẽ" | Từ cấp 2–3 [NIKL]; cột mô tả do Miwiz soạn |
| "Chọn tranh khớp lúc hai người đang nói" | Miwiz suy từ mô tả dạng câu (hội thoại về một tình huống, `design-guide`). Chưa có nguồn chính thức, cần duyệt |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz chọn hoặc tự viết (cần duyệt)

- 수리: KRDICT có 4 mục (cấp nước, thụ lý, sửa chữa, toán học). Bài dùng nghĩa "việc sửa chữa".
- 공사: KRDICT có 4 mục. Bài dùng "công trình, việc thi công".
- 접수: mục đầu KRDICT là "tịch thu" (cao cấp). Bài dùng "việc tiếp nhận" (trung cấp).
- 세우다: kho KRDICT chỉ có nghĩa "dựng, lập". Nghĩa "dừng, đỗ (xe)" Miwiz soạn, cần duyệt.
- 맡기다: KRDICT "giao, phó thác". Bài ghi "gửi, giao (đồ cho người khác giữ)", Miwiz soạn.

## Điểm cần người duyệt xem

- Câu mẫu 1 ④ và câu mẫu 3 ②: loại vì là cảnh sau lời nói. Dựa vào nguyên tắc tranh vẽ lúc đang nói; cần người duyệt xác nhận.
- Câu mẫu 2 ①: lúc nói nhân viên mới hứa giúp, tranh vẽ nhân viên chỉ về phía máy. ④ (người nữ một mình ở máy) loại vì có nhân viên đang nói chuyện với người nữ.
- Câu mẫu 3: hội thoại không nói rõ hai người ở trạm xe buýt; suy từ 버스가 안 오지요, 20분 기다렸어요. Chi tiết rào chắn công trình trong ④ chỉ để khớp 공사, không phải điểm phân biệt chính.
- Vị trí đáp án: ③, ①, ④. Độ dài 43, 47, 48 chữ (giới hạn 38–126, đều ở mức ngắn).
- Tranh tả bằng chữ tiếng Việt, không có ảnh.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 남자: 수미 씨, 이 의자는 어디에 놓을까요? 생각보다 무겁네요. / 여자: 창문 옆에 놓아 주세요. 책상은 제가 아까 옮겨 놨어요. || ① Tranh: người nữ đang bê một chiếc ghế, người nam đứng chỉ tay về phía cửa sổ ② Tranh: người nam và người nữ cùng khiêng một chiếc bàn về phía cửa sổ ③ Tranh: chiếc bàn đã đặt sát tường, người nam đang bê một chiếc ghế, người nữ chỉ tay về phía cửa sổ ④ Tranh: chiếc ghế đã đặt cạnh cửa sổ, hai người ngồi uống nước
2. 여자: 저, 책을 반납하러 왔는데요. 어디에서 하면 돼요? / 남자: 반납은 저쪽 기계에서 하시면 됩니다. 처음이시면 제가 도와 드릴게요. || ① Tranh: ở thư viện, người nữ ôm mấy quyển sách, nhân viên nam chỉ tay về phía máy trả sách ② Tranh: ở thư viện, người nữ đưa sách cho nhân viên nam qua quầy ③ Tranh: ở hiệu sách, người nữ trả tiền mua sách ở quầy ④ Tranh: ở thư viện, người nữ một mình đặt sách vào máy, xung quanh không có ai
3. 남자: 버스가 왜 이렇게 안 오지요? 벌써 20분이나 기다렸어요. / 여자: 저 앞에서 도로 공사를 하는 중이라서 늦나 봐요. 그냥 택시를 탈까요? || ① Tranh: xe buýt đã đến, hai người đang bước lên xe ② Tranh: hai người ngồi trong taxi, nhìn ra ngoài cửa sổ ③ Tranh: ở trạm xe buýt, người nam đứng một mình nhìn đồng hồ ④ Tranh: ở trạm xe buýt, hai người đứng chờ, người nam nhìn đồng hồ, phía xa trên đường có rào chắn công trình
4. 책상은 아까 옮겨 놨어요.
5. 제가 도와 드릴게요.
6. 지금 도로 공사를 하는 중이에요.
7. 버스가 늦나 봐요.
8. 제가 가져다 드릴게요.
9. 문을 닫고 있어요. 문이 닫혀 있어요.
10. 의자를 창문 옆에 놓아 주세요.
11. 책을 반납하러 왔는데요.
12. 남자: 제가 도와 드릴게요.
13. 그냥 택시를 탈까요?

## Lưu ý chung

- Kiểm cấp từ bằng `kiem_bai.py` với `tran_tu_vung: 3`: không có từ cấp 4 trở lên trong câu mẫu và bảng. Ngữ pháp trong câu mẫu đã đối chiếu `nikl-ngu-phap-cap.tsv` bằng tay: chỉ dùng mục 1–3급 (tránh -는대요, -더니, -어야지요, 에 따르면, -는 바람에 vì là 4급).
- Bộ thẻ đề xuất 20 thẻ = số dòng các bảng từ, câu chốt, ngữ pháp + số câu mẫu. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
