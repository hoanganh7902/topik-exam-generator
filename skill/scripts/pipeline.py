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
- GIAI ĐOẠN MIWIZ (người dùng chốt 2026-12-10: tự đẩy): sau khi xuất `ouput/` xong, chạy b10_deck (sinh bo-the-*.json) rồi b11_miwiz
  (`skill/miwiz/api/day-de-len-miwiz.py nap <mã>`: bài Công khai + bộ thẻ + thumbnail mẫu cố định + kiểm từng thẻ/ảnh), rồi gửi thông báo Telegram (chỉ gửi đi, không nhận lệnh;
  gửi không được thì chỉ ghi chú, không làm hỏng pipeline). Chỉ chạy khi dùng thư mục đề mặc định (không có --so-de) và không --som, không --khong-len-miwiz.
  Đề đã lên Miwiz mà sau đó de-nhap.md đổi thì DỪNG và báo (phải xóa bản cũ rồi nạp lại, script nạp không tự tạo lần hai).
  Tài khoản Miwiz đọc từ MIWIZ_USER/MIWIZ_PASS hoặc DOTENV_CONFIG_PATH (mặc định skill/miwiz/automation/.env nếu có). Không đẩy git. Không đọc hay in khóa.
- `--som`: chạy SỚM, trong lúc evals vòng 1 còn đang chạy (không cần ĐẠT): chỉ b7_audio, b7_text, b7_chart (không tốn tiền API).
  `--som-tranh` thêm b7_scene nhưng CHỈ cho câu đã qua cả ba tầng evals (vong1/trang-thai.json); chưa có trạng thái thì bỏ qua tranh.
  Sau khi đề ĐẠT, chạy `pipeline.py <mã>` bình thường: bước nào đề đổi thì chạy lại (cache), rồi PDF, vòng 2, xuất.
