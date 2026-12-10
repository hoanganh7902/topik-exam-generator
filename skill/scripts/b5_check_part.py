#!/usr/bin/env python3
"""Kiểm J1 (câu cùng ý với đề khác trong sổ đề) cho MỘT PHẦN soạn song song, trước khi gộp `parts/` thành `de-nhap.md`.

  python3 skill/scripts/b5_check_part.py <mã đề> <phần> [--so-de <thư mục exams/pbt>] [--nguong 0.45]
  ví dụ: python3 skill/scripts/b5_check_part.py PBT-T2-0012 doc-b      (hoặc đường dẫn tệp .md)

Dùng lại nguyên b5_check_similar.py (không sửa nó): dựng thư mục tạm chỉ chứa phần soạn làm `de-nhap.md`
của đề đang soạn, cùng khung.tsv, cạnh liên kết tới mọi đề khác trong sổ; báo cáo in ra màn hình, không ghi vào exams/.
Mục đích: tác nhân soạn thấy câu trùng đề cũ NGAY khi soạn xong phần của mình, khỏi chờ lượt evals vòng 1.
Lưu ý: tỉ lệ 20% của J1 tính trên cả đề; ở đây số câu chỉ là một phần nên ngưỡng "tối đa" của từng đề
do b5_check_similar tính theo số câu của phần (chặt hơn). Chỉ dùng danh sách CẶP NGHI NGỜ để sửa, không dùng kết luận ĐẠT/KHÔNG.
Mã thoát: 0 = không có cặp nghi ngờ, 1 = có cặp nghi ngờ.
"""
import argparse, glob, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("phan", help="tên phần trong parts/ (không cần .md) hoặc đường dẫn tệp")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--nguong", type=float, default=0.45)
    a = ap.parse_args()
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    src_dir = os.path.join(root, a.ma_de)
    p = a.phan if os.path.isfile(a.phan) else os.path.join(src_dir, "parts", a.phan if a.phan.endswith(".md") else a.phan + ".md")
    if not os.path.isfile(p):
        sys.exit(f"Không thấy phần soạn: {p}")
    with tempfile.TemporaryDirectory() as tmp:
        so_dang_soan = 0
        for name in os.listdir(root):
            d = os.path.join(root, name)
            if name == a.ma_de or not os.path.isdir(d):
                continue
            parts = sorted(glob.glob(os.path.join(d, "parts", "*.md")))
            if not os.path.isfile(os.path.join(d, "de-nhap.md")) and parts:
                # đề khác ĐANG SOẠN SONG SONG (mới có parts/, chưa gộp): ghép các phần thành de-nhap.md tạm để so trùng ý (2026-12-07)
                dd = os.path.join(tmp, name)
                os.makedirs(dd)
                with open(os.path.join(dd, "de-nhap.md"), "w", encoding="utf-8") as fh:
                    fh.write("\n\n".join(open(x, encoding="utf-8").read() for x in parts))
                if os.path.isfile(os.path.join(d, "khung.tsv")):
                    shutil.copy(os.path.join(d, "khung.tsv"), os.path.join(dd, "khung.tsv"))
                so_dang_soan += 1
            else:
                os.symlink(d, os.path.join(tmp, name))
        cur = os.path.join(tmp, a.ma_de)
        os.makedirs(cur)
        shutil.copy(p, os.path.join(cur, "de-nhap.md"))
        if os.path.isfile(os.path.join(src_dir, "khung.tsv")):
            shutil.copy(os.path.join(src_dir, "khung.tsv"), os.path.join(cur, "khung.tsv"))
        r = subprocess.run([sys.executable, os.path.join(HERE, "b5_check_similar.py"), a.ma_de, "--so-de", tmp,
                            "--nguong", str(a.nguong)], capture_output=True, text=True)
        rep = os.path.join(cur, "bao-cao-cung-y.md")
        txt = open(rep, encoding="utf-8").read() if os.path.isfile(rep) else (r.stdout + r.stderr)
    # chỉ in các đề có cặp nghi ngờ (báo cáo đầy đủ rất dài khi sổ có hàng chục đề)
    out, so_cap, hien = [], 0, False
    for blk in txt.split("\n## ")[1:]:
        if "\n### câu" in blk:
            so_cap += blk.count("\n### câu")
            out.append("## " + blk.rstrip())
    print(f"Phần {a.phan}: {so_cap} cặp nghi ngờ (ngưỡng {a.nguong}; so với {txt.count('## So với')} đề trong sổ, trong đó {so_dang_soan} đề đang soạn song song).")
    print("\n\n".join(out))
    if so_cap:
        print("\nSửa các câu của phần này có cặp nghi ngờ nếu đúng là cùng ý (cùng tình huống, thông tin, đáp án).")
    sys.exit(1 if so_cap else 0)


if __name__ == "__main__":
    main()
