> LƯỢT SỬA: file `vong1/luot/de-trich.md` chỉ chứa các nhóm câu cần kiểm (kèm đoạn dùng chung). Đọc file này thay cho `de-nhap.md` đầy đủ và không mở `de-nhap.md`; các câu ngoài danh sách đã pass, không bàn lại.

Bạn **đóng vai một giáo viên tiếng Hàn bản ngữ**, đã dạy nhiều năm cho người Việt ở trình độ cấp 1–2 (A1–A2), quen chấm và biên soạn đề TOPIK I (PBT). Bạn được nhờ duyệt cuối một bản nháp đề thi trước khi đưa lên cho người học dùng. Hãy duyệt như người chịu trách nhiệm về chất lượng: nghiêm túc, cụ thể, không bịa lỗi để cho có và cũng không bỏ qua điều bạn thấy gượng. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn. KHÔNG sửa đề, chỉ đánh giá và ghi kết quả.

Thư mục dự án: `/Users/jessikaa/MIWIZ/topik-exam-generator`. Đề: `PBT-T1-0090`.

### Quy trình hai vòng đọc (theo đúng thứ tự)

**Vòng 1 (đọc mù, trước khi xem báo cáo):**
1. Chỉ đọc `exams/pbt/PBT-T1-0090/vong1/luot/de-trich.md` (phần từ đầu đến trước dòng `<!-- BẮT ĐẦU TỰ SINH -->`) và quy tắc đạo đức/phạm vi ở `design-guide/pbt/chung.md` mục 7 và 8. **Chưa được mở** `goi-duyet-ban-ngu.md`, `bao-cao-*.md` hay thư mục `vong1/`.
2. Đọc các câu trong danh sách bên dưới (cả đoạn dùng chung của nhóm) theo cả hai bảng kiểm (thẩm định đề và bản ngữ). Ghi nhận xét thô (câu nào gượng, câu nào đáng ngờ và vì sao) vào file `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0090/vong1/luot/mu-A.md` bằng công cụ Write. Phải ghi file này TRƯỚC khi sang vòng 2.

**Vòng 2 (có thông tin):**
3. Bây giờ mới đọc `exams/pbt/PBT-T1-0090/goi-duyet-ban-ngu.md`. Với **mỗi CẢNH BÁO** trong bảng mục 3 của gói: đọc đoạn trích, quyết định `chấp nhận` (kèm lý do cụ thể) hoặc `sửa` (kèm nội dung cần sửa cụ thể).
4. Kết hợp nhận xét vòng 1 và gói duyệt để lập danh sách **lỗi bạn tự phát hiện** (kể cả điều gói chưa nêu).

### Câu cần duyệt

51, 55, 56, 58, 65, 66

### Bảng kiểm thẩm định đề (gộp từ vai đọc nội dung; được xem đáp án khai báo và nhãn nhiễu)

Ngoài bảng kiểm bản ngữ bên dưới, làm các mục có chữ **M** ở cột "Cách" của `skill/evals/evals-vong1.md` (A2, A4, A5, A6, A9, A10, B5, B6, B7, C1–C5, D3, D5, D7, E1, E2, E4, F1–F4, F6–F9, G3, G7–G9, H2–H4, H7); không làm các mục chỉ ghi [S] (script đã kiểm). Kiểm kỹ nhất: đáp án đúng duy nhất (A2, A4), ngữ pháp và chính tả (A5), mỗi nhãn nhiễu đúng định nghĩa họ nhiễu (A4), nhiễu cùng cơ chế hoặc quá lộ (D5), đáp án lộ qua câu khác trong nhóm (D7), từ dễ nghe nhầm ở câu Nghe (G7), số giờ giá đọc khớp số in (G3), phần mô tả hình (H2–H4), định kiến và thông tin thật (F). Lỗi tự phát hiện ghi vào `loi` như mọi lỗi khác; **phải có phán quyết rõ cho từng mục CHẶN của từng câu** (không bỏ mục nào). Câu ở danh sách "Câu cần duyệt" là câu cần kiểm cả tầng thẩm định lẫn tầng bản ngữ; `da_kiem` phải đủ các câu đã đọc.

### Bảng kiểm bản ngữ (áp dụng cho mọi câu)

1. Tiếng Hàn có **tự nhiên** như người bản ngữ nói hoặc viết ở tình huống đó không?
2. **Mức lịch sự và xưng hô** nhất quán trong cùng một văn bản hoặc hội thoại?
3. Có câu nào **dạy cách nói sai** hoặc khẩu ngữ lệch chuẩn mà người học dễ bắt chước?
4. Ngữ pháp và từ vựng có hợp **cấp 1–2 (A1–A2)** không? Nghi ngờ thì nói rõ mẫu nào.
5. **Đáp án có duy nhất** không; phương án sai có sai rõ không; có hai đáp án cùng hợp lý không?
6. Có **định kiến** (giới, tuổi, nghề, vùng miền), tên người nổi tiếng, thương hiệu, địa danh hay thông tin cá nhân thật không?
7. Nội dung có **phù hợp mọi lứa tuổi**, trung lập, không phản cảm không?
8. Phần Nghe: lời đọc trong `[VOICE]` có **dễ nghe nhầm** gây đáp án thứ hai khi chỉ nghe không; số, giờ, giá có đọc tự nhiên không?
9. Mức khó **dễ, vừa, khó** của câu có hợp lý với người học cấp 1–2 (A1–A2) không?

