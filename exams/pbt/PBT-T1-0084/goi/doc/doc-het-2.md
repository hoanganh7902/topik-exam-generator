# Gói đọc gộp (tiếp), tệp 2/4, phần doc của PBT-T1-0084

=== NGUỒN: standard/media-standard.md (sha256 77c931682c64) ===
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
| TOPIK I câu 1–26 (hội thoại ngắn, thông báo) | 0% (tốc độ bình thường; người dùng chốt 2026-12-04, trước đó −30% bị phản hồi là chậm quá) |
| TOPIK I câu 27–30 (hội thoại dài) | 0% (tốc độ bình thường; trước đó −35%) |
| TOPIK II độc thoại (bản tin, thông báo, bài giảng) | 0% (tốc độ bình thường; người dùng chốt 2026-12-03, trước đó −20%) |
| TOPIK II hội thoại hai người | 0% (tốc độ bình thường; trước đó −35%) |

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
| TOPIK I | 1–16 | 24 giây |
| TOPIK I | 17–29 | 25 giây |
| TOPIK I | 30 | 45 giây (kèm lời kết) |
| TOPIK II | 1–12 | 13 giây |
| TOPIK II | 13–14, 16–50 | 15 giây |
| TOPIK II | 15 (có đồ thị) | 17 giây |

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
- Tổng thời lượng chênh không quá khoảng 2 phút so với thời gian làm bài (TOPIK I: 40 đến 42 phút). TOPIK II: do đọc tốc độ bình thường (mục 1.3), chấp nhận khoảng 50 đến 62 phút (người dùng chốt 2026-12-03; đề thật 62,0 phút, đề PBT-T2-0001 tạo ra 51,3 phút).
- Nghe lại các từ khó phát âm.
- **Ghi chú đo TOPIK II (2026-12-03, PBT-T2-0001):** rate −20%/−35% ở mục 1.3 cho tổng thời lượng ước 67–70 phút với đề có tổng chữ Nghe nằm trong khoảng đề thật, vượt chuẩn 60–62 phút; chưa rõ do rate hay độ dài nội dung (mới tổng hợp thử 7 tệp, xem `skill/evals/evals-topik2.md` mục 5). Chờ quyết định trước khi đổi rate.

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
=== HẾT NGUỒN: standard/media-standard.md ===

=== NGUỒN: skill/SKILL.md (mục Định dạng kịch bản) (sha256 56a880fa4d1d) ===
### Định dạng kịch bản trong bản nháp (dùng ở bước 3–4; đã chốt 2026-11-27)

Bản nháp ghi kịch bản ngay cạnh từng câu cần voice hoặc hình, để bước tạo media đọc và làm theo, không tự đoán. Quy định kỹ thuật chung (tỷ lệ, kích thước, tốc độ, phong cách) nằm ở `standard/media-standard.md`, đọc ở bước 3.

**Voice** (theo định dạng đề thật và dòng quy ước ở design-guide Nghe):

```
[VOICE | câu 7]
남자 : 여기 얼마예요?
여자 : 오천 원이에요.
```
Mỗi câu hoặc đoạn nghe dùng chung một khối, tiêu đề ghi số câu. Mỗi lượt thoại một dòng, nhãn `남자 :` hoặc `여자 :`; độc thoại chỉ một nhãn. Tín hiệu âm thanh ghi dòng riêng (`[딩동댕]`). Lượt cần chọn để trống `____` chỉ nằm ở đề in, không đưa vào kịch bản đọc.

**Quy tắc bắt buộc (người dùng chốt 2026-11-30):** trước khi tạo voice, bản nháp phải chứa **toàn bộ kịch bản đọc**, gồm cả lời dẫn (tệp mở đầu, lời mở đầu câu 1, lời dẫn từng nhóm, đọc <보기>, "N번", "다시 들으십시오", lời kết), viết đầy đủ theo từng tệp âm thanh. Bước tạo voice chỉ đọc đúng văn bản trong bản nháp, không tự thêm hay sửa lời. Lời dẫn mẫu để soạn nằm ở `standard/media-standard.md` mục 1.6a.

