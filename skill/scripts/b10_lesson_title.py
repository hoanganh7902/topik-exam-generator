#!/usr/bin/env python3
"""In tiêu đề bài học Miwiz của một đề theo quy tắc người dùng chốt 2026-12-02:

    [Mã đề] Đề tham khảo số N - <tiêu đề lấy trong đề thi PDF>

  python3 skill/scripts/b10_lesson_title.py <mã đề> [--so-de <thư mục exams/pbt>]

Ví dụ: PBT-T1-0001 -> "[PBT-T1-0001] Đề tham khảo số 1 - 한국어능력시험 TOPIK I".
N là số thứ tự trong mã đề (bỏ số 0 đầu). Tiêu đề lấy từ dòng chữ đầu tiên của trang 1 trong pdf/de-thi.pdf (cần pdftotext).
Dùng: LESSON_TITLE="$(python3 skill/scripts/b10_lesson_title.py PBT-T1-0001)" khi chạy lesson-pdf-create.spec.ts.
"""
import argparse, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


def title_of(ma_de, root):
    m = re.fullmatch(r"(PBT-T[12])-(\d+)", ma_de)
    if not m:
        sys.exit("Mã đề phải dạng PBT-T1-0001 hoặc PBT-T2-0001")
    pdf = os.path.join(root, ma_de, "pdf", "de-thi.pdf")
    if not os.path.isfile(pdf):
        sys.exit(f"Chưa có {pdf}: chạy b8_build_pdf.py trước")
    p = subprocess.run(["pdftotext", "-f", "1", "-l", "1", pdf, "-"], capture_output=True, text=True)
    if p.returncode != 0:
        sys.exit("pdftotext lỗi: " + p.stderr.strip()[:100])
    first = next((l.strip() for l in p.stdout.splitlines() if l.strip()), "")
    if not first:
        sys.exit("Không đọc được tiêu đề ở trang 1 của de-thi.pdf")
    return f"[{ma_de}] Đề tham khảo số {int(m.group(2))} - {first}"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    a = ap.parse_args()
    print(title_of(a.ma_de, os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))))