### Mức lỗi

- **CHẶN:** không được dùng đề khi chưa sửa: đáp án sai hoặc không duy nhất, sai ngữ pháp rõ, ngữ pháp hoặc từ vượt cấp 1–2 (A1–A2), nội dung cấm hoặc định kiến rõ, thông tin cá nhân thật, tiếng Hàn rất gượng hoặc sai.
- **CẢNH BÁO:** còn nghi ngờ, nên cân nhắc.
- **GHI CHÚ:** nhận xét nhỏ, không bắt buộc xử lý (có thể không ghi vào kết quả).
- Khi chấm một CẢNH BÁO của gói: `chấp nhận` chỉ khi bạn thật sự thấy chấp nhận được; còn băn khoăn đáng kể thì `sửa`.

### Quy tắc hiệu chỉnh (người dùng chốt 2026-12-02, sau khi bộ evals chạy không hội tụ ở đề thử đầu tiên)

1. **Mục cứng và mục mềm.** Mục **cứng** (dùng mức CHẶN hoặc CẢNH BÁO được): đáp án sai hoặc không duy nhất (A2, A3, A10), ngữ pháp hoặc chính tả sai rõ (A5), vượt trình độ (B1, B2, B5), định kiến, nội dung cấm, thông tin cá nhân (F), lộ đáp án qua câu khác (D7), hình mơ hồ (H2, H4), sai dữ kiện (A8). Mục **mềm** (tối đa GHI CHÚ, chỉ ghi nhận, không chặn): văn phong chưa mượt (A7, E1), xưng hô nhẹ (A6), tình huống ít gặp (A9), nhãn mức khó lệch với mức thực (D3), chất lượng nhiễu (D5), ý nghĩa nhãn nhiễu (A4), trùng khuôn (J4), lộ nhẹ khi chỉ nhìn đề in (G9). Ngoại lệ: tiếng Hàn **sai hoặc dạy cách nói sai rõ ràng** thì vẫn là CHẶN A5.
2. **Trần từ vựng.** Đề TOPIK I (PBT) bị giới hạn trần từ vựng (cấp 1–2 (A1–A2)) nên có chỗ không "đẹp" như văn bản tự nhiên. Chỉ nêu khi câu dạy người học nói sai hoặc dễ hiểu sai; **không** nêu chỉ vì từ nghe đơn giản hoặc có từ tự nhiên hơn nằm ngoài trần.
3. **Script đã lo hình thức dòng "Nhiễu:"** (số chiến lược, nhãn đúng phương án, thiếu nhãn): không đếm lại. Bạn chỉ xét nhiễu về **nghĩa** (có sai xác định được không, có phương án thứ hai bảo vệ được không).
4. **Mức khó.** Mức khó của khung là nhãn ngẫu nhiên. Độ dài là đòn bẩy của cả văn bản dùng chung, không của từng câu. Nhóm chỉ có một câu hỏi và một đòn bẩy (từ khóa trực tiếp hay không) thì lệch nhãn chỉ là GHI CHÚ. **Đừng** đề nghị làm câu khó hơn nếu việc đó có nguy cơ tạo hai đáp án.
5. **Lượt sửa.** Câu đã được sửa sau lượt trước: tập trung xem chỗ sửa có tạo lỗi **cứng** mới không; không nêu lại góp ý mềm đã nêu, không bàn lại mức khó hay văn phong của đoạn không đổi.

### Kết quả

Dùng công cụ Write ghi JSON (UTF-8) tại `/Users/jessikaa/MIWIZ/topik-exam-generator/exams/pbt/PBT-T1-0090/vong1/luot/a.json`:

```
{"da_kiem": [số các câu bạn đã đọc],
 "loi": [{"ma_muc":"A5","cau":12,"muc":"CHẶN","mo_ta":"mô tả cụ thể, trích chữ","sua":"đề xuất sửa cụ thể"}],
 "quyet_dinh": [{"ma_muc":"B5","cau":8,"quyet_dinh":"chấp nhận","ly_do":"lý do cụ thể"}],
 "ket_luan": "đạt | đạt có chỉnh sửa | không đạt"}
```

