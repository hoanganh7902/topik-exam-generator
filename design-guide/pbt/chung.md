# Design-guide TOPIK PBT: quy tắc chung (TOPIK I và TOPIK II)

Cấu trúc đề (số câu, điểm, thời gian) xem `standard/pbt/PBT-standard.md`. Câu lệnh theo hướng dẫn câu lệnh NIIED hiện hành. Quy tắc riêng từng nhóm câu: TOPIK I ở `topik1-nghe.md`, `topik1-doc.md`; TOPIK II ở `topik2-nghe.md`, `topik2-doc.md`, `topik2-viet.md`.

## 1. Cố định và linh hoạt

Mỗi đề soạn ra phải **đúng cấu trúc chuẩn** và mỗi đề phải **khác các đề khác**. Vì vậy chỉ cố định những thứ sau, mọi thứ còn lại linh hoạt:

**Cố định (không được đổi):**
- Cấu trúc đề theo `PBT-standard.md`: số câu, thứ tự các nhóm câu, điểm từng câu.
- **Câu lệnh chuẩn** của từng nhóm câu, giữ nguyên văn.
- Mục tiêu đo và dạng câu của từng câu (dòng "Đo (cố định)" ở các file Nghe, Đọc, Viết), kể cả loại văn bản hoặc loại nguồn của từng câu.
- Với TOPIK I và TOPIK II Nghe, Đọc: 4 phương án ①②③④, đúng một đáp án. Với TOPIK II Viết: độ dài, điểm, barem (xem `PBT-standard.md`, mục 5).
- Các điều kiện hợp lệ ở mục 7 và danh mục cấm ở mục 8.

**Linh hoạt (phải đa dạng hóa, chọn ngẫu nhiên cho mỗi đề):** chủ đề và bối cảnh, từ vựng cụ thể, nhân vật, kiểu phương án nhiễu, loại chỗ trống, hình thức câu trả lời, vị trí đáp án đúng, độ khó trong giới hạn từng dạng câu, độ dài trong giới hạn; ở phần Viết là chủ đề, loại tài liệu và dạng câu hỏi gợi ý. **Không gán các thứ này theo số câu.** Ví dụ không được quy định "câu 28 luôn đảo chủ thể" hay "câu 29 luôn là lý do của nhân vật khác".

## 2. Chủ đề và bối cảnh

- Mỗi nhóm câu rút **ngẫu nhiên** chủ đề riêng từ mục lục giáo trình; hai nhóm trong cùng một đề không dùng cùng chủ đề (trừ hai câu dùng chung một đoạn). TOPIK I rút chủ đề cấp 1–2; TOPIK II rút chủ đề cấp 3–6 và các lĩnh vực xã hội, khoa học, kinh tế, giáo dục, văn hóa, lịch sử, sức khỏe, tâm lý, môi trường.
- Cấp 1: 소개, 학교, 일상생활, 날짜와 요일, 하루 일과, 주말, 물건 사기 (1), 음식, 집, 가족, 날씨, 전화 (1), 생일, 취미, 교통 (1).
- Cấp 2: 만남, 약속, 물건 사기 (2), 병원, 편지, 교통 (2), 전화 (2), 영화, 휴일, 외모, 여행, 공공장소, 도시, 계획, 한국 생활.
- Cấp 3: 학교생활, 대인 관계, 건강, 쇼핑, 요리, 은행, 성격, 실수, 이사, 여행, 고민, 인터넷, 희망, 영화와 드라마, 예절과 규칙.
- Cấp 4: 유행, 집안일, 감정, 생활 정보, 취직, 고장, 명절, 여가 생활, 직장, 절약, 결혼, 사건과 사고, 교육제도, 생활과 환경, 옛날이야기.
- Cấp 5: 만남과 교류, 서울, 현대인의 건강, 사회와 봉사, 뉴스와 신문, 역사 속의 인물, 속담과 관용표현, 광고, 생활의 변화와 주거, 대중문화, 관광과 안내, 산업과 경제, 한국인의 사고방식, 한국인의 일생, 한국 유학.
- Cấp 6: 가족제도, 과학과 미래, 한국어와 사회, 한국문학, 한국의 문화유산, 국제사회, 현대사회와 스포츠, 정치제도, 생활과 경제, 한국의 역사, 현대의 의학, 인간과 자연, 정보와 통신, 현대사회의 문제, 취업과 직장 생활.
- Bối cảnh Nghe rút từ các nơi và tình huống đời sống: cửa hàng, nhà, trường, bệnh viện, nhà hàng, điện thoại, đường phố, công ty, ngân hàng, bưu điện, thông báo cộng đồng...
- Chủ đề và bối cảnh được phép lặp lại giữa các đề; không có ràng buộc trùng ở cấp chủ đề. Chống trùng nằm ở cấp câu hỏi và đáp án (mục 5, quy tắc 7).

