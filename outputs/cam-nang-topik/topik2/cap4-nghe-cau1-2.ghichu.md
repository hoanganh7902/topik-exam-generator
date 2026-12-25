# Ghi chú duyệt: Chọn tranh (Nghe 1–2) · TOPIK II cấp 4

Tệp: `cap4-nghe-cau1-2.json` → `cap4-nghe-cau1-2.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo (`tran_tu_vung: 4`).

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

- 상하다: KRDICT mục đầu là "bị thương"; bài dùng nghĩa "hỏng, ôi (thức ăn)" (mục 3–4 của KRDICT).
- 떼다: KRDICT 4 mục (tháo gỡ, bớt ra, dứt lòng, thôi). Bài dùng "bóc, gỡ ra" (mục 1).
- 망가지다: KRDICT "bị phá hỏng, hư hại". Bài dùng "bị hỏng, bị hư", gồm cả hộp bị móp.
- 비닐: KRDICT ghi "vinyl"; bài ghi "nilon, lớp nhựa mỏng" cho dễ hiểu, Miwiz soạn, cần duyệt.
- 찌그러지다, 페트병, 라벨 (ngoài danh mục NIKL) và 헹구다 (6급, vượt trần) đã thay bằng 망가지다, 플라스틱 병, 비닐, 씻다 để kiểm đạt không cảnh báo.

## Ngữ pháp (đối chiếu tay với `nikl-ngu-phap-cap.tsv`; script không kiểm cấp ngữ pháp)

- -는 바람에, -는 사이에, -는 줄 (-는 줄 모르다), -을 뻔하다, -는 김에: 4급. -을 테니까, -어 놓다, -나 보다, -어야겠다: 3급.
- Không dùng -는 탓에 (탓 là 5급, vượt trần 4).
- Không dùng ngữ pháp từ 6급 (đã tránh -는다는, -자는 và các dạng định ngữ trích dẫn). Ngữ pháp 5급 không xuất hiện trong câu mẫu.

## Điểm cần người duyệt xem

- Câu mẫu 1: ③ đúng vì sau lượt cuối hộp đã mở và nhân viên đi lấy giấy; ① là cảnh trước khi mở hộp, ② là cảnh sau (nhét giấy), ④ là cảnh cuối. Cần người duyệt xác nhận nguyên tắc "tranh vẽ lúc lời cuối vừa nói xong".
- Câu mẫu 2: ① là đáp án. Người nữ nói sẽ cho quần áo vào máy giặt (việc ngay sau), người nam lau sàn; ② bị loại vì quần áo vẫn treo, hai người cùng lau (trái lời nói).
- Câu mẫu 3: ④ đúng vì người nam đã có kéo và nhận giúp; ① (tráng chai) là việc sau khi bóc lớp nhựa. Phương án ③ "người nữ đã đi ra cửa" loại vì người nữ đang nhận giúp.
- Độ dài lời thoại 120, 100, 90 chữ (giới hạn 38–126, câu mẫu 1 ở sát mức trên). Cả ba câu 3 lượt, đúng giới hạn 1–3 lượt.
- Vị trí đáp án: ③, ①, ④.
- Tranh tả bằng chữ tiếng Việt, không có ảnh.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 남자: 어서 오세요. 그 상자는 많이 망가졌네요. 무슨 일 있으셨어요? / 여자: 추석 선물로 보낼 배인데요. 오는 길에 가방에 부딪히는 바람에 이렇게 됐어요. 안에 신문지를 더 넣고 다시 포장하고 싶은데요. / 남자: 그럼 배가 상하지 않았는지 먼저 확인해 봐야겠네요. 제가 신문지를 가져올 테니까 상자를 열어 놓고 기다려 주세요. || ① Tranh: ở bưu điện, chiếc hộp méo còn đóng nắp trên quầy, người nữ chỉ vào góc méo, nhân viên nam cúi nhìn ② Tranh: ở bưu điện, hộp mở nắp trên quầy, nhân viên nam đang nhét giấy báo vào hộp, người nữ đứng nhìn ③ Tranh: ở bưu điện, chiếc hộp méo đặt mở nắp trên quầy, người nữ đứng cạnh hộp, nhân viên nam quay đi về phía kệ phía sau ④ Tranh: ở bưu điện, hộp đã dán băng keo đặt trên cân, người nữ đưa thẻ cho nhân viên nam
2. 여자: 오빠, 베란다에 널어 놓은 빨래가 다 젖었어. 내가 마트에 다녀오는 사이에 비가 왔나 봐. / 남자: 그러게. 방에서 일하고 있어서 비가 오는 줄도 몰랐어. 빨래는 세탁기에 다시 돌려야겠네. / 여자: 그건 내가 할 테니까 오빠는 창문 쪽 바닥에 흘린 물 좀 닦아 줘. 걸레는 저기 있어. || ① Tranh: trong nhà, ngoài cửa sổ trời mưa, người nữ ôm giỏ quần áo ướt đi vào phòng giặt, người nam cầm giẻ lau sàn gần cửa sổ ② Tranh: ngoài ban công trời nắng, người nữ phơi quần áo lên dây, người nam đứng nhìn ③ Tranh: trong nhà, quần áo ướt vẫn treo trên dây ngoài ban công, hai người cùng quỳ lau sàn ④ Tranh: ngoài cửa sổ trời vừa đổ mưa, người nam vội đóng cửa sổ, người nữ xách túi đồ từ siêu thị vào nhà
3. 남자: 저, 이 플라스틱 병은 비닐을 떼지 않고 그냥 버리면 안 되는데요. / 여자: 아, 그래요? 몰랐으면 그냥 버릴 뻔했네요. 비닐은 어떻게 떼요? / 남자: 가위로 자르면 돼요. 마침 가위를 가져왔으니까 제가 도와 드릴게요. 병 안은 물로 씻어서 가져오시고요. || ① Tranh: ở chỗ phân loại rác, người nữ cầm chai dưới vòi nước để tráng, người nam đứng cạnh nhìn ② Tranh: ở chỗ phân loại rác, người nam ném chai còn nguyên lớp nhựa bọc vào thùng, người nữ đứng nhìn ③ Tranh: ở chỗ phân loại rác, người nam một mình cắt lớp nhựa bọc chai, người nữ đã đi về phía cửa tòa nhà ④ Tranh: ở chỗ phân loại rác, người nam cầm kéo cắt lớp nhựa bọc một chai, người nữ cầm hai chai khác đứng cạnh chờ
4. 비가 오는 바람에 빨래가 다 젖었어요.
5. 제가 나간 사이에 택배가 왔어요.
6. 비가 오는 줄 몰랐어요.
7. 그냥 버릴 뻔했어요.
8. 우체국에 가는 김에 이 상자도 부쳐 주세요.
9. 제가 가져올 테니까 기다려 주세요.
10. 상자를 열어 놓고 기다리세요.
11. 제가 신문지를 가져올 테니까 상자를 열어 놓고 기다려 주세요.
12. 가방에 부딪히는 바람에 상자가 망가졌어요.
13. 내가 마트에 다녀오는 사이에 비가 왔나 봐.
14. 그건 내가 할 테니까 오빠는 바닥 물 좀 닦아 줘.
15. 비닐을 떼지 않고 그냥 버리면 안 되는데요.

## Lưu ý chung

- Bộ thẻ đề xuất 22 thẻ = số dòng các bảng từ, đọc số hoặc câu chốt, ngữ pháp + số câu mẫu. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
