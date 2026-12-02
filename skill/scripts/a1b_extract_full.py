#!/usr/bin/env python3
"""A1b - Trich TU VUNG TU TOAN BO giao trinh (bai hoc, doan van, hoi thoai, workbook), khong chi bang tu cuoi sach.

Chay:  python3 -I a1b_extract_full.py <thu_muc_project>
Can :  pip install kiwipiepy ; pdftotext, pdftoppm, tesseract (goi kor o skill/tessdata)

Doc : textbooks/raw/**.pdf  (12 file: 6 sach chinh + 6 workbook)
Ghi : textbooks/extracted/<bookN>_<main|wb>.txt   van bản tung trang (\\f), trang it chu da OCR
      vocab/master_full.tsv                       word, tag, level, count, pages, src, books, first_lesson
      vocab/by-level/full_bookN.tsv               tu cua tung sach (chinh + workbook)
      vocab/full_report.txt                       so lieu, trang OCR, canh bao
Quy tac: cap = cap THAP NHAT nhat noi tu xuat hien (tich luy). Giu tag tu loai de loc sau.
"""
import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from kiwipiepy import Kiwi

ROOT = Path(sys.argv[1]).resolve()  # them --ocr de OCR cac trang thieu chu (cham)
RAW, EXT, VOC = ROOT / "textbooks" / "raw", ROOT / "textbooks" / "extracted", ROOT / "vocab"
TESS = ROOT / "skill" / "tessdata"
OFF = {"book1": 2, "book2": 1, "book3": 1, "book4": 1, "book5": 1, "book6": 1}  # trang PDF = trang in + lech
KEEP = {"NNG", "NNP", "NR", "VV", "VA", "MAG", "MM", "IC", "XR", "VX"}  # tu loai giu lai
CTRL = re.compile(r"[\x00-\x08\x0b\x0d-\x1f]")  # giu \x0c (ngat trang) va \n \t
HAN = re.compile(r"[가-힣]")
report = []
n_skip = [0]  # so trang can OCR nhung chua OCR (chay them --ocr)


def classify():
    """-> {(book, kind): path}, book = book1..6 theo so cuoi ten thu muc, kind = main|wb"""
    out = {}
    for p in sorted(RAW.rglob("*.pdf")):
        m = re.search(r"(\d)\s*$", p.parent.name)
        if not m:
            continue
        out[(f"book{m.group(1)}", "wb" if "워크북" in p.name else "main")] = p
    return out


def big_image_pages(pdf):
    s = set()
    for l in subprocess.run(["pdfimages", "-list", str(pdf)], capture_output=True, text=True).stdout.splitlines()[2:]:
        c = l.split()
        if len(c) > 5 and int(c[3]) * int(c[4]) > 400 * 400:
            s.add(int(c[0]))
    return s


def ocr_page(pdf, page):
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["pdftoppm", "-r", "150", "-f", str(page), "-l", str(page), "-png", str(pdf), f"{td}/p"],
                       check=True, stderr=subprocess.DEVNULL)
        img = next(Path(td).glob("p*.png"))
        try:
            r = subprocess.run(["tesseract", str(img), "-", "-l", "kor+eng", "--psm", "6"],
                               capture_output=True, text=True, timeout=25,
                               env={"TESSDATA_PREFIX": str(TESS), "PATH": "/usr/bin:/bin", "OMP_THREAD_LIMIT": "1"})
        except subprocess.TimeoutExpired:
            report.append(f"CANH BAO OCR qua han, bo qua: {pdf.name[:30]} tr.{page}")
            return ""
        return r.stdout.replace("\f", "")  # tesseract them \f cuoi trang -> se lech so trang