## 3. Từ vựng

- **Trần từ vựng của câu là cấp đích của câu** (kho cộng dồn trong `vocab/vocab_final.tsv`). **TOPIK I: trần cấp 2** (kho cấp 1–2). **TOPIK II: trần cấp 6** (kho cấp 1–6); các nhóm đầu của mỗi phần (Nghe 1–20, Đọc 1–18) chủ yếu dùng từ cấp thấp, các nhóm sau dùng nhiều từ cấp 5–6 (giới hạn từng nhóm ở file Nghe và Đọc).
- Đo trên đề thật TOPIK II: 65% từ nội dung cấp 1–2, 23% cấp 3–4, 8% cấp 5–6, 5% ngoài kho.
- Từ rút theo chủ đề đã chọn (từ của các bài học cùng chủ đề), không dùng một bộ từ cố định cho mọi đề. Từ khóa mang đáp án không lặp lại ở quá 2 câu trong cùng một đề.
- Từ ngoài trần hoặc ngoài kho chỉ được dùng trong giới hạn "từ ngoài trần/ngoài kho tối đa" của nhóm; đó phải là từ thông dụng, không nằm ở chỗ trống hay phương án đáp án, và phải ghi vào báo cáo "từ ngoài giáo trình".
- Tên riêng hư cấu thông dụng (민수, 수미, 마이클, 김준호), số và tín hiệu âm thanh (딩동댕) không tính vào trần.

## 4. Phương án nhiễu: thư viện chiến lược

Mỗi họ dạng câu có một thư viện chiến lược. Với mỗi câu trắc nghiệm, soạn đáp án đúng trước, rồi **rút ngẫu nhiên** chiến lược cho từng phương án nhiễu từ họ tương ứng. Bản nháp ghi chiến lược đã dùng cho từng nhiễu để kiểm tra, nhưng việc gán là ngẫu nhiên, không theo số câu. Câu có hai họ (ví dụ D+C) áp dụng họ tương ứng cho từng câu hỏi trong nhóm.

**Họ A: Phản hồi hội thoại, câu nói tiếp theo** (áp dụng: TOPIK I Nghe 1–6; TOPIK II Nghe 4–8)

- A1: Lặp từ khóa của câu trước nhưng đổi vị ngữ cho sai nghĩa (hỏi "사람이 많아요?" → "아니요, 사람이 좋아요").
- A2: Sai loại thông tin (hỏi thời gian, đáp bằng nơi chốn hoặc người).
- A3: Sai chiều khẳng định/phủ định ("네," đi với nội dung phủ định).
- A4: Sai chức năng giao tiếp (đáp lời an ủi bằng lời cảm ơn; đáp lời đề nghị bằng lời chào).
- A5: Sai thì hoặc ngôi (hỏi quá khứ, đáp hiện tại).
- A6: Đúng ngữ pháp nhưng không liên quan tình huống.
- A7: Lặp lại một ý đã nói trong hội thoại thay vì nối tiếp (chỉ dùng cho TOPIK II).

**Họ B: Địa điểm, chủ đề, phạm trù, tình huống, vai** (áp dụng: TOPIK I Nghe 7–14, 27; Đọc 31–33, 52; TOPIK II Nghe 23, 29, 33, 35, 43; Đọc 5–8)

- B1: Cùng nhóm nghĩa nhưng không khớp từ khóa (đáp án là bưu điện, nhiễu là hiệu thuốc, hiệu sách, chợ).
- B2: Lấy một từ phụ trong nội dung làm phương án.
- B3: Phạm trù quá rộng hoặc quá hẹp so với nội dung.
- B4: Phạm trù của chi tiết khác trong nội dung (nói về tên nhưng chọn "gia đình").
- B5: Gần âm hoặc gần nghĩa dễ nhầm (chỉ dùng cho Nghe).
- B6: Vai hoặc hành động của nhân vật khác trong nội dung (chỉ dùng cho câu hỏi về tình huống, vai (TOPIK II)).

