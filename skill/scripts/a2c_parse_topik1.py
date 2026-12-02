#!/usr/bin/env python3
"""A2c - Tach tung cau TOPIK I (PBT) tu van ban de that da trich.

Chay: python3 a2c_parse_topik1.py <thu_muc_project> [Ky_41,Ky_47,...]
Doc : exams/pbt/_text/TOPIK_I/Ky_NN/Loi_thoai_*.txt   (Nghe, cau 1-30, co loi thoai)
      exams/pbt/_text/TOPIK_I/Ky_NN/De_nghe_doc_*.txt (Doc, cau 31-70; phan Nghe trong tep nay khong co loi thoai)
Ghi : standard/pbt/_work/topik1_items.jsonl  moi dong 1 cau:
      ky, q, part, group_from, group_to, instr, points, passage, stem, options[4]
Mac dinh chi dung cac ky co chu sach (41, 47, 52, 60). Cau co hinh/tranh/van ban dang anh se thieu chu (passage rong).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
KYS = sys.argv[2].split(",") if len(sys.argv) > 2 else ["Ky_41", "Ky_47", "Ky_52", "Ky_60"]
SRC = ROOT / "exams" / "pbt" / "_text" / "TOPIK_I"
OUT = ROOT / "standard" / "pbt" / "_work" / "topik1_items.jsonl"
CIRC = {"❶": "①", "❷": "②", "❸": "③", "❹": "④", "➊": "①", "➋": "②", "➌": "③", "➍": "④"}
NGHE_G = [(1, 4), (5, 6), (7, 10), (11, 14), (15, 16), (17, 21), (22, 24), (25, 26), (27, 28), (29, 30)]
DOC_G = [(31, 33), (34, 39), (40, 42), (43, 45), (46, 48), (49, 50), (51, 52), (53, 54), (55, 56), (57, 58),
         (59, 60), (61, 62), (63, 64), (65, 66), (67, 68), (69, 70)]  # nhom cau chuan (khung danh gia)
GROUP_OLD = re.compile(r"※\s*[～~∼]?\s*\[\s*(\d+)[\s～~∼]+(\d+)\s*\]")
QSTART = re.compile(r"(?m)^[ \t]*(\d{1,2})\.[ \t]*")
POINTS = re.compile(r"\(\s*(\d)\s*점\s*\)")


def clean(t):
    for k, v in CIRC.items():
        t = t.replace(k, v)
    t = t.replace("\f", "\n")
    out = []
    for ln in t.splitlines():
        if re.search(r"제\s*\d+\s*회\s*한국어능력시험", ln) or re.fullmatch(r"\s*\d{1,3}\s*", ln):
            continue
        if re.search(r"(듣기 통합|읽기\s*\(\s*31번)", ln):
            continue
        out.append(ln)
    return "\n".join(out)


def squash(s):
    return re.sub(r"\s+", " ", s).strip()


def parse(txt, first_q, last_q, part):
    txt = clean(txt)
    ev = []
    marks = [m for m in re.finditer("※", txt)]
    groups = NGHE_G if part == "nghe" else DOC_G
    if len(marks) != len(groups):
        print("CANH BAO: so dau ※ =", len(marks), "khac so nhom chuan", len(groups))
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
            # doan chung = chu giua het chi dan va cau hoi dau tien (khong co <보기> thi la doan/loi thoai chung)
            nxt = next((e for e in ev[i + 1:] if e[1] == "Q"), None)
            raw = txt[grp[3]: nxt[0]] if nxt else ""
            passage = "" if re.search(r"<\s*보\s*기\s*>", raw) else squash(raw)  # chi <보기> co ngoac nhon la vi du
        else:
            q, s = data
            end = ev[i + 1][0] if i + 1 < len(ev) else len(txt)
            block = txt[s:end]
            pm = POINTS.search(block[:60])
            pts = int(pm.group(1)) if pm else None
            if pm:
                block = block[: pm.start()] + block[pm.end():]
            parts = re.split(r"[①②③④]", block)
            stem = squash(parts[0])
            opts = [squash(x) for x in parts[1:5]]
            items.append({"q": q, "part": part, "group_from": grp[0] if grp else None,
                          "group_to": grp[1] if grp else None, "instr": grp[2] if grp else "",
                          "points": pts, "passage": passage if grp and grp[0] <= q <= grp[1] else "",
                          "stem": stem, "options": opts})
    return items


def main():
    rows = []
    for ky in KYS:
        d = SRC / ky
        f_l = sorted(d.glob("Loi_thoai_*.txt"))
        f_d = sorted(d.glob("De_nghe_doc_*.txt"))
        if not f_l or not f_d:
            print(ky, "thieu tep")
            continue
        nghe = parse(f_l[0].read_text(encoding="utf-8", errors="ignore"), 1, 30, "nghe")
        txt = f_d[0].read_text(encoding="utf-8", errors="ignore")
        marks = [m.start() for m in re.finditer("※", txt)]
        doc = parse(txt[marks[10]:] if len(marks) > 10 else txt, 31, 70, "doc")
        for it in nghe + doc:
            it["ky"] = ky
            rows.append(it)
        print(ky, "nghe", len(nghe), "doc", len(doc))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    bad = [(r["ky"], r["q"]) for r in rows if len([o for o in r["options"] if o]) != 4]
    print("tong", len(rows), "| cau khong du 4 phuong an (chu thieu/anh):", len(bad), bad[:30])


if __name__ == "__main__":
    main()
