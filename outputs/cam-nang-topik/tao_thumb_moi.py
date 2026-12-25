#!/usr/bin/env python3
"""Dựng thumbnail còn thiếu cho các bài đã đăng (đọc <thư mục>/da-dang.json).

  PYTHONPATH=.runtime/topik-macos-py39/lib /usr/bin/python3 outputs/cam-nang-topik/tao_thumb_moi.py topik1|topik2

Bài đã có ảnh trong thumb/<thư mục>/ thì bỏ qua. TOPIK I dùng mẫu xanh gốc, TOPIK II dùng mẫu cam. Sau đó chạy doi_thumb.py <thư mục> --lam.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
loai = sys.argv[1]
mau, xanh = ("mau-goc-t1-that.png", "xanh") if loai == "topik1" else ("mau-goc.png", None)
os.makedirs(f"{HERE}/thumb/{loai}", exist_ok=True)
d = json.load(open(f"{HERE}/{loai}/da-dang.json", encoding="utf-8"))
moi = 0
for k, v in d.items():
    out = f"{HERE}/thumb/{loai}/{k[:-5]}.png"
    if os.path.exists(out):
        continue
    bar, _, rest = v["ten"].partition(" · ")
    m = re.search(r"cấp (\d)", rest)
    cmd = ["/usr/bin/python3", f"{HERE}/thumb-demo/dung_thumb.py", bar, out, f"{HERE}/thumb-demo/{mau}", f"Cấp {m.group(1)}"]
    if xanh:
        cmd.append(xanh)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"LỖI {k}: {r.stderr[-200:]}")
    moi += 1
    print("đã dựng", os.path.basename(out))
print(f"{moi} ảnh mới")
