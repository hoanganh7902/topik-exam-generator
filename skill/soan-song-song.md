# Soạn một đề song song bằng nhiều tác nhân (đã dùng cho PBT-T2-0001, 2026-12-03)

Dùng khi đề lớn (TOPIK II có 104 câu). Mỗi tác nhân soạn một phần ra file riêng trong `exams/pbt/<mã>/parts/`, tự kiểm, rồi gộp. Mọi tác nhân dùng model sonnet (người dùng chốt).

## 1. Chuẩn bị (người điều phối)

1. Cấp mã, dựng khung (`b1_init_exam.py --reserve`, `b2_build_frame.py ... --out exams/pbt/<mã>/khung.tsv`), `b4_vocab_hint.py`.
2. Chia phần và **phân chủ đề trước** để không trùng. TOPIK II (số câu phẳng, xem `t2num.py`):

   | File | Câu phẳng | Nội dung |
   |---|---|---|
   | `nghe-a.md` | 1–30 | đời sống, nhà trường, công sở |
   | `nghe-b.md` | 31–50 | giáo dục, xã hội, khoa học, văn hóa |
   | `viet.md` | 51–54 | thư/thông báo, đoạn giải thích, đồ thị, nghị luận |
   | `doc-a.md` | 55–79 (Đọc 1–25) | đời sống, thông báo, tùy bút |
   | `doc-b.md` | 80–104 (Đọc 26–50) | bài báo, văn học, nghị luận |

   Mỗi tác nhân nhận danh sách chủ đề KHÔNG được dùng (của các phần còn lại). TOPIK I: chia theo nhóm câu tương tự, tên file tùy ý.

## 2. Lời giao việc cho một phần (điền chỗ trong ngoặc)

> Bạn soạn <PHẦN, khoảng câu> của đề <mã>, ghi vào `exams/pbt/<mã>/parts/<file>.md`; không đụng file nào khác của đề (không tạo hay sửa de-nhap.md).
> Đọc: `design-guide/pbt/chung.md`, `design-guide/pbt/<topik2-nghe|topik2-doc|topik2-viet>.md` (đúng phần của bạn), `exams/pbt/<mã>/khung.tsv` (điểm, mức khó, đáp án đúng, `do_dai_muc_tieu`: PHẢI đúng), `tu-goi-y.md`, `skill/SKILL.md` mục "Định dạng kịch bản" và một đề mẫu cũ (chỉ xem cách viết).
> Định dạng: chỉ các khối `## Nhóm a–b`, không có dòng `# PHẦN`; số câu là số phẳng; mỗi câu `### câu N (2점; <mức khó>; đáp án ①)`, phương án một dòng, `Nhiễu:`.
> Chủ đề của bạn: <...>. Tránh: <chủ đề của các phần khác>. Không tên thật, thương hiệu, chủ đề cấm.
> Kiểm sau MỖI nhóm trong thư mục tạm `/tmp/<tên>/<mã>/` (bản sao khung.tsv và de-nhap.md = dòng `# PHẦN ...` + phần của bạn): `python3 skill/scripts/b5_check_structure.py <mã> --so-de /tmp/<tên> --cau nghe:a-b|doc:a-b|viet:51-54|all`, sửa đến khi 0 lỗi; cuối cùng `b5_check_extra.py` và `b5_check_grammar.py`. Độ dài phải đếm bằng script, không ước lượng.
> Báo cáo cuối ngắn: nhóm đã soạn, kết quả script, chủ đề từng câu, việc chưa làm. Không chép lại nội dung đề.

## 3. Gộp và kiểm toàn đề

1. `python3 skill/scripts/b4_gop_phan.py <mã>` ghi `de-nhap.gop.md` (báo trùng số câu, số câu ngoài khoảng phần; nối nhóm bị chia đôi giữa hai file, ví dụ `## Nhóm 79–81` rồi `## Nhóm 80–81`). Kiểm kỹ rồi `--ghi-de` để ghi thẳng `de-nhap.md`.
2. `python3 skill/scripts/b4_gen_scripts.py <mã>` (kịch bản voice, ước lượng audio), `b5_check_structure.py <mã> --cau all`, `b5_check_extra.py`, `b5_check_grammar.py`.
3. `python3 skill/scripts/b5_check_chu_de.py <mã>`: kiểm trùng chủ đề giữa các nhóm (hai nhóm dùng chung từ 3 danh từ đặc trưng, hoặc một danh từ ở từ 5 nhóm).
4. Sang evals vòng 1 (`b5_round.py`). `gom` tự dựng `vong1/luot/sua-loi.md` khi đã có lỗi CHẶN mà đợt 2 chỉ còn phân xử.

## 4. Bài học

- Phân chủ đề trước; nếu không, giấc ngủ lặp ở 4 nhóm, "đồ gốm" lặp giữa Nghe và Đọc.
- Hai tác nhân sửa song song cùng một file dễ ghi đè nhau: giao theo nhóm câu khác nhau và dùng Edit nhỏ, hoặc sửa tuần tự.
- Tác nhân tự thêm quy ước khi gặp tình huống mới (ví dụ dòng `**Câu giới thiệu:**`): đọc báo cáo của từng phần trước khi gộp.