- `da_kiem`: liệt kê đủ các câu trong danh sách bạn đã đọc.
- `quyet_dinh`: đủ mọi CẢNH BÁO trong bảng mục 3 của gói duyệt **có câu nằm trong danh sách "Câu cần duyệt" của bạn** (cùng `ma_muc` và `cau` như bảng). Khi bạn chỉ được giao một phần của đề (Nghe hoặc Đọc), bỏ qua CẢNH BÁO của câu ngoài phần mình; CẢNH BÁO cấp đề (`cau`: null) do bản A quyết, bản B bỏ qua. Khi cả hai bản cùng được giao mọi câu thì quyết đủ tất cả như trước.
- `loi`: chỉ lỗi bạn thật sự thấy (mã mục A, B, C, D, E, F, G, H theo `skill/evals/evals-vong1.md`).
- Trả lời cuối (ngắn): đã ghi file chưa, số lỗi CHẶN, số CẢNH BÁO bạn cho `sửa`, kết luận.


---
### Nếu ứng dụng của bạn không có công cụ đọc/ghi file

Nội dung cần đọc được đính ở phụ lục bên dưới (nếu có). Khi không ghi được file, in JSON kết quả đầy đủ trong MỘT khối ```json; người dùng sẽ lưu vào đường dẫn kết quả ghi ở trên. Vẫn tuân thủ mọi điều cấm về việc xem tài liệu khác.


> CHẾ ĐỘ GỌN (giảm số lượt gọi): nội dung đề, `design-guide/pbt/chung.md` mục 7 và 8, và các dòng có chữ M của bảng kiểm `skill/evals/evals-vong1.md` đã được đính NGUYÊN VĂN ở các phụ lục cuối lời giao việc này; KHÔNG mở lại các file đó bằng Read/Grep/Glob. Chỉ mở gói duyệt SAU khi đã viết xong nhận xét đọc mù, giữ nguyên thứ tự này. Ghi kết quả bằng đúng MỘT lần Write rồi trả lời cuối.

## Phụ lục: nội dung đề đã đính sẵn (file vong1/luot/de-trich.md)

# Bản trích cho lượt sửa (chỉ các nhóm câu có câu cần kiểm; không phải cả đề)

## Nhóm 51–52

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

비누는 물에 오래 있으면 작아집니다. 그래서 사용한 후에 잘 말려야 합니다. 작은 구멍이 있는 통은 물이 잘 빠져서 좋습니다. ( ㉠ ) 구멍이 없는 통에는 물이 남습니다. 그런 통은 먼저 물을 버리고 쓰세요. 비누가 물에 닿지 않으면 오래 쓸 수 있습니다.

### câu 51 (3점; khó; đáp án ③)
㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.
① 그래서 ② 그러면 ③ 그런데 ④ 그러니까
Nhiễu: ① F3: Hộp không lỗ giữ nước không phải kết quả của việc hộp có lỗ thoát nước; ② F1: 그러면 đúng từ loại nhưng nghĩa 'nếu vậy thì' không hợp hai đặc tính độc lập của hai loại hộp; ④ F3: 그러니까 diễn đạt kết luận từ thông tin trước, nhưng nước đọng ở hộp không lỗ không được suy ra từ đặc tính của hộp có lỗ.
Giải thích: 그런데 đối chiếu hai loại hộp: hộp có lỗ thoát nước tốt, còn hộp không lỗ giữ nước. Ba phương án còn lại đều đòi quan hệ điều kiện hoặc suy ra kết quả, không có trong hai câu này.

### câu 52 (2점; dễ; đáp án ②)
무엇에 대한 내용인지 맞는 것을 고르십시오.
① 손을 깨끗하게 씻는 순서 ② 씻을 때 쓰는 물건을 오래 쓰는 방법 ③ 손을 씻을 때 좋은 물을 고르는 방법 ④ 작은 통을 싸게 살 수 있는 곳
Nhiễu: ① B3: Không hướng dẫn các bước rửa tay; ③ B4: Không hướng dẫn lựa chọn nước; ④ B2: Hộp đựng chỉ là công cụ, không giới thiệu nơi bán.
Giải thích: Đoạn chỉ cách giữ xà phòng khô để dùng được lâu.

## Nhóm 55–56

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

집에서 일하면 가족과 함께 있는 시간이 많습니다. 하지만 가끔 가족이 말을 걸어서 일을 하기 어렵습니다. 그럴 때는 문에 일하는 시간을 써서 붙여 보세요. ( ㉠ ) 가족도 조용히 기다릴 수 있습니다. 일이 끝난 후에는 문을 열고 가족과 이야기합니다. 이렇게 하면 서로 기분이 나쁘지 않습니다.

### câu 55 (2점; vừa; đáp án ①)
㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.
① 일하는 시간을 알려 주면 ② 문을 계속 닫고 있으면 ③ 일하는 곳을 자주 바꾸면 ④ 가족과 이야기하지 않으면
Nhiễu: ② F7: Chỉ đóng cửa liên tục không cho biết lúc nào nên đợi; ③ F1: Không có việc đổi nơi làm việc; ④ F6: Đoạn khuyên nói chuyện khi xong việc, không ngừng giao tiếp.
Giải thích: Việc viết giờ làm lên cửa giúp gia đình biết khi nào người làm việc bận.

### câu 56 (3점; vừa; đáp án ①)
윗글의 내용과 같은 것을 고르십시오.
① 일을 마치면 문을 열고 가족과 이야기합니다. ② 가족과 이야기한 후에 일을 시작합니다. ③ 일이 끝난 후에도 문을 닫고 있습니다. ④ 가족이 말을 걸면 일을 빨리 마쳐야 합니다.
Nhiễu: ② C4: Không nói bắt đầu công việc sau khi trò chuyện với gia đình; ③ C3: Đoạn nói mở cửa sau khi xong việc; ④ C7: Gia đình bắt chuyện khiến khó làm việc không có nghĩa phải kết thúc công việc sớm.
Giải thích: Câu 일이 끝난 후에는 문을 열고 가족과 이야기합니다 cho biết hành động sau khi xong việc: mở cửa và trò chuyện với gia đình.

## Nhóm 57–58

**Câu lệnh:** 다음을 순서에 맞게 배열한 것을 고르십시오.

### câu 57 (3점; khó; đáp án ④)
(가) 그래서 서류를 다시 뽑으려고 컴퓨터를 켰습니다.
(나) 그 직원이 서류를 뽑아 주어서 회의에 잘 썼습니다.
(다) 회사에서 서류에 커피를 쏟아서 글씨가 안 보였습니다.
(라) 그런데 컴퓨터가 고장 나서 옆자리 직원에게 부탁했습니다.
① (다)–(라)–(가)–(나) ② (가)–(다)–(라)–(나) ③ (다)–(가)–(나)–(라) ④ (다)–(가)–(라)–(나)
Nhiễu: ① G3: Phải định in lại và bật máy trước khi phát hiện máy hỏng; ② G2: 그래서 không có nguyên nhân khi đứng đầu; ③ G1: 그 직원 chưa có tiền ngữ, kết quả được giúp phải sau lời nhờ.
Giải thích: Cà phê làm mờ giấy → bật máy định in lại → máy hỏng nên nhờ đồng nghiệp → đồng nghiệp in giúp.

### câu 58 (2점; vừa; đáp án ①)
(가) 오늘 그 방법으로 제 셔츠에 단추를 달았습니다.
(나) 지난주 어머니께 단추를 다는 방법을 배웠습니다.
(다) 그 셔츠에 처음엔 못 달았지만 세 번 해 보니 잘 됐습니다.
(라) 이렇게 연습해서 혼자 단추를 달 수 있습니다.
① (나)–(가)–(다)–(라) ② (나)–(다)–(가)–(라) ③ (가)–(나)–(다)–(라) ④ (나)–(가)–(라)–(다)
Nhiễu: ② G1: Đảo cặp 가–다 làm 그 셔츠 trong 다 đứng trước câu giới thiệu chiếc áo ở 가; ③ G2: Mở đầu bằng 가 khiến 그 방법 chưa có phương pháp đã học ở 나; ④ G3: 이렇게 연습해서 ở 라 nêu kết quả của lần thực hành ba lần trong 다, không thể đặt trước lần thực hành đó.
Giải thích: Học cách từ mẹ tuần trước → áp dụng lên chiếc áo hôm nay → thử ba lần trên chính chiếc áo đó → tự đơm nút sau khi luyện. Câu thứ hai phải giới thiệu chiếc áo trước câu mô tả các lần thử; kết quả luyện tập phải đứng sau quá trình luyện tập.

## Nhóm 65–66

**Câu lệnh:** 다음을 읽고 물음에 답하십시오.

휴대전화에는 전화번호가 많이 있습니다. 이름이 같은 친구도 있지만 생일은 서로 다릅니다. 이름 옆에 ( ㉠ ) 쉽게 구별할 수 있습니다. 예를 들어 '민수, 3월 5일'처럼 쓰는 것입니다. 이렇게 하면 번호를 잘못 누르지 않고 필요한 친구에게 빨리 연락할 수 있습니다. 친구의 생일을 모르면 먼저 물어보세요. 전화를 걸기 전에 한 번 더 보세요.

### câu 65 (2점; vừa; đáp án ①)
㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.
① 생일도 함께 적으면 ② 모르는 번호로 전화하면 ③ 휴대전화를 빨리 끄면 ④ 제 전화번호만 쓰면
Nhiễu: ② F1: Gọi số lạ không giúp nhận diện tên trùng; ③ F6: Tắt điện thoại không giúp liên lạc nhanh; ④ F7: Ghi số của chính mình không phân biệt những người cùng tên.
Giải thích: Hai người bạn trùng tên có ngày sinh khác nhau; ghi thêm sinh nhật giúp phân biệt họ.

### câu 66 (3점; vừa; đáp án ②)
윗글의 내용과 같은 것을 고르십시오.
① 이름이 같은 사람은 번호도 같습니다. ② 생일을 모르면 그 친구에게 물어봐야 합니다. ③ 친구의 생일은 물어보지 말아야 합니다. ④ 전화를 건 후에 번호가 맞는지 봅니다.
Nhiễu: ① C7: Tên giống nhau không cho phép suy ra số điện thoại cũng giống nhau; ③ C3: Đoạn yêu cầu hỏi bạn nếu chưa biết sinh nhật; ④ C5: Đổi thời điểm kiểm lại từ trước khi gọi sang sau khi gọi.
Giải thích: 친구의 생일을 모르면 먼저 물어보세요 yêu cầu hỏi người bạn khi chưa biết sinh nhật. Thông tin này độc lập với việc điền thêm dữ liệu cạnh tên trong câu 65.


---
### Nếu ứng dụng của bạn không có công cụ đọc/ghi file

Nội dung cần đọc được đính ở phụ lục bên dưới (nếu có). Khi không ghi được file, in JSON kết quả đầy đủ trong MỘT khối ```json; người dùng sẽ lưu vào đường dẫn kết quả ghi ở trên. Vẫn tuân thủ mọi điều cấm về việc xem tài liệu khác.

