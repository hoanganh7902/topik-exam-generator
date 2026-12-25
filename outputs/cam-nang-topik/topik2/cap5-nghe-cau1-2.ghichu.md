# Ghi chú duyệt: Chọn tranh (Nghe 1–2) · TOPIK II cấp 5

Tệp: `cap5-nghe-cau1-2.json` → `cap5-nghe-cau1-2.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo (`tran_tu_vung: 6`).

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

- 조립, 망치, 천막 (6급, vượt cấp 5 nhưng trong trần 6) đã có trong bảng từ vựng kèm nghĩa; KRDICT: 조립 "sự lắp ráp", 망치 "cái búa", 천막 "lều, trại".
- 허용: KRDICT "sự chấp thuận, cho phép"; bài ghi thêm "허용 무게: mức cân nặng cho phép" (Miwiz soạn, cần duyệt).
- 기내: KRDICT "trong máy bay"; "기내용 가방: túi xách tay lên máy bay" là Miwiz soạn, cần duyệt.
- 박다: KRDICT 4 mục; bài dùng mục 1 "đóng (đinh, cọc)". 뜯다: dùng mục 1 và 4, bài ghi "mở, tháo (bao bì, hộp)". 비추다: dùng mục 2 "soi, rọi".
- 나사, 손전등, 텐트 (ngoài danh mục NIKL) đã thay bằng 부품, 천막 và bỏ 손전등 khỏi lời thoại (chỉ còn trong phần tả tranh tiếng Việt) để kiểm đạt không cảnh báo.
- 수속 (4급) dùng trong lời nhân viên sân bay: đã có trong danh mục.

## Ngữ pháp (đối chiếu tay với `nikl-ngu-phap-cap.tsv`; script không kiểm cấp ngữ pháp)

- -을 법하다, -는 데다가, -다가는, -기에 앞서(서): 5급. -을 테니까, -어 놓다: 3급 (nhắc lại).
- Không dùng ngữ pháp 6급 (đã tránh -는다는, -자는, -으리라). 그동안 (phó từ) xuất hiện trong lời thoại nhưng không liệt kê như ngữ pháp.

## Điểm cần người duyệt xem

- Câu mẫu 1: ③ đúng vì sau lượt cuối nữ đi tìm dưới gầm sofa, nam lắp tấm lưng bằng số chi tiết đang có. ① (xếp sách) và ② (đếm chi tiết) là cảnh sau và trước; ④ đổi vai. Cần người duyệt xác nhận nguyên tắc "tranh vẽ lúc lời cuối vừa nói xong".
- Câu mẫu 2: ① đúng. Phương án ③ (chỉ số trên cân) là cảnh trước lời cuối; ② (nhận thẻ lên máy bay) là cảnh sau; ④ đảo hướng chuyển sách. Không nêu số kilôgam cụ thể vì quy định hành lý khác nhau theo hãng.
- Câu mẫu 3: ④ đúng, nam đang lấy búa. ① (đã đóng chốt) là cảnh sau; ② (vải bay, chưa ai giữ) là cảnh trước; ③ đổi người. Cần xác nhận cách dùng 가방 (túi) và 망치와 못 (búa và đinh) là tự nhiên.
- Tranh tả bằng chữ tiếng Việt, không có ảnh.
- Độ dài lời thoại 114, 115, 96 chữ Hàn (giới hạn 38–126); cả ba câu 3 lượt, đúng giới hạn 1–3 lượt.
- Vị trí đáp án: ③, ①, ④.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng ngữ pháp.

1. 남자: 설명서대로 조립하고 있는데 부품이 하나 모자라네요. 열 개여야 하는데 아홉 개밖에 없어요. / 여자: 상자를 뜯다가 바닥에 떨어졌을 법도 해요. 제가 소파 밑을 찾아볼 테니까 그동안 뒤쪽 판부터 붙여 놓으세요. / 남자: 그럼 있는 부품으로 뒤쪽 판을 먼저 고정해 놓을게요. 모자라는 건 찾으면 그때 끼우죠. || ① Tranh: giá sách đã lắp xong và xếp đầy sách, hai người đứng cạnh nhau nhìn ② Tranh: nam mở sách hướng dẫn trải trên sàn và đếm các chi tiết, nữ đứng cạnh nhìn ③ Tranh: nữ nằm sấp soi đèn xuống gầm sofa, nam đang bắt vít tấm lưng vào khung giá sách ④ Tranh: nam nằm sấp soi đèn xuống gầm sofa, nữ đang bắt vít tấm lưng vào khung giá sách
2. 남자: 손님, 수속을 하기에 앞서 무게를 재 보니 가방이 허용 무게를 초과했습니다. 이대로는 부칠 수 없습니다. / 여자: 책이 무거운 데다가 선물까지 샀더니 짐이 늘었네요. 기내용 가방에 자리가 남았으니까 책을 거기로 옮겨 담을게요. / 남자: 네, 그렇게 하세요. 그동안 저는 뒤에 계신 손님부터 도와 드리겠습니다. || ① Tranh: ở quầy làm thủ tục, vali mở nắp dưới sàn, nữ chuyển sách từ vali sang túi xách tay nhỏ, nhân viên nam quay sang nhận hộ chiếu của khách phía sau ② Tranh: ở quầy làm thủ tục, nữ gập vali lại và nhận thẻ lên máy bay từ nhân viên nam ③ Tranh: ở quầy làm thủ tục, nhân viên nam chỉ vào số trên cân, nữ nhìn số với vẻ bất ngờ, vali đặt trên cân ④ Tranh: ở quầy làm thủ tục, nữ chuyển sách từ túi xách tay nhỏ sang vali mở nắp, nhân viên nam quay sang nhận hộ chiếu của khách phía sau
3. 남자: 바람이 세서 천이 자꾸 날아가네요. 이러다가는 해가 질 때까지 천막을 못 치겠어요. / 여자: 바람 부는 날에는 천을 바닥에 먼저 고정해야 해요. 제가 천을 잡고 있을 테니까 가방에서 망치와 못을 꺼내 박아 주세요. / 남자: 알겠어요. 가방에서 망치부터 꺼낼게요. || ① Tranh: ở bãi cắm trại, nam quỳ gõ búa đóng chốt giữ mép vải xuống đất, nữ hai tay giữ mép vải ② Tranh: ở bãi cắm trại, vải lều bị gió thổi bay lên cao, hai người đứng nhìn, chưa ai cầm gì ③ Tranh: ở bãi cắm trại, nam hai tay giữ mép vải lều đang bị gió thổi, nữ cúi lấy búa từ ba lô ④ Tranh: ở bãi cắm trại, nữ hai tay giữ mép vải lều đang bị gió thổi, nam cúi lấy búa từ ba lô
4. 열쇠를 차에 두고 왔을 법해요.
5. 길이 막히는 데다가 비까지 와요.
6. 이러다가는 늦겠어요.
7. 출발하기에 앞서 표를 확인하세요.
8. 제가 잡고 있을 테니까 열어 보세요.
9. 문을 열어 놓고 기다릴게요.

## Lưu ý chung

- Bộ thẻ đề xuất = số dòng các bảng từ, câu chốt hoặc đọc số (nếu có), ngữ pháp + số câu mẫu. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
