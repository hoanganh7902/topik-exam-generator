#!/usr/bin/env python3
"""Một lượt evals vòng 1 (kiểm bản nháp): mọi vai chạy CÙNG MỘT ĐỢT. Dùng được cho mọi đề, không gắn với đề cụ thể.

  python3 skill/scripts/b5_round.py chuan-bi <mã đề> [--thu-muc <đường dẫn dự án cho agent>] [--so-de <thư mục exams/pbt>]
  python3 skill/scripts/b5_round.py gom      <mã đề> [--so-de <thư mục exams/pbt>]
  (KHÔNG dùng -I: tầng 1 cần kiwipiepy ở gói người dùng)

chuan-bi: chạy tầng 1 (b5_run_evals.py), xác định câu MỚI hoặc ĐÃ SỬA cần test (câu đã pass và không đổi thì không test lại),
  dựng bản mù và gói duyệt, rồi ghi lời giao việc ĐÃ ĐIỀN BIẾN từ file vai trong skill/evals/vai/ vào exams/pbt/<mã>/vong1/luot/:
    giai-mu.md  doc.md  duyet-A.md                    (đợt 1: giao ba vai, tối đa 2 agent cùng lúc; MỘT người duyệt bản ngữ, không bản B, không phân xử từ 2026-12-15)
  Lượt cũ trong vong1/luot/ được chuyển vào vong1/da-xu-ly/luot-<giờ>/.
gom: gộp kết quả trong vong1/luot/ (giai.json, doc.json, a.json, b.json; c.json nếu có) vào tầng 2, tầng 3, rồi chạy
  b5_run_evals.py --chi-tong-hop. CẢNH BÁO mục cứng còn mở chưa ai quyết tự tính là CHẶN (không còn người phân xử).
  (Câu giải mù lệch đáp án khai báo là CHẶN A3 và vào phiếu sửa; không còn người giải thứ hai.) Gom chạy lại nhiều lần được (nhớ phần đã gộp ở luot/trang-thai-luot.json).
Vai và quy tắc: skill/evals/vai/00-dieu-phoi.md, quy-tac-chung.md.
"""
import argparse, datetime, json, os, re, shutil, subprocess, sys, uuid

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


CHE_DO_VA = """### 9. CHẾ ĐỘ VÁ JSON (thay cho các bước 2–4 của mục 7; làm theo mục này, không dùng Edit trên `de-nhap.md`)

1. Đọc các câu cần sửa (và đoạn chung của nhóm) trong `exams/pbt/{MA_DE}/de-nhap.md` hoặc `exams/pbt/{MA_DE}/vong1/luot/de-trich.md` bằng MỘT lần đọc. Nếu cần tra từ vựng thì gom các từ cần tra vào một lệnh grep.
2. Ghi MỘT tệp `exams/pbt/{MA_DE}/vong1/luot/va.json` dạng `{"cau": {"8": "<khối câu 8>"}, "nhom": {"7-10": "<khối nhóm 7–10>"}}`:
   - khối câu = toàn bộ từ dòng `### câu N (điểm; mức khó; đáp án X)` (GIỮ NGUYÊN dòng này) tới hết dòng `Giải thích:`, gồm cả khối VOICE/HÌNH, phương án, `Nhiễu:`, `Giải thích:`;
   - khối nhóm = từ dòng `## Nhóm a–b` tới trước câu đầu tiên (câu lệnh, `<보기>`), chỉ đưa vào khi phải sửa phần này;
   - chỉ đưa câu hoặc nhóm cần sửa; mỗi khối viết ĐẦY ĐỦ như trong đề; câu dùng chung một đoạn nghe thì sửa đoạn nghe trong khối của câu đầu.
3. Chạy một lần: `/usr/bin/python3 /Users/jessikaa/MIWIZ/topik-exam-generator/skill/miwiz/scheduled_runner.py ap-dung-sua {MA_DE}` (tệp vá cố định là `exams/pbt/{MA_DE}/vong1/luot/va.json`; nếu phiếu sửa không nêu câu có đoạn nghe chung thì thêm `--cho-phep a,b,c`). Lệnh sao lưu, thay đúng các khối, sinh lại phần tự sinh, kiểm cấu trúc khoảng câu đã vá và TRẢ LẠI bản cũ nếu có lỗi (in lý do). Có lỗi thì sửa `va.json` rồi chạy lại.
4. Không tự chạy `b4_gen_scripts.py` hoặc `b5_check_structure.py` thêm (script đã chạy). Báo lại theo mục 8, ghi rõ khối nào đã vá.
"""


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