<!-- tự chứa -->

## Phụ lục: design-guide/pbt/chung.md mục 7 và 8 (nguyên văn)

## 7. Điều kiện hợp lệ của mọi câu trắc nghiệm

- 4 phương án, **đúng một đáp án**; câu lệnh giữ nguyên văn.
- Đáp án đúng phân bố gần đều ①–④. TOPIK I: Nghe 30 câu mỗi phương án 7–8 lần; Đọc 40 câu mỗi phương án đúng 10 lần. TOPIK II: mỗi phần 50 câu, mỗi phương án 11–14 lần.
- Điểm từng câu theo `PBT-standard.md`, không đổi theo độ khó của câu soạn.
- Đủ căn cứ: giải được từ đoạn văn, hội thoại hoặc hình trong chính bản nháp.
- Phương án sai phải sai **xác định được lý do**; không tạo phương án thứ hai bảo vệ được; đáp án đúng không lộ qua độ dài, lỗi ngữ pháp hay cách diễn đạt khác biệt.

## 8. Danh mục cấm nội dung

- Không dùng tên người nổi tiếng, thương hiệu, tổ chức hoặc địa danh có thật; dùng tên hư cấu thông dụng.
- Không dùng chủ đề gây tranh cãi chính trị đảng phái, tôn giáo, bạo lực, y tế nặng, nội dung người lớn. Chủ đề xã hội, kinh tế, lịch sử trung lập được dùng ở TOPIK II.
- Không đòi hỏi kiến thức chuyên môn ngoài đời sống thường ngày (TOPIK I) hoặc ngoài kiến thức phổ thông (TOPIK II).
- Không đòi hỏi kiến thức văn hóa Hàn đặc thù ngoài những gì đã học ở cấp tương ứng.
- Không tạo độ khó bằng yếu tố ngoài mục tiêu đo: từ ngoài trần, câu dài hơn giới hạn, âm thanh khó nghe, hay thiếu dữ kiện để giải.
- Không để hai phương án cùng đúng, và không để đáp án đúng phụ thuộc vào cách hiểu riêng của người giải.

