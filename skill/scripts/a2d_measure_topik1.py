#!/usr/bin/env python3
"""A2d - Do "don bay do kho" tung cau TOPIK I va kiem gia thuyet "cau diem cao thi kho hon".

Chay: python3 a2d_measure_topik1.py <thu_muc_project>
Doc : standard/pbt/_work/topik1_items.jsonl  (tu a2c_parse_topik1.py)
      vocab/vocab_final.tsv                (kho tu chinh thuc, cap 1-6)
      reference-docs/item-design-docs-topik/_text/khung-danh-gia_TOPIK-I.tsv  (diem, muc tieu, dang cau)
Ghi : standard/pbt/_work/topik1_measures.tsv      so do tung cau
      standard/pbt/_work/topik1_group_summary.tsv tong hop theo nhom cau
      standard/pbt/_work/topik1_points_test.txt   ket qua kiem gia thuyet diem
Chi so: do dai (so chu Han) cua doan + de, do dai dap an, so cau/luot thoai, ty le tu theo cap (<=1, 2, >2, ngoai kho),
        so tu cap >2 hoac ngoai kho, so tro tu noi (EC), so dinh ngu (ETM), so tu/cau.
"""
import csv
import json
import re
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path

from kiwipiepy import Kiwi

ROOT = Path(sys.argv[1]).resolve()
W = ROOT / "standard" / "pbt" / "_work"
HAN = re.compile(r"[가-힣]")
CONTENT = {"NNG", "VV", "VA", "VX", "MAG", "MM", "NR", "XR", "IC"}
STOP = re.compile(r"(들은 내용과 같은 것을|윗글의 내용과 같은 것을|고르십시오|알맞은 것을|가장 알맞은|이 글의 내용과 같은 것을)")


def load_vocab():
    lv = {}
    for r in csv.DictReader((ROOT / "vocab" / "vocab_final.tsv").open(encoding="utf-8"), delimiter="\t"):
        if r["tag"] in ("NNP", "TABLE"):
            continue
        lv[r["word"]] = min(lv.get(r["word"], 9), int(r["level"]))
    return lv


def hcount(s):
    return len(HAN.findall(s))


def measure(kiwi, lv, it):
    body = (it["passage"] + " " + it["stem"]).strip()
    body_clean = STOP.sub(" ", body)
    opts = " ".join(it["options"])
    text = body_clean + " " + opts
    toks = kiwi.analyze(text, top_n=1)[0][0] if HAN.search(text) else []
    words, ec, etm = [], 0, 0
    for k, t in enumerate(toks):
        if t.tag == "EC":
            ec += 1
        if t.tag == "ETM":
            etm += 1
        if t.tag in CONTENT and HAN.search(t.form):
            w = t.form + ("다" if t.tag in ("VV", "VA", "VX") else "")
            words.append(w)
            if t.tag in ("NNG", "XR") and k + 1 < len(toks) and toks[k + 1].tag in ("XSV", "XSA"):
                words.append(t.form + toks[k + 1].form + "다")  # 하다/롭다 ghep
    known = [lv[w] for w in words if w in lv]
    unk = [w for w in words if w not in lv]
    n = len(words) or 1
    hi = sorted({w for w in words if (w in lv and lv[w] > 2) or w not in lv})
    sents = len([x for x in re.split(r"[.?!]", body_clean) if HAN.search(x)])
    turns = len(re.findall(r"(여자|남자|가|나)\s*:", it["passage"] + " " + it["stem"]))
    return {
        "body_chars": hcount(body_clean), "opt_chars": round(hcount(opts) / 4, 1), "sents": sents, "turns": turns,
        "n_content": len(words), "share_l1": round(sum(1 for x in known if x <= 1) / n, 3),
        "share_l2": round(sum(1 for x in known if x == 2) / n, 3),
        "share_l3p": round(sum(1 for x in known if x > 2) / n, 3), "share_unk": round(len(unk) / n, 3),
        "n_hi": len(hi), "ec": ec, "etm": etm, "tok_per_sent": round(len(toks) / max(sents, 1), 1),
        "hi_words": " ".join(hi)[:80],
    }


