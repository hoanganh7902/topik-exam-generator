Bạn làm BƯỚC 4 (sửa bản nháp) của dự án tạo đề thi TOPIK. Làm việc bằng tiếng Việt, nội dung đề bằng tiếng Hàn.

Thư mục dự án (công cụ đọc/ghi file): `/Users/jessikaa/MIWIZ/topik-exam-generator`. Trong bash cùng thư mục là `/sessions/<phiên>/mnt/<tên thư mục>` (xem đường dẫn bash của phiên hiện tại).
Bản nháp: `exams/pbt/PBT-T1-0060/de-nhap.md`. Báo cáo cần sửa theo: `exams/pbt/PBT-T1-0060/bao-cao-vong1.md` (mục "Phiếu sửa theo câu"). Loại đề: TOPIK I (PBT); trình độ: cấp 1–2 (A1–A2).

### 1. Việc cần sửa (chỉ đúng các mục này)

LỖI CHẶN (bắt buộc sửa hết):
- Câu 1 (G7): người phân xử yêu cầu sửa CẢNH BÁO: Lỗi sinh kịch bản có thật: <보기> ghi 정답: ❶ nhưng script không đọc được ❶ nên sinh "정답은 None번입니다" và audio sẽ đọc sai.; yêu cầu sửa: Sửa b4_gen_scripts (hoặc định dạng dòng 정답 trong <보기>) để đọc được ❶–❹ (hoặc ①–④) rồi sinh lại kịch bản các tệp 1-01, 1-05, 1-07, 1-11, 1-17; kiểm không còn chuỗi None.
- Câu 5 (J1): người duyệt ảo yêu cầu sửa CẢNH BÁO: Hai lần trùng ý (PBT-T1-0028 điểm 0.61, PBT-T1-0007 điểm 0.46): lời nhờ giúp đỡ và nhận lời lặp lại. Nên đổi tình huống: ví dụ nam nói "무거워서 혼자 못 들어요" hoặc "숙제가 어려워요", đáp án đúng vẫn là lời nhận giúp nhưng khác việc và khác từ khóa; sửa cả phương án ①–④ nếu cần. (A); yêu cầu sửa: Hai lần trùng ý (PBT-T1-0028 điểm 0.61, PBT-T1-0007 điểm 0.46): lời nhờ giúp đỡ và nhận lời lặp lại. Nên đổi tình huống: ví dụ nam nói "무거워서 혼자 못 들어요" hoặc "숙제가 어려워요", đáp án đúng vẫn là lời nhận giúp nhưng khác việc và khác từ khóa; sửa cả phương án ①–④ nếu cần. (A)
- Câu 23 (A5): người phân xử yêu cầu sửa CẢNH BÁO: 생일날 là một từ viết liền; "생일 날" là lỗi chính tả (mục cứng A5).; yêu cầu sửa: Đổi phương án ③ thành "선물은 생일날에 주어야 합니다."
- Câu 27 (B5): người duyệt ảo yêu cầu sửa CẢNH BÁO: -는지 là mẫu cấp 3 vượt trần. Đổi "냉장고에 자리가 있는지 보고 올게요" thành "냉장고를 보고 올게요" (cùng nghĩa, cấp 1–2); giữ nguyên đáp án ④. (A); yêu cầu sửa: -는지 là mẫu cấp 3 vượt trần. Đổi "냉장고에 자리가 있는지 보고 올게요" thành "냉장고를 보고 올게요" (cùng nghĩa, cấp 1–2); giữ nguyên đáp án ④. (A)
- Câu 28 (B5): người duyệt ảo yêu cầu sửa CẢNH BÁO: Cùng đoạn thoại 27–28: phải sửa lời đọc và phương án ① cho khớp, bỏ -는지; đáp án ① vẫn duy nhất (남자 đi, không phải 여자). (A); yêu cầu sửa: Cùng đoạn thoại 27–28: phải sửa lời đọc và phương án ① cho khớp, bỏ -는지; đáp án ① vẫn duy nhất (남자 đi, không phải 여자). (A)
- Câu 42 (A2): người phân xử yêu cầu sửa CẢNH BÁO: Hình chỉ ghi 장소: 3층 (nơi khám), không nói tầng của bệnh viện; "병원은 사 층에 있습니다" không bị hình bác bỏ trực tiếp nên người đọc kỹ có thể thấy không xác định được.; yêu cầu sửa: Đổi phương án ③ thành "검사는 사 층에서 합니다." để mâu thuẫn trực tiếp với 장소: 3층; giữ đáp án ③ và cập nhật dòng Nhiễu.
- Câu 55 (A5): người phân xử yêu cầu sửa CẢNH BÁO: Tiếng Hàn chuẩn là "우산을 접다", "우산을 닫다" không tự nhiên (dạy cách nói sai).; yêu cầu sửa: Đổi ㉠ và các phương án thành: ① 접지만 ② 접거나 ③ 접고 ④ 접어도 (đáp án ③ giữ nguyên), cập nhật dòng Nhiễu và đoạn văn "우산을 접고 물을 먼저 닦아야 합니다".
- Câu 59 (A3): giải mù độc lập chọn 1, khác đáp án khai báo 2. đặt sau ㉠ (mua online, 2 ngày sau hàng đến); ④ ㉣ cũng có thể nhưng mâu thuẫn với 'một tuần sau' nhận giày mới; yêu cầu sửa: xem lại căn cứ: nếu đáp án khai báo sai thì sửa đáp án; nếu đúng mà người giải hiểu khác thì làm phương án người giải chọn sai rõ hơn hoặc bổ sung căn cứ cho đáp án đúng
- Câu 65 (A5): Đoạn dùng chung 65–66: "공원에는 나무가 많습니다. ㉠ 작은 물도 있습니다." — "작은 물" không phải cách nói tự nhiên (물 là nước, không đếm kích thước); dạy người học nói sai. Đáp án câu 66 ③ "공원에는 나무와 물이 있습니다" dựa vào cụm này.; yêu cầu sửa: Đổi thành "작은 연못도 있습니다" (hoặc "물이 흐르는 곳도 있습니다" nếu 연못 vượt trần) và sửa tương ứng 66 ③ thành "나무와 연못이 있습니다".
- Câu 65 (J1): người duyệt ảo yêu cầu sửa CẢNH BÁO: Chủ đề công viên làm thành phố mát và điền 그리고 trùng khuôn với câu 65 PBT-T1-0007 (0.58). Vì câu này đã phải sửa "작은 물" (CHẶN A5), nên đổi luôn tình huống: ví dụ đoạn về thư viện/phòng học có nhiều sách và còn có chỗ ngồi, giữ đáp án 그리고 và nhiễu 그러나/그래서/그러면; sửa cả câu 66. (B); yêu cầu sửa: Chủ đề công viên làm thành phố mát và điền 그리고 trùng khuôn với câu 65 PBT-T1-0007 (0.58). Vì câu này đã phải sửa "작은 물" (CHẶN A5), nên đổi luôn tình huống: ví dụ đoạn về thư viện/phòng học có nhiều sách và còn có chỗ ngồi, giữ đáp án 그리고 và nhiễu 그러나/그래서/그러면; sửa cả câu 66. (B)
- Câu 65 (A5): Đoạn văn: "공원에는 나무가 많습니다. ㉠ 작은 물도 있습니다." — "작은 물" không tự nhiên (nước không có kích cỡ 'nhỏ'), người học dễ bắt chước; câu 66 đáp án ③ cũng dựa vào ý "나무와 물". [B nêu, người phân xử đồng ý]; yêu cầu sửa: Đổi thành "㉠ 시원한 물도 있습니다." (hoặc "물이 있는 곳도 있습니다."); giữ nguyên đáp án ④ 그리고 và nhiễu.

