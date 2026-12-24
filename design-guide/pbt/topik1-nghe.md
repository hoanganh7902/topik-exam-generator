# Design-guide TOPIK I PBT: Nghe (câu 1–30)

Cấu trúc đề (số câu, điểm, thời gian) xem `standard/pbt/PBT-standard.md`. Câu lệnh theo hướng dẫn câu lệnh NIIED hiện hành.

Lời thoại viết dạng `여자 :` / `남자 :` (hoặc `가 :` / `나 :` ở <보기>); lượt trả lời cần chọn để trống bằng `____`. Độ dài tính bằng số chữ Hàn của lời thoại. Quy tắc chung ở `chung.md`.

**Khuôn đề thật (áp từ PBT-T1-0088, người dùng duyệt 2026-12-18):** câu 1–14 cố định dạng theo đề thật; đáp án câu 5–14 lấy từ `topik1-nghe-dap-an.md`. Độ dài lời thoại câu 17–29 (từng đoạn và tổng) theo bảng 8 kỳ thật ở `topik1-nghe-loi-thoai.md` (từ 2026-12-24). Script `skill/scripts/b5_check_nghe_t1.py` (mục D10) kiểm và CHẶN khi lệch. Đề trước PBT-T1-0088 giữ quy tắc cũ.

### Câu 1–4: Chọn câu trả lời đúng

- **Câu lệnh chuẩn (giữ nguyên):** 다음을 듣고 <보기>와 같이 물음에 맞는 대답을 고르십시오.
- **Đo (cố định):** Nhận biết phản hồi phù hợp với câu hỏi; dạng câu: Chọn câu trả lời đúng.
- **Điểm (cố định):** 4, 4, 3, 3.
- **Bắt buộc của dạng câu:** Có <보기> mẫu trước nhóm. Hội thoại **2 lượt**: người thứ nhất hỏi, lượt trả lời để trống; 4 phương án là câu trả lời. **Câu 1–2: câu hỏi CÓ/KHÔNG** với danh từ và vị ngữ cấp 1 (사람이 많아요? / 영화를 봐요? / 오늘 학교에 가요?); 4 phương án mở bằng "네," (2 câu) và "아니요," (2 câu) và **lặp lại danh từ của câu hỏi**, chỉ khác vị ngữ hoặc trợ từ (네, 사람이 많아요 / 네, 사람이에요 / 아니요, 사람이 좋아요 / 아니요, 사람이 있어요). **Câu 3–4: câu hỏi bằng MỘT từ nghi vấn cơ bản** (언제, 어디, 몇 시, 어떻게, 어때요, 무슨, 누구, 뭐); câu hỏi có động từ hành động thì đáp án đúng thường lặp lại động từ đó (몇 시에 만나요? → 두 시에 만나요); 3 nhiễu trả lời sai loại thông tin (nơi thay cho giờ, người thay cho cách). Không dùng ở câu 1–4: so sánh nhất (제일, 가장), định ngữ (-는/-ㄴ + danh từ), -아도 되다, -ㄹ까요, 동안, số + 쯤, câu hỏi hai mệnh đề. Căn cứ: 4 kỳ thật 41, 47, 52, 60 đều theo đúng khuôn này (người dùng duyệt 2026-12-18; áp từ PBT-T1-0088; script `b5_check_nghe_t1.py`, mục D10).
- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**
  - Chủ đề, danh từ, người hỏi (nam/nữ); từ nghi vấn của câu 3 và câu 4 khác nhau.
- **Giới hạn:** nội dung 9–13 chữ Hàn, 2 lượt thoại; mỗi phương án trung bình 5–8.8 chữ; không có từ ngoài trần cấp 2.
- **Họ phương án nhiễu áp dụng:** A (Phản hồi hội thoại, câu nói tiếp theo). Rút chiến lược theo quy tắc ở `chung.md`, không gắn với số câu.
- **Đòn bẩy độ khó (chọn bậc cho từng câu theo phân bố của đề):** Chỉ dùng độ gần của nhiễu (nhiễu đúng chiều 네/아니요 nhưng sai vị ngữ là khó hơn). Không tăng độ khó bằng ngữ pháp hay kiểu câu hỏi.

### Câu 5–6: Chọn câu nói tiếp theo