def get_pages(code, kind, pdf):
    dst = EXT / f"{code}_{kind}.txt"
    # dung lai van ban da trich (nhanh, on dinh); them --refresh de trich lai tu PDF
    if dst.exists() and not any(a == "--refresh" or a.startswith("--refresh=") and f"{code}_{kind}" in a for a in sys.argv) and "\f" in dst.read_text(encoding="utf-8"):
        return dst.read_text(encoding="utf-8").split("\f"), -1
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, check=True).stdout
    pages = CTRL.sub(" ", txt.decode("utf-8", "ignore")).split("\f")
    if pages and not pages[-1].strip():
        pages = pages[:-1]
    big, n_ocr = big_image_pages(pdf), 0
    cand = [i for i, p in enumerate(pages, 1) if len(HAN.findall(p)) < 30 and (i in big or len(p.strip()) < 40)]
    (EXT / "ocr").mkdir(exist_ok=True)
    todo = [i for i in cand if "--ocr" in sys.argv and not (EXT / "ocr" / f"{code}_{kind}_p{i}.txt").exists()]
    with ThreadPoolExecutor(4) as ex:  # 4 tien trinh tesseract song song
        for i, o in zip(todo, ex.map(lambda i: ocr_page(pdf, i), todo)):
            (EXT / "ocr" / f"{code}_{kind}_p{i}.txt").write_text(o, encoding="utf-8")
    for i in cand:
        cf = EXT / "ocr" / f"{code}_{kind}_p{i}.txt"
        if not cf.exists():
            n_skip[0] += 1
            continue
        o = cf.read_text(encoding="utf-8")
        h, tot = len(HAN.findall(o)), len(re.sub(r"\s", "", o)) or 1
        # chi nhan ket qua OCR neu co nhieu chu Han that (loai trang luoi o, anh bang)
        if h > len(HAN.findall(pages[i - 1])) and h / tot > 0.3:
            pages[i - 1] += "\n" + o
            n_ocr += 1
    dst.write_text("\f".join(pages), encoding="utf-8")
    return pages, n_ocr


