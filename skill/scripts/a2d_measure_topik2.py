#!/usr/bin/env python3
"""A2d (TOPIK II) - Do gioi han tung cau TOPIK II: do dai, luot thoai, phan bo cap tu vung.

Chay: python3 a2d_measure_topik2.py <thu_muc_project>
Doc : standard/pbt/_work/topik2_items.jsonl (tu a2c_parse_topik2.py), vocab/vocab_final.tsv,
      reference-docs/item-design-docs-topik/_text/khung-danh-gia_TOPIK-II.tsv
Ghi : standard/pbt/_work/topik2_measures.tsv, topik2_group_summary.tsv
Chi so tu vung (tren tu noi dung): ty le cap 1-2, cap 3-4, cap 5-6, ngoai kho; cap cao nhat; so tu ngoai kho.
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
STOP = re.compile(r"(들은 내용과 같은 것을|들은 내용으로 맞는 것을|윗글의 내용과 같은 것을|위 글의 내용과 같은 것을|고르십시오|알맞은 것을|가장 알맞은|맞는 것을)")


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
    body = STOP.sub(" ", (it["passage"] + " " + it["stem"]).strip())
    opts = " ".join(it["options"])
    text = body + " " + opts
    toks = kiwi.analyze(text, top_n=1)[0][0] if HAN.search(text) else []
    words, ec, etm = [], 0, 0
    for k, t in enumerate(toks):
        ec += t.tag == "EC"
        etm += t.tag == "ETM"
        if t.tag in CONTENT and HAN.search(t.form):
            words.append(t.form + ("다" if t.tag in ("VV", "VA", "VX") else ""))
            if t.tag in ("NNG", "XR") and k + 1 < len(toks) and toks[k + 1].tag in ("XSV", "XSA"):
                words.append(t.form + toks[k + 1].form + "다")
    known = [lv[w] for w in words if w in lv]
    unk = [w for w in words if w not in lv]
    n = len(words) or 1
    sents = len([x for x in re.split(r"[.?!]", body) if HAN.search(x)])
    turns = len(re.findall(r"(여자|남자)\s*:", it["passage"] + " " + it["stem"]))
    return {"body_chars": hcount(body), "opt_chars": round(hcount(opts) / 4, 1), "sents": sents, "turns": turns,
            "n_content": len(words), "share_l12": round(sum(1 for x in known if x <= 2) / n, 3),
            "share_l34": round(sum(1 for x in known if 3 <= x <= 4) / n, 3),
            "share_l56": round(sum(1 for x in known if x >= 5) / n, 3), "share_unk": round(len(unk) / n, 3),
            "max_level": max(known) if known else 0, "n_unk": len(set(unk)), "ec": ec, "etm": etm,
            "unk_words": " ".join(sorted(set(unk)))[:70]}


def main():
    kiwi, lv = Kiwi(), load_vocab()
    frame = {(r["phan"], int(r["cau"])): r for r in csv.DictReader(
        (ROOT / "reference-docs" / "item-design-docs-topik" / "_text" / "khung-danh-gia_TOPIK-II.tsv").open(encoding="utf-8"),
        delimiter="\t")}
    rows = []
    for l in (W / "topik2_items.jsonl").open(encoding="utf-8"):
        it = json.loads(l)
        m = measure(kiwi, lv, it)
        fr = frame[(it["part"], it["q"])]
        m.update({"ky": it["ky"], "q": it["q"], "part": it["part"], "group": f"{it['group_from']}-{it['group_to']}",
                  "points": int(fr["diem"]), "family": fr["muc_tieu_danh_gia"] + " | " + fr["loai_cau"]})
        rows.append(m)
    cols = ["ky", "part", "q", "group", "points", "body_chars", "opt_chars", "sents", "turns", "n_content", "share_l12",
            "share_l34", "share_l56", "share_unk", "max_level", "n_unk", "ec", "etm", "unk_words", "family"]
    with (W / "topik2_measures.tsv").open("w", encoding="utf-8") as f:
        f.write("\t".join(cols) + "\n")
        for r in rows:
            f.write("\t".join(str(r[c]) for c in cols) + "\n")
    num = ["body_chars", "opt_chars", "sents", "turns", "n_content", "share_l12", "share_l34", "share_l56", "share_unk",
           "max_level", "n_unk"]
    byg = defaultdict(list)
    for r in rows:
        byg[(r["part"], r["group"])].append(r)
    with (W / "topik2_group_summary.tsv").open("w", encoding="utf-8") as f:
        f.write("part\tgroup\tn\t" + "\t".join(f"{c}_mean\t{c}_min\t{c}_max" for c in num) + "\n")
        for (part, g), rs in sorted(byg.items(), key=lambda x: (x[0][0] != "nghe", int(x[0][1].split("-")[0]))):
            cells = []
            for c in num:
                v = [x[c] for x in rs]
                cells += [round(st.mean(v), 2), min(v), max(v)]
            f.write(f"{part}\t{g}\t{len(rs)}\t" + "\t".join(map(str, cells)) + "\n")
    print("done", len(rows))


if __name__ == "__main__":
    main()
