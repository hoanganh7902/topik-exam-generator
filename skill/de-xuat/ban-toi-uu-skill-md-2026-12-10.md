# Đề xuất tối ưu `skill/SKILL.md` (2026-12-10, CHỜ DUYỆT)

Chưa sửa gì. Mọi con số kích thước là ước tính từ lần đọc ngày 2026-12-10 (SKILL.md hiện 39,7 KB, 193 dòng), chưa đo sau khi sửa.

## 1. Mục tiêu và nguyên tắc

- `SKILL.md` chỉ còn là **bản đồ quy trình**: bước nào, chạy lệnh gì, khi nào coi là đạt, và phải đọc file nào khi làm bước đó. Mục tiêu khoảng **20–22 KB** (từ 39,7 KB).
- **Không mất quy tắc nào**: mỗi quy tắc hoặc lệnh bị lược khỏi `SKILL.md` phải (a) đã có ở file khác, hoặc (b) được chuyển nguyên văn sang file mới, hoặc (c) là vết tích/lỗi thời (xem mục 3).
- Không đụng `standard/`, `design-guide/`, `skill/evals/` và không sửa script (chỉ cập nhật đường dẫn nhắc tới `SKILL.md`). Nếu cần sửa các file đó thì hỏi riêng.
- Làm từng bước nhỏ, mỗi bước một commit, có kiểm bằng máy.

## 2. Ba phát hiện cần sửa vì đang SAI (không chỉ là dài)

1. **Mâu thuẫn quy tắc upload.** `SKILL.md` nguyên tắc 6 ghi "Không upload khi người dùng chưa xác nhận" và dòng "Không được đánh đổi chất lượng" ghi "không bỏ xác nhận trước khi upload". Từ 2026-12-10 người dùng chốt **tự đẩy** (`pipeline.py` nối b10_deck, b11_miwiz). Cần sửa thành: không giao đề khi chưa qua evals vòng 1 và vòng 2 phần máy; Miwiz tự đẩy theo CLAUDE.md mục 2 bước 5.
2. **Mâu thuẫn khóa ảnh AI.** Mục sandbox ghi lấy khóa từ skill `nano-banana`, đặt vào `IMAGE_API_KEY` và "không ghi vào file". Hiện khóa nằm ở `skill/.image.env` (ngoại lệ do người dùng cho phép, CLAUDE.md mục 5). Cần thống nhất theo CLAUDE.md.
3. **Phần cài đặt sandbox lỗi thời.** "Mỗi phiên mới cần `pip install edge-tts kiwipiepy`" trái với thực tế (đã có `skill/.pylibs`, dùng `PYTHONPATH=skill/.pylibs`). Ngoài ra `vocab/master.tsv` ở Phần A trỏ tới file không tồn tại.

## 3. Xóa hẳn (an toàn, không mất quy tắc)

| Chỗ | Lý do |
|---|---|
| Đoạn "Trạng thái (2026-12-03)" ở đầu file | Báo cáo tiến độ cũ; tình trạng thật lấy bằng `day-de-len-miwiz.py hien-trang` |
| Bước 6 và bước 3 trong bảng (giữ một dòng "bước 3, 6 không còn, giữ số để khỏi đánh số lại") | Chỉ là chỗ giữ số; CLAUDE.md mục 2 đã ghi |
| "Không có bước so hash ở Phần B (đã bỏ 2026-11-27)" | Ghi lại thứ đã bỏ |
| "Bước chưa có công cụ (7, 8, 9): nếu thiếu thì bỏ qua…" và câu tương tự ở mục "Không được đánh đổi" | Cả ba bước đã có script |
| Nhãn tiến độ trong ô bảng ("đã làm cho TOPIK I (2026-12-02…, PBT-T1-0001…)", "mới thử bằng đề giả") | Nhật ký; giữ lệnh, bỏ nhãn |
| Câu "người dùng duyệt một lần duy nhất" trong đoạn định dạng kịch bản | Trái quy tắc hiện tại (không còn bước người dùng duyệt) |
| "Lưu ý vận hành tối ưu": mục 8 (chọn model theo việc), 9 (batch), và các mục trùng CLAUDE.md/bước 5 (1, 4, 5, 6, 10, 11); đoạn mở về giá token | Mục 8 trái quy tắc "tác nhân chỉ dùng sonnet"; mục 9 không dùng; còn lại trùng. Giữ lại 5–6 ý: chỉ đọc đúng file cần, cache phần cố định ở đầu prompt, sửa và test theo câu, vòng 2 hai tầng, ghi kết quả trung gian ra file, không chép lại cả đề trong báo cáo |
| Nguyên tắc bất biến số 8–11 (Miwiz, Công khai, kiểm từng thẻ, file cuối) | Trùng CLAUDE.md mục 3 và 3a; thay bằng một dòng trỏ |
| Ghi chú T2: dòng "Tên bài học Miwiz" và dòng "Soạn song song" | Trùng CLAUDE.md mục 3 và `soan-song-song.md` |

Dự kiến giảm khoảng **8–10 KB** (còn khoảng 30 KB).

## 4. Chuyển nguyên văn sang file mới (không xóa)

