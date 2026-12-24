# Tiêu chuẩn media (giọng nói và hình ảnh)

Trạng thái: Phần 1 (voice) đã viết lại thành tiêu chí ngày 2026-12-01 theo yêu cầu người dùng. Phần 2 (ảnh) giữ như bản đã chốt; các mục ghi "đề xuất" hoặc "chưa viết" ở Phần 2 chưa được duyệt hoặc chưa quyết.

Dùng chung cho mọi hình thức và loại đề (PBT, IBT; TOPIK I, II), nên đặt ngang hàng, không tách theo `pbt/` hay `ibt/`.

Phạm vi: **quy định chung** về chất lượng và kỹ thuật của hai loại tài nguyên được tạo ở bước tạo media (Phần B): tỷ lệ, kích thước, định dạng, phong cách, thời lượng, khoảng nghỉ. Quy tắc ra đề (nội dung, nhiễu, độ khó) nằm ở `design-guide/`. **Định dạng kịch bản voice và mô tả hình trong bản nháp** nằm ở `skill/SKILL.md` (mục "Định dạng kịch bản trong bản nháp"), không ở đây.

## Nguồn số đo

Số đo trong file này lấy **trực tiếp từ đề thật PBT** trong `exams/pbt/TOPIK_De_thi/`, trừ mục ghi "đề xuất" hoặc "chốt":

- **Âm thanh:** tệp nghe kỳ 60 (TOPIK I: 31 tệp; TOPIK II: 51 tệp) và một phần kỳ 96, đo bằng ffprobe, ffmpeg và phiên âm Whisper.
- **Hình:** bản PDF đề kỳ 60 (TOPIK I: `De_nghe_doc`; TOPIK II: `De_nghe_viet`), đo bằng pdfimages và pdfinfo. Phong cách hình xem trang tranh Nghe 15–16 của TOPIK I kỳ 41, 52, 60, 83, 96.

## Phần 1. Giọng nói (voice): tiêu chí

Các tiêu chí dưới đây rút ra từ số đo đề thật **một lần** (kỳ 60, TOPIK I và TOPIK II; kỳ 96 một phần) và là nơi duy nhất cần tuân theo khi viết kịch bản và tạo voice. Mỗi lần tạo đề chỉ áp dụng, không đo lại đề thật. Muốn đổi tiêu chí thì sửa số ở đây.

### 1.1 Nguyên tắc chung

- Mỗi câu hoặc cặp câu một tệp riêng, cấu trúc bộ tệp như mục 1.8.
- Nội dung đọc là kịch bản trong bản nháp đã duyệt (kể cả lời dẫn); chỉ tạo voice theo đúng văn bản đó.
- Tạo bằng `edge-tts`; chuông và nhạc dùng `skill/scripts/b7_make_signals.py`.

### 1.2 Giọng đọc

| Vai | Giọng |
|---|---|
| Nữ (`여자 :`) | `ko-KR-SunHiNeural` |
| Nam (`남자 :`) | `ko-KR-InJoonNeural` |
| Dẫn đề (lời dẫn, số câu) | `ko-KR-HyunsuMultilingualNeural` |

- Giọng rõ, chuẩn Seoul, dễ phân biệt nam và nữ.
- Giọng dẫn đề đôi khi không trả âm thanh ở lần gọi đầu; thử lại vài lần.

### 1.3 Tốc độ đọc (`rate` của edge-tts)

| Loại | rate |
|---|---|
| TOPIK I, mọi câu 1–30 | **−35%** (từ PBT-T1-0088; người dùng chốt 2026-12-23 sau khi đo audio đề thật; đề trước: 0%) |
| TOPIK II, mọi câu 1–50 | **−15%** (từ PBT-T2-0089; người dùng chốt 2026-12-23; đề trước: 0%) |

