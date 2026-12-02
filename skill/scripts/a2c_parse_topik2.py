#!/usr/bin/env python3
"""A2c (TOPIK II) - Tach tung cau Nghe (1-50) va Doc (1-50) TOPIK II PBT tu van ban de that da trich.

Chay: python3 a2c_parse_topik2.py <thu_muc_project> [Ky_41,Ky_47,...]
Doc : exams/pbt/_text/TOPIK_II/Ky_NN/Loi_thoai_*.txt (Nghe, co loi thoai) va De_doc_*.txt (Doc)
Ghi : standard/pbt/_work/topik2_items.jsonl  (ky, q, part, group_from, group_to, instr, passage, stem, options[4])
Gan nhom cau theo thu tu dau ※ (nhom chuan tu khung danh gia). Cau co hinh (phuong an la anh) se co options rong.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
KYS = sys.argv[2].split(",") if len(sys.argv) > 2 else ["Ky_41", "Ky_47", "Ky_52", "Ky_60"]
SRC = ROOT / "exams" / "pbt" / "_text" / "TOPIK_II"
OUT = ROOT / "standard" / "pbt" / "_work" / "topik2_items.jsonl"
NGHE_G = [(1, 3), (4, 8), (9, 12), (13, 16), (17, 20), (21, 22), (23, 24), (25, 26), (27, 28), (29, 30), (31, 32), (33, 34),
          (35, 36), (37, 38), (39, 40), (41, 42), (43, 44), (45, 46), (47, 48), (49, 50)]
DOC_G = [(1, 2), (3, 4), (5, 8), (9, 12), (13, 15), (16, 18), (19, 20), (21, 22), (23, 24), (25, 27), (28, 31), (32, 34),
         (35, 38), (39, 41), (42, 43), (44, 45), (46, 47), (48, 50)]
CIRC = {"❶": "①", "❷": "②", "❸": "③", "❹": "④", "➊": "①", "➋": "②", "➌": "③", "➍": "④"}
QSTART = re.compile(r"(?m)^[ \t]*(\d{1,2})\.[ \t]*")
POINTS = re.compile(r"\(\s*(\d)\s*점\s*\)")


def clean(t):
    for k, v in CIRC.items():
        t = t.replace(k, v)
    out = []
    for ln in t.replace("\f", "\n").splitlines():
        if re.search(r"제\s*\d+\s*회\s*한국어능력시험", ln) or re.fullmatch(r"\s*\d{1,3}\s*", ln):
            continue
        if re.search(r"(듣기 통합|읽기\s*\(|\d+번\s*[～~∼]\s*\d+번)", ln):
            continue
        out.append(ln)
    return "\n".join(out)


def squash(s):
    return re.sub(r"\s+", " ", s).strip()


def parse(txt, first_q, last_q, part, groups):
    txt = clean(txt)
    marks = [m for m in re.finditer("※", txt)]
    if len(marks) != len(groups):
        print("CANH BAO:", part, "so dau ※ =", len(marks), "khac so nhom chuan", len(groups))
    ev = []
    for m, (a, b) in zip(marks, groups):
        chunk = txt[m.end(): m.end() + 400]
        k = re.search(r"십시오\.?(\s*\(\s*각\s*\d\s*점\s*\))?", chunk)
        iend = m.end() + (k.end() if k else 0)
        ev.append((m.start(), "G", (a, b, squash(txt[m.end():iend]), iend)))
    expected = first_q
    for m in QSTART.finditer(txt):
        q = int(m.group(1))
        if q == expected and any(e[1] == "G" and e[0] < m.start() for e in ev):
            ev.append((m.start(), "Q", (q, m.end())))
            expected += 1
    ev.sort(key=lambda e: e[0])
    items, grp, passage = [], None, ""
    for i, (pos, kind, data) in enumerate(ev):
        if kind == "G":
            grp = data
            nxt = next((e for e in ev[i + 1:] if e[1] == "Q"), None)
            raw = txt[grp[3]: nxt[0]] if nxt else ""
            passage = "" if re.search(r"<\s*보\s*기\s*>", raw) else squash(raw)  # chi <보기> co ngoac nhon la vi du
        else:
            q, s = data
            end = ev[i + 1][0] if i + 1 < len(ev) else len(txt)
            block = txt[s:end]
            pm = POINTS.search(block[:60])
            if pm:
                block = block[: pm.start()] + block[pm.end():]
            parts = re.split(r"[①②③④]", block)
            items.append({"q": q, "part": part, "group_from": grp[0] if grp else None, "group_to": grp[1] if grp else None,
                          "instr": grp[2] if grp else "", "points": 2,
                          "passage": passage if grp and grp[0] <= q <= grp[1] else "",
                          "stem": squash(parts[0]), "options": [squash(x) for x in parts[1:5]]})
    return items


def main():
    rows = []
    for ky in KYS:
        d = SRC / ky
        f_l, f_d = sorted(d.glob("Loi_thoai_*.txt")), sorted(d.glob("De_doc_*.txt"))
        if not f_l or not f_d:
            print(ky, "thieu tep")
            continue
        nghe = parse(f_l[0].read_text(encoding="utf-8", errors="ignore"), 1, 50, "nghe", NGHE_G)
        doc = parse(f_d[0].read_text(encoding="utf-8", errors="ignore"), 1, 50, "doc", DOC_G)
        for it in nghe + doc:
            it["ky"] = ky
            rows.append(it)
        print(ky, "nghe", len(nghe), "doc", len(doc))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    bad = [(r["ky"], r["part"], r["q"]) for r in rows if len([o for o in r["options"] if o]) != 4]
    print("tong", len(rows), "| cau khong du 4 phuong an chu (anh/thieu):", len(bad), bad[:40])


if __name__ == "__main__":
    main()