def invalidate_blind_review(vd):
    """Invalidate compromised tier-2 evidence, preserving independent native reviews."""
    st = load_state(vd)
    audit = os.path.join(vd, "da-xu-ly", "blind-invalid-" + uuid.uuid4().hex)
    os.makedirs(audit)
    save_json(os.path.join(audit, "previous-state.json"), st)
    for name in ("ban-mu.md", "luot/giai.json", "luot/giai-mu.md"):
        source = os.path.join(vd, name)
        if os.path.isfile(source):
            shutil.copyfile(source, os.path.join(audit, os.path.basename(name)))
    for rec in st["cau"].values():
        rec["pass"]["2"] = False
    save_json(os.path.join(audit, "reason.json"), {
        "reason": "Blind input leaked answer explanations; full independent solve and content check required",
        "questions": sorted(map(int, st["cau"]))})
    save_json(os.path.join(vd, "trang-thai.json"), st)
    return audit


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


GON_GIAI_MU = ("\n\n> CHẾ ĐỘ GỌN (giảm số lượt gọi, 2026-12-15): bản đề mù đã được đính nguyên văn ở phụ lục cuối lời giao việc này. "
               "KHÔNG dùng Read/Grep/Glob và KHÔNG mở bất kỳ file nào khác. Giải xong thì ghi kết quả bằng đúng MỘT lần Write rồi trả lời cuối.\n")
GON_DOC = ("\n\n> CHẾ ĐỘ GỌN (giảm số lượt gọi, 2026-12-15): nội dung đề cần đọc đã được đính nguyên văn ở phụ lục cuối lời giao việc này; "
           "KHÔNG đọc lại bằng Read/Grep/Glob. Chỉ mở thêm các file mà lời giao việc yêu cầu và chưa đính (design-guide; gói duyệt chỉ SAU khi đã viết "
           "xong nhận xét đọc mù, giữ nguyên thứ tự này). Ghi kết quả bằng đúng MỘT lần Write rồi trả lời cuối.\n")


GON_DUYET = ("\n\n> CHẾ ĐỘ GỌN (giảm số lượt gọi): nội dung đề, `design-guide/pbt/chung.md` mục 7 và 8, và các dòng có chữ M của bảng kiểm "
             "`skill/evals/evals-vong1.md` đã được đính NGUYÊN VĂN ở các phụ lục cuối lời giao việc này; KHÔNG mở lại các file đó bằng Read/Grep/Glob. "
             "Chỉ mở gói duyệt SAU khi đã viết xong nhận xét đọc mù, giữ nguyên thứ tự này. Ghi kết quả bằng đúng MỘT lần Write rồi trả lời cuối.\n")


def muc_chung_7_8(text):
    """Nguyên văn mục 7 và 8 của design-guide/pbt/chung.md (từ '## 7.' tới trước tiêu đề cấp 2 kế tiếp sau mục 8)."""
    i = text.find("\n## 7.")
    if i < 0:
        return ""
    sau = re.search(r"(?m)^## (?!7\.|8\.)", text[i + 1:])
    return text[i + 1: i + 1 + sau.start()].rstrip("\n") + "\n" if sau else text[i + 1:].rstrip("\n") + "\n"


def bang_kiem_m(text):
    """Bảng kiểm của evals-vong1.md rút gọn đúng theo chỉ dẫn của lời giao việc duyệt ('làm các mục có chữ M ở cột Cách,
    không làm các mục chỉ ghi [S]'): giữ nguyên văn mọi dòng ngoài bảng và mọi dòng bảng có chữ M ở cột Cách; bỏ dòng bảng chỉ [S] hoặc [N]."""
    ra, bat_dau = [], False
    for dong in text.splitlines():
        if re.match(r"^## [A-L]\. ", dong):
            bat_dau = True
        if not bat_dau:
            continue
        if dong.startswith("|"):
            o = [x.strip() for x in dong.strip().strip("|").split("|")]
            if o and re.fullmatch(r"[A-L]\d+[a-z]?", o[0]):
                if len(o) < 3 or "M" not in {x.strip() for x in o[2].split(",")}:
                    continue
        ra.append(dong)
    return "\n".join(ra).rstrip("\n") + "\n" if ra else ""


