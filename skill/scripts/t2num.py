#!/usr/bin/env python3
"""Quy ước đánh khóa câu cho đề TOPIK II (dùng chung cho các script kiểm).

TOPIK II đánh số Nghe 1-50, Đọc 1-50, Viết 51-54, nên số câu trùng giữa Nghe và Đọc.
SỐ CÂU PHẲNG (người dùng chốt 2026-12-03, để chuỗi evals dùng lại được): trong `de-nhap.md`, `khung.tsv` và mọi báo cáo,
TOPIK II đánh số liên tục
    Nghe  1-50   (số thật 1-50)
    Viết  51-54  (số thật 51-54)
    Đọc   55-104 (số thật 1-50; số phẳng = số thật + 54)
Cột `so_cau_de` của khung.tsv giữ số thật; đề in (PDF) và bộ thẻ Miwiz hiện số thật.
TOPIK I không đổi (Nghe 1-30, Đọc 31-70, không trùng).

Trong de-nhap.md của TOPIK II các phần cách nhau bởi dòng tiêu đề cấp 1:
    # PHẦN NGHE   /   # PHẦN VIẾT   /   # PHẦN ĐỌC
Tiêu đề câu là `### câu N (...)` với N là SỐ PHẲNG (Đọc 1 thật = câu 55); nhóm `## Nhóm 55–56`, khối `[VOICE | câu N]` và `[HÌNH | câu N ...]` cũng dùng số phẳng.
"""
import csv, re

DOC_OFFSET = 54
PART_RE = re.compile(r"^#\s+PHẦN\s+(NGHE|VIẾT|ĐỌC)\b.*$", re.M | re.I)


def part_of(name):
    s = name.strip().lower()
    if s.startswith("nghe"):
        return "nghe"
    if s.startswith("viết") or s.startswith("viet"):
        return "viet"
    return "doc"


def key(part, n):
    return n + DOC_OFFSET if part == "doc" else n


def part_from_key(k):
    return "doc" if k > DOC_OFFSET else ("viet" if k >= 51 else "nghe")


def real_no(k):
    return k - DOC_OFFSET if k > DOC_OFFSET else k


PART_RANGE = {"nghe": (1, 50), "viet": (51, 54), "doc": (55, 104)}


def out_of_range(part, n):
    lo, hi = PART_RANGE[part]
    return not lo <= n <= hi


def label(k, loai="T2"):
    """Nhãn hiển thị: TOPIK I 'câu 5'; TOPIK II 'Nghe 5', 'Đọc 5', 'Viết 51'."""
    if loai == "T1":
        return f"câu {k}"
    p = part_from_key(k)
    # luôn mở đầu bằng "câu <số phẳng>" để chuỗi evals (b5_run_evals.cau_of) lấy được số câu
    return f"câu {k}" + (f" (Đọc {real_no(k)})" if p == "doc" else "")


def is_nghe(k, loai="T1"):
    return k <= (30 if loai == "T1" else 50)


def load_khung(path, loai="T2"):
    """{khóa: dòng khung}. Mỗi dòng thêm '_so_that' (số câu trên đề) và '_part'."""
    out = {}
    with open(path, encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            n = int(r["so_cau"])
            p = part_of(r["ky_nang"]) if loai == "T2" else ("nghe" if n <= 30 else "doc")
            r["_so_that"], r["_part"] = int(r.get("so_cau_de") or n), p
            out[n] = r
    return out


def split_parts(text):
    """Cắt de-nhap.md T2 theo PHẦN. Trả [(part, đoạn văn)]; không có tiêu đề PHẦN thì [('nghe', text)]."""
    ms = list(PART_RE.finditer(text))
    if not ms:
        return [("nghe", text)]
    res = []
    for i, m in enumerate(ms):
        res.append((part_of(m.group(1)), text[m.end(): ms[i + 1].start() if i + 1 < len(ms) else len(text)]))
    return res


def ouput_dir(root, ma_de, base=None):
    """Thư mục file cuối của một đề. Mặc định ouput/Topik1/<mã> hoặc ouput/Topik2/<mã> (người dùng tách thư mục 2026-12-03);
    nếu thư mục cũ ouput/<mã> còn tồn tại mà thư mục mới chưa có thì dùng thư mục cũ. `base` (--ouput) cho thì dùng base/<mã>."""
    import os
    if base:
        return os.path.join(base, ma_de)
    mới = os.path.join(root, "ouput", "Topik2" if "-T2-" in ma_de else "Topik1", ma_de)
    cũ = os.path.join(root, "ouput", ma_de)
    return cũ if (os.path.isdir(cũ) and not os.path.isdir(mới)) else mới
