# Cẩm nang ôn thi TOPIK: mục lục, nguồn, nguyên tắc

> Bản nội dung để duyệt, chưa định dạng màu. Sau khi chốt, mỗi phần lớn tách thành một bài Miwiz theo `skill/miwiz/tham-khao/QT_Mau_Dinh_Dang_Bai_Hoc.md`, văn phong theo `anti-ai-writing-style.md`.
> Nhãn nguồn [..] chỉ để duyệt, bỏ khi dựng HTML.

## 1. Năm cẩm nang

| Tệp | Cẩm nang | Chia theo cấp |
|---|---|---|
| `01-topik1-nghe.md` | TOPIK I Nghe | Cấp 1, cấp 2 |
| `02-topik1-doc.md` | TOPIK I Đọc | Cấp 1, cấp 2 |
| `03-topik2-nghe.md` | TOPIK II Nghe | Cấp 3, 4, 5, 6 |
| `04-topik2-doc.md` | TOPIK II Đọc | Cấp 3, 4, 5, 6 |
| `05-topik2-viet.md` | TOPIK II Viết | Cấp 3, 4, 5, 6 |

Mỗi cẩm nang có cùng 6 phần, mỗi phần tách được thành một bài:

| Phần | Nội dung |
|---|---|
| A | Mục tiêu theo cấp: điểm cần, số câu đúng cần, năng lực NIIED mô tả |
| B | Lộ trình ôn theo tuần cho từng cấp |
| C | Cách luyện mỗi ngày |
| D | Kiến thức cần nắm theo cấp: chủ đề, ngữ pháp, từ vựng |
| E | Mẹo làm từng dạng câu, bẫy hay gặp |
| F | Ngày thi và quy chế |

## 2. Nguyên tắc biên soạn

1. **Đạt chuẩn:** số câu, điểm, dạng câu, thời gian lấy từ `standard/pbt/PBT-standard.md` (đã chốt 2026-11-26). Năng lực từng cấp lấy từ tiêu chí đánh giá của NIIED. Ngữ pháp, từ vựng theo cấp lấy từ danh mục của Viện Quốc ngữ Quốc gia.
2. **Đúng đắn:** mỗi ý có nhãn nguồn. Ý chỉ có một nguồn hạng C ghi rõ là kinh nghiệm, không trình bày như quy định. Ý không xác minh được thì bỏ (mục 5).
3. **Đạo đức:**
   - Không hứa đỗ, không hứa số tuần đạt cấp. Lộ trình ghi rõ là gợi ý.
   - Chỉ dẫn tài liệu chính thức hoặc miễn phí hợp pháp. Không dẫn bản sách lậu, không dẫn nơi bán đề.
   - Nêu rõ quy chế cấm thiết bị AI, gian lận.
   - Nghiên cứu về phương pháp học làm trên người học tiếng Anh thì ghi rõ như vậy.
4. **Chi tiết:** danh mục ngữ pháp theo cấp chép đủ từ nguồn chính thức, không chọn lọc theo cảm tính.

## 3. Nguồn