**Căn cứ đo (2026-12-23, ffmpeg silencedetect −40 dB, quãng nghỉ ≥ 0,4 s; audio thật kỳ 83 T1 và kỳ 96 T2 trong `exams/pbt/TOPIK_De_thi/*/Ky_NN/Audio_*.zip`):**
- TOPIK I: đề thật nói 3,1–3,3 âm tiết/giây; giọng ở rate 0% là 5,6–5,7 (nhanh gấp 1,75). Thời gian có tiếng mỗi câu của đề thật gấp 1,4–1,5 lần của mình; tổng có tiếng 16,5–16,9 phút so với 11,4–12,3.
- TOPIK II: thời gian có tiếng thật 34,9 phút so với 28,5 (gấp 1,22–1,25). −20% cho tổng ước lượng 64,5 phút, vượt trần 62 của chuẩn T2, nên chọn −15%.
- Chọn bằng cách tạo thử audio thật rồi so từng câu với đề thật: T1 −35% cho thời lượng mỗi câu bằng 0,97–1,12 lần đề thật ở câu 8–20 và 25; câu 21–24 và 29 dài hơn 18–35% vì lời thoại của mình dài hơn đề thật.
- **Tiền lệ ngược:** 2026-12-04 người dùng chốt rate 0% vì −30%/−35% bị phản hồi là chậm quá. Số đo cho thấy đề thật còn chậm hơn thế, nên 2026-12-23 đổi lại theo đề thật. Đổi một hằng số `RATE_MOI` ở `skill/scripts/b4_gen_scripts.py`.

### 1.4 Số lần đọc

| Loại | Số lần |
|---|---|
| TOPIK I, mọi câu | 2 lần; từ câu 5 có "다시 들으십시오" giữa hai lần |
| TOPIK II, câu 1–20 | 1 lần ("한 번 읽겠습니다") |
| TOPIK II, từ cặp câu 21–22 | 2 lần ("두 번 읽겠습니다"), có "다시 들으십시오" giữa hai lần |

Nhóm hai câu dùng chung đoạn nghe (TOPIK I: 25–26, 27–28, 29–30; TOPIK II: 21–22, 23–24, … 49–50): tệp câu đầu chứa lời dẫn và đoạn nghe; tệp câu sau chỉ đọc số câu ("N번") rồi im lặng, không đọc lại đoạn nghe.

### 1.5 Khoảng nghỉ

Im lặng chọn đáp án (cuối tệp của câu):

| Loại | Câu | Nghỉ |
|---|---|---|
| TOPIK I | 1–16 | 19 giây (từ PBT-T1-0088; trước đó 24) |
| TOPIK I | 17–29 | 22 giây (trước đó 25) |
| TOPIK I | 30 | 40 giây, kèm lời kết (trước đó 45) |
| TOPIK II | 1–20 | 11 giây (từ PBT-T2-0089; trước đó 13–17) |
| TOPIK II | 21–50 | 10 giây (trước đó 15) |

Căn cứ: đo cùng cách trên audio thật, quãng nghỉ cuối đề thật T1 là 20,0 / 23,1–23,4 / 40,6 giây, T2 là 11,2–12,3 giây ở mọi câu; phương pháp đo cộng thêm khoảng 1 giây so với giá trị đặt.

Quãng nghỉ trong câu:

| Chỗ | Nghỉ |
|---|---|
| Sau khi đọc số câu | khoảng 2,3 giây |
| Giữa hai lần đọc (có "다시 들으십시오") | khoảng 4 giây (câu ngắn), khoảng 6,6 giây (nhóm đoạn dài) |
| Giữa các lượt thoại | khoảng 1,5 giây |

### 1.6 Lời dẫn đề và lời dẫn nhóm câu

Cấu trúc: tệp mở đầu (thông báo thu thử + nhạc); đầu câu 1 có tên kỳ thi, số câu, "nghe kỹ và chọn đáp án", số lần đọc; trước mỗi nhóm có câu lệnh chuẩn của nhóm (theo design-guide); mỗi câu đọc số câu rồi nội dung; cuối cùng có lời kết sau thời gian chọn đáp án của câu cuối. Văn bản mẫu dưới đây soạn mới, không chép lời dẫn đề thật. Đọc bằng giọng dẫn đề.

