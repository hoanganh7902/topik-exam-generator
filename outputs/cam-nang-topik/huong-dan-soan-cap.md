# Hướng dẫn soạn bài Sổ tay TOPIK II theo cấp (dùng chung cho cấp 4, 5, 6)

ROOT = `/Users/jessikaa/MIWIZ/topik-exam-generator`, CN = `ROOT/outputs/cam-nang-topik`. Làm việc bằng tiếng Việt, ví dụ bằng tiếng Hàn.

**Ưu tiên (người dùng chốt):** 1) đạt chuẩn, 2) đúng đắn và đạo đức, 3) chi tiết.

Mỗi bài = MỘT cấp + MỘT dạng câu. Không gộp cấp, không gộp dạng. Bài cấp N là bài RIÊNG cho người nhắm cấp N.

## 1. Tham chiếu để bám khung (đọc trước khi viết)

- Bài mẫu đã duyệt: `CN/topik1/cap1-nghe-cau1-4.json` (và `.md`).
- Bài cấp 3 CÙNG DẠNG với bài bạn viết: `CN/topik2/cap3-<kỹ năng>-<câu>.json` (tên cùng dạng, chỉ khác số cấp). Đọc để bám khung và giọng văn. **KHÔNG chép câu mẫu, KHÔNG dùng lại chủ đề của các câu mẫu cấp 3 và cấp thấp hơn** (tra bằng `grep` trong `CN/topik2/*.json`).
- `CN/dung_html.py`: các khối hợp lệ `h3, h4, p, meo, tranh, nen, vidu, chuy, tim, bang, hoithoai, doan`. Khối `doan`: `{"loai":"doan","tieu_de":..,"chu":.. (cho phép <br>),"hoi":..,"pa":[..]}`.

## 2. Nguồn bắt buộc

- `ROOT/standard/pbt/PBT-standard.md` (số câu, điểm, bản đồ dạng câu) và `ROOT/design-guide/pbt/topik2-nghe.md | topik2-doc.md | topik2-viet.md` (câu lệnh chuẩn NGUYÊN VĂN, lượt thoại, độ dài, tỉ lệ từ vựng, loại câu hỏi từng câu, họ nhiễu). `ROOT/design-guide/pbt/chung.md` mục 4: thư viện phương án nhiễu theo họ; mục "Bẫy" phải lấy đúng họ của dạng câu.
- Cẩm nang tổng của kỹ năng: `CN/03-topik2-nghe.md`, `CN/04-topik2-doc.md`, `CN/05-topik2-viet.md`: mục tiêu theo cấp (mục A2, A3, A4), lộ trình, cách luyện, mẹo. Tái dùng, không mâu thuẫn. Nhãn nguồn: `CN/00-muc-luc-va-nguon.md` mục 3.
- Văn phong Miwiz: `ROOT/skill/miwiz/tham-khao/anti-ai-writing-style.md` (từ cấm, giải thích ngữ pháp tối đa 2 câu theo khuôn "dùng khi + không dùng khi", câu ví dụ ngắn, không chấm than, in đậm chỉ cho tên cấu trúc và từ khóa).
- Ngữ pháp theo cấp: `CN/du-lieu/nikl-ngu-phap-cap.tsv` (cột 3 là cấp). **Script KHÔNG kiểm cấp ngữ pháp, bạn phải tự đối chiếu danh mục.** Quy tắc: câu mẫu dùng ngữ pháp ≤ cấp N; ngữ pháp cấp N+1 chỉ khi bài cần và phải giải thích trong mục ngữ pháp; không dùng ngữ pháp cấp N+2 trở lên. Lưu ý đã gặp: các dạng định ngữ trích dẫn `-는다는, -자는, -이라는` bị danh mục xếp cấp 6.
- Từ vựng theo cấp: `CN/du-lieu/nikl-tu-vung-cap.tsv`. Nghĩa tiếng Việt: `python3 -I CN/du-lieu/tra_krdict.py ROOT/vocab/krdict_han_viet.jsonl "từ1|từ2|-어미"`. **Bản chuyển đổi KRDICT có mục lệch nghĩa** (đã gặp: 이다, 날짜, 더, 찍다, 여보세요, 필요, 약속, 혹시, 별로, 주춤, 대상, 조사, 섭섭하다...). Luôn kiểm; lệch hoặc thiếu thì tự viết nghĩa đúng và ghi vào ghichu "Miwiz soạn, cần duyệt".
- Từ ngoài danh mục NIKL có lý do giữ: xem `CN/du-lieu/ngoai-danh-muc.tsv` (đừng sửa tệp này; ghi từ bạn dùng vào ghichu kèm lý do).

## 3. Trần từ vựng (`tran_tu_vung` trong hero)

Script `kiem_bai.py` cho phép từ cấp ≤ `tran_tu_vung` (giá trị từ N đến N+1). **Mọi từ có cấp trên N dùng trong câu mẫu phải có trong một bảng từ vựng của bài, kèm nghĩa**, nếu không script chặn. Từ cấp trên trần bị chặn. Tên tệp phải chứa `capN`.

## 4. Khung mỗi bài (mục h3 phải chứa các cụm)

`meo` "💡 Cách dùng" → "🧭 Bản đồ bài học" → "🎯 Mục tiêu cấp N" → "📋 Dạng câu trong đề" → "🔑 Công thức ..." → mục từ vựng (kèm nghĩa) → "📐 Ngữ pháp ..." → "⚠️ Bẫy hay gặp" (bài Viết dùng "⚠️ Lỗi bị trừ điểm") → "✍️ Câu mẫu 1 ..." → "✍️ Câu mẫu 2 ..." (nên có câu mẫu 3) → "🗓️ Luyện mỗi ngày ..." → dòng nguồn nhỏ → `meo` cuối "🎯 Bộ thẻ đính kèm: ... (đề xuất N thẻ, chưa tạo)".

