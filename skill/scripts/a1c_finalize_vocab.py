#!/usr/bin/env python3
"""A1c - Chot kho tu vung chinh thuc tu vocab/master_full.tsv + KRDICT Han-Viet.

Chay: python3 a1c_finalize_vocab.py <thu_muc_project>
Quy tac (nguoi dung chot 2026-11-26): lay moi tu co the lam tu vung, KHONG tinh ten rieng.
  - Bo NNP (ten rieng) neu khong co trong KRDICT (ten nguoi, to chuc, dia danh la). NNP co trong KRDICT (서울, 한국) giu lai.
  - Giu neu: co trong KRDICT, hoac co trong bang tu cuoi sach, hoac xuat hien >= 2 lan va dai >= 2 am tiet (khong ke 다).
  - Con lai bo (xuat hien 1 lan va khong xac nhan, hoac manh vo 1 am tiet).
Ghi: vocab/vocab_final.tsv  word, tag, level, count, books, first_lesson, status, krdict_trinh_do, nghia_viet
     vocab/vocab_dropped.tsv  tu bi loai + ly do (de kiem tra)
     vocab/vocab_final_report.txt
Nguon nghia: KRDICT (Viện Quốc ngữ Quốc gia Hàn Quốc), nhãn trinh_do la nhan nguon, KHONG phai cap TOPIK.
"""
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
V = ROOT / "vocab"
norm = lambda w: re.sub(r"[\-\^]|\d+$", "", w)

kd = defaultdict(list)
for l in (V / "krdict_han_viet.jsonl").open(encoding="utf-8"):
    r = json.loads(l)
    kd[norm(r["tu_tieng_Han"])].append(r)


def gloss(entries):
    for e in entries:
        for m in e.get("cac_nghia", []):
            for v in m.get("nghia_tieng_Viet", []):
                g = (v.get("tu_tuong_duong") or "").strip()
                if g:
                    return g.replace("\t", " ")
    return ""


def trinh_do(entries):
    c = Counter(e["trinh_do"] for e in entries if e.get("trinh_do"))
    return c.most_common(1)[0][0] if c else ""


rows = list(csv.DictReader((V / "_build" / "master_full.tsv").open(encoding="utf-8"), delimiter="\t"))
final, dropped, why = [], [], Counter()
for r in rows:
    w, tag, c = r["word"], r["tag"], int(r["count"])
    inkd, intab = w in kd, r["in_table"] == "Y"
    core = w[:-1] if w.endswith("다") else w
    if tag == "NNP" and not inkd:
        dropped.append((r, "ten_rieng")); why["ten_rieng"] += 1; continue
    if tag == "TABLE" or inkd or intab:
        status = "krdict" if inkd else "bang_cuoi_sach"
    elif c >= 2 and len(core) >= 2:
        status = "chi_trong_van_ban_can_duyet"
    else:
        reason = "1_am_tiet_khong_xac_nhan" if len(core) < 2 else "xuat_hien_1_lan_khong_xac_nhan"
        dropped.append((r, reason)); why[reason] += 1; continue
    final.append((r, status))

with (V / "vocab_final.tsv").open("w", encoding="utf-8") as f:
    f.write("word\ttag\tlevel\tcount\tbooks\tfirst_lesson\tstatus\tkrdict_trinh_do\tnghia_viet\n")
    for r, st in sorted(final, key=lambda x: (int(x[0]["level"]), -int(x[0]["count"]), x[0]["word"])):
        e = kd.get(r["word"], [])
        f.write("\t".join([r["word"], r["tag"], r["level"], r["count"], r["books"], r["first_lesson"], st,
                           trinh_do(e), gloss(e)]) + "\n")
with (V / "_build" / "vocab_dropped.tsv").open("w", encoding="utf-8") as f:
    f.write("word\ttag\tlevel\tcount\treason\n")
    for r, why_ in dropped:
        f.write(f"{r['word']}\t{r['tag']}\t{r['level']}\t{r['count']}\t{why_}\n")

uniq = defaultdict(set)
stat = Counter()
for r, st in final:
    uniq[int(r["level"])].add(r["word"])
    stat[st] += 1
rep, cum = ["Kho tu vung chinh thuc (A1c)", ""], 0
for lv in sorted(uniq):
    cum += len(uniq[lv])
    rep.append(f"cap {lv}: {len(uniq[lv])} tu moi | cong don {cum}")
rep += ["", f"Tong dong (word,tag): {len(final)} | bi loai: {len(dropped)} {dict(why)}", f"Trang thai: {dict(stat)}"]
mis = Counter()
for r, st in final:
    td = trinh_do(kd.get(r["word"], []))
    if td in ("초급", "중급", "고급"):
        mis[(int(r["level"]), td)] += 1
rep.append("Doi chieu cap sach x trinh do KRDICT (nhan nguon, khong phai cap TOPIK):")
for lv in range(1, 7):
    rep.append(f"  cap {lv}: " + ", ".join(f"{t}={mis[(lv, t)]}" for t in ("초급", "중급", "고급")))
(V / "_build" / "vocab_final_report.txt").write_text("\n".join(rep), encoding="utf-8")
print("\n".join(rep))