### 1.6a Lời dẫn mẫu: Nghe TOPIK I

Đọc bằng giọng dẫn đề (`ko-KR-HyunsuMultilingualNeural`). Lời dẫn nhóm câu theo đúng câu lệnh chuẩn của từng nhóm trong design-guide `topik1-nghe.md`. Phần <보기> lấy từ bản nháp đề: đọc hai lần bằng hai giọng nam/nữ, rồi đọc đáp án mẫu. Ký hiệu `{…}` là chỗ điền theo đề.

```
[1-00 | tệp mở đầu, khoảng 85 giây: thông báo thu thử (soạn theo cấu trúc đề thật, thay "CD" bằng "음성 파일") + nhạc]
다음은 듣기 평가를 위한 시험 녹음 부분입니다. 감독관과 수험생은 녹음된 내용을 들으면서 음성 파일의 상태가 좋은지, 소리의 크기가 적당한지, 시험장 주변에 소음이 없는지 등을 확인해 주시기 바랍니다. 문제가 있을 때에는 재생을 정지시키는 조치를 취해 주십시오. 음악이 끝난 후에 듣기 평가가 시작될 예정입니다.
(nghỉ khoảng 1 giây → nhạc 24 giây → im lặng khoảng 3 giây; xem mục 1.7)

[1-01 | đầu câu 1]
지금부터 한국어능력시험 TOPIK I 듣기 시험을 시작하겠습니다.
1번부터 30번까지는 듣기 문제입니다. 잘 듣고 알맞은 답을 고르십시오.
문제는 한 번호마다 두 번씩 읽겠습니다.
{lời dẫn nhóm 1–4}  1번부터 4번까지 질문을 듣고 <보기>와 같이 알맞은 대답을 고르십시오.
{đọc <보기> 2 lần}  정답은 1번입니다.
1번.  (rồi vào nội dung câu, đọc lần 1)

[Từ câu 2 trở đi, đầu mỗi tệp]
{N}번.  → đọc lần 1 → (từ câu 5) 다시 들으십시오. → đọc lần 2 → im lặng chọn đáp án.

[Lời dẫn đầu mỗi nhóm, đặt ở đầu tệp của câu đầu nhóm, ngay trước "N번"]
5–6   : 5번부터 6번까지 대화를 듣고 <보기>와 같이 이어지는 말을 고르십시오.
7–10  : 7번부터 10번까지 여기는 어디입니까? <보기>와 같이 알맞은 것을 고르십시오.
11–14 : 11번부터 14번까지 다음은 무엇에 대해 말하고 있습니까? <보기>와 같이 알맞은 것을 고르십시오.
15–16 : 15번부터 16번까지 다음을 듣고 가장 알맞은 그림을 고르십시오.
17–21 : 17번부터 21번까지 다음을 듣고 <보기>와 같이 대화 내용과 같은 것을 고르십시오.
22–24 : 22번부터 24번까지 다음을 듣고 여자의 중심 생각을 고르십시오.
25–26, 27–28, 29–30 : {번호}번부터 {번호}번까지 다음을 듣고 물음에 답하십시오.
  (nhóm có <보기> thì đọc <보기> hai lần và "정답은 {n}번입니다." sau lời dẫn nhóm; nhóm 15–16, 22–30 không có <보기>)

[Tệp của câu sau trong nhóm dùng chung đoạn nghe (26, 28, 30)]
{N}번.  (rồi im lặng chọn đáp án; không đọc lại đoạn nghe)

[1-30 | sau thời gian chọn đáp án của câu 30, khoảng 45 giây]
듣기 시험이 끝났습니다. 수고하셨습니다.
```

### 1.6b Lời dẫn mẫu: Nghe TOPIK II

Cấu trúc: tên kỳ thi, "1번부터 50번까지는 듣기 문제입니다", "문제를 잘 듣고 질문에 맞는 답을 고르십시오", rồi câu lệnh nhóm và "한 번/두 번 읽겠습니다", rồi số câu. Câu lệnh nhóm lấy đúng câu lệnh chuẩn trong `design-guide/pbt/topik2-nghe.md`. Đọc bằng giọng dẫn đề (`ko-KR-HyunsuMultilingualNeural`). Không chép nguyên văn đề thật.