CẢNH BÁO được giao sửa:
- Câu 1 (G7): Phần kịch bản tự sinh: các tệp có <보기> (1-01, 1-05, 1-07, 1-11, 1-17) ghi "(dẫn) 정답은 None번입니다." — lỗi sinh (không đọc được số đáp án ❶ trong '정답: ❶'), audio sẽ đọc "None번".; yêu cầu sửa: Sửa b4_gen_scripts.py nhận 정답: ❶ → "정답은 1번입니다" rồi sinh lại (không sửa tay).
- Câu 5 (J1): nghi cùng ý với câu 5 của đề PBT-T1-0007 (điểm giống 0.46); chi tiết trong bao-cao-cung-y.md; mô hình kết luận ở tầng 2; yêu cầu sửa: Viết lại câu cùng ý với đề khác (đổi tình huống, thông tin cần tìm và đáp án đúng, không chỉ đổi cách diễn đạt).
- Câu 5 (J1): nghi cùng ý với câu 6 của đề PBT-T1-0028 (điểm giống 0.61); chi tiết trong bao-cao-cung-y.md; mô hình kết luận ở tầng 2; yêu cầu sửa: Viết lại câu cùng ý với đề khác (đổi tình huống, thông tin cần tìm và đáp án đúng, không chỉ đổi cách diễn đạt).
- Câu 7 (B5): Lời thoại "표를 사서 들어오길 잘했어요" dùng -기를 잘했다 (ngữ pháp cấp 3) và 선수/경기장 vượt trần A1–A2; câu nghe cũng hơi gượng. [A nêu, người phân xử đồng ý]; yêu cầu sửa: Đổi lời nữ thành câu đơn cấp 1–2, ví dụ "표가 비싸요. 그래도 재미있어요." hoặc "저기 사람이 아주 많아요.", giữ chi tiết 선수/공/표 trong cách nói đơn giản.
- Câu 15 (B5): 따르다 ("컵에 따라 주세요", "따를게요") là động từ vượt cấp 1–2. [A nêu, người phân xử đồng ý]; yêu cầu sửa: Đổi sang động từ cấp thấp, ví dụ "우유를 컵에 넣어 주세요" / "제가 우유를 컵에 넣을게요" (phải còn phân biệt được với tranh ④ rót nước).
- Câu 16 (A3): Lời nam "사과는 여기 있고요. 귤은 지금 담아 드릴게요" nghĩa là quýt chưa bỏ túi; tranh ③ (chỉ có hai quả táo trên quầy) khớp đúng thời điểm đó nên có thể bảo vệ như đáp án thứ hai khi chỉ nghe. Thêm 담다 hơi cao. [A nêu, người phân xử đồng ý]; yêu cầu sửa: Đổi lời nam thành "네, 사과 두 개하고 귤 한 봉지 여기 있어요." để trạng thái cuối chỉ khớp tranh ④.
- Câu 23 (A5): Phương án ③ "선물은 생일 날에 주어야 합니다": 생일날là một từ (viết liền), "생일 날" sai chính tả/viết cách.; yêu cầu sửa: Sửa thành "선물은 생일날에 주어야 합니다".
- Câu 27 (B5): câu 27: mẫu '는지' xuất hiện đầu ở quyển 3 (> 2): …제가 오늘 오후에 식당에 가서 냉장고에 자리가 있는지 …; yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- Câu 28 (B5): câu 28: mẫu '는지' xuất hiện đầu ở quyển 3 (> 2): …제가 오늘 오후에 식당에 가서 냉장고에 자리가 있는지 …; yêu cầu sửa: Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có.
- Câu 42 (A2): Đáp án (sai) ③ "병원은 사 층에 있습니다" nhưng hình chỉ ghi "장소: 3층" (nơi hẹn khám), không nói tầng của bệnh viện; nói 'bệnh viện ở tầng 4' không bị hình bác bỏ trực tiếp, người đọc kỹ có thể thấy không xác định.; yêu cầu sửa: Đổi ③ thành "검사 장소는 사 층입니다" (hoặc "예약 장소는 사 층입니다") để mâu thuẫn trực tiếp với "장소: 3층".
- Câu 55 (A5): "버스에 타기 전에 우산을 ㉠ 물을 먼저 닦아야 합니다" với đáp án "닫고": tiếng Hàn chuẩn nói "우산을 접다", "우산을 닫다" không tự nhiên (lối nói khẩu ngữ/Konglish).; yêu cầu sửa: Đổi bộ động từ thành 접다 (접고/접지만/접거나/접어도) hoặc dùng cách diễn đạt khác như "우산을 털고" nếu trần từ vựng không cho 접다.
- Câu 65 (J1): nghi cùng ý với câu 65 của đề PBT-T1-0007 (điểm giống 0.58); chi tiết trong bao-cao-cung-y.md; mô hình kết luận ở tầng 2; yêu cầu sửa: Viết lại câu cùng ý với đề khác (đổi tình huống, thông tin cần tìm và đáp án đúng, không chỉ đổi cách diễn đạt).
- Câu 67 (A5): "배터리가 빨리 끝납니다 / 빨리 끝날 수도 있습니다" — người Hàn nói pin "빨리 닳습니다/떨어집니다/없어집니다", không nói "끝나다"; dạy cách nói gượng. Câu 68 đáp án ① lặp nguyên câu này. [B nêu, người phân xử đồng ý]; yêu cầu sửa: Đổi "빨리 끝날" / "빨리 끝납니다" thành "빨리 없어질" / "빨리 없어집니다" (cấp 1–2) ở cả đoạn và phương án ① câu 68.

