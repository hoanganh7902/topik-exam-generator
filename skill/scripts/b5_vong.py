#!/usr/bin/env python3
"""Gộp các lệnh điều phối lặp lại của một vòng evals thành hai lệnh, để phiên điều phối đỡ tốn lượt gọi.

  python3 skill/scripts/b5_vong.py truoc <mã đề> [--gop] [--bo-qua-gen] [--thu-muc <đường dẫn dự án cho agent>] [--so-de <thư mục>]
  python3 skill/scripts/b5_vong.py sau   <mã đề> [--che-do-va] [--so-de <thư mục>]

truoc: [--gop: gộp parts/ thành de-nhap.md (b4_gop_phan.py --ghi-de)] → sinh phần tự sinh (b4_gen_scripts.py) →
       b5_round.py chuan-bi (tầng 1 và lời giao việc cho giải mù, duyệt bản ngữ). Dừng ngay nếu một bước báo lỗi
       và nói rõ bước nào. In ra tóm tắt ngắn, không in lại đầu ra dài của từng script (chi tiết ở các báo cáo trong exams/pbt/<mã>/).
sau:   b5_round.py gom (kèm --che-do-va nếu cần) → in kết luận và việc kế tiếp (sửa lỗi hay sang media).

Không giao agent và không sửa nội dung đề: việc giao giải mù, duyệt bản ngữ và sửa lỗi vẫn do điều phối làm
bằng lời giao việc đã sinh trong exams/pbt/<mã>/vong1/luot/. Mỗi bước vẫn là script gốc, không có logic kiểm mới.
"""
import argparse
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
MA = re.compile(r"PBT-T[12]-\d{4,}$")


def chay(script, args):
    r = subprocess.run([sys.executable, os.path.join(HERE, script)] + args, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


def _duoi(out, n=12):
    dong = [d for d in out.splitlines() if d.strip()]
    return "\n".join(dong[-n:])


def truoc(ma, gop=False, thu_muc=None, so_de=None, bo_qua_gen=False):
    chung = ["--so-de", so_de] if so_de else []
    thu_muc_de = os.path.join(so_de or os.path.join(ROOT, "exams", "pbt"), ma)
    if not gop and not os.path.isfile(os.path.join(thu_muc_de, "de-nhap.md")):
        # chưa có de-nhap.md (vòng đầu, đề soạn theo phần): tự gộp parts/, không bắt người gọi nhớ cờ --gop
        parts = os.path.join(thu_muc_de, "parts")
        if os.path.isdir(parts) and any(f.endswith(".md") for f in os.listdir(parts)):
            gop = True
            print("[OK] chưa có de-nhap.md nhưng có parts/: tự gộp (không cần --gop)")
        else:
            print(f"[LỖI] {ma} chưa có de-nhap.md và không có parts/*.md: chưa có gì để chuẩn bị lượt evals.")
            return 1
    if gop and os.path.isfile(os.path.join(so_de or os.path.join(ROOT, "exams", "pbt"), ma, "vong1", "trang-thai.json")):
        print(f"[LỖI] --gop bị từ chối: {ma} đã có vòng evals, gộp lại từ parts/ sẽ ghi đè các bản vá trong de-nhap.md. "
              "Chỉ dùng --gop ở vòng đầu tiên.")
        return 1
    buoc = []
    if gop:
        buoc.append(("gộp parts/ thành de-nhap.md", "b4_gop_phan.py", [ma, "--ghi-de"] + chung))
    if not bo_qua_gen:
        buoc.append(("sinh phần tự sinh (kịch bản voice)", "b4_gen_scripts.py", [ma] + chung))
    cb = ["chuan-bi", ma] + chung
    if thu_muc:
        cb += ["--thu-muc", thu_muc]
    buoc.append(("chuẩn bị lượt evals", "b5_round.py", cb))
    for ten, script, args in buoc:
        rc, out = chay(script, args)
        if rc != 0:
            print(f"[LỖI] {ten}: {script} trả mã {rc}. Dừng, chưa chạy các bước sau.")
            print(_duoi(out))
            return 1
        print(f"[OK] {ten}")
        if script == "b5_round.py":
            for d in out.splitlines():
                if d.startswith(("Tầng 1:", "Câu test tầng", "  - vong1/luot/")) or "giao tối đa" in d:
                    print(d)
    return 0


def sau(ma, che_do_va=False, so_de=None):
    chung = ["--so-de", so_de] if so_de else []
    args = ["gom", ma] + chung + (["--che-do-va"] if che_do_va else [])
    rc, out = chay("b5_round.py", args)
    if rc != 0:
        print(f"[LỖI] gom kết quả evals: b5_round.py trả mã {rc}.")
        print(_duoi(out))
        return 1
    dat = "ĐẠT EVALS VÒNG 1" in out and "CHƯA ĐẠT" not in out
    for d in out.splitlines():
        if d.startswith(("Tầng 2:", "Tầng 3:", "Phân xử:", "## Kết luận")):
            print(d)
    if dat:
        print(f"Việc kế tiếp: đạt evals vòng 1 → sang media (pipeline.py {ma}).")
    else:
        va = f" Agent sửa lỗi ghi va.json rồi chạy b4_ap_dung_sua.py." if che_do_va else ""
        print(f"Việc kế tiếp: giao agent sửa lỗi theo exams/pbt/{ma}/vong1/luot/sua-loi.md.{va} "
              f"Sau đó chạy lại: python3 skill/scripts/b5_vong.py truoc {ma}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="lenh", required=True)
    t = sub.add_parser("truoc")
    t.add_argument("ma_de")
    t.add_argument("--gop", action="store_true")
    t.add_argument("--bo-qua-gen", action="store_true", help="bỏ bước sinh phần tự sinh (chỉ khi thử trên đề thiếu câu)")
    t.add_argument("--thu-muc", default=None)
    t.add_argument("--so-de", default=None)
    s = sub.add_parser("sau")
    s.add_argument("ma_de")
    s.add_argument("--che-do-va", action="store_true")
    s.add_argument("--so-de", default=None)
    a = ap.parse_args(argv)
    if not MA.match(a.ma_de):
        print("LỖI: mã đề không hợp lệ", file=sys.stderr)
        return 1
    if a.lenh == "truoc":
        return truoc(a.ma_de, a.gop, a.thu_muc, a.so_de, a.bo_qua_gen)
    return sau(a.ma_de, a.che_do_va, a.so_de)


if __name__ == "__main__":
    sys.exit(main())