```
[2-00 | tệp mở đầu, khoảng 85 giây: thu thử + nhạc]  (dùng lại văn bản mục 1.6a)

[2-01 | đầu câu 1]
지금부터 한국어능력시험 TOPIK II 듣기 시험을 시작하겠습니다.
1번부터 50번까지는 듣기 문제입니다. 문제를 잘 듣고 질문에 맞는 답을 고르십시오.
{câu lệnh nhóm}  (1–3: 다음을 듣고 가장 알맞은 그림 또는 그래프를 고르십시오.)
한 번 읽겠습니다.
1번.  → nội dung (đọc 1 lần) → im lặng chọn đáp án

[Đầu tệp của câu đầu mỗi nhóm, ngay trước "N번"]
4–8   : 다음을 듣고 이어질 수 있는 말로 가장 알맞은 것을 고르십시오.  한 번 읽겠습니다.
9–12  : 다음을 듣고 여자가 이어서 할 행동으로 가장 알맞은 것을 고르십시오.  한 번 읽겠습니다.
13–16 : 다음을 듣고 들은 내용과 같은 것을 고르십시오.  한 번 읽겠습니다.
17–20 : 다음을 듣고 남자의 중심 생각으로 가장 알맞은 것을 고르십시오.  한 번 읽겠습니다.
21–50 (mỗi cặp) : 다음을 듣고 물음에 답하십시오.  두 번 읽겠습니다.

[Cặp câu dùng chung đoạn nghe, tệp của câu đầu (21, 23, … 49)]
{N}번.  → đoạn nghe lần 1 → 다시 들으십시오. → đoạn nghe lần 2 → (hai câu hỏi in trong đề, không đọc thành lời) → im lặng chọn đáp án

[Tệp của câu sau (22, 24, … 50)]
{N}번.  (rồi im lặng chọn đáp án; không đọc lại đoạn nghe)

[2-50 | sau thời gian chọn đáp án của câu 50, khoảng 15 giây]
듣기 시험이 끝났습니다. 수고하셨습니다.
```

### 1.7 Tín hiệu âm thanh (chuông, nhạc)

Tự tổng hợp bằng code, không dùng đoạn cắt từ đề thật; script `skill/scripts/b7_make_signals.py`. Định dạng MP3, 44,1 kHz, stereo, 128 kbps.

| Tín hiệu | Thông số |
|---|---|
| Chuông 딩동댕 (`chuong_dingdongdang.mp3`) | 3,8 giây; ba nốt đi xuống 392, 330, 262 Hz; đặt ở đầu và cuối thông báo (câu thông báo như TOPIK I câu 25) |
| Nhạc mở đầu (`nhac_mo_dau_24s.mp3`) | 24 giây; hợp âm rải đô – la thứ – fa – sol – đô – la thứ – fa – đô, 80 nhịp/phút, nhỏ dần 3 giây cuối |

Dựng tệp mở đầu (1-00 / 2-00, khoảng 85 giây ở đề thật): giọng dẫn đề đọc thông báo (mục 1.6a) → nghỉ khoảng 1 giây → nhạc 24 giây → im lặng khoảng 3 giây. Không ép đúng 85 giây.

### 1.8 Tệp âm thanh

| Hạng mục | Giá trị |
|---|---|
| Định dạng | MP3 |
| Tần số lấy mẫu | 44,1 kHz |
| Kênh | 2 kênh (stereo) |
| Tốc độ bit | 128 kbps |
| Mức âm lượng | trung bình −24 đến −28 dB, đỉnh −2 đến −5 dB (đo 2 tệp TOPIK I) |

Cấu trúc bộ tệp:

