# Ghi chú duyệt: Chọn chủ đề (Nghe 11–14) · TOPIK I cấp 2

Tệp: `cap2-nghe-cau11-14.json` → `cap2-nghe-cau11-14.html`. Kiểm `kiem_bai.py`: ĐẠT, 0 lỗi, 0 cảnh báo.

## Nguồn từng phần

| Phần | Nguồn |
|---|---|
| Điểm nhóm, mốc 140/200, câu lệnh, dạng câu | [CHUẨN] `standard/pbt/PBT-standard.md` mục 2–4 |
| Nghe khoảng 70 điểm, 20–23 câu đúng | `01-topik1-nghe.md` mục A2 (chia đều hai phần, tính từ bảng điểm [CHUẨN]) |
| Câu 1–16 cộng 55 điểm; thiếu 15 điểm so với 70 | Tính từ bảng điểm [CHUẨN]: 7 câu 4 điểm + 9 câu 3 điểm = 55 |
| Năng lực cần có | [TC-NIIED] (`01-topik1-nghe.md` mục A3, cấp 2) |
| Số lượt thoại, độ dài chữ Hàn, độ dài phương án, câu khó hơn ở đâu | [ĐO] `design-guide/pbt/topik1-nghe.md` (giới hạn và đòn bẩy độ khó của nhóm) |
| Số lần nghe (2 lần) | [ĐỀ-ÂM] |
| Công thức các bước | Miwiz soạn, dựa trên `01-topik1-nghe.md` mục E2–E8 |
| Đọc trước phương án, không để trống | [TT] (`01-topik1-nghe.md` mục E1), kinh nghiệm, không phải quy định |
| Cấp từ vựng, ngữ pháp | [NIKL] `du-lieu/nikl-tu-vung-cap.tsv`, `du-lieu/nikl-ngu-phap-cap.tsv`; kiểm bằng `kiem_bai.py` |
| Nghĩa từ | [NIKL-DICT] qua `tra_krdict.py`; mục lệch ghi ở dưới |
| Giải thích ngữ pháp (dùng khi / không dùng khi) | Miwiz soạn, cần duyệt |
| Luyện mỗi ngày | `01-topik1-nghe.md` mục C1: chép chính tả, đọc đuổi [NC-SH] (nghiên cứu trên người học tiếng Anh), ôn giãn cách [NC-GD] |
| Lộ trình, 45 phút mỗi ngày | `01-topik1-nghe.md` mục B3 (gợi ý của Miwiz, không phải quy định) |
| Đề để luyện | [NIIED-ĐỀ], đề luyện Miwiz |
| Câu mẫu, ví dụ tiếng Hàn | Miwiz soạn, không chép đề thật, không mở `exams/pbt/TOPIK_De_thi` |
| Bẫy | [TK họ B] (`design-guide/pbt/chung.md` mục 4); mỗi phương án sai gắn một chiến lược của họ |
| Bảng phạm trù cấp 2 | Danh từ phạm trù cấp ≤ 2 trong [NIKL], chọn phạm trù chưa có trong bài cấp 1, gắn với chủ đề cấp 2 (`chung.md` mục 2). 외모 là chủ đề cấp 2 trong giáo trình nhưng từ 외모 là 3급 nên không đưa vào |

## Nghĩa KRDICT bị lệch hoặc thiếu, Miwiz tự viết (cần duyệt)

- 약속: KRDICT nghĩa đầu là "lời hứa". Bài dùng "cuộc hẹn" theo bối cảnh. Miwiz soạn.
- 고장: KRDICT có hai mục (quê; sự hư hỏng). Bài dùng "hỏng hóc".
- 위치: KRDICT "sự tọa lạc, vị trí". Bài dùng "vị trí".

## Điểm cần người duyệt xem

- Câu mẫu 2 ① 가족: hai người nói về em của 수미, nên có người có thể cho 가족 là chủ đề. Miwiz giải là phạm trù của chi tiết khác (B4), đáp án 성격 vì câu hỏi 어떤 사람이에요? và hai từ tính cách. Cần người duyệt xác nhận.
- Câu mẫu 1: không đưa 직업 vào phương án vì 선생님이 되고 싶어요 có thể bị cãi là nói về nghề. Đáp án 계획.
- Câu mẫu 3 ③ 가게, ④ 쇼핑 cùng chiến lược B4. Ba nhiễu dùng 2 chiến lược (B2, B4).
- Từ 집안일 (2급) bị bộ tách từ tách thành 집안 (3급) nên đã thay phạm trù 집안일 bằng 요리. Từ 조용하다 bị tách thành 조용 (không có trong danh mục) nên đã đổi sang 착하다, 말이 적다.
- Vị trí đáp án: ②, ④, ①. Độ dài 28, 27, 25 chữ (giới hạn 14–29); phương án 2 chữ.

## Câu tiếng Hàn tự soạn cần giáo viên bản ngữ duyệt

Câu mẫu ghi dạng `lời thoại || phương án`; các dòng sau là câu ví dụ trong bảng.

1. 여자: 졸업하면 뭐 하고 싶어요? / 남자: 고향에 돌아가서 한국어 선생님이 되고 싶어요. || ① 고향 ② 계획 ③ 수업 ④ 나라
2. 남자: 수미 씨 동생은 어떤 사람이에요? / 여자: 말이 적지만 친절해서 친구가 많아요. || ① 가족 ② 친구 ③ 나이 ④ 성격
3. 남자: 우체국이 어디에 있어요? / 여자: 은행 앞에 있어요. 꽃집하고 빵집 사이예요. || ① 위치 ② 은행 ③ 가게 ④ 쇼핑
4. 방학에 고향에 가기로 했어요.
5. 제 일은 아이들을 가르치는 거예요.
6. 다른 회사에서 일하게 됐어요.
7. 언니처럼 착해요.
8. 비가 올 것 같아요.
9. 아침마다 공원에서 걸어요.
10. 다음 주에 새 집으로 이사해요. / 짐이 많아요? 제가 도와줄게요.
11. 내일 몇 시에 어디에서 만날까요? / 세 시에 학교 앞에서 만나요.
12. 저는 아침마다 공원에서 걸어요. / 저는 저녁마다 수영을 해요.
13. 이 가방은 너무 무거워요. / 그럼 이 가방은 어떠세요? 아주 가벼워요.
14. 언니는 몇 살이에요? / 스무 살이에요. 저보다 두 살 많아요.

## Lưu ý chung

- Bài cấp 2 là bài riêng: không chép câu mẫu của bài cấp 1 (đã đối chiếu bằng script, chỉ trùng câu lệnh chuẩn và câu xã giao cố định nêu ở trên nếu có).
- Bộ thẻ đề xuất 26 thẻ = số dòng bảng từ vựng + số dòng bảng ngữ pháp + số câu mẫu (mỗi câu hỏi một thẻ). Chưa tạo thẻ.
- Chưa có giáo viên bản ngữ thật duyệt. Chưa đăng Miwiz.
