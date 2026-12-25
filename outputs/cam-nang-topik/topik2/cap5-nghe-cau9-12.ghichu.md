# Ghi chú duyệt: Chọn hành động tiếp theo (Nghe 9–12) · TOPIK II cấp 5

Tệp: `cap5-nghe-cau9-12.json` → `cap5-nghe-cau9-12.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo (`tran_tu_vung: 6`).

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

- 검진: KRDICT "việc khám bệnh"; 우대: "sự ưu đãi"; 환율, 수수료, 창구 ("quầy giao dịch") đúng nghĩa.
- 차량: KRDICT "lượng xe", "toa tàu" lệch; bài ghi "xe, phương tiện đi lại" (Miwiz soạn). 지원: dùng mục "sự hỗ trợ". 진행: dùng mục 2 "sự tiến hành". 인원: "số người".
- 이삿짐센터, 사다리차, 견적, 인증서, 앱, 워크숍 (ngoài NIKL) đã bỏ hoặc thay bằng 직원 모임, 추가 비용, 본인 확인, 휴대 전화.

## Ngữ pháp (đối chiếu tay với `nikl-ngu-phap-cap.tsv`; script không kiểm cấp ngữ pháp)

- -는 이상, -을 만하다, -고말고요: 5급. -는 편이다, -어 놓다: 3급 (nhắc lại).
- 차라리, 다만, 일단 là phó từ, không phải ngữ pháp. 받기만 하면 되다 là cấu trúc -기만 하면 되다, không liệt kê riêng.

## Điểm cần người duyệt xem

- Câu mẫu 1: ④ đúng (xem trang web). ① (gọi điện) là đề nghị của người nam cho thứ Năm, người nữ từ chối; cần xác nhận người học không coi gọi điện là việc người nữ sẽ làm.
- Câu mẫu 2: ② đúng (so tỉ giá). Cần xác minh hai nhận định chung: tỉ giá đổi ở sân bay thường kém, và đăng ký qua điện thoại thường được ưu đãi hơn quầy ngân hàng. Bài viết "thường", không nêu con số.
- Câu mẫu 3: ③ đúng (gọi chỗ rộng). ② (đặt chỗ gần) bị loại vì người nữ muốn chỗ rộng nếu có xe, chưa chốt chỗ gần.
- Hai lần đổi ý có ở câu mẫu 1 (thứ Tư, thứ Sáu, thứ Năm bị loại) và câu mẫu 2 (sân bay thành qua điện thoại).
- Độ dài lời thoại 121, 125, 119 chữ Hàn (giới hạn 64–126); 4–5 lượt; độ dài trung bình phương án 7,5; 7,2; 7,8 (giới hạn 5,2–9,2).
- Vị trí đáp án: ④, ②, ③.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng ngữ pháp.

1. 남자: 김 대리, 건강검진 예약했어요? 저는 수요일 오전으로 했어요. / 여자: 아직요. 수요일은 미팅이 있고, 금요일은 병원이 쉰다고 하더라고요. / 남자: 그럼 목요일 오후는요? 병원에 전화해서 물어보면 되잖아요. / 여자: 목요일은 회의가 있는 이상 어려워요. 차라리 토요일 오전이 낫겠어요. 홈페이지에서 예약이 되는지 확인해 볼게요. || ① 병원에 전화한다. ② 수요일 오전에 간다. ③ 금요일에 간다. ④ 홈페이지를 확인한다.
2. 여자: 출장 때 쓸 현금은 준비했어요? 저는 공항에서 바꿀까 해요. / 남자: 공항은 환율이 안 좋은 편이에요. 휴대 전화로 미리 신청하면 공항에서 받기만 하면 돼요. / 여자: 수수료가 더 들지 않을까요? / 남자: 대개 은행 창구보다 우대를 받아요. 다만 본인 확인 절차가 좀 번거로워요. / 여자: 그건 해 놨으니 해 볼 만하네요. 지금 은행마다 환율을 비교해 볼게요. || ① 공항에서 환전한다. ② 환율을 비교한다. ③ 본인 확인을 한다. ④ 은행 창구에 간다.
3. 남자: 직원 모임 장소는 정했어요? 서른 명이라 큰 방이 필요해요. / 여자: 두 곳을 봤는데 한 곳은 넓지만 멀고, 한 곳은 가깝지만 스무 명까지만 들어가요. / 남자: 가까운 곳에서 인원을 나누거나, 넓은 곳에 차량 지원이 되는지 물어볼 수 있어요. / 여자: 인원을 나누기는 번거로워요. 차량이 지원되면 멀어도 괜찮고말고요. 넓은 곳에 전화해 볼게요. || ① 인원을 나눈다. ② 가까운 곳을 예약한다. ③ 넓은 곳에 전화한다. ④ 모임 날짜를 바꾼다.
4. 일정이 있는 이상 갈 수 없어요.
5. 그 정도면 해 볼 만해요.
6. 멀어도 괜찮고말고요.
7. 환율이 좋은 편이에요.
8. 이미 신청해 놨어요.

## Lưu ý chung

- Bộ thẻ đề xuất = số dòng các bảng từ, câu chốt hoặc đọc số (nếu có), ngữ pháp + số câu mẫu. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
