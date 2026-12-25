# Ghi chú duyệt: Chọn ý chính (Nghe 17–20) · TOPIK II cấp 5

Tệp: `cap5-nghe-cau17-20.json` → `cap5-nghe-cau17-20.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo (`tran_tu_vung: 6`).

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

- 헐다 (6급) vượt cấp 5, trong trần 6, đã ghi trong bảng từ vựng: KRDICT 헐다 có nhiều mục đồng âm, bài dùng nghĩa "phá vỡ, phá sập" (nhà cửa).
- 굳이: KRDICT "cố ý", "kiên quyết" lệch với cách dùng "굳이 ...-ㄹ 필요는 없다"; bài ghi "nhất thiết, cứ phải (thường đi với phủ định)" (Miwiz soạn, cần duyệt). 따지다: dùng mục 3 "cân nhắc". 전달: dùng mục "sự truyền đạt" (không phải "tháng trước"). 어색하다: dùng "gượng gạo, không tự nhiên".
- 말씨, 쓰임새, 헐리다 (ngoài NIKL hoặc dạng bị động) đã thay bằng 말투, 용도, 없어지다/헐다.

## Ngữ pháp (đối chiếu tay với `nikl-ngu-phap-cap.tsv`; script không kiểm cấp ngữ pháp)

- -을지라도, -기에 앞서(서), -기 마련이다, -기가 쉽다, -더라고요: 5급. -을수록: 4급. -잖아요: 3급 (nhắc lại).
- Không dùng ngữ pháp 6급.

## Điểm cần người duyệt xem

- Câu mẫu 1: ② đúng (nên chừa chỗ trống trong lịch). ① là ý và kế hoạch của người nữ. Người duyệt xem ③ "하루에 두 곳만" có bị đọc là ý chính hay chỉ là ví dụ của người nam.
- Câu mẫu 2: ④ đúng. Chủ đề giọng địa phương nhạy cảm: người nam bảo vệ giọng địa phương, không hạ thấp vùng nào; ① (phải dùng chuẩn) là đáp án sai vì trái quan điểm người nam.
- Câu mẫu 3 (phỏng vấn, câu 20): ① đúng. ④ "무슨 일이 있어도 보존해야 한다" là tuyệt đối hóa; người duyệt xem có bị cãi là đúng không.
- Độ dài lời thoại câu mẫu 1 và 2 là 166 chữ, sát giới hạn trên 167.
- Độ dài lời thoại 166, 166, 152 chữ Hàn (giới hạn 87–167); độ dài trung bình phương án 16,2; 20,2; 19,2 (giới hạn 12–21,2).
- Vị trí đáp án: ②, ④, ①.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng ngữ pháp.

1. 여자: 이번 제주도 여행은 하루에 네 군데씩 가는 일정으로 짜 봤어요. 언제 또 오겠어요, 가능한 한 많이 보려고요. / 남자: 많이 보는 건 좋지만 일정이 너무 꽉 차면 이동만 하다가 끝나기 쉬워요. 저는 하루에 두 곳만 정하고 나머지는 비워 두는 편이에요. / 여자: 그래도 다시 오기 힘든데 못 보면 아깝지 않을까요? / 남자: 꽉 채워 다닐수록 기억에 남는 건 오히려 줄어들더라고요. 여유를 두면 우연히 만난 풍경이 그 여행에서 가장 좋은 기억이 되기도 해요. || ① 여행에서는 많은 곳을 보는 것이 가장 좋다. ② 여행 일정은 여유를 두고 짜는 것이 좋다. ③ 제주도에서는 하루에 두 곳만 가야 한다. ④ 이동이 많은 여행은 가지 않는 것이 낫다.
2. 여자: 이번에 서울 지점으로 옮기게 됐는데 제 사투리 때문에 걱정이에요. 말투를 고쳐야 할까요? / 남자: 저는 굳이 고칠 필요는 없다고 생각해요. 사투리는 그 지역의 삶이 담긴 말이라서 억지로 없애면 오히려 말이 어색해지기 마련이에요. / 여자: 그래도 손님들이 못 알아들으면 곤란하잖아요. / 남자: 그건 사투리를 쓰느냐의 문제가 아니라 얼마나 천천히 또렷하게 말하느냐의 문제예요. 말투는 그대로 두고 속도만 조금 늦춰도 충분히 전달돼요. || ① 서울에서 일하려면 표준어를 쓰는 것이 필요하다. ② 사투리는 지역의 역사이므로 보존해야 한다. ③ 손님이 못 알아들으면 말투를 먼저 고쳐야 한다. ④ 말투를 바꾸기보다 천천히 또렷하게 말하는 것이 중요하다.
3. 여자: 선생님은 오래된 건물을 고쳐서 다시 쓰는 일을 하고 계신데요. 새 건물을 짓는 것과 무엇이 다른가요? / 남자: 새로 지으면 편하고 깔끔하지만 그 건물에 쌓인 시간은 사라지고 맙니다. 비록 고치는 데 돈과 시간이 더 들지라도 오래된 건물은 동네 사람들의 기억을 담고 있어서 한번 없어지면 다시 만들 수 없어요. 건물을 헐기에 앞서 용도를 바꿔 살릴 수 있는지부터 따져 봐야 한다고 생각합니다. || ① 건물을 헐기 전에 용도를 바꿀 방법부터 찾아야 한다. ② 새 건물을 짓는 것이 고치는 것보다 편하다. ③ 오래된 건물은 돈이 많이 들어서 활용하기 어렵다. ④ 오래된 건물은 무슨 일이 있어도 보존해야 한다.
4. 돈이 들지라도 고쳐야 해요.
5. 결정하기에 앞서 비용부터 따져 봐야 해요.
6. 억지로 하면 어색해지기 마련이에요.
7. 일정이 꽉 차면 지치기가 쉬워요.
8. 꽉 채워 다니면 기억이 줄어들더라고요.
9. 많이 볼수록 기억이 줄어요.
10. 손님이 못 알아들으면 곤란하잖아요.

## Lưu ý chung

- Bộ thẻ đề xuất = số dòng các bảng từ, câu chốt hoặc đọc số (nếu có), ngữ pháp + số câu mẫu. Chưa tạo thẻ.
- Đáp án mỗi câu mẫu do Miwiz tự giải lại; chưa có người giải mù độc lập.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
