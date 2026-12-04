#!/usr/bin/env python3
"""Một lượt evals vòng 1 (kiểm bản nháp): mọi vai chạy CÙNG MỘT ĐỢT. Dùng được cho mọi đề, không gắn với đề cụ thể.

  python3 skill/scripts/b5_round.py chuan-bi <mã đề> [--thu-muc <đường dẫn dự án cho agent>] [--so-de <thư mục exams/pbt>]
  python3 skill/scripts/b5_round.py gom      <mã đề> [--so-de <thư mục exams/pbt>]
  (KHÔNG dùng -I: tầng 1 cần kiwipiepy ở gói người dùng)

chuan-bi: chạy tầng 1 (b5_run_evals.py), xác định câu MỚI hoặc ĐÃ SỬA cần test (câu đã pass và không đổi thì không test lại),
  dựng bản mù và gói duyệt, rồi ghi lời giao việc ĐÃ ĐIỀN BIẾN từ file vai trong skill/evals/vai/ vào exams/pbt/<mã>/vong1/luot/:
    giai-mu.md  doc.md  duyet-A.md  duyet-B.md        (đợt 1: giao cùng lúc bốn agent)
  Lượt cũ trong vong1/luot/ được chuyển vào vong1/da-xu-ly/luot-<giờ>/.
gom: gộp kết quả trong vong1/luot/ (giai.json, doc.json, a.json, b.json; giai2.json, c.json nếu có) vào tầng 2, tầng 3, rồi chạy
  b5_run_evals.py --chi-tong-hop. Nếu còn việc phải quyết thì ghi lời giao việc đợt 2:
    giai-mu-2.md (câu lệch đáp án khai báo)   phan-xu.md (bất đồng giữa hai người duyệt, CẢNH BÁO còn mở)
  rồi chạy lại gom sau khi có giai2.json, c.json. Gom chạy lại nhiều lần được (nhớ phần đã gộp ở luot/trang-thai-luot.json).
Vai và quy tắc: skill/evals/vai/00-dieu-phoi.md, quy-tac-chung.md.
"""
import argparse, datetime, json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from b5_merge_native_review import SOFT as SOFT_MUC
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
VAI = os.path.join(ROOT, "skill", "evals", "vai")
MARK = "## NỘI DUNG GIAO VIỆC"
THU_MUC_MAC_DINH = "/Users/jessikaa/MIWIZ/topik-exam-generator"

LOAI = {
    "1": dict(LOAI_DE="TOPIK I (PBT)", TRINH_DO="cấp 1–2 (A1–A2)",
              DESIGN_GUIDE="`design-guide/pbt/topik1-nghe.md`, `design-guide/pbt/topik1-doc.md`"),
    "2": dict(LOAI_DE="TOPIK II (PBT)", TRINH_DO="cấp 3–6 (B1–C2)",
              DESIGN_GUIDE="`design-guide/pbt/topik2-nghe.md`, `design-guide/pbt/topik2-doc.md`, `design-guide/pbt/topik2-viet.md`"),
}


def load_json(p, default):
    try:
        return json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return default


