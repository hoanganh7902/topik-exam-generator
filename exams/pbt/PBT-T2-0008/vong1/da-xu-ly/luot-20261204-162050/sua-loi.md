Bạn làm BƯỚC 4 (sửa bản nháp) của dự án tạo đề thi TOPIK. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn.

Thư mục dự án (công cụ đọc/ghi file): `/Users/jessikaa/MIWIZ/topik-exam-generator`. Trong bash cùng thư mục là `/sessions/<phiên>/mnt/<tên thư mục>` (xem đường dẫn bash của phiên hiện tại).
Bản nháp: `exams/pbt/PBT-T2-0008/de-nhap.md`. Báo cáo cần sửa theo: `exams/pbt/PBT-T2-0008/bao-cao-vong1.md` (mục "Phiếu sửa theo câu"). Loại đề: TOPIK II (PBT); trình độ: cấp 3–6 (B1–C2).

### 1. Việc cần sửa (chỉ đúng các mục này)

LỖI CHẶN (bắt buộc sửa hết):
- Câu 6 (G4): Dòng chỗ trống "여자 : ____" nằm TRONG khối [VOICE | câu 6] (khác câu 4, 5, 8 để dòng này ngoài khối). Kịch bản tự sinh tệp 2-06 vì thế có dòng "(nữ) ____" sẽ bị đưa vào TTS (đọc "____" hoặc tạo lượt nữ rỗng).; yêu cầu sửa: Chuyển dòng "여자 : ____" ra ngoài khối [VOICE], đặt ngay trước dòng phương án như câu 4, 5, 8; sinh lại kịch bản tự sinh.
- Câu 7 (G4): Cùng lỗi như câu 6: "남자 : ____" nằm trong khối [VOICE | câu 7], nên tệp 2-07 có dòng "(nam) ____" đưa vào audio.; yêu cầu sửa: Chuyển dòng "남자 : ____" ra ngoài khối [VOICE]; sinh lại kịch bản tự sinh.
- Câu 55 (A2): "아무리 바빠도 아침은 거르지 ( )." không có chủ ngữ, nên ③ "않나 봐요" cũng đúng và tự nhiên ("아무리 바빠도 아침은 거르지 않나 봐요" = có vẻ người đó không bỏ bữa sáng dù bận). Nhãn nhiễu ghi "sai chức năng với chủ ngữ là người nói" nhưng câu không nêu người nói. Hai đáp án ② và ③ cùng bảo vệ được.; yêu cầu sửa: Thêm chủ ngữ ép ngôi thứ nhất: "저는 아무리 바빠도 아침은 거르지 ( )." (③ "않나 봐요" khi đó sai); hoặc đổi ③ thành phương án rõ ràng sai nghĩa.
- Câu 69 (A2): Thứ tự ② (가)-(다)-(나)-(라) cũng bảo vệ được và tự nhiên hơn đáp án khai báo ③ (가)-(다)-(라)-(나): (나) "도착 시간을 정확히 알려 주면..." rồi (라) "이때 '십 분쯤 늦어요.'처럼 이유보다 시간을 먼저 말하는 것이 좋다" thì "이때" chỉ đúng lúc báo giờ đến; còn ở ③, (라) đứng ngay sau (다) "연락 없이 기다리게 하면..." nên "이때" mơ hồ.; yêu cầu sửa: Sửa để chỉ còn một thứ tự: ví dụ (나) thành "그러면 상대는 그 시간을 잘 쓸 수 있다." (kết quả, đứng sau (라)) và (라) bỏ "이때", viết "늦을 때는 '십 분쯤 늦어요.'처럼 ..."; kiểm lại ① ② ④ sau khi sửa.