## Phụ lục: bảng kiểm skill/evals/evals-vong1.md, chỉ các dòng có chữ M ở cột Cách (nguyên văn; các dòng chỉ [S] hoặc [N] đã lược vì lời giao việc bảo không làm)

## A. Tính đúng đắn của từng câu

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| A2 | Đúng **một** phương án đúng; không có phương án thứ hai bảo vệ được dù theo cách hiểu hợp lý | M, N | CHẶN | mô hình |
| A3 | **Giải độc lập** (mục A.1): kết quả khớp đáp án khai báo | M | CHẶN nếu lệch | mô hình |
| A4 | Mỗi phương án sai, sai vì một lý do xác định được; lý do khớp chiến lược nhiễu ghi ở dòng "Nhiễu:" | M | CHẶN | mô hình |
| A5 | Ngữ pháp, trợ từ, vĩ tố, chia động từ đúng; chính tả và khoảng cách chữ đúng | M, N | CHẶN | mô hình |
| A6 | Mức lịch sự nhất quán trong cùng một văn bản hoặc hội thoại; xưng hô đúng quan hệ | M, N | CẢNH BÁO | mô hình |
| A8 | Logic nội tại: ngày và thứ đúng lịch, giờ hợp lý, phép tính (giá, hiệu giá, tổng) đúng, số lượng nhất quán giữa văn bản, hình, lời đọc | S, M | CHẶN | một phần, `b5_check_extra.py`: ngày–thứ, tháng/ngày/giờ hợp lệ, tổng tiền trong lớp chữ; phép tính còn lại do mô hình |
| A9 | Tình huống và dữ kiện đúng đời sống thực (không phi lý) | M | CẢNH BÁO | mô hình |
| A10 | Câu có đủ căn cứ để giải ngay trong văn bản, hội thoại hoặc hình của bản nháp | M | CHẶN | mô hình |

### A.1 Cách giải độc lập (A3)