- **Câu lệnh chuẩn (giữ nguyên):** 다음을 듣고 <보기>와 같이 이어지는 말을 고르십시오.
- **Đo (cố định):** Nhận biết phản hồi phù hợp với tình huống hội thoại; dạng câu: Chọn câu nói tiếp theo.
- **Điểm (cố định):** 4, 3.
- **Bắt buộc của dạng câu:** Có <보기>. Lượt 1 là **MỘT câu xã giao quen thuộc** (được thêm tên gọi "민수 씨," hoặc "여보세요,"); lượt 2 để trống. **Đáp án đúng phải là câu xã giao ở cột "Đáp án đúng" của bảng A** (`topik1-nghe-dap-an.md`); 3 nhiễu cũng là câu xã giao cố định, nên lấy từ bảng A (nhiễu ngoài bảng chỉ bị ghi chú). Không dùng câu đáp theo nội dung (네, 들어오셔도 돼요 / 제가 잡고 있을게요 / 모레 만날 수 있어요).
- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**
  - Hai câu của nhóm dùng hai tình huống khác nhau trong bảng A; kiểu lịch sự (-습니다 / -어요) theo lượt 1. Được dùng lại tình huống và đáp án đã có ở đề khác (đề thật cũng lặp).
- **Giới hạn:** nội dung 10–22 chữ Hàn, 2 lượt thoại; mỗi phương án trung bình 4–7 chữ; tối đa 1 từ ngoài trần cấp 2 mỗi câu. Khoảng chia độ dài: ngắn ≤ 14 chữ; vừa 14–18; dài ≥ 18.
- **Họ phương án nhiễu áp dụng:** A (Phản hồi hội thoại, câu nói tiếp theo). Rút chiến lược theo quy tắc ở `chung.md`, không gắn với số câu.
- **Đòn bẩy độ khó (chọn bậc cho từng câu theo phân bố của đề):** Độ phổ biến của tình huống (chào, cảm ơn dễ hơn gọi điện, chuyển lời).

### Câu 7–10: Chọn địa điểm

- **Câu lệnh chuẩn (giữ nguyên):** 여기는 어디입니까? <보기>와 같이 알맞은 것을 고르십시오.
- **Đo (cố định):** Nghe hội thoại, suy luận tình huống; dạng câu: Chọn địa điểm diễn ra hội thoại.
- **Điểm (cố định):** 3, 3, 3, 4.
- **Bắt buộc của dạng câu:** Có <보기>. Hội thoại **2 lượt** diễn ra tại một địa điểm; 4 phương án là danh từ chỉ địa điểm. **Đáp án đúng phải thuộc bảng B** của `topik1-nghe-dap-an.md` (nơi có hoạt động đặc trưng, quen thuộc); 3 nhiễu nên lấy từ bảng B (nhiễu ngoài bảng chỉ bị ghi chú, và vẫn phải là địa điểm quen thuộc). Lời thoại nên có **từ khóa hoặc đồ vật gợi ý** của đáp án (cột phải bảng B; đề thật gợi cả bằng đồ vật: 오렌지 → 시장, 구두 → 백화점), máy chỉ ghi chú khi thiếu; nhiễu không có từ khóa trong lời thoại. Không dùng bộ phận nhà/đường hay nơi hiếm (계단, 정문, 지하도, 빨래방, 항구, 광장...).
- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**
  - Người nói (nam/nữ), vai (khách/nhân viên, bạn bè); bốn câu của nhóm bốn địa điểm khác nhau. Được dùng lại địa điểm đã làm đáp án ở đề khác (đề thật lặp 은행, 서점...); chỉ lời thoại phải khác.
- **Giới hạn:** nội dung 19–27 chữ Hàn, 2 lượt thoại; mỗi phương án trung bình 2–3.8 chữ; tối đa 1 từ ngoài trần cấp 2 mỗi câu.
- **Họ phương án nhiễu áp dụng:** B (Địa điểm, chủ đề, phạm trù, tình huống, vai). Rút chiến lược theo quy tắc ở `chung.md`, không gắn với số câu.
- **Đòn bẩy độ khó (chọn bậc cho từng câu theo phân bố của đề):** Một từ khóa (dễ) hay hai chi tiết cùng chỉ một nơi (khó); đáp án vẫn là địa điểm quen thuộc của bảng B. **Không** tăng độ khó bằng địa điểm hiếm.

### Câu 11–14: Chọn chủ đề