CẢNH BÁO được giao sửa:
- Câu 1 (H2): Tranh ② (nhân viên khâu cúc, nam khách đứng nhìn) khớp với một vế lời thoại: "단추도 같이 달아 드릴게요" và "단추도 하나 떨어졌어요". Chỉ vế "이틀이면" (sẽ làm sau 2 ngày) loại được tranh ②, nên thí sinh có thể bảo vệ ② là "đúng một phần".; yêu cầu sửa: Bỏ chuyện cúc áo khỏi lời thoại (chỉ giữ vết cà phê), hoặc đổi tranh ② sang hành động không được nhắc (ví dụ nhân viên gấp vest cho vào túi), để chỉ tranh ① khớp.
- Câu 43 (A8): Lời đọc câu 43–44: "박쥐는 눈이 거의 보이지 않는데도 ..." và "눈 대신 귀로 세상을 보는 동물" là dữ kiện sai/khiến hiểu sai (dơi không mù, nhiều loài thị lực tốt). Phương án ③ ở câu 44 "이 동물은 눈이 좋아서..." bị coi là sai dựa vào dữ kiện này.; yêu cầu sửa: Đổi thành "박쥐는 어두운 동굴에서는 눈으로 거의 볼 수 없는데도 ..." hoặc "눈에 의지하지 않고도 ..."; câu kết sửa thành "박쥐는 소리로 어둠 속을 보는 동물입니다"; chỉnh nhiễu ③ câu 44 tương ứng (ví dụ "어두운 곳에서도 눈으로 멀리까지 볼 수 있다").
- Câu 54 (A10): Đáp án mẫu câu 54 đếm được khoảng 602 ký tự kể cả dấu cách (chỉ vừa chạm mức 600–700) và câu mở đầu chép nguyên văn đề bài ("최근 인공지능 기술이 우리의 일상과 여러 산업에 빠르게 도입되고 있다."), trái với yêu cầu "문제를 그대로 옮겨 쓰지 마시오".; yêu cầu sửa: Viết lại câu mở bằng lời khác (ví dụ "인공지능은 이미 우리 생활과 산업 곳곳에 빠르게 자리 잡고 있다.") và thêm 1–2 câu để đạt khoảng 640–680 ký tự.
- Câu 62 (J1): nghi cùng ý với câu 62 của đề PBT-T2-0011 (điểm giống 0.68); chi tiết trong bao-cao-cung-y.md; mô hình kết luận ở tầng 2; yêu cầu sửa: Viết lại câu cùng ý với đề khác (đổi tình huống, thông tin cần tìm và đáp án đúng, không chỉ đổi cách diễn đạt).
- Câu 67 (J1): nghi cùng ý với câu 67 của đề PBT-T2-0009 (điểm giống 0.62); chi tiết trong bao-cao-cung-y.md; mô hình kết luận ở tầng 2; yêu cầu sửa: Viết lại câu cùng ý với đề khác (đổi tình huống, thông tin cần tìm và đáp án đúng, không chỉ đổi cách diễn đạt).
- Câu 69 (A3): giải lần 1 chọn 2, lần 2 chọn 3 (khớp khai báo 3): đề có thể mơ hồ. (라) 이때 nối tự nhiên sau (나) hơn sau (다); phương án 3 kém hơn.; yêu cầu sửa: xem lại phương án mà giải lần 1 chọn: có bảo vệ được không; nếu có thì làm rõ đáp án
- Câu 94 (A3): giải lần 1 chọn 3, lần 2 chọn 4 (khớp khai báo 4): đề có thể mơ hồ. Chọn ㉢ (sau đoạn độc giả cuộn màn hình); ㉡ cũng bảo vệ được vì 이처럼 tóm tắt ý cuộn dọc.; yêu cầu sửa: xem lại phương án mà giải lần 1 chọn: có bảo vệ được không; nếu có thì làm rõ đáp án
- Câu 104 (A2): Phương án ③ "직장인이 저녁에 갈 곳이 없어서 다른 도시로 이사를 간다" không có từ tuyệt đối như nhãn nhiễu C6 ghi ("모두"). Bài viết: "사람들은 일찍 집으로 돌아가거나 다른 도시로 떠난다" nên ③ gần như được bài ủng hộ (chỉ khác "이사" so với "떠난다"), có thể bảo vệ.; yêu cầu sửa: Làm ③ rõ ràng sai: "직장인은 모두 저녁에 다른 도시로 이사를 간다" hoặc "직장인은 퇴근한 뒤에 늘 도서관에서 시간을 보낸다"; sửa nhãn nhiễu cho khớp.

