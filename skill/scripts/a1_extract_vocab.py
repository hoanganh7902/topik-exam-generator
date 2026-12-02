#!/usr/bin/env python3
"""A1 - Trich kho tu vung + chu de tu giao trinh "Tieng Han tong hop danh cho nguoi Viet" (KF).

Chay:  python3 -I a1_extract_vocab.py <thu_muc_project>

Doc : textbooks/raw/**.pdf (chi sach chinh, khong doc workbook)
Ghi : textbooks/extracted/<book>.txt      van ban tung trang (ngan cach \\f)
      vocab/by-level/<book>.tsv           tu trong bang tu cuoi sach: word, level, book, pages, lessons
      vocab/master.tsv                    gop; cap = cap THAP NHAT noi tu xuat hien (quy tac tich luy)
      vocab/lessons.tsv                   bai hoc: book, level, lesson, title, start_page (trang in)
      vocab/topics.md                     chu de theo cap
      vocab/.textbook-hash.tsv            ten file, kich thuoc, sha256 rut gon (de buoc 2 so sanh)
In ra: so tu moi sach, tong so tu moi cap, canh bao.
"""
import hashlib
import re
import subprocess
import sys
from collections import Counter, OrderedDict, defaultdict
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
RAW, EXT = ROOT / "textbooks" / "raw", ROOT / "textbooks" / "extracted"
VOC = ROOT / "vocab"
BUILD = VOC / "_build"  # file trung gian
BYLV = BUILD / "by-level"

# book -> (cap cua sach, khoa nhan dien file, do lech trang: trang PDF = trang in + lech)
BOOKS = {
    "book1": (1, "1권 (개정판-본책)", 2),
    "book2": (2, "2099.pdf", 1),
    "book3": (3, "3권+이북용.pdf", 1),
    "book4": (4, "4권+이북용.pdf", 1),
    "book5": (5, "5권+이북용.pdf", 1),
    "book6": (6, "2128.pdf", 1),
}
FILL = re.compile(r"[.·…�•]{3,}")
ENTRY = re.compile(r"([^|\n]*?[가-힣][^|\n]*?)\s*\|\s*(\d{1,3}(?:\s*,\s*\d{1,3})*)")
TOC = re.compile(
    r"BÀI\s*[….\s�]*(\d{1,2})\s*[….\s�]*([가-힣][^….�\d]*?(?:\(\d\))?)\s*"
    r"(?:[A-ZĐ][^….�]*?)?\s*[….\s�]*(\d{2,3})\s*$", re.M)
HEAD = re.compile(r"^\s*(\d{1,2})\s+([가-힣][가-힣 ()·,/0-9]{0,24}?)\s+(\d{1,3})\s*$")


def find_pdf(key):
    for p in RAW.rglob("*.pdf"):
        if "워크북" in p.name:
            continue
        if key in p.name or key in p.name.replace(" ", "+"):
            return p
    return None