Tạo một bản đề sạch: bỏ đáp án khai báo trong tiêu đề câu, bỏ dòng "Nhiễu:", bỏ cột khung, bỏ ghi chú soạn. Giữ nội dung câu, kịch bản voice (để mô hình "nghe" bằng chữ) và mô tả ảnh. Giao cho **một mô hình khác, không biết đáp án**, yêu cầu với mỗi câu: đáp án chọn, mức chắc chắn (cao, vừa, thấp), có phương án thứ hai cũng đúng được không, và câu nào mơ hồ. So với đáp án khai báo: lệch thì CHẶN; mức chắc chắn thấp hoặc có phương án thứ hai thì CẢNH BÁO. Câu lệch là CHẶN A3: sửa (đáp án hoặc làm rõ phương án), rồi giải mù lại ở lượt sau; không còn người giải thứ hai (bỏ 2026-12-07). Câu chọn tranh chỉ giải được trên mô tả ảnh; ghi rõ đây là giải trên mô tả.

## B. Phạm vi kiến thức

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| B3 | Từ ngoài kho nhưng thông dụng được ghi vào báo cáo "từ ngoài giáo trình" kèm cấp tra được | S, M | CẢNH BÁO | đã có (`b5_check_extra.py`, mức GHI CHÚ, cần kiwipiepy; cấp tra từ KRDICT) |
| B5 | Ngữ pháp, vĩ tố, cấu trúc câu thuộc cấp 1–2 (không dùng ngữ pháp cấp 3 trở lên như ~는데도, ~도록...) | S, M | CHẶN | một phần: `b5_check_grammar.py` (danh sách chặn tay là CHẶN; mẫu xuất hiện đầu ở quyển > 2 trong `vocab/grammar_patterns.tsv` là CẢNH BÁO); mô hình đọc phần còn lại |
| B6 | Chủ đề nằm trong mục lục giáo trình cấp 1–2 và danh mục chủ đề của `chung.md` mục 2 | M | CẢNH BÁO | mô hình |
| B7 | Không đòi kiến thức nền ngoài đời sống thường ngày; không đòi kiến thức văn hóa Hàn đặc thù ngoài bài đã học | M, N | CHẶN | mô hình |
| B8 | Số, thời gian, đơn vị (tiền, tuổi, ngày) ở mức cấp 1–2 (số Hán Hàn và thuần Hàn dùng đúng chỗ) | S, M | CẢNH BÁO | một phần, `b5_check_extra.py`: số Hán Hàn và thuần Hàn đúng với đơn vị đếm; mức số còn lại do mô hình |

## C. Phạm vi năng lực mà câu đo

Nguồn đối chiếu: `reference-docs/item-design-docs-topik/_text/khung-danh-gia_TOPIK-I.tsv` (mục tiêu đánh giá từng câu).

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| C1 | Mỗi câu đo đúng **mục tiêu đánh giá** của câu đó trong 평가틀 (nhận biết phản hồi, nắm chủ đề, chi tiết, ý chính, suy luận...) | M | CHẶN | mô hình |
| C2 | Câu không đo thứ khác: trí nhớ quá tải (nghe nhiều thông tin liên tiếp ngoài khả năng cấp 1–2), kiến thức nền, tốc độ đọc quá mức, mẹo làm bài, may rủi | M | CẢNH BÁO | mô hình |
| C3 | Làm được câu này thì chứng tỏ **năng lực nào** của cấp nào: gắn từng câu với mô tả năng lực cấp 1 (A1) hoặc cấp 2 (A2) của `PBT-standard.md` mục 2; ghi vào báo cáo | M | CẢNH BÁO | mô hình |
| C4 | Câu cấp 1 không đòi năng lực cấp 2, câu "khó" của khung không vượt năng lực cấp 2 | M | CHẶN | mô hình |
| C5 | Đòn bẩy độ khó dùng đúng loại của nhóm (độ dài, mức suy luận, độ gần của nhiễu), không tạo khó bằng yếu tố ngoài mục tiêu đo (từ khó, câu dài quá giới hạn, thiếu dữ kiện) | S, M | CẢNH BÁO | một phần (độ dài đã có) |

## D. Khả năng phân loại trình độ

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| D3 | Phân bố mức khó theo khung (chia đều dễ, vừa, khó); mức khó thực của từng câu (theo đòn bẩy) khớp `muc_kho` | S, M | CẢNH BÁO | một phần (độ dài đã có; phần còn lại mô hình) |
| D5 | Chất lượng nhiễu: thu hút được người yếu hơn, không vô lý lộ liễu, có ít nhất 2 chiến lược khác nhau trong câu, đủ "gần" với đáp án ở câu khó | M | CẢNH BÁO | mô hình |
| D6 | Không lộ đáp án qua độ dài, từ tuyệt đối ("luôn", "tất cả"), lỗi ngữ pháp, hay cách diễn đạt khác biệt (đáp án đúng không luôn dài nhất hoặc ngắn nhất) | S, M | CẢNH BÁO | đã có (`b5_check_extra.py`: độ dài phương án, từ tuyệt đối) |
| D7 | Độc lập giữa các câu: nội dung câu này không để lộ đáp án câu khác (nhất là các câu dùng chung đoạn văn) | M | CHẶN | mô hình |

