#!/usr/bin/env python3
"""A2b - Rut ban do dang cau (cau a~b la dang gi) va diem tung cau tu de that PBT da trich.

Chay: python3 a2b_question_map.py <thu_muc_project> [TOPIK_I|TOPIK_II]
Doc : exams/pbt/_text/<TOPIK_x>/Ky_NN/De_*.txt  (chi dan "※ [a~b] ...")
      exams/pbt/_text/<TOPIK_x>/Ky_NN/Dap_an_*.txt (bang dap an, chi khi co chu that)
Ghi : standard/pbt/_work/<topik>_question_map.tsv    ky, phan, tu_cau, den_cau, chi_dan
      standard/pbt/_work/<topik>_points.tsv          ky, phan, cau, dap_an, diem
      standard/pbt/_work/<topik>_map_report.txt      so sanh giua cac ky (khop / lech)
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
LEVEL = sys.argv[2] if len(sys.argv) > 2 else "TOPIK_I"
SRC = ROOT / "exams" / "pbt" / "_text" / LEVEL
OUT = ROOT / "standard" / "pbt" / "_work"
OUT.mkdir(parents=True, exist_ok=True)
MARK = re.compile(r"※")
CIRCLED = "①②③④"


def norm(s):
    s = re.sub(r"[�\x00-\x08]", " ", s)
    return re.sub(r"[ \t]+", " ", s)


def instructions(txt):
    """Tim cac khoi chi dan bat dau bang ※ va chua [a~b] (cho phep nhieu kieu ngat dong, ky tu ~ bi vo)."""
    out = []
    for m in MARK.finditer(txt):
        chunk = norm(txt[m.end(): m.end() + 260])
        n = re.match(r"[^\d\[]{0,12}\[?\s*(\d{1,2})\D{1,8}?(\d{1,2})\s*\]?(.*)", chunk, re.S)
        if not n:
            n1 = re.match(r"[^\d\[]{0,12}\[?\s*(\d{1,2})\s*\](.*)", chunk, re.S)
            if n1:
                a = b = int(n1.group(1)); rest = n1.group(2)
            else:
                continue
        else:
            a, b, rest = int(n.group(1)), int(n.group(2)), n.group(3)
            if b < a:  # truong hop dinh nhu "[1 4]" doc thanh 1 va 4 la dung; "[7 10]" ok. Neu b<a thi coi la cau don
                b = a
        rest = re.sub(r"\s+", " ", rest).strip(" ]")
        # cat o het cau chi dan: den dau ')' hoac '.' dau tien sau chu "고르십시오"/"쓰십시오"/...
        k = re.search(r"(십시오|하십시오|쓰십시오)\.?(\s*\(.*?점\))?", rest)
        if k:
            rest = rest[: k.end()]
        out.append((a, b, rest[:160]))
    return out


def part_of(fname, a):
    return fname


def answer_table(txt):
    """Trich (cau, dap an, diem) tu bang dap an co chu that."""
    rows, part, seen = [], 0, set()
    for m in re.finditer(r"(?<!\d)(\d{1,2})\s+([①②③④])\s+(\d)(?!\d)", txt):
        q = int(m.group(1))
        if q in seen and q <= 2:  # bang ke tiep (Doc) bat dau lai tu cau 1
            part += 1
            seen = set()
        seen.add(q)
        rows.append((part, q, CIRCLED.index(m.group(2)) + 1, int(m.group(3))))
    return rows


def main():
    mp, pts = [], []
    per_ky = {}
    for ky in sorted(SRC.glob("Ky_*")):
        for f in sorted(ky.glob("De_*.txt")):
            txt = f.read_text(encoding="utf-8", errors="ignore")
            ins = instructions(txt)
            kind = "doc" if "De_doc" in f.name else ("nghe_viet" if "nghe_viet" in f.name else "nghe_doc")
            if "link_da_gui" in f.name:
                continue
            per_ky.setdefault(f"{ky.name}/{kind}", []).extend(ins)
            for a, b, t in ins:
                mp.append((ky.name, f.stem[:14], a, b, t))
        for f in sorted(ky.glob("Dap_an_*.txt")):
            txt = f.read_text(encoding="utf-8", errors="ignore")
            rows = answer_table(txt)
            if len(rows) >= 20:
                for part, q, ans, p in rows:
                    pts.append((ky.name, ["nghe", "doc", "p3"][min(part, 2)], q, ans, p))
    with (OUT / f"{LEVEL.lower()}_question_map.tsv").open("w", encoding="utf-8") as fh:
        fh.write("ky\tfile\ttu_cau\tden_cau\tchi_dan\n")
        for r in mp:
            fh.write("\t".join(map(str, r)) + "\n")
    with (OUT / f"{LEVEL.lower()}_points.tsv").open("w", encoding="utf-8") as fh:
        fh.write("ky\tfile\tcau\tdap_an\tdiem\n")
        for r in pts:
            fh.write("\t".join(map(str, r)) + "\n")
    # so sanh khoang cau giua cac ky
    rep = [f"Ban do dang cau {LEVEL}: {len(per_ky)} ky co chi dan doc duoc", ""]
    ranges = {ky: sorted({(a, b) for a, b, _ in v}) for ky, v in per_ky.items()}
    cnt = Counter(tuple(v) for v in ranges.values())
    rep.append("Cac khoang cau [a~b] theo tung ky:")
    for ky, v in ranges.items():
        rep.append(f"  {ky}: " + " ".join(f"{a}-{b}" for a, b in v))
    if cnt:
        top, n = cnt.most_common(1)[0]
        rep.append(f"\nCach chia pho bien nhat ({n}/{len(ranges)} ky): " + " ".join(f"{a}-{b}" for a, b in top))
    # diem tung cau: so sanh giua ky
    byq = defaultdict(set)
    for ky, part, q, ans, p in pts:
        byq[(part, q)].add(p)
    kys = sorted({p[0] for p in pts})
    rep.append(f"\nDiem tung cau tu {len(kys)} ky co bang dap an dang chu: {', '.join(kys)}")
    diff = [q for q, s in sorted(byq.items()) if len(s) > 1]
    rep.append("Cau co diem KHAC nhau giua cac ky: " + (", ".join(f"{a}:{b}" for a, b in diff) if diff else "khong co"))
    tot = defaultdict(int)
    for ky, f, q, ans, p in pts:
        tot[(ky, f)] += p
    for k, v in sorted(tot.items()):
        rep.append(f"  tong diem {k[0]} {k[1]}: {v}")
    (OUT / f"{LEVEL.lower()}_map_report.txt").write_text("\n".join(rep), encoding="utf-8")
    print("\n".join(rep))


if __name__ == "__main__":
    main()