- **TOPIK I:** 31 tệp, `1-00.mp3` (mở đầu, khoảng 85 giây) và `1-01.mp3` đến `1-30.mp3` (mỗi câu một tệp). Tổng thời lượng 41,8 phút, thời gian làm bài là 40 phút.
- **TOPIK II:** 51 tệp, `2-00.mp3` (mở đầu, khoảng 85 giây) và `2-01.mp3` đến `2-50.mp3`. Tổng thời lượng 62,0 phút, thời gian làm bài là 60 phút.
- **Nhóm hai câu dùng chung một đoạn nghe:** tệp của câu đầu chứa đoạn nghe và dài (khoảng 100 đến 200 giây); tệp của câu sau ngắn (khoảng 13 đến 25 giây).
- **Tên tệp :** theo đề thật, thêm mã đề ở thư mục chứa, ví dụ `PBT-T1-0001/audio/1-07.mp3`.

### 1.9 Kiểm tra sau khi tạo

- Có đủ số tệp (TOPIK I: 31, TOPIK II: 51).
- Đúng định dạng và thông số ở mục 1.8.
- Tổng thời lượng chênh không quá khoảng 2 phút so với thời gian làm bài (TOPIK I: 40 đến 42 phút). TOPIK II: chấp nhận khoảng 50 đến 62 phút (đề thật 62,0 phút); với chuẩn âm thanh mới (rate −15%, nghỉ 11/10 giây, từ PBT-T2-0089) ước lượng khoảng 61–62 phút. TOPIK I: đề thật 39,8 phút; với chuẩn mới (rate −35%) ước lượng khoảng 45 phút nếu lời thoại giữ độ dài cũ (dài hơn đề thật 2–39% ở câu 17–30); từ 2026-12-24 luật độ dài lời thoại (`design-guide/pbt/topik1-nghe-loi-thoai.md`) đưa tổng lời thoại về mức đề thật, ước tính còn khoảng 41–42 phút nếu bám trung bình của bảng, tối đa khoảng 44 phút nếu tổng lời thoại sát trần 1250 (tiết kiệm khoảng 3,4 phút khi về trung bình = 200 chữ × 2 lần đọc × 0,5 giây/chữ ở −35%; ước tính, chưa đo trên đề thật của mình); không có chuẩn thời lượng bắt buộc cho T1.
- Nghe lại các từ khó phát âm.
- **Ghi chú đo TOPIK II (2026-12-03, PBT-T2-0001):** rate −20%/−35% ở mục 1.3 cho tổng thời lượng ước 67–70 phút với đề có tổng chữ Nghe nằm trong khoảng đề thật, vượt chuẩn 60–62 phút; chưa rõ do rate hay độ dài nội dung (mới tổng hợp thử 7 tệp, xem `skill/evals/evals-topik2.md` mục 5). **Cập nhật 2026-12-23:** đã chọn rate −15% cho T2 cùng nghỉ đáp án 11/10 giây (mục 1.3, 1.5), ước lượng 61–62 phút.

## Phần 2. Hình ảnh (ảnh)

### 2.1 Nguyên tắc chung

Hình làm theo kích thước, tỷ lệ và bố cục của hình trong đề thật PDF. **Khác đề thật ở một điểm đã chốt: hình dùng màu** (đề thật in đen trắng). Hình vẫn phải phân biệt được các chi tiết khi in đen trắng (đề xuất).

**Nguyên tắc tiết kiệm (người dùng ưu tiên 2026-11-30):** việc nào code làm được thì dùng code, không gọi AI; chỉ gọi AI cho phần hình không có chữ (tranh bối cảnh, minh họa). Mỗi hình AI sinh một lần ở kích thước nhỏ nhất đủ dùng (1536 × 1024), kiểm bằng script trước, chỉ sinh lại đúng hình lỗi. Không tạo mẫu thử thừa.

### 2.2 Phân loại hình theo dạng câu