**Họ C: Nội dung khớp, chi tiết** (áp dụng: TOPIK I Nghe 17–21, 26, 28, 30; Đọc 43–45, 50, 54, 56, 60, 62, 64, 66, 68, 70; TOPIK II mọi câu "chọn nội dung khớp" (Nghe 13–16, 22, 24, 26, 28, 30, 34, 36, 38, 40, 42, 44, 45, 47, 49; Đọc 9–12, 22, 24, 32–34, 43, 47, 50))

- C1: Đảo chủ thể (nam ↔ nữ; người này ↔ người kia).
- C2: Chi tiết có thật nhưng gán sai nhân vật hoặc sự kiện.
- C3: Trái với nội dung (phủ định hoặc ngược lại).
- C4: Thông tin không được nhắc tới.
- C5: Đổi số liệu, thời gian, địa điểm hoặc đối tượng.
- C6: Khái quát quá mức hoặc tuyệt đối hóa ("luôn", "tất cả").
- C7: Suy diễn sai từ một chi tiết.
- C8: Đảo quan hệ nguyên nhân – kết quả hoặc thứ tự (chỉ dùng cho TOPIK II).

**Họ D: Ý chính, chủ đề** (áp dụng: TOPIK I Nghe 22–24; Đọc 46–48; TOPIK II Nghe 17–21, 25, 31, 37, 41; Đọc 20, 35–38, 45)

- D1: Chi tiết đúng nhưng không phải ý chính.
- D2: Ý của nhân vật hoặc người nói khác.
- D3: Trái với quan điểm của người nói hoặc người viết.
- D4: Quá hẹp hoặc quá rộng so với ý chính.
- D5: Dùng từ khóa của nội dung nhưng suy ra ý sai.
- D6: Ý chính của đoạn trước hoặc của một ví dụ minh họa (chỉ dùng cho TOPIK II).

**Họ E: Mục đích, lý do, ý đồ** (áp dụng: TOPIK I Nghe 25, 29; Đọc 63; TOPIK II Nghe 27, 35; Đọc 48)

- E1: Mục đích hoặc lý do cùng chủ đề nhưng khác nội dung.
- E2: Mục đích hoặc lý do của nhân vật khác.
- E3: Hệ quả hoặc kết quả thay vì mục đích, lý do.
- E4: Mục đích gần nghĩa nhưng khác loại văn bản (알려 주려고 / 안내하려고 / 확인하려고).
- E5: Ý có trong nội dung nhưng chỉ là chi tiết phụ.

**Họ F: Điền chỗ trống** (áp dụng: TOPIK I Đọc 34–39 và câu đầu của các nhóm 49–56, 61–62, 65–70; TOPIK II Đọc 1–2, 16–19, 21, 28–31, 44, 49)

- F1: Cùng từ loại, đúng ngữ pháp, sai nghĩa theo văn cảnh (듭니다 / 납니다 / 옵니다 / 잡니다).
- F2: Đúng nghĩa nhưng sai hình thức (trợ từ, vĩ tố hoặc dạng chia sai chức năng).
- F3: Sai quan hệ logic với câu trước và sau (liên từ hoặc vĩ tố nối ngược nghĩa).
- F4: Gần nghĩa nhưng khác phạm vi hoặc sắc thái.
- F5: Từ có trong đoạn nhưng không hợp vị trí.
- F6: Đối nghĩa.
- F7: Đúng một vế nhưng mâu thuẫn với phần còn lại của câu hoặc của đoạn (chỉ dùng cho chỗ trống là cụm hoặc mệnh đề).

**Họ G: Sắp xếp câu** (áp dụng: TOPIK I Đọc 57–58; TOPIK II Đọc 13–15)

- G1: Đảo một cặp câu liền kề.
- G2: Đặt câu có liên từ hoặc đại từ chỉ định ở đầu.
- G3: Đảo quan hệ nguyên nhân – kết quả.
- G4: Đảo mạch thời gian.

**Họ H: Chèn câu** (áp dụng: TOPIK I Đọc 59; TOPIK II Đọc 39–41)