| Nội dung | Từ `SKILL.md` | Sang | Dự kiến |
|---|---|---|---|
| Định dạng kịch bản trong bản nháp: khối `[VOICE]`, `[HÌNH]` loại A–E, `[VIẾT]`, quy tắc kịch bản đủ trước khi tạo voice, quy ước số ký tự Viết, **cộng** ghi chú T2 về số câu phẳng, `# PHẦN`, `**Câu giới thiệu:**` | mục "Định dạng kịch bản" và "Ghi chú riêng TOPIK II" | `skill/dinh-dang-ban-nhap.md` (mới) | ~8 KB |
| Phần A xây dựng kho từ vựng và design-guide | mục "Phần A" | `skill/xay-dung-kho.md` (mới) | ~3 KB |

Cả hai chỉ đọc khi cần: định dạng kịch bản khi soạn (bước 3–4), Phần A khi người dùng yêu cầu học lại giáo trình. `SKILL.md` chỉ giữ một dòng trỏ, và mỗi dòng bước liên quan ghi **"PHẢI đọc … khi làm bước này"** (như đã làm với `soan-song-song.md`).

## 5. Cấu trúc `SKILL.md` sau khi sửa

1. Frontmatter (giữ nguyên) và một đoạn mở ngắn.
2. Đầu vào và đầu ra (~0,7 KB).
3. Nguyên tắc bất biến, còn khoảng 7 mục (~1,6 KB): giữ 1 đến 5; sửa 6 (mục 2.1); giữ mục bảo mật; một dòng trỏ CLAUDE.md mục 3 và 3a cho Miwiz và file cuối.
4. Bảng 10 bước, mỗi bước các cột: **Việc | Lệnh | Đạt khi | PHẢI đọc** (~7 KB; hiện 24 KB cho cả Phần B).
5. Vòng lặp bước 4–5 dạng danh sách (~1,2 KB); ô bước 5 trong bảng rút còn vài dòng trỏ vào danh sách này và `skill/evals/`.
6. Lưu ý vận hành (5–6 ý, ~1 KB) và sandbox (4 dòng đã sửa theo mục 2, ~0,5 KB).
7. Ý đã loại và việc chưa làm của evals (giữ, ~1,7 KB) và "Việc skill không làm".

Ước tính tổng: **khoảng 20–22 KB**, cộng hai file tham chiếu mới (~11 KB) chỉ đọc khi cần.

## 6. Cách bảo đảm không mất gì và không gãy liên kết

1. **Sổ quy tắc trước khi sửa.** Chạy script trích từ bản `SKILL.md` hiện tại: mọi câu có "người dùng chốt", mọi dòng lệnh trong dấu backtick, mọi đường dẫn file. Sau khi sửa, script kiểm từng mục còn xuất hiện ở đâu đó trong `SKILL.md`, CLAUDE.md, `soan-song-song.md` hoặc hai file mới; mục nào mất thì liệt kê để tôi và bạn quyết định (xóa có chủ ý hay phải đưa lại).
2. **Script kiểm đường dẫn** (`skill/scripts/kiem_tai_lieu.py`, có test): quét `SKILL.md`, CLAUDE.md, `soan-song-song.md` và hai file mới, báo mọi đường dẫn `skill/...`, `standard/...`, `design-guide/...` không tồn tại. Chạy trong `run_tests.py` để lần sau tài liệu trỏ tới file đã xóa sẽ lộ ngay.
3. **Cập nhật mọi chỗ trỏ vào mục bị chuyển.** Các nơi đang nhắc `SKILL.md` mục "Định dạng kịch bản" (`soan-song-song.md`, `b4_gen_scripts.py`, `b7_make_chart_images.py`, `skill/evals/evals-topik2.md`) phải trỏ sang `skill/dinh-dang-ban-nhap.md`. `skill/evals/` chỉ sửa đường dẫn trích dẫn nếu bạn đồng ý.
4. Mỗi bước một commit; có thể quay lại bằng `git revert`.

## 7. Thứ tự thực hiện (mỗi bước dừng chờ bạn xem)

1. Script kiểm đường dẫn và sổ quy tắc (không sửa tài liệu).
2. Sửa 3 điểm sai (mục 2) và xóa các mục ở mục 3; đưa bản so sánh.
3. Tách `dinh-dang-ban-nhap.md`, cập nhật các chỗ trỏ.
4. Tách `xay-dung-kho.md`.
5. Viết lại bảng 10 bước gọn và gộp vòng lặp bước 4–5.
6. Chạy sổ quy tắc, kiểm đường dẫn, toàn bộ test; báo kích thước thật.

## 8. Rủi ro còn lại

- Tách ra nhiều file nên phiên mới phải mở thêm file mới đủ thông tin. Cách giảm: dòng "PHẢI đọc" ở từng bước và dòng nhắc trong CLAUDE.md mục 2.
- Khi rút bảng có thể lược mất sắc thái. Cách giảm: sổ quy tắc (mục 6.1) và bạn xem bản so sánh ở bước 2 và 5.
- Chưa đọc kỹ từng ô của bảng bước 1–2, 7–10 (mỗi ô dài 0,5–2 KB); lúc làm bước 5 sẽ đọc từng ô và chỉ lược nhãn tiến độ, giữ lệnh.

## 9. Việc cần bạn quyết định

1. Đồng ý cách sửa quy tắc upload ở mục 2.1 (không giao khi chưa qua evals và vòng 2 máy; tự đẩy theo CLAUDE.md).
2. Khóa ảnh AI: theo CLAUDE.md (`skill/.image.env`).
3. Có đồng ý tách hai file mới `dinh-dang-ban-nhap.md` và `xay-dung-kho.md` không.
