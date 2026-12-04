#!/usr/bin/env python3
"""Gom mọi file cuối của một đề vào thư mục ouput/<mã đề>/ để người dùng xem. Dùng lại cho mọi đề.

  python3 skill/scripts/b10_export_output.py <mã đề> [--so-de <thư mục exams/pbt>] [--ouput <thư mục>]

Kết quả (mỗi mã đề một thư mục):
  ouput/<mã đề>/de-thi.pdf  dap-an.pdf  script-nghe.pdf   (TOPIK II: de-thi-nghe-viet.pdf dap-an-nghe-viet.pdf de-thi-doc.pdf dap-an-doc.pdf script-nghe.pdf)
  ouput/<mã đề>/anh/*.png          (mọi hình của đề: tranh AI, hình chữ, đồ thị)
  ouput/<mã đề>/voice/*.mp3        (mọi tệp audio, đúng tên 1-00 ... 1-30)
Chỉ SAO CHÉP (không di chuyển) từ exams/pbt/<mã đề>/pdf, images, audio; thư mục anh/ và voice/ được làm sạch trước khi chép để không còn tệp cũ.
Không chép ảnh gốc _raw, bộ nhớ đệm _cache, _signals, báo cáo. Kiểm: số hình khớp khối [HÌNH] trong de-nhap.md, số audio khớp kịch bản,
đủ ba PDF; thiếu thì dừng và nói thiếu gì (chưa tạo media thì chưa xuất).
"""
import argparse, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
BD = "<!-- BẮT ĐẦU TỰ SINH -->"
PDFS_T1 = ("de-thi.pdf", "dap-an.pdf", "script-nghe.pdf")
PDFS_T2 = ("de-thi-nghe-viet.pdf", "dap-an-nghe-viet.pdf", "de-thi-doc.pdf", "dap-an-doc.pdf", "script-nghe.pdf")   # TOPIK II: hai bài như đề thật


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--ouput", default=None, help="thư mục gốc của file cuối (mặc định ouput/Topik1 hoặc ouput/Topik2)")
    a = ap.parse_args()
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    PDFS = PDFS_T2 if "-T2-" in a.ma_de else PDFS_T1
    text = open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read()
    draft, tail = text.split(BD)[0], text[text.index(BD):] if BD in text else ""
    imgs = sorted(set(re.findall(r"\[HÌNH \| câu \d+ \| loại [A-E] \| tệp ([^\s|]+) \|", draft)))
    tracks = sorted(set(re.findall(r"\[TỆP (\d+-\d+) \|", tail)))
    loi = []
    for n in PDFS:
        if not os.path.isfile(os.path.join(d, "pdf", n)):
            loi.append(f"thiếu pdf/{n}")
    for n in imgs:
        if not os.path.isfile(os.path.join(d, "images", n)):
            loi.append(f"thiếu images/{n}")
    for n in tracks:
        if not os.path.isfile(os.path.join(d, "audio", n + ".mp3")):
            loi.append(f"thiếu audio/{n}.mp3")
    if loi:
        sys.exit("Chưa xuất được, " + a.ma_de + ": " + "; ".join(loi[:12]) + (" ..." if len(loi) > 12 else ""))
    sys.path.insert(0, HERE)
    import t2num as T2
    out = T2.ouput_dir(ROOT, a.ma_de, a.ouput)
    os.makedirs(out, exist_ok=True)
    for n in PDFS:
        shutil.copy2(os.path.join(d, "pdf", n), os.path.join(out, n))
    for sub, files, src, ext in (("anh", imgs, "images", ""), ("voice", tracks, "audio", ".mp3")):
        dst = os.path.join(out, sub)
        shutil.rmtree(dst, ignore_errors=True)
        os.makedirs(dst)
        for n in files:
            shutil.copy2(os.path.join(d, src, n + ext), os.path.join(dst, n + ext))
    mb = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(out) for f in fs) / 1e6
    print(f"Đã xuất {a.ma_de} vào {out}: {len(PDFS)} PDF, {len(imgs)} ảnh, {len(tracks)} voice ({mb:.1f} MB)")


if __name__ == "__main__":
    main()