def lessons(code):
    rows = []
    for l in (VOC / "lessons.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        b, lv, n, t, s = l.split("\t")
        if b == code:
            rows.append((int(n), int(s)))
    return rows


def lesson_of(pdf_page, les, code):
    pr, cur = pdf_page - OFF[code], None
    for n, s in les:
        if pr >= s:
            cur = n
    return cur


def lemma(tok):
    f = tok.form
    return f + "다" if tok.tag in ("VV", "VA", "VX") else f


def main():
    EXT.mkdir(parents=True, exist_ok=True)
    kiwi = Kiwi()
    files = classify()
    stat = {}  # (word, tag) -> dict
    for (code, kind), pdf in sorted(files.items()):
        level = int(code[-1])
        pages, n_ocr = get_pages(code, kind, pdf)
        les = lessons(code) if kind == "main" else []
        hangul = sum(len(HAN.findall(p)) for p in pages)
        report.append(f"{code} {kind}: {len(pages)} trang | {hangul} chu Han | OCR them {n_ocr if n_ocr >= 0 else 'dung lai van ban da luu'} trang | {pdf.name[:40]}")
        for i, p in enumerate(pages, 1):
            if not HAN.search(p):
                continue
            text = re.sub(r"[ \t]+", " ", p)
            lesson = lesson_of(i, les, code) if les else None
            toks = kiwi.analyze(text, top_n=1)[0][0]
            items = []
            for k, tok in enumerate(toks):
                if tok.tag in KEEP and HAN.search(tok.form):
                    items.append((lemma(tok), tok.tag))
                # danh tu/gốc từ + hau to 하다/롭다/스럽다/되다... -> them dong/tinh tu ghep (격려하다, 자유롭다)
                if tok.tag in ("NNG", "XR", "NNP") and k + 1 < len(toks) and toks[k + 1].tag in ("XSV", "XSA"):
                    items.append((tok.form + toks[k + 1].form + "다", "VV" if toks[k + 1].tag == "XSV" else "VA"))
            for w, tag in items:
                e = stat.setdefault((w, tag), {"level": level, "count": 0, "pages": set(), "src": set(),
                                              "books": set(), "lesson": None})
                e["level"] = min(e["level"], level)
                e["count"] += 1
                e["pages"].add((code, kind, i))
                e["src"].add(kind)
                e["books"].add(code)
                if lesson and (e["lesson"] is None or (level, lesson) < e["lesson"]):
                    e["lesson"] = (level, lesson)
        print(report[-1], flush=True)

    # gop voi bang tu cuoi sach (A1 v1): danh dau in_table, them cum tu khong khop
    table = {}
    for l in (VOC / "_build" / "master.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        w, lv, bk, ls = l.split("\t")
        table[w] = int(lv)
    lem_levels = {}
    for (w, tag), e in stat.items():
        lem_levels[w] = min(lem_levels.get(w, 9), e["level"])
    in_table = set()
    for w in table:
        if w in lem_levels:
            in_table.add(w)
    only_table = [w for w in table if w not in lem_levels]

    out = VOC / "_build" / "master_full.tsv"
    with out.open("w", encoding="utf-8") as f:
        f.write("word\ttag\tlevel\tcount\tn_pages\tsrc\tbooks\tfirst_lesson\tin_table\treliable\n")
        rows = sorted(stat.items(), key=lambda kv: (kv[1]["level"], -kv[1]["count"], kv[0][0]))
        for (w, tag), e in rows:
            fl = f"book{e['lesson'][0]}L{e['lesson'][1]}" if e["lesson"] else ""
            f.write(f"{w}\t{tag}\t{e['level']}\t{e['count']}\t{len(e['pages'])}\t{'+'.join(sorted(e['src']))}\t"
                    f"{','.join(sorted(e['books']))}\t{fl}\t{'Y' if w in table else ''}\t{'Y' if (e['count'] >= 2 or w in table) and e['count'] and len(w) >= 2 else ''}\n")
        for w in sorted(only_table, key=lambda x: (table[x], x)):
            f.write(f"{w}\tTABLE\t{table[w]}\t0\t0\ttable\t\t\tY\tY\n")
    for b in range(1, 7):
        code = f"book{b}"
        with (VOC / "_build" / "by-level" / f"full_{code}.tsv").open("w", encoding="utf-8") as f:
            f.write("word\ttag\tcount\tn_pages\tsrc\n")
            for (w, tag), e in sorted(stat.items(), key=lambda kv: (-kv[1]["count"], kv[0][0])):
                if code in e["books"]:
                    c = sum(1 for p in e["pages"] if p[0] == code)
                    f.write(f"{w}\t{tag}\t{c}\t{c}\t\n")
    per = Counter(e["level"] for e in stat.values())
    uniq = defaultdict(set)
    for (w, tag), e in stat.items():
        uniq[e["level"]].add(w)
    cum = 0
    report.append("\nTu rieng biet theo cap thap nhat (loai tu: bo trung lemma khac tag):")
    for lv in sorted(uniq):
        cum += len(uniq[lv])
        report.append(f"  cap {lv}: {len(uniq[lv])} moi | cong don {cum}")
    freq2 = sum(1 for e in stat.values() if e["count"] >= 2)
    report.append(f"Tong (word,tag): {len(stat)} | xuat hien >=2 lan: {freq2}")
    report.append(f"Tu o bang cuoi sach: {len(table)} | khop duoc voi tu tach tu van ban: {len(in_table)} | "
                  f"chi co trong bang (cum tu, giu lai tag TABLE): {len(only_table)}")
    report.append(f"Trang can OCR nhung chua OCR: {n_skip[0]} (bia/ngan bai/luoi o; chay lai voi --ocr)")
    (VOC / "_build" / "full_report.txt").write_text("\n".join(report), encoding="utf-8")
    print("\n".join(report[-8:]))


if __name__ == "__main__":
    main()
