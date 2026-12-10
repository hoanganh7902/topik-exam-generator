#!/usr/bin/env python3
"""Chạy liền các bước MÁY làm sau khi đề ĐẠT EVALS VÒNG 1: audio, ảnh, PDF, kiểm vòng 2 phần máy, xuất `ouput/`.

  python3 skill/scripts/pipeline.py <mã đề> [--so-de <thư mục exams/pbt>] [--dry-run] [--lam-lai] [--chi b7_audio,b8_pdf]

Các bước (SKILL.md bước 7–8, vòng 2 phần máy, bước 11): b7_audio, b7_text, b7_chart, b7_scene, b8_pdf, b9_check, b10_export.
- Chỉ chạy khi `bao-cao-vong1.md` ghi ĐẠT EVALS VÒNG 1 (không chạy cho đề chưa đạt).
- Trạng thái ghi ở `exams/pbt/<mã>/trang-thai-pipeline.json`; chạy lại thì bỏ qua bước đã xong NẾU `de-nhap.md` và `khung.tsv` không đổi
  kể từ lúc bước đó chạy (dấu vân tay `hash` lưu theo từng bước; đề đã đổi hoặc trạng thái cũ chưa có hash thì chạy lại, nhờ cache nên nhanh;
  thêm 2026-12-07). Mỗi bước xong khi mã thoát 0
  (b7_audio thoát 2 = "CHƯA XONG": tự chạy lại tối đa 12 lần). Bước không áp dụng (đề không có ảnh loại đó) được ghi "bỏ qua".
- b7_scene cần `IMAGE_API_KEY` (hoặc skill/.image.env); thiếu thì DỪNG ở bước đó và báo rõ, không làm tiếp PDF (PDF cần đủ ảnh).
- KHÔNG số hóa lên Miwiz và KHÔNG đẩy git: việc đó chỉ làm khi người dùng đồng ý. Không đọc hay in khóa.
- `--som`: chạy SỚM, trong lúc evals vòng 1 còn đang chạy (không cần ĐẠT): chỉ b7_audio, b7_text, b7_chart (không tốn tiền API).
  `--som-tranh` thêm b7_scene nhưng CHỈ cho câu đã qua cả ba tầng evals (vong1/trang-thai.json); chưa có trạng thái thì bỏ qua tranh.
  Sau khi đề ĐẠT, chạy `pipeline.py <mã>` bình thường: bước nào đề đổi thì chạy lại (cache), rồi PDF, vòng 2, xuất.
- Hai đề chạy cùng lúc được (mỗi đề một tiến trình, thư mục riêng); một đề chạy hai lần cùng lúc thì không.
"""
import argparse, hashlib, json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
STEPS = ["b7_audio", "b7_text", "b7_chart", "b7_scene", "b8_pdf", "b9_check", "b10_export"]
STEPS_SOM = ["b7_audio", "b7_text", "b7_chart"]      # --som: không tốn tiền API, an toàn khi đề còn có thể đổi
SCRIPT = {"b7_audio": "b7_make_audio.py", "b7_text": "b7_make_text_images.py", "b7_chart": "b7_make_chart_images.py",
          "b7_scene": "b7_make_scene_images.py", "b8_pdf": "b8_build_pdf.py", "b9_check": "b9_check_media.py",
          "b10_export": "b10_export_output.py"}
# thông điệp báo "đề không có loại ảnh này": mã thoát 1 hoặc 2 kèm câu này nghĩa là bỏ qua, không phải lỗi
KHONG_AP_DUNG = ("Không có khối [HÌNH]", "Không có khối")


def da_dat_vong1(d):
    try:
        for l in open(os.path.join(d, "bao-cao-vong1.md"), encoding="utf-8"):
            if l.startswith("## Kết luận"):
                return "ĐẠT EVALS VÒNG 1" in l and "CHƯA ĐẠT" not in l
    except OSError:
        pass
    return False


def dau_van_tay(d):
    """Hash nội dung đề (de-nhap.md + khung.tsv): bước nào chạy trên bản đề khác thì phải chạy lại."""
    h = hashlib.sha1()
    for f in ("de-nhap.md", "khung.tsv"):
        try:
            h.update(open(os.path.join(d, f), "rb").read())
        except OSError:
            h.update(b"-")
        h.update(b"\0")
    return h.hexdigest()[:16]


def cau_da_pass(d):
    """Số câu đã qua cả ba tầng evals (vong1/trang-thai.json); None nếu chưa có trạng thái."""
    try:
        st = json.load(open(os.path.join(d, "vong1", "trang-thai.json"), encoding="utf-8"))
        return sorted(int(n) for n, r in st["cau"].items() if all(r["pass"].get(t) for t in ("1", "2", "3")))
    except (OSError, ValueError, KeyError):
        return None


def lenh(buoc, ma, root, lam_lai=False, cau=None):
    c = [sys.executable, os.path.join(HERE, SCRIPT[buoc]), ma, "--so-de", root]
    if lam_lai and buoc == "b7_audio":
        c.append("--lam-lai")
    if cau and buoc == "b7_scene":
        c += ["--cau", ",".join(map(str, cau))]
    return c