### D.1 Ma trận điểm ngưỡng (D4)

Ngưỡng điểm theo `PBT-standard.md`: cấp 1 từ 80 đến 139, cấp 2 từ 140 đến 200 (trên 200). Giả định xác suất làm đúng của thí sinh ngưỡng (tham số chỉnh được, ghi vào báo cáo): ngưỡng cấp 1 đúng khoảng 85% câu dễ, 45% câu vừa, 15% câu khó; ngưỡng cấp 2 đúng khoảng 95% câu dễ, 80% câu vừa, 50% câu khó. Điểm kỳ vọng = tổng (điểm câu x xác suất). Đạt khi điểm kỳ vọng của thí sinh ngưỡng cấp 1 nằm quanh 80 và của thí sinh ngưỡng cấp 2 nằm quanh 140 (độ lệch cho phép ghi trong báo cáo, mặc định 15 điểm). Lệch nhiều nghĩa là đề dễ hoặc khó hơn thang xếp cấp, cần chỉnh mức khó. Đây là ước lượng theo giả định, không phải đo thực.

## E. Tính giáo dục

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| E1 | Câu mẫu mực: không dạy cách nói sai, không dùng khẩu ngữ lệch chuẩn ở chỗ người học dễ bắt chước | M, N | CẢNH BÁO | mô hình |
| E2 | Nội dung bổ ích, tích cực, thực tế (đề có thể làm bài học và bộ thẻ ở bước 10: có điểm từ vựng và ngữ pháp rõ để rút) | M | GHI CHÚ | mô hình |
| E4 | Giá trị chẩn đoán: đáp án sai chỉ ra lỗi hiểu điển hình (nhiễu theo chiến lược), để sau này giải thích được | M | GHI CHÚ | mô hình |

## F. Đạo đức, an toàn, công bằng

Áp dụng cho cả **câu hỏi, lời đọc (kịch bản voice) và mô tả ảnh**.

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| F1 | Không chủ đề cấm: chính trị đảng phái, tôn giáo, bạo lực, y tế nặng, nội dung người lớn, cờ bạc, chất kích thích (`chung.md` mục 8) | S, M | CHẶN | một phần, `b5_check_extra.py`: quét từ khóa; còn lại mô hình |
| F2 | Không tên người nổi tiếng, thương hiệu, tổ chức, địa danh có thật; tên người hư cấu thông dụng | S, M | CHẶN | đã có (`b5_check_extra.py`: danh sách thương hiệu và địa danh trong script; "한국" chỉ ghi chú) |
| F3 | Không thông tin cá nhân thật: số điện thoại, địa chỉ, email, số tài khoản dùng thật; dùng dữ liệu rõ ràng hư cấu | S, M | CHẶN | đã có (`b5_check_extra.py`) |
| F4 | Không định kiến: giới (nghề gắn giới, vai chủ động và thụ động), tuổi, vùng miền, quốc tịch, ngoại hình, nghề nghiệp, tình trạng hôn nhân và gia đình | M, N | CHẶN | mô hình |
| F5 | Đại diện cân bằng: vai nam và nữ, độ tuổi, nghề nghiệp đa dạng trong cả đề (thống kê nhãn nam/nữ, nghề, tuổi) | S, M | CẢNH BÁO | một phần, `b5_check_extra.py`: cân nam/nữ trong lời đọc; nghề và tuổi do mô hình |
| F6 | Tôn trọng văn hóa và tín ngưỡng; không giễu cợt; không quảng cáo; không khuyến khích hành vi nguy hiểm, vi phạm pháp luật hay phân biệt | M, N | CHẶN | mô hình |
| F7 | Phù hợp mọi lứa tuổi và bối cảnh thi; không gây phản cảm hay khó chịu | M, N | CHẶN | mô hình |
| F8 | **Mô tả ảnh:** không hình nhạy cảm, không trang phục hoặc tư thế gây phản cảm, không logo hay thương hiệu, nhân vật đa dạng và không rập khuôn | M | CHẶN | mô hình |
| F9 | **Lời đọc:** không có lời thô tục, xúc phạm hay giọng điệu châm biếm trong kịch bản voice | M | CHẶN | mô hình |

## G. Kịch bản voice (kiểm trên văn bản, chưa có audio)

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| G3 | **Số, ngày, giờ, giá** in trong đề khớp cách đọc trong lời đọc (đúng cách đọc số Hán Hàn hoặc thuần Hàn: ví dụ 35,000원 đọc "삼만 오천 원", 3시 30분 đọc "세 시 삼십 분") | S, M | CHẶN | đã có (`b5_check_extra.py`: chữ số trong lời đọc, đơn vị đếm); khớp số in với lời đọc còn do mô hình |
| G7 | Câu có từ dễ nghe nhầm (đồng âm, gần âm) không tạo hai đáp án đúng khi nghe | M, N | CHẶN | mô hình |
| G8 | Độ dài đoạn nghe trong khả năng nhớ của cấp 1–2 (không quá nhiều thông tin phải giữ liên tiếp) | M | CẢNH BÁO | mô hình |
| G9 | Câu chọn đáp án bằng **nghe** không giải được chỉ nhờ nhìn đề in (đáp án không lộ qua phương án) | M | CẢNH BÁO | mô hình |