def save_json(p, o):
    json.dump(o, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def run(script, args):
    p = subprocess.run([sys.executable, os.path.join(HERE, script)] + args, capture_output=True, text=True)
    return p.returncode, (p.stdout + p.stderr).strip()


def role_body(fname):
    t = open(os.path.join(VAI, fname), encoding="utf-8").read()
    if MARK not in t:
        sys.exit(f"File vai {fname} thiếu mục '{MARK}'")
    return t.split(MARK, 1)[1].lstrip("\n")


def fill(body, **kw):
    for k, v in kw.items():
        body = body.replace("{" + k + "}", str(v))
    left = sorted(set(re.findall(r"\{([A-Z_]+)\}", body)))
    if left:
        sys.exit(f"Còn biến chưa điền trong lời giao việc: {left}")
    return body


def loai_de(ma):
    m = re.match(r"PBT-T([12])-\d+$", ma)
    if not m:
        sys.exit("Mã đề phải dạng PBT-T1-0001 hoặc PBT-T2-0001")
    return LOAI[m.group(1)]


def fmt(lst):
    return ", ".join(str(x) for x in sorted(lst)) if lst else "không có"


def load_state(vd):
    st = load_json(os.path.join(vd, "trang-thai.json"), {})
    if not st:
        sys.exit("Chưa có vong1/trang-thai.json: chạy chuan-bi trước")
    return st


def open_warnings(d):
    """CẢNH BÁO còn mở chưa có quyết định (cùng quy tắc với b5_make_review_pack.py)."""
    vd = os.path.join(d, "vong1")
    st = load_state(vd)
    items = load_json(os.path.join(vd, "tang1.json"), []) + st["loi"].get("2", []) + st["loi"].get("3", [])
    qd = st.get("qd", {})
    out = [i for i in items if i["muc"] == "CẢNH BÁO" and f"{i['ma_muc']}|{i['cau']}" not in qd]
    out.sort(key=lambda i: (i["cau"] if i["cau"] is not None else 0, i["ma_muc"]))
    return out



def phieu_sua(d):
    """Tách 'Phiếu sửa theo câu' và 'Vấn đề cấp đề' của bao-cao-vong1.md thành hai danh sách dòng (CHẶN, CẢNH BÁO)."""
    try:
        t = open(os.path.join(d, "bao-cao-vong1.md"), encoding="utf-8").read()
    except OSError:
        return [], []
    sec = re.search(r"^## 2\. Phiếu sửa theo câu.*?\n(.*?)(?=^## 4\.)", t, re.M | re.S)
    chan, canh, cur, last = [], [], None, None
    for l in (sec.group(1) if sec else "").splitlines():
        h = re.match(r"### câu (\d+)", l)
        if h:
            cur = f"Câu {h.group(1)}"
            continue
        if re.match(r"## 3\.", l):
            cur = "Cấp đề"
            continue
        x = re.match(r"- \*\*\[(CHẶN|CẢNH BÁO)\] (\w+)\*\* \(tầng \d\): (.*)", l)
        if x:
            last = [f"{cur or 'Cấp đề'} ({x.group(2)}): {x.group(3)}"]
            (chan if x.group(1) == "CHẶN" else canh).append(last)
            continue
        y = re.match(r"\s*- Yêu cầu sửa: (.*)", l)
        if y and last is not None:
            last[0] += f"; yêu cầu sửa: {y.group(1)}"
    return [x[0] for x in chan], [x[0] for x in canh]


def da_chap_nhan(d):
    st = load_json(os.path.join(d, "vong1", "trang-thai.json"), {})
    return [f"{k.replace('|', ' câu ')}: {v.get('ly_do', '')[:140]}" for k, v in st.get("qd", {}).items() if v.get("quyet_dinh") == "chấp nhận"]


BD = "<!-- BẮT ĐẦU TỰ SINH -->"
CHAN_TRANG = "<!-- tự chứa -->"
FOOT = ("\n\n---\n### Nếu ứng dụng của bạn không có công cụ đọc/ghi file\n\n"
        "Nội dung cần đọc được đính ở phụ lục bên dưới (nếu có). Khi không ghi được file, in JSON kết quả đầy đủ trong MỘT khối ```json; "
        "người dùng sẽ lưu vào đường dẫn kết quả ghi ở trên. Vẫn tuân thủ mọi điều cấm về việc xem tài liệu khác.\n")


def tu_chua(d, luot, noi_tuyen):
    """Làm mỗi lời giao việc trong luot/ dùng được ở ứng dụng bất kỳ: thêm chân hướng dẫn, và (khi --noi-tuyen) đính nội dung cần đọc."""
    raw = ""
    try:
        raw = open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read().split(BD)[0]
    except OSError:
        pass
    def doc(p):
        try:
            return open(p, encoding="utf-8").read()
        except OSError:
            return ""
    for name in sorted(os.listdir(luot)):
        if not name.endswith(".md") or name.startswith("mu-"):
            continue
        fp = os.path.join(luot, name)
        t = open(fp, encoding="utf-8").read()
        if CHAN_TRANG in t:
            continue
        t += FOOT
        if noi_tuyen:
            if name.startswith("giai-mu"):
                t += "\n## Phụ lục: bản đề mù (file vong1/ban-mu.md)\n\n" + doc(os.path.join(d, "vong1", "ban-mu.md"))
            elif name.startswith(("doc", "sua-loi", "phan-xu")):
                t += "\n## Phụ lục: bản nháp đề (file de-nhap.md, phần trước kịch bản tự sinh)\n\n" + raw
                t += "\n## Phụ lục: khung (file khung.tsv)\n\n" + doc(os.path.join(d, "khung.tsv"))
            elif name.startswith("duyet"):
                t += "\n## Phụ lục 1: bản nháp đề, đọc mù (file de-nhap.md)\n\n" + raw
                t += ("\n## Phụ lục 2: gói duyệt (file goi-duyet-ban-ngu.md); CHỈ mở sau khi đã viết xong nhận xét đọc mù\n\n"
                      + doc(os.path.join(d, "goi-duyet-ban-ngu.md")))
        open(fp, "w", encoding="utf-8").write(t + "\n" + CHAN_TRANG + "\n")


def conclusion(d):
    try:
        for l in open(os.path.join(d, "bao-cao-vong1.md"), encoding="utf-8"):
            if l.startswith("## Kết luận"):
                return l.strip()
    except OSError:
        pass
    return "(chưa có báo cáo)"


# ---------------------------------------------------------------- chuẩn bị
def dung_trich(d, can, luot):
    """Lượt sửa: ghi vong1/luot/de-trich.md chỉ gồm các nhóm câu có câu cần test (cả đoạn dùng chung), để agent không
    đọc lại cả đề. Trả về True nếu có dùng bản trích (khi số câu cần test nhỏ hơn nhiều so với cả đề)."""
    raw = open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read()
    if "<!-- BẮT ĐẦU TỰ SINH -->" in raw:
        raw = raw[:raw.index("<!-- BẮT ĐẦU TỰ SINH -->")]
    parts = re.split(r"(?m)^(?=## )", raw)
    head, body = parts[0], parts[1:]
    giu = []
    for sec in body:
        m = re.match(r"## Nhóm (\d+)(?:[–-](\d+))?", sec)
        if not m:
            continue
        lo, hi = int(m.group(1)), int(m.group(2) or m.group(1))
        if any(lo <= n <= hi for n in can):
            giu.append(sec.rstrip() + "\n")
    if not giu or len(giu) > 14:      # gần như cả đề: đọc đề đầy đủ
        return False
    open(os.path.join(luot, "de-trich.md"), "w", encoding="utf-8").write(
        "# Bản trích cho lượt sửa (chỉ các nhóm câu có câu cần kiểm; không phải cả đề)\n\n" + "\n".join(giu))
    return True


def chuan_bi(a):
    d = os.path.join(a.root, a.ma_de)
    if not os.path.exists(os.path.join(d, "de-nhap.md")):
        sys.exit(f"Thiếu {os.path.join(d, 'de-nhap.md')}")
    L = loai_de(a.ma_de)
    vd = os.path.join(d, "vong1")
    luot = os.path.join(vd, "luot")
    extra = ["--so-de", a.root]

    # không để mất kết quả agent chưa gom: lượt cũ còn file kết quả mà chưa gom đủ thì dừng
    ts_cu = load_json(os.path.join(luot, "trang-thai-luot.json"), None)
    if os.path.isdir(luot) and ts_cu is not None and not a.bo_qua_chua_gom:
        co_kq = [f for f in ("giai.json", "doc.json", "a.json", "b.json", "c.json") if os.path.exists(os.path.join(luot, f))]
        if co_kq and not (ts_cu.get("tang2") and ts_cu.get("tang3")):
            sys.exit(f"Lượt trước còn kết quả chưa gom hết ({', '.join(co_kq)}). Chạy: python3 skill/scripts/b5_round.py gom {a.ma_de}"
                     " (nếu còn 'Đợt 2' thì giao phan-xu.md rồi gom lại). Muốn bỏ lượt cũ thì thêm --bo-qua-chua-gom.")
    rc, out = run("b5_run_evals.py", [a.ma_de] + extra)
    print("Tầng 1:", (out.splitlines() or ["(không có đầu ra)"])[-1])
    if not os.path.exists(os.path.join(vd, "trang-thai.json")):
        sys.exit("Tầng 1 không chạy được:\n" + out[-600:])
    st = load_state(vd)
    s2 = sorted(int(n) for n, r in st["cau"].items() if not r["pass"]["2"])
    s3 = sorted(int(n) for n, r in st["cau"].items() if not r["pass"]["3"])
    if not s2 and not s3:
        print("Không có câu nào cần test lại ở tầng 2, 3.", conclusion(d))
        return

    if os.path.isdir(luot):
        ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        dst = os.path.join(vd, "da-xu-ly", f"luot-{ts}")
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.move(luot, dst)
    os.makedirs(luot)
    save_json(os.path.join(luot, "trang-thai-luot.json"), {"tang2": False, "tang3": False, "cbm": False})

    if s2:
        rc, out = run("b5_make_blind_copy.py", [a.ma_de, "--cau", ",".join(map(str, s2))] + extra)
        if rc != 0:
            sys.exit("Không dựng được bản mù:\n" + out)
    rc, out = run("b5_make_review_pack.py", [a.ma_de, "--bo-cong"] + extra)
    if rc != 0:
        sys.exit("Không dựng được gói duyệt:\n" + out)

    trich = dung_trich(d, set(s2) | set(s3), luot) if (set(s2) | set(s3)) else False
    if trich:
        print(f"(Lượt sửa: dùng bản trích vong1/luot/de-trich.md cho vai đọc nội dung và duyệt bản ngữ)")
    base = dict(MA_DE=a.ma_de, THU_MUC_DU_AN=a.thu_muc, **L)
    # Chia việc duyệt (2026-12-02): lượt lớn (từ 20 câu) thì bản A duyệt phần Nghe (câu 1–30), bản B duyệt phần Đọc (31–70),
    # mỗi bản quyết CẢNH BÁO của câu mình duyệt (cấp đề: bản A); lượt sửa nhỏ thì cả hai cùng duyệt như trước.
    chia = len(s3) >= 20 and not a.khong_chia
    cut = 54 if "-T2-" in a.ma_de else 30           # TOPIK II (số phẳng): Nghe + Viết 1-54 cho bản A, Đọc 55-104 cho bản B
    s3a = [n for n in s3 if n <= cut] if chia else list(s3)
    s3b = [n for n in s3 if n > cut] if chia else list(s3)
    save_json(os.path.join(luot, "chia.json"), {"chia": chia, "A": s3a, "B": s3b})
    if chia:
        print(f"(Chia duyệt: bản A duyệt {len(s3a)} câu Nghe, bản B duyệt {len(s3b)} câu Đọc)")
    jobs = [
        ("giai-mu.md", "02-giai-mu.md", dict(CAU_GIAI=fmt(s2), KET_QUA_JSON=f"{a.thu_muc}/exams/pbt/{a.ma_de}/vong1/luot/giai.json"), "giai.json"),
        ("doc.md", "03-doc-noi-dung.md", dict(CAU_DOC=fmt(s2), KET_QUA_JSON=f"{a.thu_muc}/exams/pbt/{a.ma_de}/vong1/luot/doc.json"), "doc.json"),
        ("duyet-A.md", "04-duyet-ban-ngu.md", dict(CAU_DUYET=fmt(s3a), GHI_CHU_MU=f"{a.thu_muc}/exams/pbt/{a.ma_de}/vong1/luot/mu-A.md",
                                                  KET_QUA_JSON=f"{a.thu_muc}/exams/pbt/{a.ma_de}/vong1/luot/a.json"), "a.json"),
        ("duyet-B.md", "04-duyet-ban-ngu.md", dict(CAU_DUYET=fmt(s3b), GHI_CHU_MU=f"{a.thu_muc}/exams/pbt/{a.ma_de}/vong1/luot/mu-B.md",
                                                  KET_QUA_JSON=f"{a.thu_muc}/exams/pbt/{a.ma_de}/vong1/luot/b.json"), "b.json"),
    ]
    print(f"\nĐợt 1: giao cùng lúc {len(jobs)} agent (mô hình khác nhau), mỗi agent nhận đúng một file, không thêm bớt:")
    for out_name, role, kw, res in jobs:
        if (role.startswith("02") or role.startswith("03")) and not s2:
            continue
        if role.startswith("04") and not s3:
            continue
        if role.startswith("04") and chia and ((out_name == "duyet-A.md" and not s3a) or (out_name == "duyet-B.md" and not s3b)):
            continue
        text = fill(role_body(role), **base, **kw)
        if trich and (role.startswith("03") or role.startswith("04")):
            text = text.replace(f"exams/pbt/{a.ma_de}/de-nhap.md", f"exams/pbt/{a.ma_de}/vong1/luot/de-trich.md")
            text = ("> LƯỢT SỬA: file `vong1/luot/de-trich.md` chỉ chứa các nhóm câu cần kiểm (kèm đoạn dùng chung). "
                    "Đọc file này thay cho `de-nhap.md` đầy đủ và không mở `de-nhap.md`; các câu ngoài danh sách đã pass, không bàn lại.\n\n") + text
        open(os.path.join(luot, out_name), "w", encoding="utf-8").write(text)
        print(f"  - vong1/luot/{out_name}  ->  kết quả: vong1/luot/{res}")
    tu_chua(d, luot, a.noi_tuyen)
    print(f"\nCâu test tầng 2: {fmt(s2)}\nCâu test tầng 3: {fmt(s3)}")
    print(f"Khi cả bốn đã ghi kết quả: python3 skill/scripts/b5_round.py gom {a.ma_de}")


# ---------------------------------------------------------------- gom
def gom(a):
    d = os.path.join(a.root, a.ma_de)
    vd = os.path.join(d, "vong1")
    luot = os.path.join(vd, "luot")
    if not os.path.isdir(luot):
        sys.exit("Chưa có vong1/luot/: chạy chuan-bi trước")
    L = loai_de(a.ma_de)
    extra = ["--so-de", a.root]
    sp = os.path.join(luot, "trang-thai-luot.json")
    ts = load_json(sp, {"tang2": False, "tang3": False, "cbm": False})
    f = lambda n: os.path.join(luot, n)
    has = lambda n: os.path.exists(f(n))
    base = dict(MA_DE=a.ma_de, THU_MUC_DU_AN=a.thu_muc, **L)
    wave2, tin = [], []
    # mục CẢNH BÁO đã có quyết định của người duyệt hoặc phân xử (kể cả "sửa"): không giao phân xử lại, chờ bước 4 sửa
    dq = set(ts.get("da_quyet", []))
    cu = sorted(n for n in os.listdir(luot) if re.fullmatch(r"c-\d+\.json", n))
    for fn, key in [("a.json", "quyet_dinh"), ("b.json", "quyet_dinh")] + [(n, k) for n in ["c.json"] + cu for k in ("quyet_dinh", "canh_bao_mo", "xet_lai")]:
        if has(fn):
            for x in load_json(f(fn), {}).get(key, []):
                dq.add(f"{x.get('ma_muc')}|{x.get('cau')}")
    ts["da_quyet"] = sorted(dq)

    # tầng 2
    if not ts["tang2"]:
        if has("giai.json") and has("doc.json"):
            args = [a.ma_de, "--doc", f("doc.json"), "--giai", f("giai.json")] + extra
            if has("giai2.json"):
                args += ["--giai2", f("giai2.json")]
            rc, out = run("b5_merge_tang2.py", args)
            if rc == 0:
                ts["tang2"] = True
                tin.append("Tầng 2: " + out.splitlines()[-1])
            elif rc == 3:
                lai = load_json(os.path.join(vd, "can-giai-lai.json"), [])
                cau = [x["cau"] for x in lai]
                rc2, out2 = run("b5_make_blind_copy.py", [a.ma_de, "--cau", ",".join(map(str, cau))] + extra)
                open(f("giai-mu-2.md"), "w", encoding="utf-8").write(
                    fill(role_body("02-giai-mu.md"), **base, CAU_GIAI=fmt(cau),
                         KET_QUA_JSON=f"{a.thu_muc}/exams/pbt/{a.ma_de}/vong1/luot/giai2.json"))
                wave2.append(f"giai-mu-2.md (người giải thứ hai, câu {fmt(cau)}) -> giai2.json")
                tin.append(f"Tầng 2: {len(cau)} câu giải lệch đáp án khai báo, cần người giải thứ hai.")
            else:
                sys.exit("Gộp tầng 2 lỗi:\n" + out)
        else:
            tin.append("Tầng 2: chưa đủ giai.json và doc.json.")

    # tầng 3
    bat_dong = os.path.join(vd, "nguoi-duyet-ao", "bat-dong.json")
    if not ts["tang3"]:
        cj = load_json(f("chia.json"), {"A": [1], "B": [1]})
        cho_a = has("a.json") or not cj.get("A")
        cho_b = has("b.json") or not cj.get("B")
        if cho_a and cho_b and (has("a.json") or has("b.json")):
            args = [a.ma_de] + (["--a", f("a.json")] if has("a.json") else []) + (["--b", f("b.json")] if has("b.json") else []) + extra
            if has("c.json"):
                args += ["--c", f("c.json")]
            if has("chia.json"):
                args += ["--chia", f("chia.json")]
            rc, out = run("b5_merge_native_review.py", args)
            if rc == 0:
                ts["tang3"] = True
                tin.append("Tầng 3: " + out.splitlines()[-1])
            elif rc == 3:
                tin.append("Tầng 3: hai người duyệt bất đồng, cần người phân xử.")
                wave2.append("phan-xu.md")
            else:
                sys.exit("Gộp tầng 3 lỗi:\n" + out)
        else:
            tin.append("Tầng 3: chưa đủ a.json và b.json.")
    save_json(sp, ts)

    rc, out = run("b5_run_evals.py", [a.ma_de, "--chi-tong-hop"] + extra)

    # CẢNH BÁO còn mở: áp quyết định của người phân xử (nếu có), chỉ cho mục thật sự còn mở
    open_w = open_warnings(d)
    if open_w and has("c.json") and not ts["cbm"]:
        c = load_json(f("c.json"), {})
        mo = {(i["ma_muc"], i["cau"]) for i in open_w}
        qd, loi = [], []
        for x in c.get("canh_bao_mo", []):
            if (x.get("ma_muc"), x.get("cau")) not in mo:
                continue
            if x.get("quyet_dinh") == "chấp nhận":
                qd.append({"ma_muc": x["ma_muc"], "cau": x.get("cau"), "quyet_dinh": "chấp nhận", "ly_do": "[phân xử] " + x.get("ly_do", "")})
            elif x.get("ma_muc") in SOFT_MUC:
                qd.append({"ma_muc": x["ma_muc"], "cau": x.get("cau"), "quyet_dinh": "chấp nhận",
                           "ly_do": "[phân xử; mục mềm, ghi nhận không chặn, nên sửa nếu tiện] " + x.get("ly_do", "") + " | " + x.get("sua", "")})
                loi.append({"ma_muc": x["ma_muc"], "cau": x.get("cau"), "muc": "GHI CHÚ",
                            "mo_ta": "[mềm] phân xử đề nghị sửa: " + x.get("ly_do", ""), "sua": x.get("sua", x.get("ly_do", ""))})
            else:
                loi.append({"ma_muc": x["ma_muc"], "cau": x.get("cau"), "muc": "CHẶN",
                            "mo_ta": "người phân xử yêu cầu sửa CẢNH BÁO: " + x.get("ly_do", ""), "sua": x.get("sua", x.get("ly_do", ""))})
        if qd or loi:
            if os.path.exists(os.path.join(vd, "tang3.json")):
                sys.exit("vong1/tang3.json chưa được áp dụng; chạy lại gom")
            save_json(os.path.join(vd, "tang3.json"), {"da_kiem": [], "loi": loi, "quyet_dinh": qd})
            run("b5_run_evals.py", [a.ma_de, "--chi-tong-hop"] + extra)
            tin.append(f"Phân xử: {len(qd)} CẢNH BÁO chấp nhận, {len(loi)} yêu cầu sửa.")
        ts["pxu"] = ts.get("pxu", 0) + 1
        os.replace(f("c.json"), f(f"c-{ts['pxu']}.json"))        # giữ lại, để lần phân xử sau ghi c.json mới
        open_w = open_warnings(d)
        ts["cbm"] = not open_w
        save_json(sp, ts)

    # việc đợt 2 cho người phân xử (chỉ các mục chưa ai quyết)
    ts["da_quyet"] = sorted(set(ts.get("da_quyet", [])))
    save_json(sp, ts)
    open_w = [i for i in open_w if f"{i['ma_muc']}|{i['cau']}" not in set(ts["da_quyet"])]
    # câu đã có yêu cầu sửa (lỗi CHẶN) thì sẽ được sửa và kiểm lại cả câu: các CẢNH BÁO còn mở của câu đó đi cùng phiếu sửa, không phân xử riêng
    st_ = load_state(vd)
    chan_cau = {x.get("cau") for t in ("1", "2", "3") for x in st_["loi"].get(t, []) if x.get("muc") == "CHẶN" and x.get("cau") is not None}
    chan_cau |= {x.get("cau") for x in load_json(os.path.join(vd, "tang1.json"), []) if x.get("muc") == "CHẶN" and x.get("cau") is not None}
    open_w = [i for i in open_w if i["cau"] not in chan_cau]
    if open_w and ts.get("pxu", 0) >= 3:
        tin.append("Đã phân xử 3 lần mà vẫn còn CẢNH BÁO chưa quyết: dừng và báo người dùng.")
    elif ("phan-xu.md" in wave2) or (open_w and ts["tang2"] and ts["tang3"] and not ts["cbm"]):
        lines = [f"- [{i['muc']}] {i['ma_muc']} câu {i['cau'] if i['cau'] is not None else 'đề'}: {i['mo_ta']}" for i in open_w] or ["(không có)"]
        open(f("phan-xu.md"), "w", encoding="utf-8").write(
            fill(role_body("05-phan-xu.md"), **base,
                 BAT_DONG=(f"`{a.thu_muc}/exams/pbt/{a.ma_de}/vong1/nguoi-duyet-ao/bat-dong.json`" if os.path.exists(bat_dong) and not ts["tang3"] else "không có"),
                 CANH_BAO_MO="\n".join(lines), KET_QUA_JSON=f"{a.thu_muc}/exams/pbt/{a.ma_de}/vong1/luot/c.json"))
        if "phan-xu.md" not in wave2:
            wave2.append("phan-xu.md")

    tu_chua(d, luot, a.noi_tuyen)
    print("\n".join(tin))
    print(conclusion(d))
    if wave2:
        print("\nĐợt 2: giao cùng lúc:")
        for w in wave2:
            print("  - vong1/luot/" + w)
        print(f"Rồi chạy lại: python3 skill/scripts/b5_round.py gom {a.ma_de}")
        # đợt 2 chỉ còn phân xử nhưng đã có lỗi CHẶN cần sửa: dựng sẵn lời giao việc sửa lỗi để sửa song song (2026-12-04)
        chan_s, canh_s = phieu_sua(d)
        if chan_s and all(w.startswith("phan-xu") for w in wave2):
            ok_s = da_chap_nhan(d)
            txt_s = lambda xs: "\n".join("- " + x for x in xs) if xs else "(không có)"
            open(f("sua-loi.md"), "w", encoding="utf-8").write(
                fill(role_body("07-sua-loi.md"), **base, CHAN=txt_s(chan_s), CANH_BAO=txt_s(canh_s), KHONG_SUA=txt_s(ok_s[:30]) if ok_s else "(không có)"))
            print(f"Đã có {len(chan_s)} lỗi CHẶN: lời giao việc sửa lỗi dựng sẵn ở vong1/luot/sua-loi.md (vai 07), có thể giao ngay, không cần chờ phân xử.")
    elif "ĐẠT EVALS VÒNG 1" in conclusion(d):
        print("Đạt evals vòng 1: sang bước 7 (tạo audio, ảnh), không cần người dùng duyệt.")
    else:
        chan, canh = phieu_sua(d)
        ok = da_chap_nhan(d)
        txt = lambda xs: "\n".join("- " + x for x in xs) if xs else "(không có)"
        open(f("sua-loi.md"), "w", encoding="utf-8").write(
            fill(role_body("07-sua-loi.md"), **base, CHAN=txt(chan), CANH_BAO=txt(canh), KHONG_SUA=txt(ok[:30]) if ok else "(không có)"))
        print(f"Báo cáo exams/pbt/{a.ma_de}/bao-cao-vong1.md có phiếu sửa. Lời giao việc sửa lỗi: vong1/luot/sua-loi.md (vai 07); "
              f"sau khi sửa chạy lại: python3 skill/scripts/b5_round.py chuan-bi {a.ma_de}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lenh", choices=["chuan-bi", "gom"])
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--khong-chia", action="store_true", help="cả hai bản duyệt cùng đọc mọi câu (mặc định: lượt từ 20 câu thì chia Nghe/Đọc)")
    ap.add_argument("--bo-qua-chua-gom", action="store_true", help="chuan-bi dù lượt trước chưa gom hết kết quả (sẽ bỏ kết quả đó)")
    ap.add_argument("--noi-tuyen", action="store_true", help="đính nội dung cần đọc vào lời giao việc, để dùng ở ứng dụng không có công cụ đọc/ghi file")
    ap.add_argument("--thu-muc", default=THU_MUC_MAC_DINH, help="đường dẫn thư mục dự án mà agent dùng để đọc/ghi file")
    a = ap.parse_args()
    a.root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    (chuan_bi if a.lenh == "chuan-bi" else gom)(a)


if __name__ == "__main__":
    main()