**Cùng nguyên tắc cho ảnh:** bản nháp phải chứa **kịch bản tạo ảnh hoàn chỉnh** cho từng hình (prompt đầy đủ gồm cảnh chung, nhân vật, chi tiết từng tranh, quy tắc phong cách và tham chiếu ở `standard/media-standard.md` mục 2, kích thước, tên tệp đầu ra), đủ để bước tạo ảnh chạy ngay mà không phải soạn thêm. **Bước 7 chỉ thực hiện đúng kịch bản trong bản nháp, không tự thêm.** (Kiểm từng ảnh sau khi tạo để bắt lỗi AI vẽ sai chi tiết vẫn bắt buộc, nhưng đó là kiểm tra kết quả, không phải duyệt lại nội dung.)
**Vị trí (người dùng chốt 2026-11-30):** kịch bản voice đầy đủ và kịch bản ảnh nằm **trong chính bản nháp tổng của đề** (`de-nhap.md`, MỘT file duy nhất soạn trực tiếp cả Nghe và Đọc; không tách file khối, người dùng chốt bỏ việc tách 2026-12-01), để evals vòng 1 kiểm cả nội dung câu hỏi lẫn kịch bản media trong cùng một file. Không tách file kịch bản riêng.

**Hình: một khung chung cho 5 loại A–E** (phân loại ở `standard/media-standard.md` mục 2.2; người dùng duyệt khung 2026-11-30). Mỗi hình một khối `[HÌNH]`; bước 7 tự ghép NO TEXT + khối phong cách (media-standard 2.3) + phần cảnh ghi ở đây + dòng cấm, nên **bản nháp không lặp lại khối phong cách**. Chữ trong hình do code ghép, AI chỉ vẽ phần không chữ.

```
[HÌNH | câu {N} | loại {A|B|C|D|E} | tệp {số câu}_{tên}.png | {rộng}x{cao} px]
Phần AI vẽ (loại A, B, D; loại C chỉ khi có nền bản đồ hoặc cảnh):
  Cảnh: <địa điểm tổng thể và đồ vật chính, nêu vị trí tương đối>
  Nhân vật: <số người, nam/nữ, tuổi gần đúng, trang phục, hành động>
  Chi tiết cần đo: <vật, số lượng, vị trí; vật được chỉ đặt sát tay nhân vật>
  Vùng để trống cho chữ: <vị trí, nếu có>
Lớp chữ (loại B, C, D, E; code ghép, ghi đúng từng ký tự):
  [1] "<nội dung>" | vị trí: <trên/giữa/dưới, trái/phải> | cỡ: <tiêu đề/thân/nhỏ> | đậm: <có/không> | gạch chân: <có/không>
  [2] ...
Cấu trúc (loại C, D, E):
  - Bảng, lịch: số hàng, số cột, nội dung từng ô
  - Giao diện (email, bài đăng, tin nhắn): thanh tiêu đề, các trường, nút
  - Đồ thị: loại, tiêu đề, đơn vị, số liệu đầy đủ từng đối tượng
Đáp án đúng: <số> (khớp cột dap_an_dung trong bảng khung)
Chiến lược nhiễu: <J? hoặc I? trong design-guide/pbt/chung.md>
```

Quy ước theo loại:

- **A (tranh chọn đáp án; TOPIK I Nghe 15–16, TOPIK II Nghe 1–2):** mỗi câu 4 khối `[HÌNH]` (tranh ①–④) dùng chung một **cảnh chung** (địa điểm tổng thể, nhân vật cùng người cùng quần áo); mỗi tranh chỉ khác chỗ trong địa điểm, hành động, đồ vật hoặc góc nhìn (chi tiết cần đo). Không có chữ. Số chi tiết phân biệt theo mức khó của câu. Đặt cảnh chung ở khối tranh ①, các khối sau ghi "Cảnh chung: như tranh ①" rồi chỉ ghi phần khác.
- **B (vật có chữ):** phần AI vẽ vật hoặc nền với mặt chữ để trống; chữ ghi ở "Lớp chữ" kèm vị trí trên vật.
- **C (hình thông tin: thực đơn, bảng giá, lịch, thời khóa biểu, bản đồ thời tiết):** thường không cần AI; ghi "Cấu trúc" và "Lớp chữ"; nếu có nền bản đồ hoặc cảnh thì ghi phần AI vẽ không chữ.
- **D (giao diện màn hình: email, bài đăng, tin nhắn):** ghi "Cấu trúc" giao diện và "Lớp chữ"; ảnh người hoặc cảnh trong bài đăng (nếu có) ghi ở phần AI vẽ, không chữ.
- **E (đồ thị, bảng số liệu; TOPIK II Nghe 3, Đọc 10, Viết 53):** không cần AI; code vẽ từ số liệu (`b7_make_chart_images.py`). Khuôn khối: `[HÌNH | câu N | loại E | tệp ten.png | WxH px]` rồi các dòng `Loại đồ thị:` (cột, đường, tròn, bảng), `Tiêu đề:`, `Đơn vị:` (tùy chọn), `Trục ngang:`, `Trục dọc:` (tùy chọn), `Chuỗi:` (tên các cột giá trị, ngăn bằng `|`; bỏ với đồ thị tròn), `Số liệu:` kèm các dòng thụt vào dạng `nhãn | giá trị 1 | giá trị 2`, và `Đáp án đúng:` khi câu có 4 đồ thị. Với 4 phương án đồ thị (TOPIK II Nghe 3) ghi đủ số liệu của cả bốn khối. Đồ thị tròn đơn vị % phải có tổng 100.
**Phần Viết TOPIK II (câu 51–54; khuôn chốt 2026-12-03):** không có phương án nên không có khối `[VOICE]` hay `Nhiễu:`; mỗi câu một khối `[VIẾT]`. Barem A–F dùng nguyên `PBT-standard.md` mục 5, không lặp vào từng câu.

```
[VIẾT | câu {51-54} | điểm {10|10|30|50}]
Câu lệnh: <nguyên văn design-guide topik2-viet.md>
Văn bản / Tài liệu / Đề: <câu 51: văn bản thực dụng có ㉠(   ) ㉡(   ), kèm khối [HÌNH] loại D;
  câu 52: đoạn chữ có ㉠ ㉡; câu 53: kèm khối [HÌNH] loại E (đồ thị, bảng, sơ đồ; số liệu đủ);
  câu 54: đoạn dẫn nêu chủ đề + ba gợi ý gạch đầu dòng>
Đáp án mẫu:
  <câu 51, 52> ㉠ <một câu chuẩn> | Chấp nhận: <biến thể 1> ; <biến thể 2>   (và ㉡ tương tự)
  <câu 53, 54> một bài văn xuôi trang trọng (-ㄴ/는다), mở, thân, kết, không gạch đầu dòng, không tiêu đề
Lỗi thường gặp: <sai ngữ cảnh / thừa nội dung / sai độ trang trọng / bỏ sót ý ...>
Ý chính (cho thẻ Miwiz):
  - <ý 1>
  - <ý 2>
```

Số ký tự tính **cả dấu cách và dấu câu**; script kiểm đáp án mẫu câu 53 trong 200–300 và câu 54 trong 600–700. "Ý chính" gạch đầu dòng chỉ dùng cho thẻ Miwiz của phần Viết, không đưa vào đáp án mẫu (đáp án mẫu vẫn là văn xuôi).

- Chữ gạch chân hoặc in đậm trong câu lệnh (ví dụ "않는" ở TOPIK I Đọc 40–42) ghi ở phần câu hỏi, không ghi ở khối hình.
=== HẾT NGUỒN: skill/SKILL.md (mục Định dạng kịch bản) ===

