#!/usr/bin/env python3
"""Tầng 2: tạo BẢN ĐỀ MÙ cho người giải độc lập (evals-vong1.md mục A.1).

  python3 skill/scripts/b5_make_blind_copy.py <mã đề> [--cau 12,39,50-52] [--so-de <thư mục exams/pbt>]

Đọc exams/pbt/<mã>/de-nhap.md, ghi exams/pbt/<mã>/vong1/ban-mu.md với nội dung đề nhưng KHÔNG có thông tin lộ đáp án:
  - bỏ phần ghi chú soạn đầu file và phần kịch bản tự sinh cuối file;
  - tiêu đề câu "### câu N (3점; khó; đáp án ③)" thành "### câu N (3점)" (bỏ mức khó và đáp án);
  - bỏ mọi dòng bắt đầu bằng "Nhiễu", "Đáp án đúng", "Chiến lược nhiễu", "Ghi chú:";
  - giữ nguyên câu lệnh, <보기>, khối [VOICE] (để "nghe" bằng chữ), khối [HÌNH] (để giải trên mô tả), phương án.
--cau: chỉ lấy các nhóm có chứa những câu này (giữ cả nhóm vì đoạn chung dùng chung); dùng khi chỉ test lại câu mới hoặc đã sửa.
In ra danh sách câu có trong bản mù. Không sửa de-nhap.md.
"""
import argparse, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
BD = "<!-- BẮT ĐẦU TỰ SINH -->"
NHOM = re.compile(r"^##\s+Nhóm\s+(\d+)(?:\s*[–-]\s*(\d+))?\s*$")
CAU = re.compile(r"^###\s+câu\s+(\d+)\s*\(([^;)]*)[^)]*\)\s*$")
BO = re.compile(r"^\s*(?:\*\*)?(Nhiễu|Đáp án đúng|Chiến lược nhiễu|Giải thích|Ghi chú\s*:)", re.I)


def parse_cau(s):
    out = set()
    for part in s.split(","):
        part = part.strip()
        if not part:
            continue
        m = re.fullmatch(r"(\d+)\s*-\s*(\d+)", part)
        if m:
            out.update(range(int(m.group(1)), int(m.group(2)) + 1))
        else:
            out.add(int(part))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--cau", default=None)
    ap.add_argument("--so-de", default=None)
    a = ap.parse_args()
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    src = os.path.join(d, "de-nhap.md")
    if not os.path.isfile(src):
        print(f"Không thấy {src}"); sys.exit(1)
    text = open(src, encoding="utf-8").read()
    if BD in text:
        text = text.split(BD)[0]
        text = re.sub(r"\n##\s+Kịch bản voice theo tệp.*\Z", "\n", text, flags=re.S)
    lines = text.split("\n")
    # bỏ phần đầu file đến trước nhóm đầu tiên
    first = next((i for i, l in enumerate(lines) if NHOM.match(l)), None)
    if first is None:
        print("Không thấy dòng '## Nhóm a–b' nào trong de-nhap.md"); sys.exit(1)
    lines = lines[first:]
    want = parse_cau(a.cau) if a.cau else None

    # tách theo nhóm
    groups, cur = [], None
    for l in lines:
        m = NHOM.match(l)
        if m:
            cur = {"a": int(m.group(1)), "b": int(m.group(2) or m.group(1)), "lines": []}
            groups.append(cur)
        cur["lines"].append(l)

    out = [f"# {a.ma_de}: bản đề mù (không đáp án, không mức khó, không chiến lược nhiễu)", ""]
    ncau = []
    for g in groups:
        if any(l.startswith("[VIẾT |") for l in g["lines"]):
            continue        # TOPIK II phần Viết: không có phương án để giải mù; người đọc nội dung duyệt đề bài và đáp án mẫu
        if want is not None and not any(g["a"] <= n <= g["b"] for n in want):
            continue
        in_code, buf = False, []
        for l in g["lines"]:
            if l.strip().startswith("```"):
                in_code = not in_code
                buf.append(l)
                continue
            m = CAU.match(l)
            if m:
                ncau.append(int(m.group(1)))
                buf.append(f"### câu {m.group(1)} ({m.group(2).strip()})")
                continue
            if BO.match(l):
                continue
            buf.append(l)
        out.extend(buf)
    res = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).rstrip() + "\n"
    # kiểm không còn rò rỉ
    for pat in (r"đáp án\s*[①②③④]", r"Nhiễu\s*:", r"Chiến lược nhiễu", r"Đáp án đúng", r"(?im)^\s*(?:\*\*)?Giải thích"):
        if re.search(pat, res):
            print(f"Còn rò rỉ ({pat}) trong bản mù, không ghi."); sys.exit(2)
    vd = os.path.join(d, "vong1")
    os.makedirs(vd, exist_ok=True)
    p = os.path.join(vd, "ban-mu.md")
    open(p, "w", encoding="utf-8").write(res)
    print(f"Đã ghi {p}: {len(ncau)} câu ({ncau[0] if ncau else '-'}–{ncau[-1] if ncau else '-'}).")
    print("Câu có trong bản mù:", ",".join(map(str, ncau)))


if __name__ == "__main__":
    main()
