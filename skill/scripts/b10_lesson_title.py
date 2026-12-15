#!/usr/bin/env python3
"""Generate public lesson titles without codes; preserve the Korean PDF heading."""
import argparse, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


sys.path.insert(0, os.path.join(ROOT, 'skill', 'miwiz', 'api'))
from exam_naming import lesson_title, pdf_title_from_deck

PDF_PHAN = {"nghe-viet": "de-thi-nghe-viet.pdf", "doc": "de-thi-doc.pdf"}   # TOPIK II: hai bài như đề thật


KY_NANG = {None: "Nghe + Đọc", "nghe-viet": "Nghe + Viết", "doc": "Đọc"}   # kỹ năng ở CUỐI tiêu đề bài học (người dùng chốt 2026-12-04)


def _tieu_de_tu_bo_the(ma_de, root, phan=None):
    """Tiêu đề PDF = phần sau cùng của deckName trong ouput/<Topik1|Topik2>/<mã>/bo-the-*.json (sinh từ cùng PDF).
    Phải lấy ĐÚNG bộ thẻ của phần đang hỏi (T2: nghe-viet -> bo-the-nghe.json, doc -> bo-the-doc.json; T1: bo-the-nghe.json);
    lấy nhầm bộ thẻ khác sẽ ra tiêu đề sai (bản trước lấy bo-the-doc.json cho cả bài Nghe + Viết: "읽기" thay vì "듣기 · 쓰기")."""
    import glob, json
    ouput = os.path.normpath(os.path.join(root, "..", "..", "ouput"))
    ten = "doc" if phan == "doc" else "nghe"
    for f in sorted(glob.glob(os.path.join(ouput, "Topik*", ma_de, f"bo-the-{ten}.json"))):
        try:
            data = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        return pdf_title_from_deck(data)
    return ""


def title_of(ma_de, root, phan=None, ky_nang=True):
    m = re.fullmatch(r"(PBT-T[12])-(\d+)", ma_de)
    if not m:
        sys.exit("Mã đề phải dạng PBT-T1-0001 hoặc PBT-T2-0001")
    if m.group(1) == "PBT-T2" and not phan:
        sys.exit("TOPIK II có hai bài: thêm --phan nghe-viet hoặc --phan doc")
    pdf = os.path.join(root, ma_de, "pdf", PDF_PHAN[phan] if phan else "de-thi.pdf")
    if not os.path.isfile(pdf):
        sys.exit(f"Chưa có {pdf}: chạy b8_build_pdf.py trước")
    try:
        p = subprocess.run(["pdftotext", "-f", "1", "-l", "1", pdf, "-"], capture_output=True, text=True)
    except FileNotFoundError:
        p = None   # máy không có pdftotext (ví dụ macOS chưa cài poppler): lấy tiêu đề từ bộ thẻ đã sinh cùng mã đề
    if p is not None and p.returncode != 0:
        sys.exit("pdftotext lỗi: " + p.stderr.strip()[:100])
    if p is None:
        first = _tieu_de_tu_bo_the(ma_de, root, phan)
        if not first:
            sys.exit("Không có pdftotext và chưa có bo-the-*.json để lấy tiêu đề: cài poppler (brew install poppler)")
    else:
        first = next((l.strip() for l in p.stdout.splitlines() if l.strip()), "")
    if not first:
        sys.exit("Không đọc được tiêu đề ở trang 1 của de-thi.pdf")
    kind = ('doc' if phan == 'doc' else 'nv') if m.group(1) == 'PBT-T2' else None
    result = lesson_title(ma_de, first, kind)
    if not ky_nang and kind:
        result = result.rsplit(' - ', 1)[0]
    return result



if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--phan", choices=list(PDF_PHAN), default=None, help="TOPIK II: nghe-viet hoặc doc")
    a = ap.parse_args()
    print(title_of(a.ma_de, os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt")), a.phan))