- Hai đề chạy cùng lúc được (mỗi đề một tiến trình, thư mục riêng); một đề chạy hai lần cùng lúc thì không.
"""
import argparse, hashlib, json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
STEPS = ["b7_audio", "b7_scene", "b7_text", "b7_chart", "b8_pdf", "b9_check", "b10_export"]
STEPS_MIWIZ = ["b10_deck", "b11_miwiz"]       # giai đoạn cuối, chỉ với thư mục đề mặc định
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


API_MIWIZ = os.path.join(ROOT, "skill", "miwiz", "api", "day-de-len-miwiz.py")
TELEGRAM = os.path.join(ROOT, "skill", "miwiz", "telegram_notify.py")
ENV_MIWIZ = os.path.join(ROOT, "skill", "miwiz", "automation", ".env")
STATE_API = os.path.join(ROOT, "skill", "miwiz", "automation", "outputs", "state-api")


def moi_truong_miwiz(env=None, env_file=ENV_MIWIZ):
    """Môi trường cho script nạp: giữ nguyên nếu đã có MIWIZ_USER/PASS hoặc DOTENV_CONFIG_PATH, không thì dùng tệp .env mặc định nếu có (chỉ truyền đường dẫn, không đọc)."""
    e = dict(os.environ if env is None else env)
    if not (e.get("MIWIZ_USER") and e.get("MIWIZ_PASS")) and not e.get("DOTENV_CONFIG_PATH") and os.path.isfile(env_file):
        e["DOTENV_CONFIG_PATH"] = env_file
    return e


def thong_bao_miwiz(ma, ok, rec=None, loi=""):
    """Nội dung Telegram (tiếng Việt, ngắn): kết quả số hóa Miwiz của một đề."""
    if not ok:
        return f"{ma}: số hóa Miwiz LỖI, chưa xác nhận hoàn tất. Xem log để biết trạng thái dữ liệu và kết quả dọn phần dở.\n{loi.strip()[-700:]}"
    rec = rec or {}
    dong = [f"{ma}: đã lên Miwiz (Công khai), kiểm từng thẻ và thumbnail đạt."]
    for k, u in (rec.get("url") or {}).items():
        dong.append(f"Bài {k}: {u}")
    if rec.get("so_the"):
        dong.append("Bộ thẻ: " + ", ".join(f"{k} {n} thẻ" for k, n in rec["so_the"].items()))
    if (rec.get("thoi_gian") or {}).get("tổng"):
        dong.append(f"Thời gian nạp: {rec['thoi_gian']['tổng']} giây")
    return "\n".join(dong)


def gui_telegram(ma, noi_dung, ok):
    """Gửi một chiều. Lỗi (ví dụ sandbox không có Keychain) chỉ in ghi chú."""
    if ok and os.environ.get("TOPIK_BATCH_RUN_ID"):
        print("[telegram] kết quả đề lưu trong nhật ký; phiên theo lịch gửi một kết quả cuối cả lô")
        return False
    muc = "2" if "-T2-" in ma else "1"
    ev = "complete" if ok else "failed"
    try:
        r = subprocess.run([sys.executable, TELEGRAM, "send", "--level", muc, "--event", ev],
                           input=noi_dung, capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as e:
        print(f"[telegram] chưa gửi trực tiếp được ({type(e).__name__}); xếp vào hộp thư")
        r = None
    if r is not None and r.returncode == 0:
        print("[telegram] " + (r.stdout.strip().splitlines() or ["đã gửi"])[-1])
        return True
    if r is not None:
        print("[telegram] chưa gửi trực tiếp được: " + ((r.stderr or r.stdout).strip().splitlines() or ["không rõ lý do"])[-1])
    # Sandbox không có Keychain: xếp hàng, tiến trình nền trên Mac (launchd) sẽ gửi. CHƯA phải đã gửi.
    try:
        q = subprocess.run([sys.executable, TELEGRAM, "enqueue", "--level", muc, "--event", ev],
                           input=noi_dung, capture_output=True, text=True, timeout=30)
        print("[telegram] " + ((q.stdout or q.stderr).strip().splitlines() or ["đã xếp hàng"])[-1] + " (chờ Mac gửi, chưa gửi)")
    except (OSError, subprocess.TimeoutExpired):
        print("[telegram] không xếp hàng được")
    return False


def giai_doan_miwiz(ma, d, st, sp, lam_lai):
    """Chạy b10_deck và b11_miwiz; trả True nếu xong, False nếu lỗi (đã in lý do)."""
    h0 = dau_van_tay(d)
    for buoc in STEPS_MIWIZ:
        cu = st.get(buoc, {})
        if not lam_lai and cu.get("trang_thai") == "xong":
            if cu.get("hash") == h0:
                print(f"[{buoc}] đã xong (đề không đổi), bỏ qua")
                continue
            if buoc == "b11_miwiz":
                print(f"[{buoc}] Đề {ma} đã lên Miwiz nhưng de-nhap.md/khung.tsv ĐÃ ĐỔI sau đó. Không tự nạp lần hai: xóa bản cũ trên Miwiz "
                      f"(day-de-len-miwiz.py hien-trang {ma}), xóa khóa {buoc} trong trang-thai-pipeline.json rồi chạy lại.")
                return False
        t0 = time.time()
        if buoc == "b10_deck":
            lenh_m = [sys.executable, os.path.join(HERE, "b10_build_deck.py"), ma]
            env = None
        else:
            lenh_m = [sys.executable, API_MIWIZ, "nap", ma]
            env = moi_truong_miwiz()
            if not (env.get("DOTENV_CONFIG_PATH") or (env.get("MIWIZ_USER") and env.get("MIWIZ_PASS"))):
                gc = "thiếu tài khoản Miwiz (MIWIZ_USER/MIWIZ_PASS hoặc DOTENV_CONFIG_PATH, hoặc tệp skill/miwiz/automation/.env)"
                st[buoc] = {"trang_thai": "thieu-khoa", "ghi_chu": gc, "giay": 0, "hash": h0}
                json.dump(st, open(sp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
                print(f"[{buoc}] {gc}")
                return False
        r = subprocess.run(lenh_m, capture_output=True, text=True, env=env)
        out = (r.stdout + r.stderr).strip()
        out_ng = "\n".join(x for x in out.splitlines() if not x.lstrip().startswith("(429"))
        tt = "xong" if r.returncode == 0 else "loi"
        st[buoc] = {"trang_thai": tt, "ghi_chu": "\n".join(out_ng.splitlines()[-3:]), "giay": round(time.time() - t0), "hash": h0}
        json.dump(st, open(sp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"[{buoc}] {tt} ({st[buoc]['giay']} s)")
        if tt == "loi":
            print("\n".join(out_ng.splitlines()[-12:]))
            if buoc == "b11_miwiz":
                gui_telegram(ma, thong_bao_miwiz(ma, False, loi="\n".join(out_ng.splitlines()[-6:])), False)
            return False
        if buoc == "b11_miwiz":
            rec = {}
            try:
                rec = json.load(open(os.path.join(STATE_API, ma + ".json"), encoding="utf-8"))
            except (OSError, ValueError):
                pass
            expected = {'bai'} if '-T1-' in ma else {'nv', 'doc'}
            deck_keys = {'nghe', 'doc'} if '-T1-' in ma else {'nghe', 'doc', 'viet'}
            if (not rec.get('thumbnail2_verified') or set(rec.get('thumbnails') or {}) != expected
                    or not rec.get('deck_thumbnails_verified') or set(rec.get('deck_thumbnails') or {}) != deck_keys):
                st[buoc]['trang_thai'] = 'loi'
                st[buoc]['ghi_chu'] = 'Thiếu biên nhận thumbnail, chưa báo hoàn tất'
                json.dump(st, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
                print(st[buoc]['ghi_chu'])
                return False
            gui_telegram(ma, thong_bao_miwiz(ma, True, rec), True)
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--lam-lai", action="store_true", help="làm lại cả bước đã xong (và audio --lam-lai)")
    ap.add_argument("--chi", default=None, help="chỉ chạy các bước này, ví dụ b7_audio,b8_pdf")
    ap.add_argument("--som", action="store_true", help="chạy sớm (không cần ĐẠT evals): b7_audio, b7_text, b7_chart")
    ap.add_argument("--som-tranh", action="store_true", help="như --som, thêm b7_scene chỉ cho câu đã qua cả ba tầng evals")
    ap.add_argument("--khong-len-miwiz", action="store_true", help="dừng sau khi xuất ouput/, không tự số hóa lên Miwiz")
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
        if not som and a.so_de is None and not a.khong_len_miwiz and (not a.chi or "b11_miwiz" in a.chi.split(",")):
            for b in STEPS_MIWIZ:
                ok = st.get(b, {}).get("trang_thai") == "xong" and st[b].get("hash") == dau_van_tay(d)
                print(("đã xong, bỏ qua " if ok else "sẽ chạy ") + b + " (tự số hóa Miwiz; tắt bằng --khong-len-miwiz)")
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
    tu_dong = a.so_de is None and not a.khong_len_miwiz and (not a.chi or "b11_miwiz" in a.chi.split(","))
    if not tu_dong:
        print("Xong phần máy. Chưa số hóa Miwiz (" + ("dùng --so-de" if a.so_de else "--khong-len-miwiz hoặc --chi") + "). Số hóa: python3 skill/miwiz/api/day-de-len-miwiz.py nap " + a.ma_de)
        return
    print("Xong phần máy; chuyển sang giai đoạn Miwiz.")
    if not giai_doan_miwiz(a.ma_de, d, st, sp, a.lam_lai):
        sys.exit(f"Dừng ở giai đoạn Miwiz của {a.ma_de}. ouput/ đã xuất xong; xem thông báo ở trên rồi chạy lại đúng lệnh này.")
    print("Xong: đề đã lên Miwiz. Việc còn lại cần người: xem tranh, nghe audio (M5).")


if __name__ == "__main__":
    main()