- **Câu lệnh chuẩn (giữ nguyên):** 다음은 무엇에 대해 말하고 있습니까? <보기>와 같이 알맞은 것을 고르십시오.
- **Đo (cố định):** Nghe hội thoại, nắm chủ đề; dạng câu: Chọn chủ đề.
- **Điểm (cố định):** 3, 3, 4, 3.
- **Bắt buộc của dạng câu:** Có <보기>. Hội thoại **2 lượt**; 4 phương án là danh từ phạm trù lấy từ **bảng C** của `topik1-nghe-dap-an.md`; đáp án bao quát cả hai lượt. Đáp án là **danh từ khái quát**, không nằm nguyên văn trong lời thoại và không phải vật cụ thể vừa nghe (không dùng 필통, 가위, 열쇠 làm đáp án).
- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**
  - Bốn câu bốn phạm trù khác nhau; tối đa một nhiễu cùng nhóm nghĩa với đáp án (đề thật: 과일 với 채소 / 과자 / 고기). Được dùng lại phạm trù đã làm đáp án ở đề khác; chỉ lời thoại phải khác.
- **Giới hạn:** nội dung 14–29 chữ Hàn, 2 lượt thoại; mỗi phương án trung bình 1.5–2 chữ; tối đa 1 từ ngoài trần cấp 2 mỗi câu. Khoảng chia độ dài: ngắn ≤ 19 chữ; vừa 19–24; dài ≥ 24.
- **Họ phương án nhiễu áp dụng:** B (Địa điểm, chủ đề, phạm trù, tình huống, vai). Rút chiến lược theo quy tắc ở `chung.md`, không gắn với số câu.
- **Đòn bẩy độ khó (chọn bậc cho từng câu theo phân bố của đề):** Phạm trù gần với từ trong lời thoại (몇 살 → 나이, dễ) hay phải khái quát từ ví dụ (수박, 포도 → 과일, khó).

### Câu 15–16: Chọn tranh khớp

- **Câu lệnh chuẩn (giữ nguyên):** 다음을 듣고 가장 알맞은 그림을 고르십시오.
- **Đo (cố định):** Nghe hội thoại, suy luận tình huống; dạng câu: Chọn tranh khớp.
- **Điểm (cố định):** 4, 4.
- **Bắt buộc của dạng câu:** Hội thoại **2 lượt** về một tình huống; 4 phương án là **4 tranh** (không có chữ). Bản nháp mô tả mỗi tranh bằng một câu tiếng Việt để dựng hình ở bước 6; chỉ một tranh khớp.
- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**
  - Tình huống (hành động, địa điểm, vật dụng), nhân vật và bối cảnh tùy chọn; hai câu của nhóm dùng hai tình huống khác nhau.
  - Tranh khác nhau ở một chi tiết hay hai chi tiết: tùy chọn.
- **Giới hạn:** nội dung 18–34 chữ Hàn, 2 lượt thoại; mỗi phương án trung bình 0 chữ; không có từ ngoài trần cấp 2. Khoảng chia độ dài: ngắn ≤ 23 chữ; vừa 23–29; dài ≥ 29.
- **Họ phương án nhiễu áp dụng:** J (Chọn tranh, đồ thị). Rút chiến lược theo quy tắc ở `chung.md`, không gắn với số câu.
- **Đòn bẩy độ khó (chọn bậc cho từng câu theo phân bố của đề):** Số chi tiết phân biệt các tranh (một chi tiết dễ hơn hai chi tiết).

### Câu 17–21: Chọn nội dung khớp với hội thoại

- **Câu lệnh chuẩn (giữ nguyên):** 다음을 듣고 <보기>와 같이 대화 내용과 같은 것을 고르십시오.
- **Đo (cố định):** Nghe hội thoại, nắm chi tiết; dạng câu: Chọn nội dung khớp.
- **Điểm (cố định):** 3, 3, 3, 3, 3.
- **Bắt buộc của dạng câu:** Có <보기>. Hội thoại nhiều lượt giữa một nam và một nữ; 4 phương án là câu hoàn chỉnh; đúng một phương án khớp một chi tiết. Chủ đề **đời sống cá nhân hằng ngày** (ăn uống, mua sắm, sức khỏe, học, đi lại, hẹn gặp). Mỗi hội thoại **một chi tiết then chốt**; đáp án đúng nói lại gần như nguyên văn một lượt thoại (đề thật: 요리하는 걸 좋아해서 만들어서 먹어요 → 남자는 보통 집에서 저녁을 먹습니다). Không gài bẫy nhầm tên, đổi điều kiện theo ngày, luật nhiều bước.
- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**
  - Bối cảnh: cửa hàng, nhà, trường, bệnh viện, nhà hàng, điện thoại, đường phố, công ty, ngân hàng, bưu điện... Năm câu của nhóm dùng bối cảnh khác nhau.
  - Số lượt thoại trong giới hạn; vị trí của chi tiết đúng trong hội thoại (đầu, giữa, cuối); chủ ngữ của phương án (여자는/남자는/cả hai/vật) tùy chọn.
