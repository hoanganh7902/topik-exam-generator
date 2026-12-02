#!/usr/bin/env python3
"""A2 - Trich van ban de thi that PBT (de, loi thoai, dap an) ra exams/pbt/_text/<TOPIK_x>/<Ky>/<ten_pdf>.txt

Chay: python3 a2_extract_exams.py <thu_muc_project> [--budget=240] [--only=TOPIK_I]
- PDF co chu chon duoc: pdftotext -layout.
- PDF scan (it chu Han): OCR tesseract kor, 150 dpi, cache tung trang o exams/pbt/_text/_ocr/.
- --budget=giay: dung lai khi het thoi gian; chay lai se tiep tuc tu cache (sandbox hay treo khi chay lau).
Ghi bao cao exams/pbt/_text/_status.tsv (file, so trang, so chu Han, nguon: text|ocr|ocr_thieu).
"""
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
SRC = ROOT / "exams" / "pbt" / "TOPIK_De_thi"
OUT = ROOT / "exams" / "pbt" / "_text"
TESS = ROOT / "skill" / "tessdata"
BUDGET = next((int(a.split("=")[1]) for a in sys.argv if a.startswith("--budget=")), 240)
ONLY = next((a.split("=")[1] for a in sys.argv if a.startswith("--only=")), "")
HAN = re.compile(r"[가-힣]")
T0 = time.time()


def n_pages(pdf):
    r = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True)
    m = re.search(r"Pages:\s+(\d+)", r.stdout)
    return int(m.group(1)) if m else 0


def ocr(pdf, page, cache):
    if cache.exists():
        return cache.read_text(encoding="utf-8")
    if time.time() - T0 > BUDGET:
        return None
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["pdftoppm", "-r", "150", "-f", str(page), "-l", str(page), "-png", str(pdf), f"{td}/p"],
                       check=True, stderr=subprocess.DEVNULL, timeout=60)
        img = next(Path(td).glob("p*.png"))
        try:
            r = subprocess.run(["tesseract", str(img), "-", "-l", "kor+eng", "--psm", "6"], capture_output=True,
                               text=True, timeout=40,
                               env={"TESSDATA_PREFIX": str(TESS), "PATH": "/usr/bin:/bin", "OMP_THREAD_LIMIT": "1"})
            txt = r.stdout.replace("\f", "")
        except subprocess.TimeoutExpired:
            txt = ""
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(txt, encoding="utf-8")
    return txt


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for pdf in sorted(SRC.rglob("*.pdf")):
        rel = pdf.relative_to(SRC)
        if ONLY and ONLY not in rel.parts:
            continue
        dst = OUT / rel.with_suffix(".txt")
        dst.parent.mkdir(parents=True, exist_ok=True)
        txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, timeout=120).stdout.decode(
            "utf-8", "ignore")
        pages = txt.split("\f")
        if pages and not pages[-1].strip():
            pages = pages[:-1]
        np_ = max(len(pages), n_pages(pdf))
        han = len(HAN.findall(txt))
        # PDF co chu that: dung luon. Dap an co the chi la so/ky hieu nen kiem theo kich thuoc PDF
        src = "text"
        empty_key = "Dap_an" in pdf.name and len(re.sub(r"\s", "", txt)) < 100  # dap an dang anh
        if han < 50 * max(1, np_) // 10 and ("Dap_an" not in pdf.name or empty_key):
            cdir = OUT / "_ocr" / "_".join(rel.with_suffix("").parts)
            with ThreadPoolExecutor(3) as ex:
                res = list(ex.map(lambda p: ocr(pdf, p, cdir / f"p{p}.txt"), range(1, np_ + 1)))
            missing = sum(1 for r in res if r is None)
            pages = [r if r is not None else "" for r in res]
            src = "ocr" if not missing else f"ocr_thieu_{missing}"
            han = sum(len(HAN.findall(p)) for p in pages)
        if src.startswith("ocr") or not dst.exists():
            dst.write_text("\f".join(pages), encoding="utf-8")
        rows.append((str(rel), np_, han, src))
        print(f"{rel} pages={np_} han={han} {src}", flush=True)
    with (OUT / "_status.tsv").open("w", encoding="utf-8") as f:
        f.write("file\tpages\thangul\tsource\n")
        for r in rows:
            f.write("\t".join(map(str, r)) + "\n")


if __name__ == "__main__":
    main()