| Loại | Xuất hiện ở | Cách làm |
|---|---|---|
| A. Tranh bối cảnh | TOPIK I Nghe 15–16; TOPIK II Nghe 1–2 (4 tranh mỗi câu) | AI vẽ, không chữ |
| B. Vật có chữ (hộp sữa, biển, vé, quảng cáo) | TOPIK I Đọc 40–41; TOPIK II Đọc 5–9 | AI vẽ vật hoặc nền không chữ, code ghép chữ |
| C. Hình thông tin (bản đồ thời tiết, lịch, thời khóa biểu, thực đơn, bảng giá) | TOPIK I Đọc 40–42 | Code vẽ khung, bảng, biểu tượng và chữ; nền bản đồ hoặc cảnh (nếu có) do AI vẽ không chữ |
| D. Giao diện màn hình (email, bài đăng, tin nhắn) | TOPIK I Đọc 42, 63–64; TOPIK II Viết 51 | Code dựng khung giao diện và chữ; ảnh người hoặc cảnh trong bài đăng do AI vẽ không chữ |
| E. Đồ thị, bảng số liệu | TOPIK II Nghe 3, Đọc 10, Viết 53 | Code vẽ từ số liệu trong bản nháp |

### 2.3 Phong cách hình

- **Hệ màu: màu (RGB)** (người dùng chốt 2026-11-27). Đề thật in ảnh xám; ở đây giữ phong cách của đề thật nhưng tô màu.

**Phong cách của đề thật** (xem trang tranh Nghe 15–16 của kỳ 41, 52, 60, 83, 96 của TOPIK I; cả năm kỳ cùng một phong cách):

- **Kiểu vẽ (người dùng chốt 2026-11-27): 2D bán hiện thực như đề thật, tô màu.** Không dùng 3D, không dùng chibi, không dùng flat illustration.
- Minh họa 2D kiểu truyện tranh, **nét viền gọn và đổ bóng sắc độ xám**; người trẻ Hàn Quốc, tỷ lệ cơ thể người thật (khoảng 7–8 đầu), đầu không to, mắt không phóng đại, nét mặt đơn giản, không biếm họa.
- Mỗi tranh là một cảnh đời sống đầy đủ bối cảnh (cửa hàng, nhà, lớp học, bến xe...), có chiều sâu và đồ vật nền; thường 1–2 nhân vật, hành động rõ.
- Khung viền mảnh quanh mỗi tranh; không có chữ đọc được (chữ trên bảng hiệu hay thực đơn trong nền chỉ là nét mờ).
- Các kỳ cũ (41, 52) đơn giản, chi tiết ít hơn; các kỳ mới (83, 96) nhiều chi tiết nền hơn, đổ bóng sâu hơn. Chuẩn dùng: **mức chi tiết của kỳ 83 và 96**.
- Một đề dùng **một phong cách duy nhất** cho mọi tranh (cùng nét, cùng cách đổ bóng, cùng bảng màu).
**Quy tắc phong cách ảnh tạo mới (người dùng chốt 2026-11-30 sau khi xem ảnh thử):**

1. **Không dùng ảnh tham chiếu lúc tạo ảnh** (người dùng chốt 2026-11-30). Ảnh tham chiếu từ đề thật chỉ dùng một lần khi viết tiêu chuẩn này, để rút ra khối phong cách bằng chữ ở dưới. Lúc tạo, mọi prompt ảnh bắt đầu bằng đúng khối này, không sửa chữ, để mọi đề ra cùng một dạng ảnh. Quy tắc 2–6 là diễn giải của khối.
2. **Nét vẽ:** nét mực số hóa sạch, viền đen đều cỡ vừa, tô phẳng, đổ bóng bằng mảng cứng; không chuyển sắc, không vân giấy, không giả bút chì hay màu nước.
3. **Nhân vật:** người trẻ Hàn Quốc bình thường, tỷ lệ cơ thể tự nhiên (khoảng 7–8 đầu), nét mặt trung tính, mắt nhỏ, mũi bình thường.
4. **Màu:** dịu, tự nhiên, thực tế; độ tương phản vừa.
5. **Nền:** cảnh đời sống giản lược, chỉ đồ đạc chính của nơi chốn, ít chi tiết nhỏ, có chiều sâu; khung viền đen mảnh quanh tranh.
6. **Cấm:** phong cách anime hay dễ thương, mắt to lấp lánh, bóng bẩy, ánh sáng kịch tính hay mềm mờ (glow, bokeh), 3D, chibi, flat vector.
7. **Không có chữ:** khối cấm chữ (không chữ, số, Hangul, logo, nhãn, biển hiệu đọc được; biển hiệu nền để trống) đặt ở **cả đầu và cuối** prompt.
8. **Mỗi tranh một ảnh riêng** (không để công cụ vẽ lưới 2×2); khổ sinh 1536 × 1024 rồi cắt và resize về 715 × 475 px (mục 2.6).
9. **Kiểm từng ảnh một sau khi tạo (bắt buộc):** ảnh có thể vẽ sai chi tiết cần đo (đã gặp: nhân vật chỉ nhầm bánh, ngón tay chỉ mơ hồ giữa hai bánh). Sai chi tiết phân biệt thì sinh lại.