def tu_chua(d, luot, noi_tuyen, gon=False):
    """Làm mỗi lời giao việc trong luot/ dùng được ở ứng dụng bất kỳ: thêm chân hướng dẫn, và (khi --noi-tuyen) đính nội dung cần đọc.
    gon (mặc định bật ở dòng lệnh): đính sẵn bản mù (giải mù) hoặc đề/bản trích (đọc nội dung, duyệt) để tác nhân khỏi phải đọc từng file;
    KHÔNG đính gói duyệt (giữ nguyên thứ tự đọc mù trước), không đổi nội dung vai."""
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
        elif gon:
            if name.startswith("giai-mu"):
                ban_mu = doc(os.path.join(d, "vong1", "ban-mu.md"))
                if ban_mu:
                    t += GON_GIAI_MU + "\n## Phụ lục: bản đề mù (file vong1/ban-mu.md)\n\n" + ban_mu
            elif name.startswith(("doc", "duyet")):
                trich = os.path.join(luot, "de-trich.md")
                nguon, nhan = (doc(trich), "vong1/luot/de-trich.md") if os.path.exists(trich) else (raw, "de-nhap.md, phần trước kịch bản tự sinh")
                if nguon:
                    m78 = bang_m = ""
                    if name.startswith("duyet"):
                        m78 = muc_chung_7_8(doc(os.path.join(ROOT, "design-guide", "pbt", "chung.md")))
                        bang_m = bang_kiem_m(doc(os.path.join(ROOT, "skill", "evals", "evals-vong1.md")))
                    t += (GON_DUYET if (m78 and bang_m) else GON_DOC) + f"\n## Phụ lục: nội dung đề đã đính sẵn (file {nhan})\n\n" + nguon
                    if m78 and bang_m:
                        t += "\n## Phụ lục: design-guide/pbt/chung.md mục 7 và 8 (nguyên văn)\n\n" + m78
                        t += ("\n## Phụ lục: bảng kiểm skill/evals/evals-vong1.md, chỉ các dòng có chữ M ở cột Cách (nguyên văn; "
                              "các dòng chỉ [S] hoặc [N] đã lược vì lời giao việc bảo không làm)\n\n" + bang_m)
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

    if getattr(a, "giai_lai_tat_ca", False):
        print("Đã vô hiệu kết quả giải mù:", invalidate_blind_review(vd))
        a.bo_qua_chua_gom = True

    # không để mất kết quả agent chưa gom: lượt cũ còn file kết quả mà chưa gom đủ thì dừng
    ts_cu = load_json(os.path.join(luot, "trang-thai-luot.json"), None)
    if os.path.isdir(luot) and ts_cu is not None and not a.bo_qua_chua_gom:
        co_kq = [f for f in ("giai.json", "doc.json", "a.json", "b.json", "c.json") if os.path.exists(os.path.join(luot, f))]
        if co_kq and not (ts_cu.get("tang2") and ts_cu.get("tang3")):
            sys.exit(f"Lượt trước còn kết quả chưa gom hết ({', '.join(co_kq)}). Chạy: python3 skill/scripts/b5_round.py gom {a.ma_de}"
                     ". Muốn bỏ lượt cũ thì thêm --bo-qua-chua-gom.")
    rc, out = run("b5_run_evals.py", [a.ma_de] + extra)
    print("Tầng 1:", (out.splitlines() or ["(không có đầu ra)"])[-1])
    if not os.path.exists(os.path.join(vd, "trang-thai.json")):
        sys.exit("Tầng 1 không chạy được:\n" + out[-600:])
    st = load_state(vd)
    s2 = sorted(int(n) for n, r in st["cau"].items() if not r["pass"]["2"])
    # Writing is deliberately absent from ban-mu.md; never ask the blind solver
    # to invent answers to unseen 51–54. The content reader still checks them.
    s2_giai = [n for n in s2 if not ("-T2-" in a.ma_de and 51 <= n <= 54)]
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
    save_json(os.path.join(luot, "trang-thai-luot.json"), {"tang2": not s2, "tang3": not s3, "cbm": False})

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
    # Từ 2026-12-15 (mặc định): MỘT người duyệt bản ngữ duyệt mọi câu cần duyệt, một lần; không có bản B và không còn phân xử.
    # Từ 2026-12-15 vai đọc nội dung đã gộp vào người duyệt: người duyệt kiêm chuyên gia thẩm định nên duyệt cả câu cần tầng 2
    # (trước đây do vai đọc nội dung kiểm) lẫn câu cần tầng 3.
    s3a = sorted(set(s2) | set(s3))
    save_json(os.path.join(luot, "chia.json"), {"chia": True, "A": s3a, "B": [], "mot_nguoi": True})
    print(f"(Một người duyệt kiêm chuyên gia thẩm định duyệt {len(s3a)} câu, một lần; không có bản B, vai đọc nội dung và phân xử)")
    jobs = [
        ("giai-mu.md", "02-giai-mu.md", dict(CAU_GIAI=fmt(s2_giai), KET_QUA_JSON=f"{a.thu_muc}/exams/pbt/{a.ma_de}/vong1/luot/giai.json"), "giai.json"),
        ("duyet-A.md", "04-duyet-ban-ngu.md", dict(CAU_DUYET=fmt(s3a), GHI_CHU_MU=f"{a.thu_muc}/exams/pbt/{a.ma_de}/vong1/luot/mu-A.md",
                                                  KET_QUA_JSON=f"{a.thu_muc}/exams/pbt/{a.ma_de}/vong1/luot/a.json"), "a.json"),
    ]
    print(f"\nĐợt 1: giao tối đa {len(jobs)} agent (giải mù và duyệt bản ngữ kiêm thẩm định; hai mô hình khác nhau), cả hai độc lập nên chạy cùng lúc (tối đa 2 agent; xem soan-song-song.md mục 5), mỗi agent nhận đúng một file, không thêm bớt:")
    for out_name, role, kw, res in jobs:
        if role.startswith("02") and s2 and not s2_giai:
            save_json(os.path.join(luot, "giai.json"), {"giai": [], "ghi_chu": "Chỉ kiểm Viết: không có câu trắc nghiệm trong bản mù; người duyệt kiêm thẩm định vẫn bắt buộc."})
            continue
        if role.startswith("02") and not s2:
            continue
        if role.startswith("04") and not s3a:
            continue
        text = fill(role_body(role), **base, **kw)
        if trich and role.startswith("04"):
            text = text.replace(f"exams/pbt/{a.ma_de}/de-nhap.md", f"exams/pbt/{a.ma_de}/vong1/luot/de-trich.md")
            text = ("> LƯỢT SỬA: file `vong1/luot/de-trich.md` chỉ chứa các nhóm câu cần kiểm (kèm đoạn dùng chung). "
                    "Đọc file này thay cho `de-nhap.md` đầy đủ và không mở `de-nhap.md`; các câu ngoài danh sách đã pass, không bàn lại.\n\n") + text
        open(os.path.join(luot, out_name), "w", encoding="utf-8").write(text)
        print(f"  - vong1/luot/{out_name}  ->  kết quả: vong1/luot/{res}")
    tu_chua(d, luot, a.noi_tuyen, getattr(a, "gon", False))
    print(f"\nCâu test tầng 2: {fmt(s2)}\nCâu test tầng 3: {fmt(s3)}")
    print(f"Khi các agent đã ghi kết quả: python3 skill/scripts/b5_round.py gom {a.ma_de}")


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
    if getattr(a, "lai_gom", False):
        # Reapply corrected reviewer files through the normal merger, never by editing state.
        ts.update(tang2=False, tang3=False, cbm=False)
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

    # tầng 2: người duyệt kiêm thẩm định thay vai đọc nội dung (gộp 2026-12-15). Lỗi của người đó nằm ở tầng 3 (a.json);
    # tầng 2 chỉ cần biết những câu nào người đó đã đọc, nên dựng doc.json với da_kiem của a.json và không lặp lỗi.
    if has("a.json") and (not has("doc.json") or str(load_json(f("doc.json"), {}).get("ghi_chu", "")).startswith("dựng từ a.json")):
        save_json(f("doc.json"), {"da_kiem": load_json(f("a.json"), {}).get("da_kiem", []), "loi": [], "quyet_dinh": [],
                                   "ghi_chu": "dựng từ a.json: người duyệt kiêm chuyên gia thẩm định (không còn vai đọc nội dung)"})
    if not ts["tang2"]:
        if has("giai.json") and has("doc.json"):
            args = [a.ma_de, "--doc", f("doc.json"), "--giai", f("giai.json")] + extra
            rc, out = run("b5_merge_tang2.py", args)
            if rc == 0:
                ts["tang2"] = True
                tin.append("Tầng 2: " + out.splitlines()[-1])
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
            else:
                sys.exit("Gộp tầng 3 lỗi:\n" + out)
        else:
            tin.append("Tầng 3: chưa đủ a.json và b.json.")
    save_json(sp, ts)

    rc, out = run("b5_run_evals.py", [a.ma_de, "--chi-tong-hop"] + extra)

    # CẢNH BÁO còn mở chưa ai quyết: không còn người phân xử (gỡ 2026-12-15), mục cứng tính là CHẶN, mục mềm ghi nhận GHI CHÚ
    open_w = open_warnings(d)
    mot = True
    if mot and open_w and ts["tang2"] and ts["tang3"] and not ts["cbm"] and not has("c.json"):
        # Không còn phân xử (2026-12-15): CẢNH BÁO còn mở chưa ai quyết thì mục cứng tính là CHẶN (vào phiếu sửa),
        # mục mềm ghi nhận GHI CHÚ; dùng lại đường áp quyết định bên dưới.
        save_json(f("c.json"), {"canh_bao_mo": [dict(ma_muc=i["ma_muc"], cau=i["cau"], quyet_dinh="sửa", ly_do=i.get("mo_ta", ""),
                                                      sua=i.get("sua") or i.get("mo_ta", "")) for i in open_w]})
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
                            "mo_ta": ("CẢNH BÁO mục cứng chưa ai quyết, tính là CHẶN (không còn phân xử): " if mot else "người phân xử yêu cầu sửa CẢNH BÁO: ") + x.get("ly_do", ""),
                            "sua": x.get("sua", x.get("ly_do", ""))})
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
    tu_chua(d, luot, a.noi_tuyen, getattr(a, "gon", False))
    print("\n".join(tin))
    print(conclusion(d))
    if "ĐẠT EVALS VÒNG 1" in conclusion(d) and "CHƯA ĐẠT" not in conclusion(d):
        print("Đạt evals vòng 1: sang bước 7 (tạo audio, ảnh), không cần người dùng duyệt.")
    else:
        chan, canh = phieu_sua(d)
        ok = da_chap_nhan(d)
        txt = lambda xs: "\n".join("- " + x for x in xs) if xs else "(không có)"
        sua_loi = fill(role_body("07-sua-loi.md"), **base, CHAN=txt(chan), CANH_BAO=txt(canh), KHONG_SUA=txt(ok[:30]) if ok else "(không có)")
        if getattr(a, "che_do_va", False):
            sua_loi = sua_loi.rstrip("\n") + "\n\n" + CHE_DO_VA.replace("{MA_DE}", a.ma_de)
        open(f("sua-loi.md"), "w", encoding="utf-8").write(sua_loi)
        print(f"Báo cáo exams/pbt/{a.ma_de}/bao-cao-vong1.md có phiếu sửa. Lời giao việc sửa lỗi: vong1/luot/sua-loi.md (vai 07); "
              f"sau khi sửa chạy lại: python3 skill/scripts/b5_round.py chuan-bi {a.ma_de}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lenh", choices=["chuan-bi", "gom"])
    ap.add_argument("ma_de")
    ap.add_argument("--lai-gom", action="store_true", help="gom lại tệp reviewer đã đính chính, giữ nguyên lượt và bản nháp")
    ap.add_argument("--giai-lai-tat-ca", action="store_true", help="vô hiệu bằng chứng tầng 2 bị lộ đáp án và giải mù toàn đề lại")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--khong-chia", action="store_true", help="cả hai bản duyệt cùng đọc mọi câu (mặc định: lượt từ 20 câu thì chia Nghe/Đọc)")
    ap.add_argument("--bo-qua-chua-gom", action="store_true", help="chuan-bi dù lượt trước chưa gom hết kết quả (sẽ bỏ kết quả đó)")
    ap.add_argument("--che-do-va", action="store_true", help="gom: thêm vào sua-loi.md chế độ vá JSON (agent sửa ghi một va.json, script b4_ap_dung_sua.py áp dụng)")
    ap.add_argument("--noi-tuyen", action="store_true", help="đính nội dung cần đọc vào lời giao việc, để dùng ở ứng dụng không có công cụ đọc/ghi file")
    ap.add_argument("--khong-gon", action="store_true", help="tắt chế độ gọn (mặc định bật từ 2026-12-15): không đính sẵn bản mù/đề vào lời giao việc, tác nhân tự đọc từng file")
    ap.add_argument("--thu-muc", default=THU_MUC_MAC_DINH, help="đường dẫn thư mục dự án mà agent dùng để đọc/ghi file")
    a = ap.parse_args()
    a.gon = not a.khong_gon
    a.root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    (chuan_bi if a.lenh == "chuan-bi" else gom)(a)
    try:  # ghi giờ để đo thời gian từng lượt; lỗi ghi log không được làm hỏng lượt evals
        import ghi_gio
        ghi_gio.ghi(a.ma_de, "evals-" + a.lenh, a.root)
    except Exception:
        pass


if __name__ == "__main__":
    main()