- **Giới hạn:** nội dung 24–106 chữ Hàn (lời thoại, không tính nhãn và chú thích; từng câu và tổng ở `topik1-nghe-loi-thoai.md`), 3–4 lượt thoại; mỗi phương án trung bình 10.8–16.5 chữ; tối đa 3 từ ngoài trần cấp 2 mỗi câu.
- **Họ phương án nhiễu áp dụng:** C (Nội dung khớp, chi tiết). Rút chiến lược theo quy tắc ở `chung.md`, không gắn với số câu.
- **Đòn bẩy độ khó (chọn bậc cho từng câu theo phân bố của đề):** Độ dài và số lượt thoại. Chi tiết nói trực tiếp (dễ) hay diễn đạt lại (khó). Độ gần của phương án nhiễu với đáp án.

### Câu 22–24: Chọn ý chính của người nữ

- **Câu lệnh chuẩn (giữ nguyên):** 다음을 듣고 여자의 중심 생각을 고르십시오.
- **Đo (cố định):** Nghe hội thoại, suy luận ý chính; dạng câu: Chọn ý chính.
- **Điểm (cố định):** 3, 3, 3.
- **Bắt buộc của dạng câu:** Hội thoại nam và nữ; câu hỏi luôn về **ý chính của người nữ**; 4 phương án là mệnh đề một câu; đáp án là quan điểm hoặc mong muốn của người nữ, không phải chi tiết đơn lẻ. Chủ đề là **lựa chọn hoặc sở thích cá nhân** (đi làm bằng gì, ngồi chỗ nào, có lên kế hoạch du lịch không, mua online hay ở cửa hàng); không dùng chủ đề xã hội, chính sách, nuôi dạy con. Ý chính của người nữ **nói thẳng ở một lượt** của người nữ. Không dùng 어떨까요, 관련되다, 스스로.
- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**
  - Bối cảnh, người mở lời (nam hay nữ), cách người nữ thể hiện quan điểm (đồng ý, phản đối, mong muốn, quyết định).
- **Giới hạn:** nội dung 39–134 chữ Hàn (lời thoại, không tính nhãn và chú thích; từng câu và tổng ở `topik1-nghe-loi-thoai.md`), 4 lượt thoại; mỗi phương án trung bình 12.2–15.8 chữ; tối đa 3 từ ngoài trần cấp 2 mỗi câu.
- **Họ phương án nhiễu áp dụng:** D (Ý chính, chủ đề). Rút chiến lược theo quy tắc ở `chung.md`, không gắn với số câu.
- **Đòn bẩy độ khó (chọn bậc cho từng câu theo phân bố của đề):** Ý chính ở lượt cuối (dễ) hay ở lượt giữa (khó). Độ dài hội thoại.

### Câu 25–26: Thông báo (một người nói): mục đích và chi tiết

- **Câu lệnh chuẩn (giữ nguyên):** 다음을 듣고 물음에 답하십시오. (25. 여자가 왜 이 이야기를 하고 있는지 고르십시오. / 26. 들은 내용과 같은 것을 고르십시오.)
- **Câu 25 (cố định):** Nghe diễn ngôn truyền thông, suy luận ý đồ hoặc mục đích của người nói; dạng câu: Chọn ý đồ/mục đích của người nói.
- **Câu 26 (cố định):** Nghe diễn ngôn truyền thông, nắm chi tiết; dạng câu: Chọn nội dung khớp.
- **Điểm (cố định):** 3, 4.
- **Bắt buộc của dạng câu:** Một đoạn **độc thoại** dạng thông báo hoặc phát thanh do **người nữ** đọc, có chuông 딩동댕 ở đầu và cuối. Câu 25 hỏi mục đích, câu 26 chọn nội dung khớp.
- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**
  - Loại thông báo: giao thông, cửa hàng, công ty, trường học, tòa nhà, sự kiện, dịch vụ...
  - Mục đích nêu ở đầu hay cuối đoạn; hình thức vế mục đích (~려고, ~고 싶어서...) tùy chọn.
