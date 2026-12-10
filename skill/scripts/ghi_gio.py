#!/usr/bin/env python3
"""Ghi giờ từng giai đoạn làm một đề, để đo thời gian thật thay vì đoán.

  python3 skill/scripts/ghi_gio.py <mã đề> <sự kiện>     ghi một dòng vào exams/pbt/<mã>/thoi-gian-giai-doan.log
  python3 skill/scripts/ghi_gio.py <mã đề> --tom-tat       in thời gian giữa hai sự kiện liền nhau

Tên sự kiện tự đặt, nên theo cặp bat-dau/xong, ví dụ: soan-bat-dau, soan-xong, evals-chuan-bi, evals-gom, sua-bat-dau, sua-xong.
b5_round.py tự ghi evals-chuan-bi và evals-gom (kèm số lượt). Media đã có giây từng bước trong pipeline.py.
Tệp log chỉ thêm dòng, không sửa. Không đụng tệp nào khác của đề.
"""
import argparse, datetime, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
TEN = "thoi-gian-giai-doan.log"


def duong_dan(ma, root=None):
    return os.path.join(root or os.path.join(ROOT, "exams", "pbt"), ma, TEN)


def ghi(ma, su_kien, root=None, ghi_chu="", bay_gio=None):
    p = duong_dan(ma, root)
    if not os.path.isdir(os.path.dirname(p)):
        return False
    t = (bay_gio or datetime.datetime.now()).strftime("%Y-%m-%dT%H:%M:%S")
    with open(p, "a", encoding="utf-8") as f:
        f.write(f"{t}\t{su_kien}\t{ghi_chu}\n")
    return True


def doc(ma, root=None):
    p = duong_dan(ma, root)
    if not os.path.exists(p):
        return []
    rows = []
    for dong in open(p, encoding="utf-8"):
        c = dong.rstrip("\n").split("\t")
        if len(c) >= 2:
            rows.append((datetime.datetime.fromisoformat(c[0]), c[1], c[2] if len(c) > 2 else ""))
    return rows


def tom_tat(ma, root=None):
    rows = doc(ma, root)
    out = []
    for (t0, s0, _), (t1, s1, g1) in zip(rows, rows[1:]):
        ph = (t1 - t0).total_seconds() / 60
        out.append(f"{s0} → {s1}: {ph:.1f} phút" + (f" ({g1})" if g1 else ""))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("su_kien", nargs="?")
    ap.add_argument("--ghi-chu", default="")
    ap.add_argument("--tom-tat", action="store_true")
    ap.add_argument("--so-de", default=None)
    a = ap.parse_args()
    if a.tom_tat:
        dong = tom_tat(a.ma_de, a.so_de)
        print("\n".join(dong) if dong else "chưa đủ hai sự kiện để tóm tắt")
        return
    if not a.su_kien:
        sys.exit("thiếu tên sự kiện (hoặc dùng --tom-tat)")
    if not ghi(a.ma_de, a.su_kien, a.so_de, a.ghi_chu):
        sys.exit(f"không có thư mục đề {a.ma_de}")


if __name__ == "__main__":
    main()