**Bảng màu cho hình do code vẽ (loại B–E; người dùng chốt 2026-12-01):** chữ đen xám đậm `#222222`; nền hình trắng `#FFFFFF`; khung và viền bảng xám đậm `#333333`; màu nhấn cho biểu đồ, cột, vùng tô gồm 4 màu dịu, khác nhau rõ về độ sáng để vẫn phân biệt được khi in đen trắng: xanh navy đậm `#1F3A5F`, xanh dương vừa `#4A7FB5`, cam `#E8943A`, vàng nhạt `#F4E3A1`. Ảnh AI (loại A và phần minh họa) không có bảng màu cố định, theo quy tắc 4.

**Khối phong cách cố định** (tiếng Anh vì công cụ tạo ảnh hiểu tốt hơn; phần cảnh, nhân vật và chi tiết từng tranh chèn vào giữa, sau "Landscape 3:2"; khối chữ NO TEXT có ở đầu và cuối prompt). Bản 2 (2026-11-30), sửa sau khi so ảnh thử với đề thật kỳ 83: đề thật là **nét mực sạch, tô phẳng, nền giản lược**, không phải tranh sắc độ mềm.

```
NO TEXT: no letters, numbers, Hangul, logos, labels or readable signs anywhere; leave signboards blank.
2D semi-realistic comic-style illustration of an everyday scene in Korea, like the black-and-white line illustrations printed in a Korean language exam booklet, but coloured. Clean digital ink line art with uniform, confident black outlines of medium weight; flat cel shading with simple hard-edged shadow shapes; no gradients, no paper texture, no watercolor or pencil texture. Young Korean adults with natural proportions (about 7-8 heads tall), simple clean facial features, plain neutral expressions. Flat muted natural colours. Simplified background with few small details: only the main furniture and objects of the place, with some depth. Thin black rectangular frame around the picture. Landscape 3:2.
Not anime, not cute, no large sparkling eyes, no painterly or soft shading, no glossy or glowing effects, no dramatic or blurry lighting (no glow, no bokeh), not 3D, not chibi, not flat vector icon style.
NO TEXT: no letters, numbers, Hangul, logos, labels or readable signs anywhere.
```

**Quy tắc đặt vật cần đo (rút từ lần thử câu 15):** với tranh có hành động chỉ vào một vật, đặt vật được chỉ **sát tay nhân vật**, các vật khác xa hơn, và mô tả "ngón tay gần chạm vật đó"; không để vật khác nằm giữa tay và vật được chỉ.

**Trạng thái: bản 2 đã chốt (người dùng duyệt 2026-11-30) sau khi thử 1 ảnh câu 15.** Bản 1 bị lệch (nét phác bút chì, bóng mềm, nền quá nhiều chi tiết, ngón tay chỉ mơ hồ giữa hai bánh). Bản 2 đạt: nét mực sạch, tô phẳng, nền giản lược, chi tiết cần đo đúng, không chữ. Mức giống đề thật: **vừa phải**, vẫn hơi theo kiểu minh họa đời sống hiện đại (mặt tròn hơn, ít mảng bóng và gạch bóng hơn, nét viền nhẹ hơn, góc nhìn ngang). Người dùng chấp nhận mức này để tiết kiệm; **không sinh thêm ảnh thử**. Nếu sau này muốn sát hơn, thêm vào khối: giải phẫu mặt thật hơn (sống mũi, mí mắt), mảng bóng cứng kèm vài nét gạch bóng, viền nhân vật đậm hơn, góc nhìn chéo có chiều sâu.