Hero: `"nhan": "CẨM NANG TOPIK II · CẤP N · NGHE|ĐỌC|VIẾT"`, `"ten": "Câu X–Y: <Dạng>"`, `"thong_ke"`, `"ten_miwiz"`, `"tran_tu_vung"`.
`ten_miwiz` = tên của bài cấp 3 cùng dạng (tra trong `CN/topik2/da-dang.json`), thay "cấp 3" bằng "cấp N". Ví dụ: "Chọn tranh (Nghe 1–2) · TOPIK II cấp 4".

**Mục tiêu cấp N phải nói thật:** số câu đúng cần có (lấy từ mục A2 của cẩm nang tổng), vùng câu nên làm chắc, nhóm nào cấp N chưa cần chắc hết, cách lấy thêm điểm; không bỏ trống; không hứa đỗ hay điểm số. Không viết "TOPIK không trừ điểm câu sai" (chưa có nguồn), chỉ nói bỏ trống chắc chắn 0 điểm.

## 5. Quy tắc câu mẫu (rút ra từ cấp 3)

- Tự soạn, KHÔNG chép đề thật, **không mở** `ROOT/exams/pbt/TOPIK_De_thi/` (ngoại lệ bài Viết, xem mục 6).
- Câu lệnh chuẩn nguyên văn theo design-guide; dùng dạng lịch sự của đề thật: `쓰십시오`, `쓰지 마십시오`, `고르십시오`, `답하십시오` (không dùng `쓰시오`).
- Đúng MỘT đáp án; **không phương án sai nào có thể bị cãi là đúng**; giải thích mỗi phương án sai bằng một bẫy thật của họ nhiễu. Đổi vị trí đáp án giữa các câu mẫu.
- Bài Nghe 21–50: câu giới thiệu loại bài ("다음은 대담입니다. 잘 듣고 물음에 답하십시오.") đặt TRƯỚC lời thoại (trong `tieu_de`), câu hỏi đặt sau.
- Sự thật (số liệu, ngày tháng, khoa học, lịch sử) phải đúng; không bịa nghiên cứu hay tên người. Nghi ngờ thì đổi sang nội dung hư cấu hợp lý và nói rõ là ví dụ.
- Tiếng Hàn tự nhiên như người bản ngữ (kính ngữ đúng, văn phong đúng thể loại); không chắc thì viết đơn giản hơn.
- Bài không có ảnh: tranh mô tả bằng chữ tiếng Việt trong phương án; đồ thị, biểu đồ bằng khối `bang` với số liệu nhất quán.
- Đạo đức: không hứa đỗ; chỉ dẫn đề chính thức topik.go.kr, đề luyện Miwiz, nguồn miễn phí hợp pháp (누리-세종학당); không dẫn tài liệu lậu; nhắc dùng AI khi luyện chỉ để soát lỗi, mang thiết bị AI vào phòng thi bị cấm thi.

## 6. Riêng bài Viết

Được đọc để rút quy tắc (không chép nguyên đề hay bài mẫu): `pdftotext -layout ROOT/exams/pbt/TOPIK_De_thi/TOPIK_II/Bo_tro/Huong_dan_viet_TOPIK_II_2017.pdf -` và đáp án Viết kỳ 52, 60 (`Ky_52`, `Ky_60`, tệp `Dap_an_*.pdf` có chữ 쓰기). Chủ đề đã có trong đề thật hoặc bài cấp 3 thì không dùng lại (집들이, 칭찬, 인터넷의 장단점, 환경오염, 자전거, 조기 교육, 아이를 낳는 것, 의사소통, 출입증, 음악 치료, 대학생 아르바이트, 독서, 걷기 운동, 직장인 점심시간, 낮잠, 물 마시기). Bài mẫu 53: 200–300 자, 54: 600–700 자; đếm bằng script theo cách NIIED (tính cả dấu cách, ghi rõ trong bài).

## 7. Kiểm và dựng (bắt buộc từng bài)

1. `cd ROOT && PYTHONPATH=.runtime/topik-macos-py39/lib /usr/bin/python3 outputs/cam-nang-topik/kiem_bai.py outputs/cam-nang-topik/topik2/<tệp>.json` → sửa đến khi ĐẠT. Cảnh báo "không có trong danh mục": từ nội dung thật thì thay; gốc tính từ bị tách hoặc từ trong `ngoai-danh-muc.tsv` thì giữ và ghi lý do trong ghichu.
2. `cd ROOT && python3 -I outputs/cam-nang-topik/dung_html.py outputs/cam-nang-topik/topik2/<tệp>.json` (CHỈ chạy trên tệp của bạn, không chạy vòng lặp trên thư mục).
3. `CN/topik2/<tên>.ghichu.md`: nguồn từng phần, câu tự soạn cần giáo viên bản ngữ duyệt, KRDICT lệch đã sửa, phương án có thể gây tranh cãi.

## 8. Không được

Không sửa `dung_html.py`, `kiem_bai.py`, `dang_miwiz.py`, `doi_thumb.py`, `du-lieu/`, tệp `00`–`05`, `standard/`, `design-guide/`, thư mục `topik1/`, các tệp `topik2/` không thuộc nhóm của bạn, tệp `thumb*/`. Không đăng Miwiz, không commit, không đọc `.env`.

## 9. Báo cáo cuối (dưới 300 từ)

Danh sách tệp, kết quả kiểm, cảnh báo còn giữ và lý do, điểm cần người duyệt (phương án dễ tranh cãi, nghĩa tự viết, sự thật cần xác minh), câu hỏi nào bạn không chắc.
