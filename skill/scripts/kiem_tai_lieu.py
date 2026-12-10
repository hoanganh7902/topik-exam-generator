#!/usr/bin/env python3
"""Kiểm đường dẫn trong tài liệu: mọi đường dẫn `skill/...`, `standard/...`, `design-guide/...`, `vocab/...`, `tests/...` được ghi trong dấu backtick
ở SKILL.md, CLAUDE.md, README.md và skill/soan-song-song.md phải tồn tại. Báo đường dẫn không tồn tại (tài liệu trỏ tới file đã xóa/đổi tên).

  python3 skill/scripts/kiem_tai_lieu.py [--them <tệp.md> ...]

Bỏ qua đường dẫn có mẫu (`<mã>`, `*`) và các thư mục dữ liệu không đưa lên git (`exams/`, `ouput/`, `textbooks/`, `reference-docs/`).
Mã thoát 1 nếu có đường dẫn không tồn tại.
"""
import argparse, glob, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
DOCS = ["skill/SKILL.md", "CLAUDE.md", "README.md", "skill/soan-song-song.md"]
PATH = re.compile(r"`((?:skill|standard|design-guide|vocab|tests)/[\w./\-]+)`")
# đường dẫn được nhắc như thứ SẼ được sinh ra (đầu ra của một bước), không phải tệp có sẵn
SINH_RA = ("vocab/by-level/", "vocab/lessons.tsv", "vocab/.textbook-hash.tsv")


def kiem(docs, root=ROOT):
    loi = []
    for d in docs:
        p = os.path.join(root, d)
        if not os.path.isfile(p):
            loi.append((d, "(tài liệu không tồn tại)"))
            continue
        for path in sorted(set(PATH.findall(open(p, encoding="utf-8").read()))):
            if path.startswith(SINH_RA):
                continue
            q = os.path.join(root, path.rstrip("/"))
            if not os.path.exists(q) and not glob.glob(q):
                loi.append((d, path))
    return loi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--them", nargs="*", default=[])
    a = ap.parse_args()
    loi = kiem(DOCS + a.them)
    if not loi:
        print(f"Đạt: mọi đường dẫn trong {len(DOCS + a.them)} tài liệu đều tồn tại.")
        return 0
    print(f"{len(loi)} đường dẫn không tồn tại:")
    for d, p in loi:
        print(f"  {d}: {p}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
