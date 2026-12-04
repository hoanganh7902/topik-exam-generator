#!/usr/bin/env python3
"""In tiêu đề bài học Miwiz của một đề theo quy tắc người dùng chốt 2026-12-02:

    [Mã đề] Đề tham khảo số N - <tiêu đề lấy trong đề thi PDF>

  python3 skill/scripts/b10_lesson_title.py <mã đề> [--so-de <thư mục exams/pbt>]

Ví dụ: PBT-T1-0001 -> "[PBT-T1-0001] Đề tham khảo số 1 - 한국어능력시험 TOPIK I - Nghe + Đọc"; T2: "... - Nghe + Viết" hoặc "... - Đọc" (kỹ năng ở cuối).
N là số thứ tự trong mã đề (bỏ số 0 đầu). Tiêu đề lấy từ dòng chữ đầu tiên của trang 1 trong pdf/de-thi.pdf (cần pdftotext).
Dùng: LESSON_TITLE="$(python3 skill/scripts/b10_lesson_title.py PBT-T1-0001)" khi chạy lesson-pdf-create.spec.ts.
"""
import argparse, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


PDF_PHAN = {"nghe-viet": "de-thi-nghe-viet.pdf", "doc": "de-thi-doc.pdf"}   # TOPIK II: hai bài như đề thật


KY_NANG = {None: "Nghe + Đọc", "nghe-viet": "Nghe + Viết", "doc": "Đọc"}   # kỹ năng ở CUỐI tiêu đề bài học (người dùng chốt 2026-12-04)


def title_of(ma_de, root, phan=None, ky_nang=True):
    m = re.fullmatch(r"(PBT-T[12])-(\d+)", ma_de)
    if not m:
        sys.exit("Mã đề phải dạng PBT-T1-0001 hoặc PBT-T2-0001")
    if m.group(1) == "PBT-T2" and not phan:
        sys.exit("TOPIK II có hai bài: thêm --phan nghe-viet hoặc --phan doc")
    pdf = os.path.join(root, ma_de, "pdf", PDF_PHAN[phan] if phan else "de-thi.pdf")
    if not os.path.isfile(pdf):
        sys.exit(f"Chưa có {pdf}: chạy b8_build_pdf.py trước")
    p = subprocess.run(["pdftotext", "-f", "1", "-l", "1", pdf, "-"], capture_output=True, text=True)
    if p.returncode != 0:
        sys.exit("pdftotext lỗi: " + p.stderr.strip()[:100])
    first = next((l.strip() for l in p.stdout.splitlines() if l.strip()), "")
    if not first:
        sys.exit("Không đọc được tiêu đề ở trang 1 của de-thi.pdf")
    base = f"[{ma_de}] Đề tham khảo số {int(m.group(2))} - {first}"
    return f"{base} - {KY_NANG[phan]}" if ky_nang else base      # ky_nang=False: tiêu đề không có hậu tố (b10_build_deck dùng để đặt tên bộ thẻ)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--phan", choices=list(PDF_PHAN), default=None, help="TOPIK II: nghe-viet hoặc doc")
    a = ap.parse_args()
    print(title_of(a.ma_de, os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt")), a.phan))