### 2.4 Tính nhất quán

Bốn tranh của một câu cùng **địa điểm tổng thể** (cùng cửa hàng, cùng nhà, cùng bến xe...) và cùng nhân vật (cùng người, cùng quần áo). Phần khác nhau giữa các tranh là **chỗ trong địa điểm** (quầy, bàn, cửa ra vào, phòng khác của cùng một nhà), hành động, đồ vật và góc nhìn; đây là chỗ đặt chi tiết cần đo và các tranh nhiễu. Không bắt buộc cùng một khung hình (quan sát TOPIK I Nghe 15 và 16 các kỳ 41, 52, 60, 83, 96). Hai câu tranh trong cùng một đề dùng hai địa điểm khác nhau.

### 2.5 Chữ trong hình

- **Loại A (tranh bối cảnh):** không có chữ đọc được.
- **Loại B, C, D, E:** chữ **do code ghép**, không để AI vẽ chữ. Chữ lấy nguyên văn từ danh sách lớp chữ trong bản nháp.
- **Kiểu chữ (người dùng chốt 2026-12-01; font có sẵn trong môi trường chạy):** Noto Sans CJK KR (thường và đậm), kiểu gothic như đề thật; cỡ chữ thân khoảng 10 pt (khoảng 42 px ở 300 ppi), tiêu đề lớn hơn.
- Hình AI ở loại B, C, D để sẵn chỗ trống cho chữ; code ghép chữ vào đúng vị trí ghi trong kịch bản.

### 2.6 Kích thước, tỷ lệ, độ phân giải

- **Trang đề:** A4 (595 × 842 pt).
- **Độ phân giải:** 300 ppi.
- **Tranh chọn đáp án:** 715 × 475 px (TOPIK I) và 715 × 477 px (TOPIK II), tức khoảng 6,0 × 4,0 cm, **tỷ lệ 3:2**. Bốn tranh xếp lưới 2 × 2; số ①–④ đặt ngoài khung, góc trên bên trái mỗi tranh.
- **Văn bản dạng hình** (kích thước từng hình đo được): TOPIK I: 1654 × 591, 1090 × 515, 717 × 806, 1654 × 811 px; TOPIK II: 1654 × 945, 1654 × 886, 715 × 591, 661 × 555 px. Chưa quy định công thức tỷ lệ chung, chỉ ghi các giá trị đo.

### 2.7 Tệp hình

- Đề thật nhúng hình dạng JPEG xám 8 bit. Với tệp tạo mới: ảnh **màu RGB 8 bit**, 300 ppi.
- **Đuôi tệp: PNG** cho mọi hình (ảnh AI và hình code ghép; người dùng chốt 2026-12-01), nhúng vào PDF ở 300 ppi.
- **Tên tệp:** `<mã đề>/images/<số câu>_<phương án>.png`, ví dụ `PBT-T1-0001/images/15_1.png`.

### 2.8 Kiểm tra sau khi tạo (đề xuất)

- Có đủ số hình theo bảng khung và bản nháp.
- Đúng kích thước, tỷ lệ ở mục 2.6; hệ màu và phong cách ở mục 2.3 (cùng một phong cách cho mọi tranh trong đề).
- Tranh chọn đáp án: không có chữ đọc được; bốn tranh cùng cảnh; đúng một tranh khớp kịch bản.
- Không có nội dung cấm (xem `design-guide/pbt/chung.md` mục 8).
- Hình AI (loại A và phần minh họa) không lọt chữ: quét bằng công cụ nhận dạng chữ có sẵn trong dự án.
- Chữ ghép trong hình khớp từng ký tự với danh sách lớp chữ trong bản nháp (script đối chiếu).
