#!/usr/bin/env python3
"""A1d: rút "mẫu đuôi từ, vĩ tố" theo từng quyển giáo trình để biết mẫu ngữ pháp nào xuất hiện đầu tiên ở quyển nào.

  python3 skill/scripts/a1d_grammar_levels.py [--sach 1,2,3,4,5,6] [--toi-thieu 2]
  (KHÔNG dùng -I: cần kiwipiepy; pip install kiwipiepy)

Cách làm: đọc textbooks/extracted/book<N>_main.txt (quyển n = cấp n), lấy các dòng có tiếng Hàn, phân tích hình thái bằng
kiwipiepy, gom mỗi CHUỖI đuôi liên tiếp (EP, EF, EC, ETN, ETM, kèm danh từ phụ thuộc hoặc động từ bổ trợ liền sau, ví dụ
"ㄹ+수+있") thành một "mẫu". Ghi vocab/grammar_patterns.tsv: mẫu, quyển đầu tiên xuất hiện (với số lần >= --toi-thieu),
và số lần ở từng quyển. Quyển đầu tiên > 2 nghĩa là mẫu chưa được dạy ở cấp 1–2.
Giới hạn: dữ liệu rút từ văn bản trích xuất (có nhiễu OCR, bảng biểu), nên chỉ dùng để CẢNH BÁO, không phải danh mục chính thức.
"""
import argparse, os, re, sys
from collections import Counter, defaultdict

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
E_TAGS = {"EP", "EF", "EC", "ETN", "ETM"}
HAN = re.compile(r"[가-힣]")


def patterns_of(tokens):
    """tokens: danh sách (form, tag). Trả về danh sách mẫu (chuỗi) trong câu."""
    out, i, n = [], 0, len(tokens)
    while i < n:
        if tokens[i][1] in E_TAGS:
            j = i
            while j < n and tokens[j][1] in E_TAGS:
                j += 1
            run = [t[0] for t in tokens[i:j]]
            # kèm tối đa 2 token liền sau nếu là danh từ phụ thuộc hoặc động từ/tính từ bổ trợ (vd ㄹ 수 있다, 고 싶다)
            k = j
            while k < n and k < j + 2 and tokens[k][1] in ("NNB", "VX"):
                run.append(tokens[k][0])
                k += 1
            out.append("+".join(run))
            i = max(k, j)
        else:
            i += 1
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sach", default="1,2,3,4,5,6")
    ap.add_argument("--toi-thieu", type=int, default=2, help="số lần tối thiểu trong một quyển để tính là có xuất hiện")
    a = ap.parse_args()
    try:
        from kiwipiepy import Kiwi
    except Exception:
        sys.exit("Thiếu kiwipiepy: pip install kiwipiepy")
    kiwi = Kiwi()
    cnt = defaultdict(Counter)  # mẫu -> {quyển: số lần}
    for b in [int(x) for x in a.sach.split(",")]:
        p = os.path.join(ROOT, "textbooks", "extracted", f"book{b}_main.txt")
        if not os.path.exists(p):
            print("bỏ qua, thiếu", p)
            continue
        lines = []
        for l in open(p, encoding="utf-8", errors="ignore"):
            l = l.strip()
            if len(HAN.findall(l)) >= 4:
                lines.append(l[:300])
        n = 0
        for res in kiwi.analyze(lines, top_n=1):
            toks = [(t.form, t.tag) for t in res[0][0]]
            for pat in patterns_of(toks):
                cnt[pat][b] += 1
            n += 1
        print(f"quyển {b}: {n} dòng")
    books = sorted({b for c in cnt.values() for b in c})
    rows = []
    for pat, c in cnt.items():
        first = next((b for b in books if c.get(b, 0) >= a.toi_thieu), None)
        rows.append((pat, first, [c.get(b, 0) for b in range(1, 7)]))
    rows.sort(key=lambda r: (r[1] if r[1] else 99, -sum(r[2])))
    out = os.path.join(ROOT, "vocab", "grammar_patterns.tsv")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("pattern\tfirst_book\tb1\tb2\tb3\tb4\tb5\tb6\n")
        for pat, first, cs in rows:
            fh.write(f"{pat}\t{first or ''}\t" + "\t".join(map(str, cs)) + "\n")
    print(f"Đã ghi {out}: {len(rows)} mẫu")


if __name__ == "__main__":
    main()