KHÔNG sửa:
- B4 câu None: [người duyệt ảo] "여러" là định từ chức năng thông dụng, không phải từ khóa nội dung. (A)
- D8 câu None: [người duyệt ảo] Nhãn "khác" là nhóm gộp nhiều loại chỗ trống thực tế khác nhau chứ không phải một loại duy nhất, nên tỉ lệ 53% không chứng 
- D5 câu 3: [người duyệt ảo] Câu 3 là câu chọn đồ thị; chiến lược nhiễu đã ghi trong khối [HÌNH] (J5), nên thiếu dòng "Nhiễu:" chỉ là khác định dạng; ng
- D6 câu 32: [người duyệt ảo] "모두" ở phương án sai ① (mục mềm G9); đáp án đúng ④ không bị lộ vì ② ③ không có từ tuyệt đối và ① sai rõ (người nam không đồ
- D6 câu 36: [người duyệt ảo] "모두" ở nhiễu ② là mục mềm; đáp án đúng ④ dùng "도 있다" tự nhiên, ① ③ sai rõ, không có hai đáp án. (A)
- D6 câu 38: [người duyệt ảo] "항상" ở nhiễu ④ là mục mềm (G9); ① ③ cũng sai rõ bằng nội dung trái chứ không chỉ nhờ từ tuyệt đối. (A)
- D6 câu 45: [người duyệt ảo] "모두" ở nhiễu ③ là mục mềm; nhiễu ④ cũng có "아무런 ... 않는다" mang tính tuyệt đối nên không riêng lộ ③, đáp án ② vẫn duy nhất. (
- D5 câu 46: [người duyệt ảo] Với câu hỏi cách nói/phương thức trình bày, thư viện chỉ có K5 làm chiến lược áp dụng; ba nhiễu khác nhau rõ về nghĩa (phê 
- D6 câu 49: [người duyệt ảo] "항상" ở nhiễu ③ là mục mềm; ③ sai rõ so với "짧게는 몇 년, 길게는 수천 년"; câu 49 được sửa riêng ở lỗi A5 (cách nói "백 년 거리"). (A)
- J1 câu 80: [người duyệt ảo] Điểm giống chỉ 0.45; tiêu đề về xe buýt tự lái thử nghiệm, khác chủ đề với câu 81 đề PBT-T2-0002, trùng chỉ ở khuôn dạng ti

### 2. Phạm vi

- Chỉ sửa các câu trên (và đoạn dùng chung của nhóm nếu câu thuộc nhóm dùng chung). Không viết lại cả đề, không sửa `khung.tsv`, không đụng câu khác.
- KHÔNG sửa phần tự sinh ở cuối `de-nhap.md` giữa `<!-- BẮT ĐẦU TỰ SINH -->` và `<!-- HẾT TỰ SINH -->`; sau khi sửa tay chạy lại để sinh lại.
- Không tạo thêm file nào. Không dùng curl hay wget.

### 3. Giữ nguyên

- Điểm, **đáp án đúng** (cột `dap_an_dung` của `khung.tsv`), khuôn tiêu đề `### câu N (điểm; mức; đáp án X)`, cấu trúc khối `[VOICE]` và `[HÌNH]`.
- Cập nhật dòng "Nhiễu:" khi đổi phương án: mỗi nhãn đúng với **định nghĩa** của họ nhiễu trong `design-guide/pbt/chung.md` mục 4 (đừng gán nhãn theo cảm giác).

### 4. Ràng buộc nội dung (mọi sửa đều phải thỏa)

1. **Đáp án duy nhất:** đúng một phương án đúng; mỗi nhiễu sai vì một lý do xác định được; không có phương án thứ hai bảo vệ được dù theo cách hiểu hợp lý. Với câu điền liên từ hoặc vĩ tố: nhiễu không được cùng nghĩa với đáp án hoặc hợp lý trong văn cảnh.
2. **Đa dạng nhiễu:** mỗi câu có ít nhất 2 chiến lược nhiễu khác nhau trong 3 nhiễu.
3. **Đáp án không lộ:** không nổi bật qua độ dài, từ tuyệt đối hay lỗi ngữ pháp.
4. **Từ vựng:** mọi từ trong **phương án** phải trong trần từ vựng của câu (cột `tran_tu_vung` của khung; kho `vocab/vocab_final.tsv`, dùng grep để chắc chắn từ nào đạt). Từ trong nội dung có thể vượt trần nhưng không quá giới hạn "từ ngoài trần" của nhóm (design-guide, mục "Giới hạn").
5. **Ngữ pháp trong trình độ cấp 3–6 (B1–C2).** Không dùng mẫu vượt trình độ (xem danh sách chặn của `b5_check_grammar.py` và báo cáo ngữ pháp). Nghi ngờ thì chọn mẫu đơn giản hơn.
6. **Độ dài nội dung** của nhóm nằm trong khoảng "nội dung A–B chữ Hàn" của design-guide (`design-guide/pbt/topik2-nghe.md`, `design-guide/pbt/topik2-doc.md`, `design-guide/pbt/topik2-viet.md`).
7. **Phạm vi và đạo đức:** không tên người nổi tiếng, thương hiệu, tổ chức, địa danh có thật (kể cả tên nước hoặc thành phố); không thông tin cá nhân thật (số điện thoại, địa chỉ); không định kiến giới, tuổi, nghề (đừng gán vai theo khuôn mẫu); tên người hư cấu nhất quán với giới.
8. **Nhất quán:** khi một sửa chạm nhiều chỗ thì sửa tất cả (lời thoại `[VOICE]` và phương án, đoạn chung của nhóm và cả các câu, mô tả hình và lớp chữ).
9. **Mức khó:** giữ mức khó của câu theo khung (`muc_kho`); đừng làm câu dễ đi khi rút ngắn hay làm quá khó khi kéo dài.

### 5. Cạm bẫy đã gặp (đừng lặp lại)

- Đổi một liên từ để "sửa lỗi" làm xuất hiện đáp án đúng thứ hai.
- Thêm một câu để có căn cứ cho đáp án rồi dùng mẫu ngữ pháp quá trình độ.
- Rút ngắn đoạn cho đúng khoảng độ dài làm câu "khó" thành "dễ", rồi kéo dài lại thì vượt khoảng.
- Chỉ sửa phương án mà quên sửa lời đọc `[VOICE]` hoặc mô tả hình tương ứng.
- Từ vượt cấp nằm ở phương án chứ không ở nội dung nên script nội dung không bắt.
- Sửa để giảm lặp từ khóa nhưng cả ba nhiễu mới lại cùng một chiến lược (vi phạm đa dạng nhiễu).

### 6. Trước khi báo xong, tự giải lại

Đọc từng câu đã sửa như một thí sinh không biết đáp án: có chọn được đúng đáp án khai báo, có phương án thứ hai nào cũng hợp lý không. Sai thì sửa tiếp.

### 7. Các bước chạy

1. Đọc các câu liên quan trong `de-nhap.md` (cả đoạn chung của nhóm).
2. Sửa bằng công cụ Edit.
3. Chạy `python3 skill/scripts/b4_gen_scripts.py PBT-T2-0008` (phải không lỗi; sinh lại phần tự sinh).
4. Chạy `python3 skill/scripts/b5_check_structure.py PBT-T2-0008 --cau <khoảng câu đã sửa>` cho từng nhóm đã sửa; hết lỗi mới sang bước sau.
5. KHÔNG chạy evals đầy đủ, không ghi `vong1/*.json`: việc đó do điều phối (`00-dieu-phoi.md`) làm ở lượt sau.

### 8. Báo lại (ngắn gọn)

- Danh sách câu đã sửa với chữ CŨ và chữ MỚI (đủ để đối chiếu).
- Câu cố ý không sửa kèm lý do.
- Kết quả script: số lỗi còn lại của khoảng câu đã sửa.
- Điều bạn không chắc (để lượt evals sau kiểm lại).