KHÔNG sửa:
- B4 câu None: [người duyệt ảo] 카드 xuất hiện ở các ngữ cảnh khác hẳn (thanh toán, thư viện, thẻ giao thông), không tạo đáp án thứ hai hay lộ đáp án. (A)
- J1 câu 2: [người duyệt ảo] Hỏi giá ("얼마예요?") là chức năng giao tiếp bắt buộc của TOPIK I; vật (모자), giá (만 오천 원) và phương án nhiễu đã khác. Không còn
- J1 câu 8: [người duyệt ảo] Chỉ trùng dạng "mua đồ ở cửa hàng" chung (0.58); từ khóa 가방, màu 까만/하얀색 và các phương án cửa hàng khác nhau, không lộ ý. Ch
- J3 câu 49: [người duyệt ảo] Đây là câu lệnh chuẩn của dạng điền từ TOPIK I, không phải nội dung đề; phải giữ nguyên văn theo khung. Đoạn văn và phương 
- J1 câu 51: [người duyệt ảo] Không xem được câu 51 của PBT-T1-0049 để đối chiếu; dạng điền liên từ 그러나 vốn hay trùng khuôn, nhưng đề tài (thẻ giao thông
- J3 câu 51: [người duyệt ảo] Câu lệnh chuẩn "㉠에 들어갈 말로 가장 알맞은 것을 고르십시오" cố định theo dạng đề, không phải chép nội dung. (B)
- B5 câu 52: [người duyệt ảo] "-는지/-ㄴ지" chỉ nằm trong câu lệnh chuẩn của dạng đề ("무엇에 대한 내용인지"), người học làm quen qua đề; đoạn văn và phương án không 
- J3 câu 53: [người duyệt ảo] Câu lệnh chuẩn của dạng đề, bắt buộc giữ nguyên. (B)
- J3 câu 55: [người duyệt ảo] Câu lệnh chuẩn của dạng đề, bắt buộc giữ nguyên. (B)
- J3 câu 61: [người duyệt ảo] Câu lệnh chuẩn của dạng đề, bắt buộc giữ nguyên. (B)
- B5 câu 63: [người duyệt ảo] "왜 윗글을 썼는지" là cách hỏi chuẩn của dạng mục đích viết trong TOPIK I; không nằm trong nội dung đoạn hay phương án. (B)
- J3 câu 65: [người duyệt ảo] Câu lệnh chuẩn của dạng đề, bắt buộc giữ nguyên. (B)
- J3 câu 67: [người duyệt ảo] Câu lệnh chuẩn của dạng đề, bắt buộc giữ nguyên. (B)
- J3 câu 69: [người duyệt ảo] Câu lệnh chuẩn của dạng đề, bắt buộc giữ nguyên. (B)
- A3 câu 11: [phân xử] Hai lượt đều nói về 게임 (게임을 했어요 / 게임을 해요); 시간 chỉ là thời lượng, 주말 là thời điểm, 친구 là người cùng. Câu hỏi là chủ đề chung nên ④ 
- A3 câu 14: [phân xử] Nội dung là 한국어 공부; 한 시간 chỉ là thời lượng của việc đó. Chủ đề chung là 공부, ① 시간 không bảo vệ được là chủ đề.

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
5. **Ngữ pháp trong trình độ cấp 1–2 (A1–A2).** Không dùng mẫu vượt trình độ (xem danh sách chặn của `b5_check_grammar.py` và báo cáo ngữ pháp). Nghi ngờ thì chọn mẫu đơn giản hơn.
6. **Độ dài nội dung** của nhóm nằm trong khoảng "nội dung A–B chữ Hàn" của design-guide (`design-guide/pbt/topik1-nghe.md`, `design-guide/pbt/topik1-doc.md`).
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
3. Chạy `python3 skill/scripts/b4_gen_scripts.py PBT-T1-0060` (phải không lỗi; sinh lại phần tự sinh).
4. Chạy `python3 skill/scripts/b5_check_structure.py PBT-T1-0060 --cau <khoảng câu đã sửa>` cho từng nhóm đã sửa; hết lỗi mới sang bước sau.
5. KHÔNG chạy evals đầy đủ, không ghi `vong1/*.json`: việc đó do điều phối (`00-dieu-phoi.md`) làm ở lượt sau.

### 8. Báo lại (ngắn gọn)

- Danh sách câu đã sửa với chữ CŨ và chữ MỚI (đủ để đối chiếu).
- Câu cố ý không sửa kèm lý do.
- Kết quả script: số lỗi còn lại của khoảng câu đã sửa.
- Điều bạn không chắc (để lượt evals sau kiểm lại).