- H1: Vị trí đứng trước câu có liên từ hoặc đại từ đối chiếu.
- H2: Vị trí cắt giữa cặp nguyên nhân – kết quả.
- H3: Vị trí chấp nhận được về nghĩa chung nhưng đứt tiền ngữ của đại từ.

**Họ I: Chọn nội dung KHÔNG khớp** (áp dụng: TOPIK I Đọc 40–42 (ba phương án khớp, một phương án sai))

- I1: Phương án sai đổi giờ hoặc ngày.
- I2: Phương án sai đổi địa điểm.
- I3: Phương án sai đổi giá hoặc số lượng.
- I4: Phương án sai đổi đối tượng hoặc điều kiện.
- I5: Phương án sai nêu mục không có trong văn bản.

**Họ J: Chọn tranh, đồ thị** (áp dụng: TOPIK I Nghe 15–16; TOPIK II Nghe 1–3)

- J1: Tranh sai hành động.
- J2: Tranh sai địa điểm hoặc bối cảnh.
- J3: Tranh sai đối tượng hoặc số người.
- J4: Tranh sai đồ vật.
- J5: Đồ thị hoặc bảng sai số liệu, thứ hạng hoặc xu hướng (chỉ dùng cho đồ thị).

**Họ K: Thái độ, tâm trạng, cách nói** (áp dụng: TOPIK II Nghe 32, 46, 48, 50; Đọc 23, 42, 46)

- K1: Thái độ hoặc tâm trạng trái ngược.
- K2: Cảm xúc đúng hướng nhưng sai mức độ (quá mạnh hoặc quá nhẹ).
- K3: Thái độ của nhân vật hoặc người nói khác.
- K4: Cảm xúc chung chung hợp với tình huống nhưng không khớp ngữ cảnh cụ thể.
- K5: Cách nói sai (chỉ trích ↔ giải thích ↔ so sánh ↔ đề xuất) (dùng cho câu hỏi về cách nói).

**Họ L: Tiêu đề bài báo** (áp dụng: TOPIK II Đọc 25–27)

- L1: Chỉ nêu một phần nội dung của tiêu đề.
- L2: Suy diễn vượt quá tiêu đề.
- L3: Hiểu sai từ then chốt hoặc nghĩa bóng của tiêu đề.
- L4: Đảo quan hệ hoặc chiều biến đổi (tăng ↔ giảm, nguyên nhân ↔ kết quả).

**Họ M: Từ hoặc cấu trúc gần nghĩa** (áp dụng: TOPIK II Đọc 3–4)

- M1: Gần nghĩa nhưng khác sắc thái hoặc mức độ.
- M2: Nghĩa khác của một từ đa nghĩa.
- M3: Phản nghĩa hoặc nghĩa đối lập một phần.
- M4: Cùng từ gốc nhưng khác nghĩa ngữ pháp.

**Họ N: Hành động tiếp theo, nội dung trước hoặc sau** (áp dụng: TOPIK II Nghe 9–12, 39)

- N1: Hành động đã làm xong hoặc đã được nhắc ở trước.
- N2: Hành động của người khác.
- N3: Hành động đã bị từ chối hoặc thay đổi trong hội thoại.
- N4: Hành động không liên quan đến kết luận cuối.
- N5: Nội dung đã được nói trong chính đoạn hội thoại thay vì nội dung trước hoặc sau.

## 5. Quy tắc đa dạng (kiểm được bằng script)

Các ngưỡng dưới đây là **tham số mặc định**, chỉnh được khi cần:

1. Mỗi câu có 3 nhiễu dùng **ít nhất 2 chiến lược khác nhau**.
2. Trong một đề, mỗi chiến lược chiếm tối đa 35% số nhiễu của họ (khi họ có từ 9 nhiễu trở lên). Hai câu liền kề cùng họ không dùng cùng tổ hợp chiến lược.
3. **Vị trí đáp án đúng** ngẫu nhiên, đạt phân bố ở mục 7; không gắn một kiểu nhiễu với một vị trí.
4. Độ dài và khung ngữ pháp của đáp án đúng không khác hệ thống với nhiễu; đáp án đúng không luôn là phương án dài nhất hoặc ngắn nhất.
5. **Loại chỗ trống** (liên từ, vĩ tố, cụm) chọn ngẫu nhiên; trong các nhóm điền chỗ trống của một phần Đọc có ít nhất 2 loại khác nhau và mỗi loại không quá 40% số chỗ trống. **Ngoại lệ TOPIK I từ PBT-T1-0088 (2026-12-23):** 8 chỗ ㉠ của phần Đọc theo cơ cấu đề thật 8 kỳ (cụm 4–7, vĩ tố 0–4, liên từ 0–1), xem `topik1-doc-doan.md`.
6. **Chủ đề và bối cảnh** không trùng giữa các nhóm trong đề (mục 2); được phép lặp với các đề khác. Nghe TOPIK I dùng ít nhất 6 bối cảnh khác nhau; Nghe TOPIK II dùng ít nhất 8 chủ đề khác nhau.
7. **Độ giống giữa hai đề:** tỉ lệ câu cùng ý với một câu của đề khác (cùng tình huống, cùng thông tin cần nghe hoặc đọc và cùng đáp án đúng, dù diễn đạt khác) không quá 20% so với bất kỳ đề nào trong sổ đề. Lặp chủ đề hoặc bối cảnh không tính là giống; nội dung câu hỏi và đáp án phải khác. **Ngoại lệ TOPIK I Nghe câu 1–14 và Đọc câu 31–39 (từ PBT-T1-0088, người dùng duyệt 2026-12-18):** đề thật lặp đáp án qua các kỳ (은행, 서점, 고향, 나라, 아주...), nên được dùng lại đáp án (Nghe 5–14 và Đọc 31–33 lấy từ danh sách `topik1-nghe-dap-an.md`); chỉ tính trùng khi lời thoại hoặc đoạn văn gần như y hệt.
8. **Độ khó (Nghe T1, đính chính 2026-12-24):** không chia đều 1/3 rồi xáo toàn bài. Câu 1–4 giữ cơ bản (nhãn dễ); 5–14 chỉ dễ/vừa; từ 15 nhãn dễ/vừa/khó chỉ so tương đối trong cùng nhóm dạng. Xáo trong nhóm, không ép đủ 10 câu khó toàn phần Nghe. Đây là chính sách soạn để giữ khuôn đề thật, không phải tỷ lệ độ khó thống kê do NIIED công bố. Dạng câu, từ vựng, ngữ pháp và độ dài theo guide luôn ưu tiên hơn nhãn. TOPIK II Nghe/Đọc: câu thật 1–12 dễ/vừa, 13–36 dễ/vừa/khó, 37–50 vừa/khó; chỉ xáo trong nhóm dạng (xem `topik2-phan-bo-do-kho.md`). Đọc T1 giữ quy tắc hiện hành.
9. **TOPIK II Viết:** chủ đề câu 52, tài liệu câu 53 và chủ đề câu 54 chọn ngẫu nhiên; hai đề liên tiếp không dùng cùng loại tài liệu câu 53 và cùng dạng ba câu hỏi gợi ý của câu 54.

## 6. Độ khó

- **TOPIK I:** không dùng điểm của câu làm bậc độ khó (kiểm trên 12 nhóm có điểm khác nhau: câu điểm cao không nhất quán dài hơn hay khó từ hơn câu điểm thấp).
- **TOPIK II:** mọi câu Nghe và Đọc cùng 2 điểm nên điểm không phân biệt độ khó.
- Bậc dễ, vừa, khó của một câu đặt bằng các đòn bẩy; mỗi nhóm câu ghi đòn bẩy riêng ở file Nghe, Đọc, Viết:

1. **Độ dài nội dung** trong giới hạn của nhóm (khoảng chia ngắn, vừa, dài). Nhóm có giới hạn quá hẹp (chênh dưới 10 chữ) không dùng đòn bẩy này.
2. **Mức suy luận:** chi tiết nói trực tiếp dễ hơn chi tiết phải diễn đạt lại hoặc suy ra.
3. **Độ gần của phương án nhiễu:** nhiễu khác rõ nội dung là dễ; nhiễu cùng từ khóa với đáp án, chỉ khác chủ thể hoặc điều kiện là khó.
4. **Số lượt thoại và số thông tin phải giữ** (Nghe).
5. **Cấp từ vựng và mức trừu tượng của chủ đề** (TOPIK II): tỉ lệ từ cấp 5–6 và từ chuyên môn càng cao càng khó.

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