def sha(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()[:16]


def extract_text(pdf, dst):
    if not dst.exists() or dst.stat().st_mtime < pdf.stat().st_mtime:
        subprocess.run(["pdftotext", "-layout", str(pdf), str(dst)],
                       check=True, stderr=subprocess.DEVNULL)
    return dst.read_text(encoding="utf-8", errors="ignore")


def clean_word(w):
    w = re.sub(r"[\x00-\x1f]", "", w)           # ky tu dieu khien (\x08 o sach 1)
    w = re.sub(r"\s+", " ", w).strip(" ,;:.")
    w = re.sub(r"^\[[^\]]*\]\s*", "", w)        # tieu de nhom [ㄱ]
    return w.strip()


def index_pages(pages):
    n = len(pages)
    return [i for i in range(max(0, n - 90), n)
            if len(re.findall(r"[.·…�]{5,}\s*\d", pages[i])) >= 8]


def lessons_of(pages, code):
    """Tra ve [(so_bai, ten_bai, trang_in_bat_dau)]."""
    found = OrderedDict()
    toc = "\n".join(re.sub(r"[.·…�\t]{2,}", " … ", p) for p in pages[8:16])
    for m in TOC.finditer(toc):
        found.setdefault(int(m.group(1)), (m.group(2).strip(), int(m.group(3))))
    if len(found) >= 15:
        return [(n, t, p) for n, (t, p) in sorted(found.items())]
    # sach 5, 6: dung tieu de chay "01 ten bai 21" o dau/cuoi moi trang
    first, titles = {}, defaultdict(Counter)
    for i, p in enumerate(pages):
        lines = p.splitlines()
        for line in lines[:8] + lines[-8:]:
            m = HEAD.match(line)
            if m:
                n, pr = int(m.group(1)), int(m.group(3))
                if 1 <= n <= 15 and abs((i + 1) - pr) <= 3:
                    titles[n][m.group(2).strip()] += 1
                    first[n] = min(first.get(n, 999), pr)
                break
    return [(n, titles[n].most_common(1)[0][0], first[n]) for n in sorted(titles)]


def lesson_of(page, lessons, span):
    cur = None
    for n, _, start in lessons:
        if page >= start:
            cur = n
    if cur is not None and lessons and page >= lessons[-1][2] + span:
        return None  # sau bai cuoi: phu luc
    return cur


def main():
    EXT.mkdir(parents=True, exist_ok=True)
    BYLV.mkdir(parents=True, exist_ok=True)
    report, hashes, all_lessons, master = [], [], [], {}
    for code, (level, key, off) in BOOKS.items():
        pdf = find_pdf(key)
        if pdf is None:
            report.append(f"{code}: KHONG TIM THAY FILE ({key})")
            continue
        hashes.append((str(pdf.relative_to(ROOT)), pdf.stat().st_size, sha(pdf)))
        pages = extract_text(pdf, EXT / f"{code}.txt").split("\f")
        les = lessons_of(pages, code)
        if len(les) != 15:
            report.append(f"CANH BAO {code}: tim thay {len(les)} bai, ky vong 15")
        span = 20 if len(les) < 2 else int(sorted(b[2] - a[2] for a, b in zip(les, les[1:]))[len(les) // 2])
        for n, t, s in les:
            all_lessons.append((code, level, n, t, s))
        words = {}
        idx = index_pages(pages)
        for i in idx:
            for line in pages[i].splitlines():
                for m in ENTRY.finditer(FILL.sub(" | ", line)):
                    w = clean_word(m.group(1))
                    if not re.search(r"[가-힣]", w) or len(w) > 40:
                        continue
                    for pg in re.split(r"\s*,\s*", m.group(2)):
                        words.setdefault(w, set()).add(int(pg))
        with (BYLV / f"{code}.tsv").open("w", encoding="utf-8") as f:
            f.write("word\tlevel\tbook\tpages\tlessons\n")
            for w in sorted(words):
                ls = sorted({lesson_of(p, les, span) for p in words[w]} - {None})
                f.write(f"{w}\t{level}\t{code}\t{','.join(map(str, sorted(words[w])))}\t"
                        f"{','.join(map(str, ls))}\n")
                e = master.setdefault(w, {"level": level, "books": [], "lessons": []})
                e["level"] = min(e["level"], level)
                e["books"].append(code)
                e["lessons"] += [f"{code}L{x}" for x in ls]
        report.append(f"{code}: cap {level} | {len(pages)} trang | bang tu tr.{idx[0]+1 if idx else '-'}"
                      f"-{idx[-1]+1 if idx else '-'} | {len(words)} tu | {len(les)} bai")
    with (BUILD / "master.tsv").open("w", encoding="utf-8") as f:
        f.write("word\tlevel\tbooks\tlessons\n")
        for w in sorted(master, key=lambda x: (master[x]["level"], x)):
            e = master[w]
            f.write(f"{w}\t{e['level']}\t{','.join(e['books'])}\t{','.join(e['lessons'])}\n")
    with (VOC / "lessons.tsv").open("w", encoding="utf-8") as f:
        f.write("book\tlevel\tlesson\ttitle\tstart_page\n")
        for r in all_lessons:
            f.write("\t".join(map(str, r)) + "\n")
    with (VOC / "topics.md").open("w", encoding="utf-8") as f:
        f.write("# Chu de theo cap (tu muc luc giao trinh)\n\nSinh tu dong boi a1_extract_vocab.py.\n")
        cur = None
        for code, level, n, t, s in all_lessons:
            if code != cur:
                f.write(f"\n## Cap {level} ({code})\n\n")
                cur = code
            f.write(f"- Bai {n}: {t}\n")
    with (VOC / ".textbook-hash.tsv").open("w", encoding="utf-8") as f:
        f.write("file\tsize\tsha256_16\n")
        for r in hashes:
            f.write("\t".join(map(str, r)) + "\n")
    per = Counter(e["level"] for e in master.values())
    report.append("Tong tu rieng biet theo cap thap nhat: " + ", ".join(f"cap{k}={per[k]}" for k in sorted(per))
                  + f" | tong {len(master)}")
    print("\n".join(report))


if __name__ == "__main__":
    main()