=== NGUỒN: exams/pbt/PBT-T1-0084/goi/doc/khung.tsv (sha256 a29ff3173189) ===
so_cau	ky_nang	nhom_dang	dang_cau	nhom_chung	diem	tran_tu_vung	kieu_tra_loi	muc_kho	huong_dan_chu_de	dap_an_dung	do_dai_muc_tieu
31	Đọc	31-33	Đọc, nói về điều gì		2	2	trắc nghiệm ①②③④	khó	mỗi câu một phạm trù khác nhau	②	
32	Đọc	31-33	Đọc, nói về điều gì		2	2	trắc nghiệm ①②③④	khó	mỗi câu một phạm trù khác nhau	④	
33	Đọc	31-33	Đọc, nói về điều gì		2	2	trắc nghiệm ①②③④	dễ	mỗi câu một phạm trù khác nhau	②	
34	Đọc	34-39	Điền từ phù hợp vào chỗ trống ( ) (có <보기>)		2	2	trắc nghiệm ①②③④	khó	mỗi câu một chủ đề hoặc tình huống khác nhau trong nhóm	①	
35	Đọc	34-39	Điền từ phù hợp vào chỗ trống ( ) (có <보기>)		2	2	trắc nghiệm ①②③④	dễ	mỗi câu một chủ đề hoặc tình huống khác nhau trong nhóm	①	
36	Đọc	34-39	Điền từ phù hợp vào chỗ trống ( ) (có <보기>)		2	2	trắc nghiệm ①②③④	vừa	mỗi câu một chủ đề hoặc tình huống khác nhau trong nhóm	④	
37	Đọc	34-39	Điền từ phù hợp vào chỗ trống ( ) (có <보기>)		3	2	trắc nghiệm ①②③④	vừa	mỗi câu một chủ đề hoặc tình huống khác nhau trong nhóm	①	
38	Đọc	34-39	Điền từ phù hợp vào chỗ trống ( ) (có <보기>)		3	2	trắc nghiệm ①②③④	dễ	mỗi câu một chủ đề hoặc tình huống khác nhau trong nhóm	④	
39	Đọc	34-39	Điền từ phù hợp vào chỗ trống ( ) (có <보기>)		2	2	trắc nghiệm ①②③④	dễ	mỗi câu một chủ đề hoặc tình huống khác nhau trong nhóm	①	
40	Đọc	40-42	Đọc, chọn nội dung không đúng		3	2	trắc nghiệm ①②③④	vừa	mỗi câu một chủ đề hoặc tình huống khác nhau trong nhóm	④	
41	Đọc	40-42	Đọc, chọn nội dung không đúng		3	2	trắc nghiệm ①②③④	dễ	mỗi câu một chủ đề hoặc tình huống khác nhau trong nhóm	③	
42	Đọc	40-42	Đọc, chọn nội dung không đúng		3	2	trắc nghiệm ①②③④	khó	mỗi câu một chủ đề hoặc tình huống khác nhau trong nhóm	①	
43	Đọc	43-45	Chọn nội dung giống văn bản		3	2	trắc nghiệm ①②③④	dễ	mỗi câu một chủ đề hoặc tình huống khác nhau trong nhóm	③	ngắn (≤ 46 chữ Hàn)
44	Đọc	43-45	Chọn nội dung giống văn bản		2	2	trắc nghiệm ①②③④	vừa	mỗi câu một chủ đề hoặc tình huống khác nhau trong nhóm	①	vừa (46–51 chữ Hàn)
45	Đọc	43-45	Chọn nội dung giống văn bản		3	2	trắc nghiệm ①②③④	khó	mỗi câu một chủ đề hoặc tình huống khác nhau trong nhóm	④	dài (≥ 51 chữ Hàn)
46	Đọc	46-48	Đọc, chọn ý chính		3	2	trắc nghiệm ①②③④	khó	ba câu ba chủ đề khác nhau	③	dài (≥ 52 chữ Hàn)
47	Đọc	46-48	Đọc, chọn ý chính		3	2	trắc nghiệm ①②③④	khó	ba câu ba chủ đề khác nhau	③	dài (≥ 52 chữ Hàn)
48	Đọc	46-48	Đọc, chọn ý chính		2	2	trắc nghiệm ①②③④	dễ	ba câu ba chủ đề khác nhau	②	ngắn (≤ 45 chữ Hàn)
49	Đọc	49-50	Đọc một văn bản rồi trả lời hai câu hỏi	49-50	2	2	trắc nghiệm ①②③④	vừa	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	②	vừa (100–110 chữ Hàn)
50	Đọc	49-50	Đọc một văn bản rồi trả lời hai câu hỏi	49-50	2	2	trắc nghiệm ①②③④	vừa	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	②	vừa (100–110 chữ Hàn)
51	Đọc	51-52	Đọc một văn bản rồi trả lời hai câu hỏi	51-52	3	2	trắc nghiệm ①②③④	vừa	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	③	vừa (103–112 chữ Hàn)
52	Đọc	51-52	Đọc một văn bản rồi trả lời hai câu hỏi	51-52	2	2	trắc nghiệm ①②③④	dễ	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	③	vừa (103–112 chữ Hàn)
53	Đọc	53-54	Đọc một văn bản rồi trả lời hai câu hỏi	53-54	2	2	trắc nghiệm ①②③④	vừa	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	②	dài (≥ 127 chữ Hàn)
54	Đọc	53-54	Đọc một văn bản rồi trả lời hai câu hỏi	53-54	3	2	trắc nghiệm ①②③④	khó	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	①	dài (≥ 127 chữ Hàn)
55	Đọc	55-56	Đọc một văn bản rồi trả lời hai câu hỏi	55-56	2	2	trắc nghiệm ①②③④	dễ	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	④	vừa (113–133 chữ Hàn)
56	Đọc	55-56	Đọc một văn bản rồi trả lời hai câu hỏi	55-56	3	2	trắc nghiệm ①②③④	vừa	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	①	vừa (113–133 chữ Hàn)
57	Đọc	57-58	Sắp xếp các câu theo thứ tự đúng		3	2	trắc nghiệm ①②③④	dễ	mỗi câu một chủ đề hoặc tình huống khác nhau trong nhóm	④	ngắn (≤ 74 chữ Hàn)
58	Đọc	57-58	Sắp xếp các câu theo thứ tự đúng		2	2	trắc nghiệm ①②③④	dễ	mỗi câu một chủ đề hoặc tình huống khác nhau trong nhóm	②	ngắn (≤ 74 chữ Hàn)
59	Đọc	59-60	Đọc một văn bản rồi trả lời hai câu hỏi	59-60	2	2	trắc nghiệm ①②③④	khó	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	②	dài (≥ 138 chữ Hàn)
60	Đọc	59-60	Đọc một văn bản rồi trả lời hai câu hỏi	59-60	3	2	trắc nghiệm ①②③④	khó	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	③	dài (≥ 138 chữ Hàn)
61	Đọc	61-62	Đọc một văn bản rồi trả lời hai câu hỏi	61-62	2	2	trắc nghiệm ①②③④	dễ	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	①	vừa (115–131 chữ Hàn)
62	Đọc	61-62	Đọc một văn bản rồi trả lời hai câu hỏi	61-62	2	2	trắc nghiệm ①②③④	vừa	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	④	vừa (115–131 chữ Hàn)
63	Đọc	63-64	Đọc một văn bản rồi trả lời hai câu hỏi	63-64	2	2	trắc nghiệm ①②③④	khó	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	③	
64	Đọc	63-64	Đọc một văn bản rồi trả lời hai câu hỏi	63-64	3	2	trắc nghiệm ①②③④	dễ	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	②	
65	Đọc	65-66	Đọc một văn bản rồi trả lời hai câu hỏi	65-66	2	2	trắc nghiệm ①②③④	vừa	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	②	vừa (132–140 chữ Hàn)
66	Đọc	65-66	Đọc một văn bản rồi trả lời hai câu hỏi	65-66	3	2	trắc nghiệm ①②③④	dễ	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	③	vừa (132–140 chữ Hàn)
67	Đọc	67-68	Đọc một văn bản rồi trả lời hai câu hỏi	67-68	3	2	trắc nghiệm ①②③④	vừa	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	③	vừa (132–138 chữ Hàn)
68	Đọc	67-68	Đọc một văn bản rồi trả lời hai câu hỏi	67-68	3	2	trắc nghiệm ①②③④	vừa	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	①	vừa (132–138 chữ Hàn)
69	Đọc	69-70	Đọc một văn bản rồi trả lời hai câu hỏi	69-70	3	2	trắc nghiệm ①②③④	khó	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	④	dài (≥ 146 chữ Hàn)
70	Đọc	69-70	Đọc một văn bản rồi trả lời hai câu hỏi	69-70	3	2	trắc nghiệm ①②③④	khó	cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)	④	dài (≥ 146 chữ Hàn)
=== HẾT NGUỒN: exams/pbt/PBT-T1-0084/goi/doc/khung.tsv ===

=== HẾT TỆP 2/4 ===
