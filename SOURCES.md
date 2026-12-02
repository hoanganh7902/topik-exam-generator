# SOURCES

## Hạng nguồn

| Hạng | Ý nghĩa | Cách dùng |
|---|---|---|
| A | Chính thức (NIIED, topik.go.kr, Bộ Giáo dục Hàn Quốc) | Căn cứ quy định |
| A-mirror | Đề hoặc đáp án do NIIED công bố, tải từ trang sao lưu | Dùng như hạng A sau khi đối chiếu |
| B | Nghiên cứu học thuật (KCI, RISS) | Gợi ý có căn cứ |
| C | Blog, web luyện đề, sách ngoài | Chỉ để tham khảo, luôn ghi "chưa chính thức" |

## Nguồn dùng ở Giai đoạn 1

| Mã | Nguồn | Hạng | Dùng cho |
|---|---|---|---|
| N218 | Quy định vận hành cơ bản TOPIK số 218 (24/9/2025). https://www.niied.go.kr/convert/preview/1764681501492/index.html | A | Số câu, thời gian, ngưỡng cấp |
| NIIED-OV | Trang tổng quan TOPIK, cập nhật 17/9/2025. https://www.niied.go.kr/web/niied/contents/niied_topik | A | Đối chiếu tổng điểm |
| K52-I | Đáp án và bảng điểm TOPIK I kỳ 52. https://testingcenter.spbu.ru/images/files/TOPIK_I_answer.pdf | A-mirror | Điểm từng câu TOPIK I |
| K52-II | Đáp án và bảng điểm TOPIK II kỳ 52 (Kanata) | A-mirror | Điểm từng phần TOPIK II, Viết |
| W24 | TOPIK II 쓰기 답안 작성 방법 (2024). https://exam.topik.go.kr/nasdata/webnas/raonkeditordata/uploadId/2024/02/20240227_175504804_07236.pdf | A | Barem câu 51 đến 54 |

Các file gốc được lấy từ project `topik-exam-review/sources/official/` (đã tải ngày 2026-11-23), không sao chép vào đây.

## Nguồn hạng C đã tham khảo (không dùng làm căn cứ)

TopikPrep, TOPIK Online (K-Edu), TOPIK PASS, Migii. Chỉ dùng để học cách các web trình bày đề, không dùng số liệu của họ làm chuẩn.

## Đã đọc ngày 2026-11-26 (theo danh sách người dùng gửi)

- **Quy định vận hành TOPIK số 209 (22/1/2025)** và **số 218 (24/9/2025)**, NIIED. Số 218 là bản sửa đổi lần 11, mới hơn số 209. Điều 3 (số câu, thời gian) và Phụ lục 1 (ngưỡng cấp) của hai bản giống hệt nhau, nên khi trích dẫn dùng **số 218**. Bản 218 thêm vào Phụ lục 2 (gian lận) điều khoản về thiết bị AI, không ảnh hưởng cấu trúc đề. Hạng A.
- **Trang NIIED TOPIK** (cập nhật 17/9/2025): bảng số câu, thời gian, tổng điểm, ngưỡng cấp, khớp quy định. Hạng A.
- **IIG Việt Nam, trang TOPIK**: khung CEFR (cấp 1 = A1 đến cấp 6 = C2), mốc từ vựng cấp 1 khoảng 800 từ và cấp 2 khoảng 1.500–2.000 từ, danh sách dạng nhiệm vụ Nghe, Đọc, Viết. Có liệt kê thêm các quyết định 449, 633, 901 (2025) và 1124 (2026) bổ sung đơn vị liên kết. Hạng B (đơn vị được NIIED ủy quyền, không phải văn bản gốc).
- **Hướng dẫn viết TOPIK II** (W24): file tải từ web bị hỏng, nhưng bản gốc người dùng gửi (`reference-docs/official-docs-topik-pbt/01_Huong_dan_Viet_TOPIK_II_GOC.pdf`) giống hệt từng byte file `Huong_dan_viet_TOPIK_II_2017.pdf` trong `exams/`. Nghĩa là W24 chính là bản này (PDF tạo năm 2017, đăng trên exam.topik.go.kr). Đã đối chiếu xong. Hạng A.
- **Quyết định 605/QĐ-BGDĐT**: đã đọc từ bản gốc người dùng gửi. Điều 2 khoản 2: đề thi và quy trình thi thực hiện theo quy định NIIED và pháp luật Việt Nam; không có ma trận dạng câu. Hạng A (pháp lý Việt Nam).
- Toàn bộ tài liệu gốc lưu ở `reference-docs/official-docs-topik-pbt/` (xem mục "Tài liệu tham chiếu" trong `README.md`). Trang luyện đề topik.go.kr cần JavaScript nên không lưu được nội dung.

## Nguồn của design-guide TOPIK I (2026-11-26)

- **평가틀 안내 và 발문 안내** (Trung tâm Năng lực tiếng Hàn, NIIED, 31/7/2020, áp dụng từ 2021), bản đăng lại trong `reference-docs/item-design-docs-topik/`. Hạng A-: điểm 70 câu TOPIK I khớp đề thật; câu lệnh khớp đề các kỳ mới (83, 91, 96). Dùng cho mục tiêu đánh giá, loại văn bản, dạng câu và câu lệnh chuẩn.
- **Đề thật PBT kỳ 41, 47, 52, 60** (bản có chữ sạch, hạng A): dùng đo giới hạn độ dài, từ ngoài trần và kiểm cấu tạo từng nhóm câu. Đề cũ nên câu lệnh in trên đề có vài chỗ khác 발문 hiện hành.
- **Ahmed & Pollitt (1999)**, Cambridge: khung yếu tố gây khó hợp lệ và không hợp lệ, dùng cho danh mục cấm và đòn bẩy độ khó (nghiên cứu, không phải quy định TOPIK).
- **Đề thật PBT TOPIK II kỳ 41, 47, 52, 60** (bản có chữ sạch, hạng A): đo giới hạn độ dài, lượt thoại, phân bố cấp từ vựng; khung đánh giá TOPIK II (bảng 104 câu `reference-docs/item-design-docs-topik/_text/khung-danh-gia_TOPIK-II.tsv`, đọc trực tiếp từ ảnh 평가틀, điểm khớp đề thật). Đề kỳ 41–60 là đề cũ: loại câu hỏi thứ hai của vài nhóm Đọc TOPIK II khác khung đánh giá hiện hành (ví dụ câu 20); design-guide theo khung đánh giá hiện hành.
- Số đo thô và script: `standard/pbt/_work/topik1_*`, `topik2_*`; `skill/scripts/a2c_parse_topik1.py`, `a2c_parse_topik2.py`, `a2d_measure_topik1.py`, `a2d_measure_topik2.py`, `a2f_make_frame_topik2.py`, `a2e_build_guide_topik1.py` (thư viện dữ liệu TOPIK I), `a2g_build_guides.py` (sinh toàn bộ design-guide).