def chay_buoc(buoc, ma, root, lam_lai, cau=None):
    """Trả (trang_thai, ghi_chu): 'xong' | 'bo-qua' | 'loi' | 'thieu-khoa'."""
    for lan in range(12 if buoc == "b7_audio" else 1):
        r = subprocess.run(lenh(buoc, ma, root, lam_lai and lan == 0, cau), capture_output=True, text=True)
        out = (r.stdout + r.stderr).strip()
        if r.returncode == 0:
            return "xong", out.splitlines()[-1] if out else ""
        if buoc == "b7_audio" and r.returncode == 2 and "CHƯA XONG" in out:
            continue
        if any(k in out for k in KHONG_AP_DUNG):
            return "bo-qua", "đề không có khối ảnh loại này"
        if "Thiếu biến môi trường IMAGE_API_KEY" in out:
            return "thieu-khoa", "thiếu IMAGE_API_KEY (đặt trong môi trường hoặc skill/.image.env)"
        return "loi", "\n".join(out.splitlines()[-12:])
    return "loi", "b7_audio vẫn CHƯA XONG sau 12 lần chạy"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--lam-lai", action="store_true", help="làm lại cả bước đã xong (và audio --lam-lai)")
    ap.add_argument("--chi", default=None, help="chỉ chạy các bước này, ví dụ b7_audio,b8_pdf")
    ap.add_argument("--som", action="store_true", help="chạy sớm (không cần ĐẠT evals): b7_audio, b7_text, b7_chart")
    ap.add_argument("--som-tranh", action="store_true", help="như --som, thêm b7_scene chỉ cho câu đã qua cả ba tầng evals")
    a = ap.parse_args()
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    if not os.path.isfile(os.path.join(d, "de-nhap.md")):
        sys.exit(f"Thiếu {d}/de-nhap.md")
    som = a.som or a.som_tranh
    if not som and not da_dat_vong1(d):
        sys.exit(f"{a.ma_de} chưa ghi ĐẠT EVALS VÒNG 1 trong bao-cao-vong1.md: không chạy media (tránh tốn khi đề còn phải sửa). "
                 "Muốn làm sớm phần không tốn tiền API: thêm --som (hoặc --som-tranh sau lượt evals đầu).")
    steps = [s for s in STEPS if not a.chi or s in a.chi.split(",")]
    cau_scene = None
    if som:
        steps = [s for s in steps if s in STEPS_SOM or (a.som_tranh and s == "b7_scene")]
        if "b7_scene" in steps:
            cau_scene = cau_da_pass(d)
            if not cau_scene:   # None (chưa có trạng thái) hoặc [] (chưa câu nào qua): KHÔNG được để --cau rỗng làm tạo tranh cả đề
                print("[b7_scene] chưa có câu nào qua cả ba tầng evals (hoặc chưa có vong1/trang-thai.json): bỏ qua tranh ở chế độ sớm")
                steps.remove("b7_scene")
    sp = os.path.join(d, "trang-thai-pipeline.json")
    try:
        st = json.load(open(sp, encoding="utf-8"))
    except (OSError, ValueError):
        st = {}
    # chạy sớm ghi trạng thái dưới khóa riêng "som-<bước>": bước chạy một phần (tranh chỉ cho câu đã pass) không được tính là đã xong khi chạy chính thức
    kh = (lambda x: "som-" + x) if som else (lambda x: x)
    if a.dry_run:
        for s in steps:
            h0 = dau_van_tay(d)
            ok = st.get(kh(s), {}).get("trang_thai") in ("xong", "bo-qua")
            print(("làm lại " if a.lam_lai else ("đã xong, bỏ qua " if ok and st[kh(s)].get("hash") == h0 else ("đề đã đổi hoặc chưa có hash, chạy lại " if ok else "sẽ chạy "))) + s + ": " + " ".join(os.path.basename(x) for x in lenh(s, a.ma_de, root, a.lam_lai, cau_scene)))
        return
    for s in steps:
        h0 = dau_van_tay(d)
        if not a.lam_lai and st.get(kh(s), {}).get("trang_thai") in ("xong", "bo-qua"):
            if st[kh(s)].get("hash") == h0:
                print(f"[{s}] đã {st[kh(s)]['trang_thai']} (đề không đổi), bỏ qua")
                continue
            print(f"[{s}] đã {st[kh(s)]['trang_thai']} nhưng đề đã đổi hoặc chưa có hash: chạy lại (có cache)")
        t0 = time.time()
        tt, gc = chay_buoc(s, a.ma_de, root, a.lam_lai, cau_scene)
        st[kh(s)] = {"trang_thai": tt, "ghi_chu": gc, "giay": round(time.time() - t0), "hash": h0}
        json.dump(st, open(sp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"[{s}] {tt} ({st[kh(s)]['giay']} s) {gc.splitlines()[0] if gc else ''}")
        if tt in ("loi", "thieu-khoa"):
            if tt == "loi":
                print(gc)
            sys.exit(f"Dừng ở {s}. Sửa rồi chạy lại đúng lệnh này (bước đã xong được bỏ qua).")
    if som:
        print("Xong phần chạy sớm. Khi đề ĐẠT EVALS VÒNG 1: python3 skill/scripts/pipeline.py " + a.ma_de + " (chỉ làm lại phần đề đã đổi, rồi PDF, vòng 2, xuất).")
        return
    print("Xong phần máy. Việc còn lại cần người: xem tranh, nghe audio (M5), rồi mới số hóa Miwiz khi người dùng đồng ý.")


if __name__ == "__main__":
    main()