- **Giới hạn:** nội dung 74–136 chữ Hàn (lời thoại, không tính nhãn và chú thích; từng câu và tổng ở `topik1-nghe-loi-thoai.md`), 1 lượt thoại; mỗi phương án trung bình 10.5–18 chữ; tối đa 5 từ ngoài trần cấp 2 mỗi câu.
- **Họ phương án nhiễu áp dụng:** E (Mục đích, lý do, ý đồ), C (Nội dung khớp, chi tiết). Rút chiến lược theo quy tắc ở `chung.md`, không gắn với số câu.
- **Đòn bẩy độ khó (chọn bậc cho từng câu theo phân bố của đề):** Độ dài đoạn. Mục đích nêu rõ (dễ) hay phải suy từ cả đoạn (khó). Chi tiết khớp từ (dễ) hay phải đối chiếu số liệu (khó).

### Câu 27–28: Hội thoại dài: chủ đề và chi tiết

- **Câu lệnh chuẩn (giữ nguyên):** 다음을 듣고 물음에 답하십시오. (27. 두 사람이 무엇에 대해 이야기를 하고 있는지 고르십시오. / 28. 들은 내용과 같은 것을 고르십시오.)
- **Câu 27 (cố định):** Nghe hội thoại, nắm chủ đề; dạng câu: Chọn chủ đề.
- **Câu 28 (cố định):** Nghe hội thoại, nắm chi tiết; dạng câu: Chọn nội dung khớp.
- **Điểm (cố định):** 3, 4.
- **Bắt buộc của dạng câu:** Hội thoại **nhiều lượt**. Câu 27 hỏi hai người nói về điều gì; câu 28 chọn nội dung khớp.
- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**
  - Chủ đề, bối cảnh, quan hệ hai người; hình thức phương án câu 27 (cụm danh từ, tùy chọn cùng từ trung tâm hoặc không).
- **Giới hạn:** nội dung 73–186 chữ Hàn (lời thoại, không tính nhãn và chú thích; từng câu và tổng ở `topik1-nghe-loi-thoai.md`), 6 lượt thoại; mỗi phương án trung bình 8–18.8 chữ; tối đa 3 từ ngoài trần cấp 2 mỗi câu.
- **Họ phương án nhiễu áp dụng:** B (Địa điểm, chủ đề, phạm trù, tình huống, vai), C (Nội dung khớp, chi tiết). Rút chiến lược theo quy tắc ở `chung.md`, không gắn với số câu.
- **Đòn bẩy độ khó (chọn bậc cho từng câu theo phân bố của đề):** Độ dài và số lượt thoại. Chủ đề lặp nhiều lần (dễ) hay chỉ nêu qua chi tiết (khó).

### Câu 29–30: Hội thoại dài: lý do và chi tiết

- **Câu lệnh chuẩn (giữ nguyên):** 다음을 듣고 물음에 답하십시오. (29. 여자가 이곳에 온 이유를 고르십시오. / 30. 들은 내용과 같은 것을 고르십시오.)
- **Câu 29 (cố định):** Nghe hội thoại, nắm chi tiết; dạng câu: Chọn ý đồ/mục đích/lý do.
- **Câu 30 (cố định):** Nghe hội thoại, nắm chi tiết; dạng câu: Chọn nội dung khớp.
- **Điểm (cố định):** 3, 4.
- **Bắt buộc của dạng câu:** Hội thoại **nhiều lượt**, là nhóm Nghe dài nhất đề. Câu 29 hỏi lý do người nữ đến nơi đó; câu 30 chọn nội dung khớp. Cả hội thoại có **tối đa 3 con số** (giờ, tuổi, ngày, giá...).
- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**
  - Nơi chốn và lý do đến (tư vấn, mua hàng, nhờ giúp, đăng ký, hỏi thông tin...), bối cảnh, nghề nghiệp của người nam tùy chọn.
- **Giới hạn:** nội dung 111–261 chữ Hàn (lời thoại, không tính nhãn và chú thích; từng câu và tổng ở `topik1-nghe-loi-thoai.md`), 6 lượt thoại; mỗi phương án trung bình 10.8–19 chữ; tối đa 4 từ ngoài trần cấp 2 mỗi câu.
- **Họ phương án nhiễu áp dụng:** E (Mục đích, lý do, ý đồ), C (Nội dung khớp, chi tiết). Rút chiến lược theo quy tắc ở `chung.md`, không gắn với số câu.
- **Đòn bẩy độ khó (chọn bậc cho từng câu theo phân bố của đề):** Độ dài hội thoại. Lý do nói ngay lượt đầu (dễ) hay nói rải rác có chi tiết phụ (khó).