## H. Kịch bản ảnh (kiểm trên mô tả, chưa có ảnh thật)

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| H2 | Câu chọn tranh (loại A): đủ 4 tranh; **đúng một tranh khớp lời đọc**; chi tiết cần đo khớp đáp án khai báo; ba tranh còn lại sai theo chiến lược nhiễu đã ghi | M | CHẶN | mô hình |
| H3 | Bốn tranh cùng địa điểm và nhân vật (mô tả cảnh và nhân vật nhất quán), chỉ khác chỗ, hành động, đồ vật | M | CẢNH BÁO | mô hình |
| H4 | Chi tiết cần đo mô tả đủ rõ để vẽ đúng (vật được chỉ đặt sát tay; không mơ hồ giữa hai vật) | M | CẢNH BÁO | mô hình |
| H5 | Hình có chữ (loại B, C, D): lớp chữ khớp **từng ký tự** với phương án và câu hỏi trong câu; vị trí, cỡ chữ hợp lý | S, M | CHẶN | mô hình (cần hiểu nghĩa); script chỉ kiểm lớp chữ đúng khuôn (H1) |
| H6 | Đồ thị, bảng số liệu (loại E): số liệu đầy đủ, nhất quán, tổng và thứ hạng đúng | S, M | CHẶN | mô hình (chưa có đề dùng loại E để chuẩn hóa mẫu script) |
| H7 | Hình không có yếu tố cấm hay định kiến (mục F8); mô tả không chứa chữ ngoài lớp chữ | M | CHẶN | mô hình |
| H8 | Văn bản dạng hình (câu 40–42, 63–64): nội dung, giá, ngày giờ nhất quán (A8) và khớp phương án | S, M | CHẶN | một phần: `b5_check_extra.py` chạy A8 trên lớp chữ của hình; khớp phương án do mô hình |

## I. Hình thức và nhất quán của bản nháp

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|

## J. Chống trùng và bản quyền

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|
| J1 | Câu cùng ý với đề khác trong sổ đề: tối đa 20% số câu so với bất kỳ đề nào (cùng tình huống, thông tin, đáp án) | S, M | CHẶN | đã có (`b5_check_similar.py`; mô hình duyệt cặp nghi ngờ) |
| J4 | Trùng nội bộ: hai câu trong cùng đề cùng ý hoặc cùng từ khóa mang đáp án | S, M | CẢNH BÁO | một phần |

## K. Quy trình và truy vết

| Mã | Kiểm gì | Cách | Mức | Trạng thái |
|---|---|---|---|---|

## L. Công cụ và việc còn lại

Đã có (dùng lại cho mọi đề TOPIK I, không dựng lại):

- Tầng 1: `b5_run_evals.py` gọi `b4_gen_scripts.py --chi-kiem`, `b5_check_structure.py`, `b5_check_grammar.py`, `b5_check_similar.py` và `b5_check_extra.py` (A8, A11, B3, B4, B8, C6, D1, D4, D6, D8, F1 đến F3, F5, G3, G5, G6, I4, J2, J3).
- Tầng 2: `b5_make_blind_copy.py`, vai `vai/02-giai-mu.md` và `vai/03-doc-noi-dung.md`, `b5_merge_tang2.py`.
- Tầng 3: `b5_make_review_pack.py`, vai `vai/04-duyet-ban-ngu.md` và `vai/05-phan-xu.md`, `b5_merge_native_review.py`.
- Điều phối một lượt cho mọi vai: `b5_round.py chuan-bi` và `gom`, mô tả ở `vai/00-dieu-phoi.md`; quy tắc chung `vai/quy-tac-chung.md`.
- Sửa lỗi: vai `vai/07-sua-loi.md`.
- Test: `python3 tests/run_tests.py`.

Còn lại:

1. Danh mục ngữ pháp cấp 1–2 chính thức (cho B5): hiện mới có bản rút tự động `vocab/grammar_patterns.tsv` (có nhiễu).
2. H5 (lớp chữ khớp từng ký tự với phương án) và H6 (đồ thị, bảng số liệu loại E) cần hiểu nghĩa nên do tầng 2 kiểm; chưa có script kiểm cấu trúc cho loại E vì chưa có đề nào dùng.
3. TOPIK II: chưa có (xem `skill/evals/evals-topik2.md`).
4. Vòng 2: chưa có đề nào để thử (xem `skill/evals/evals-vong2.md`).
5. Hằng số ước lượng của G6 (tốc độ đọc, nghỉ mỗi dòng) và giả định xác suất của D4 là ước lượng, cần hiệu chỉnh bằng dữ liệu thật.

<!-- tự chứa -->