def main():
    kiwi, lv = Kiwi(), load_vocab()
    frame = {int(r["cau"]): r for r in csv.DictReader(
        (ROOT / "reference-docs" / "item-design-docs-topik" / "_text" / "khung-danh-gia_TOPIK-I.tsv").open(encoding="utf-8"),
        delimiter="\t")}
    rows = []
    for l in (W / "topik1_items.jsonl").open(encoding="utf-8"):
        it = json.loads(l)
        m = measure(kiwi, lv, it)
        fr = frame[it["q"]]
        m.update({"ky": it["ky"], "q": it["q"], "part": it["part"], "group": f"{it['group_from']}-{it['group_to']}",
                  "points": int(fr["diem"]), "family": fr["muc_tieu_danh_gia"] + " | " + fr["loai_cau"]})
        rows.append(m)
    cols = ["ky", "q", "part", "group", "points", "body_chars", "opt_chars", "sents", "turns", "n_content", "share_l1",
            "share_l2", "share_l3p", "share_unk", "n_hi", "ec", "etm", "tok_per_sent", "hi_words", "family"]
    with (W / "topik1_measures.tsv").open("w", encoding="utf-8") as f:
        f.write("\t".join(cols) + "\n")
        for r in rows:
            f.write("\t".join(str(r[c]) for c in cols) + "\n")
    # tong hop theo nhom cau (trung binh qua 4 ky)
    num = ["body_chars", "opt_chars", "sents", "turns", "n_content", "share_l1", "share_l2", "share_l3p", "share_unk",
           "n_hi", "ec", "etm", "tok_per_sent"]
    byg = defaultdict(list)
    for r in rows:
        byg[(r["part"], r["group"])].append(r)
    with (W / "topik1_group_summary.tsv").open("w", encoding="utf-8") as f:
        f.write("part\tgroup\tn\t" + "\t".join(f"{c}_mean\t{c}_min\t{c}_max" for c in num) + "\n")
        for (part, g), rs in sorted(byg.items(), key=lambda x: (x[0][0] != "nghe", int(x[0][1].split("-")[0]))):
            cells = []
            for c in num:
                v = [x[c] for x in rs]
                cells += [round(st.mean(v), 2), min(v), max(v)]
            f.write(f"{part}\t{g}\t{len(rs)}\t" + "\t".join(map(str, cells)) + "\n")
    # kiem gia thuyet: trong cung (muc tieu | dang cau), cau diem cao co "kho" hon cau diem thap khong?
    fam = defaultdict(lambda: defaultdict(list))
    for r in rows:
        fam[r["family"]][r["ky"]].append(r)
    tests = ["body_chars", "opt_chars", "sents", "n_hi", "share_l3p", "share_unk", "ec", "etm", "tok_per_sent"]
    res = {c: [] for c in tests}
    lines = ["Kiem gia thuyet: trong cung muc tieu va dang cau, cau diem CAO hon co do do kho cao hon khong?",
             "(chi xet cac nhom co ca diem cao va diem thap; chenh = TB cau diem cao - TB cau diem thap, tinh tung ky)", ""]
    used = 0
    for fk, kys in fam.items():
        pts = sorted({r["points"] for rs in kys.values() for r in rs})
        if len(pts) < 2:
            continue
        used += 1
        hi_p, lo_p = pts[-1], pts[0]
        lines.append(f"- {fk}: diem {lo_p} vs {hi_p}")
        for c in tests:
            diffs = []
            for ky, rs in kys.items():
                a = [r[c] for r in rs if r["points"] == hi_p]
                b = [r[c] for r in rs if r["points"] == lo_p]
                if a and b:
                    diffs.append(st.mean(a) - st.mean(b))
            if diffs:
                res[c].append(st.mean(diffs))
    lines += ["", f"So nhom co diem khac nhau: {used}", "", "Tong hop theo chi so (so nhom diem cao > diem thap / tong so nhom; TB chenh):"]
    for c in tests:
        v = res[c]
        if v:
            lines.append(f"  {c:12s}: {sum(1 for x in v if x > 0)}/{len(v)} nhom cao hon | TB chenh {st.mean(v):+.2f}")
    (W / "topik1_points_test.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