| Nhãn | Nguồn | Hạng |
|---|---|---|
| [CHUẨN] | `standard/pbt/PBT-standard.md`: Quy định vận hành TOPIK số 218 (NIIED, 24/9/2025), đề thật kỳ 41, 47, 52, 60 | A |
| [ĐỀ-ÂM] | Lời dẫn audio đề thật: TOPIK I "한 번호마다 두 번씩 읽겠습니다", TOPIK II câu 21–50 đọc hai lần (`skill/scripts/b4_gen_scripts.py`) | A |
| [TC-NIIED] | 한국어능력시험 평가 기준 (NIIED, bản PDF 2011, 6 cấp × 5 cột: tổng quát, từ vựng-ngữ pháp, viết, nghe, đọc). Phần tổng quát vẫn được dùng nguyên văn hiện nay (ko.wikipedia, trang đăng ký TOPIK). Bản này có trước cải tổ 2014 nên chỉ dùng để mô tả năng lực, không dùng cho cấu trúc đề | A- |
| [W24] | TOPIK Ⅱ 쓰기 답안 작성 방법, exam.topik.go.kr (đã đọc toàn văn) | A |
| [ĐA-52], [ĐA-60] | 정답 및 채점기준표 phần Viết kỳ 52, 60 (đáp án mẫu và barem chi tiết), trong `exams/pbt/TOPIK_De_thi/TOPIK_II/` | A |
| [NIKL] | Viện Quốc ngữ Quốc gia (국립국어원), 2017 국제 통용 한국어 표준 교육과정 적용 연구(4단계): danh mục ngữ pháp 336 mục, từ vựng khoảng 10.600 từ chia cấp 1–6 (bản sửa 17/11/2020). Đây là chuẩn chương trình dạy, không phải danh sách ra đề TOPIK; cấp 1–6 của chuẩn này khớp cấp TOPIK | A |
| [NIKL-DICT] | 한국어기초사전 krdict.korean.go.kr: 50.000 từ, có cấp sao, có bản dịch tiếng Việt | A |
| [NIIED-ĐỀ] | topik.go.kr › 학습하기: 12 đề đã công bố (kỳ 35 đến 102), tải đề, đáp án, audio | A |
| [BGD] | Bộ Giáo dục Hàn Quốc, công bố 29/9/2026 (Kyunghyang, Hankook Ilbo, Etnews): cải tổ từ 2029, chế tài thiết bị AI | A |
| [ĐO] | Số đo trên đề thật trong `design-guide/pbt/` (độ dài đoạn, tỉ lệ từ cấp 1–2) | A (đo trực tiếp) |
| [TK] | `design-guide/pbt/chung.md` mục 4: thư viện phương án nhiễu do dự án rút từ đề thật | B |
| [GT] | Giáo trình *Tiếng Hàn tổng hợp dành cho người Việt Nam*, Sơ cấp 1 đến Cao cấp 6: chỉ dùng tên chủ đề trong mục lục | B |
| [YS] | Trường tiếng Hàn ĐH Yonsei (yskli.com): mỗi cấp chính quy 10 tuần, 200 giờ | B |
| [NC-GD] | Kim & Webb (2022), *Language Learning* 72(1): phân tích tổng hợp, học giãn cách hiệu quả hơn học dồn (hiệu ứng trung bình đến lớn). Nghiên cứu trên người học ngoại ngữ nói chung | B |
| [NC-SH] | Các nghiên cứu shadowing và chép chính tả trên người Hàn học tiếng Anh (English Teaching 65(3), 2010; Maeng & Kim 2022). Chưa có nghiên cứu tương tự trên người học tiếng Hàn | B |
| [UDEMY] | Khóa 합격특강 토픽2 듣기 (Darakwon, giảng viên từng dạy trường tiếng Yonsei) | B |
| [GV-BJS] | Cô 배정선, YouTube: giải câu 52 | B |
| [GV-SRK] | Super Real Korean (giáo viên người Hàn): Nghe câu 1–5, câu 54 | B |
| [GV-SCRIBD] | Kế hoạch lớp TOPIK của một giáo viên người Hàn (Scribd) | B |
| [WEB-TIQ] | topikiq.com, có dẫn tài liệu 원고지 사용법 của NIIED | C |
| [WEB] | aat.kr, loro.im, Code Camp, Easy Korean Chat, fromrisingsuntomorningcalm.com | C |
| [TT] | Trung tâm và người thi Việt Nam: tfocus, Han Sarang, thubong.home.blog, An Nhiên Korea | C |

## 4. Thông tin chung (đặt đầu mọi cẩm nang)

| | TOPIK I | TOPIK II |
|---|---|---|
| Phần thi | Nghe 30 câu, 40 phút · Đọc 40 câu, 60 phút | Nghe 50 câu, 60 phút · Viết 4 câu, 50 phút · Đọc 50 câu, 70 phút |
| Điểm | 200 | 300 |
| Cấp | 1: 80–139 · 2: 140–200 | 3: 120–149 · 4: 150–189 · 5: 190–229 · 6: 230–300 |

- Cấp xếp theo **tổng điểm**, không có điểm sàn từng phần. Phần mạnh bù được phần yếu. [CHUẨN]
- Dạng đề hiện tại giữ đến hết 2028. Từ 2029 áp dụng đề mới (AI ra đề và chấm, thi tại nhà cho cấp thấp). [BGD]

## 5. Đã loại khỏi cẩm nang

| Ý | Lý do |
|---|---|
| "Mỗi đoạn Nghe chỉ phát một lần" | Sai với TOPIK I và TOPIK II câu 21–50 [ĐỀ-ÂM] |
| "Dùng giờ trống phần Nghe để làm dàn ý Viết" | Chưa xác minh quy chế phòng thi cho phép |
| "Luyện nghe tốc độ 1,25" | Một nguồn hạng C, không có căn cứ |
| "Cấp 6 cần 8.000 từ" | Không có trong tiêu chí NIIED |
| Bảng số câu Nghe TOPIK II của blog 2014 | Thay bằng [CHUẨN] |
| "Đỗ TOPIK I trong 90 ngày" và các cam kết thời gian | Không có căn cứ, trái nguyên tắc đạo đức |
| Sách luyện thi bản PDF trên trang chia sẻ lậu | Vi phạm bản quyền |

## 6. Việc chưa làm

- Giáo viên bản ngữ thật chưa duyệt.
- Chưa mở bản gốc 원고지 사용법 của NIIED (dùng qua [WEB-TIQ]).
- Nghĩa tiếng Việt của danh mục ngữ pháp chưa thêm: 336 mục cần người duyệt, tránh dịch sai.
- Chưa có bộ thẻ đi kèm.
