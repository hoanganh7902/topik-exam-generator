#!/usr/bin/env python3
"""Kiểm chứng NGOÀI MẪU cho khuôn đề thật TOPIK I (D10 Nghe, D11 Đọc), trên các kỳ thật chưa dùng để hiệu chuẩn.

  python3 skill/scripts/b5_kiem_chung_de_that.py [--ky Ky_64,Ky_83,Ky_91,Ky_96] [--goc <thư mục TOPIK_I>] [--so-sanh] [--de-minh 10]

Vì sao có công cụ này: ngưỡng và bảng của D10/D11 được dựng từ 4 kỳ 41, 47, 52, 60 (`standard/pbt/_work/topik1_items.jsonl`), nên "đạt 100% đề
thật" trên 4 kỳ đó chỉ chứng minh luật khớp chính mẫu đã học. Kho còn các kỳ 64, 83, 91, 96 (văn bản OCR trong exams/pbt/_text/TOPIK_I).
Chạy công cụ này sau mỗi lần sửa bảng/ngưỡng: nếu luật chặn một kỳ thật chưa từng thấy thì luật quá chặt (hoặc bảng thiếu).

Hai nguồn dữ liệu cho mỗi kỳ (ưu tiên nguồn sạch):
  1. DỮ LIỆU SẠCH (2026-12-23): chép tay từ ảnh PDF vào exams/pbt/_text/TOPIK_I/_ngoai_mau/<Ky>.json, có đáp án đúng, kiểm tổng bằng
     b5_nap_ngoai_mau.py (tổng điểm, điểm từng câu theo khung, phân bố đáp án). Có cho kỳ 64, 83, 91, 96. Mọi luật D10/D11 được kiểm đầy đủ.
  2. OCR (dự phòng khi chưa có dữ liệu sạch): văn bản OCR hỏng nặng, đã gặp:
     - dấu ①②③④ bị nhận sai (0, @, (2), ©...): phương án được tách theo khoảng trắng rộng, bỏ ký hiệu đầu;
     - bảng đáp án OCR là chuỗi vô nghĩa nên KHÔNG có đáp án đúng; các luật cần đáp án đổi sang dạng không cần đáp án;
     - phương án thành chữ vô nghĩa: câu đó bị bỏ qua và nêu riêng là "nhiễu OCR", không tính là lỗi luật.
Không ghi gì vào repo; chỉ đọc. Mã thoát 1 nếu có lỗi CHẶN trên đề thật (không phải nhiễu OCR): nghĩa là phải chỉnh luật hoặc bảng.

--on-dinh bỏ lần lượt từng kỳ thật để xem ngưỡng D11 có ổn định không (cần dữ liệu sạch của các kỳ kiểm chứng).
--so-sanh in thêm bảng % số từ khác nhau từ quyển 2 trở đi (câu 31–48 gộp, tính cả phương án 40–42): 4 kỳ hiệu chuẩn, các kỳ kiểm chứng
và --de-minh đề T1 gần nhất của mình, để thấy khoảng cách giữa đề thật và đề mình.
"""
import argparse, collections, csv, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import b5_check_doc_t1 as D  # noqa: E402
import b5_check_nghe_t1 as N1  # noqa: E402
import b5_nap_ngoai_mau as NM  # noqa: E402

GOC = os.path.join(ROOT, "exams", "pbt", "_text", "TOPIK_I")
KY_MAC_DINH = ["Ky_64", "Ky_83", "Ky_91", "Ky_96"]
HDR = re.compile(r"^\s*(\d{1,2})\s*\.\s*[|\]]?\s*(\(\s*\d\s*점\s*\))?\s*(.*)$")
NHIEU_DONG = re.compile(r"한국어능력시험|TOPIK.*\d{4,}|^\s*\d{1,3}\s*$|^\s*<\s*\d|듣기 통합|읽기\s*\(|^\s*[|=_\-\s]*$")
HET_NHOM = re.compile(r"※|\[\s*\d{1,2}\s*[~～∼]\s*\d{1,2}\s*\]")
KY_HIEU_CHUAN = ("Ky_41", "Ky_47", "Ky_52", "Ky_60")
MARK = re.compile(r"^[^가-힣A-Za-z]{0,6}(?=[가-힣])")        # ký hiệu ①②③④ bị OCR nhận sai (0, @, (2), ©, ®...)


def chunks(line):
    out = []
    for c in re.split(r"\s{2,}", line.strip()):
        c = MARK.sub("", c.strip()).strip()
        if c:
            out.append(c)
    return out


def doc_dong(path):
    with open(path, encoding="utf-8") as fh:
        t = fh.read().replace("\f", "\n")
    return [l.rstrip() for l in t.splitlines() if not NHIEU_DONG.search(l)]


def blocks(lines, lo, hi, truoc=()):
    """{số câu: [dòng]} cho câu lo..hi, đánh số tăng dần; dừng ở dòng có ※ hoặc "[a~b]" (đầu nhóm mới) để không lẫn chữ nhóm sau.
    truoc: các câu đầu nhóm có đoạn nghe dùng chung đặt GIỮA dòng ※ và dòng "N." (kỳ 91, 96: nhóm 25–30); đoạn đó được gắn vào câu đầu nhóm."""
    out, cur, expect, cho = {}, None, lo, None
    for l in lines:
        m = HDR.match(l)
        if m and int(m.group(1)) == expect and expect <= hi and not HET_NHOM.search(l):
            cur = expect
            out[cur] = (cho or []) if expect in truoc else []
            if m.group(3).strip():
                out[cur].append(m.group(3))
            cho = None
            expect += 1
            continue
        if HET_NHOM.search(l):
            cur, cho = None, []
            continue
        if cur is not None:
            out[cur].append(l)
        elif cho is not None:
            cho.append(l)
    return out


def bi_nhieu(x):
    """Phương án là chữ vô nghĩa do OCR (không có chữ Hàn nào, hoặc lẫn ký hiệu/chữ Latinh). Phương án một âm tiết (값, 맛, 옷) là thật."""
    return not re.search(r"[가-힣]", x) or bool(re.search(r"[@®©A-Za-z]", x))


def nghe(goc, ky):
    f = sorted(glob.glob(f"{goc}/{ky}/Loi_thoai_*.txt"))
    if not f:
        return {}
    de = {}
    for n, ls in blocks(doc_dong(f[0]), 1, 30, truoc=(25, 27, 29)).items():
        luot, opts, in_opts = [], [], False
        for l in ls:
            s = re.sub(r"^역자", "여자", l.strip())
            m = re.match(r"(남자|여자)\s*[:：]\s*(.*)", s)
            if m and not in_opts:
                luot.append((m.group(1), m.group(2).strip()))
                continue
            if luot and not in_opts and not re.match(r"^[^가-힣A-Za-z]{1,6}\s*[가-힣]", s) and not re.search(r"\s{3,}", s):
                luot[-1] = (luot[-1][0], luot[-1][1] + " " + s)       # dòng tiếp của lượt thoại
                continue
            if s:
                in_opts = True
                opts += chunks(l) if n <= 14 else [MARK.sub("", s)]
        de[n] = dict(dap=None, luot=luot, pa={i + 1: o for i, o in enumerate(opts)}, ok4=len(opts) == 4)
    return de


def doc(goc, ky):
    f = sorted(glob.glob(f"{goc}/{ky}/De_nghe_doc_*.txt"))
    if not f:
        return {}
    ls = doc_dong(f[0])
    i = next((k for k, l in enumerate(ls) if re.search(r"\[\s*31\s*[~～∼]", l)), None)
    if i is None:
        return {}
    de = {}
    for n, b in blocks(ls[i + 1:], 31, 48).items():
        if n <= 39:
            opts = chunks(b[-1]) if b else []
            stem = " ".join(x.strip() for x in b[:-1])
        else:
            if len(b) < 5:
                continue
            opts = [MARK.sub("", x.strip()) for x in b[-4:]]
            stem = " ".join(x.strip() for x in b[:-4])
        if 40 <= n <= 42:
            stem = ""
        de[n] = dict(dap=None, stem=" ".join(stem.split()), pa={j + 1: o for j, o in enumerate(opts)}, ok4=len(opts) == 4)
    return de


def nghe_sach(goc, ky):
    """Dữ liệu chép tay từ ảnh PDF (b5_nap_ngoai_mau.py) nếu có: có đáp án đúng, không nhiễu OCR. Trả {} nếu chưa có."""
    if not os.path.exists(NM.duong_dan(goc, ky)):
        return {}
    d = NM.doc_json(goc, ky)
    out = {}
    for k, q in d.get("nghe", {}).items():
        n = int(k)
        pa = {i + 1: x for i, x in enumerate(q.get("pa", []))}
        out[n] = dict(dap=d["dap_an"]["nghe"][n - 1], luot=[(a, b) for a, b in q["luot"]], pa=pa, ok4=len(pa) == 4)
    return out


def doc_sach(goc, ky):
    if not os.path.exists(NM.duong_dan(goc, ky)):
        return {}
    d = NM.doc_json(goc, ky)
    return {int(k): dict(dap=d["dap_an"]["doc"][int(k) - 31], stem=" ".join(q.get("stem", "").split()),
                         pa={i + 1: x for i, x in enumerate(q["pa"])}, ok4=len(q["pa"]) == 4) for k, q in d.get("doc", {}).items()}


def kiem_nghe(goc, ky, ds):
    """Trả (số câu 1–14 dùng được, [(câu, lỗi)] thật, [(câu, lỗi)] nhiễu OCR, [(câu, thông tin)])."""
    dn = nghe_sach(goc, ky)
    co_sach = bool(dn)
    dn = dn or nghe(goc, ky)
    dung = {n: q for n, q in dn.items() if n <= 14 and q["ok4"] and q["luot"]}
    sach = dict(dung) if co_sach else {n: q for n, q in dung.items() if not any(bi_nhieu(o) for o in q["pa"].values())}
    thuc, nhieu, tin = [], [], []
    for n in sorted(dung):
        if n not in sach:
            nhieu.append((n, "có phương án là chữ vô nghĩa do OCR: " + " / ".join(dung[n]["pa"].values())))
    thuc += N1.kiem(sach, ds)
    if co_sach:                                     # có đáp án: kiểm đúng như đề của mình (từ khóa câu 7–10 là GHI CHÚ)
        tin += N1.ghi_chu(sach, ds)
    for n in range(7, 11):                          # không có đáp án: chỉ in ra
        if co_sach:
            break
        q = sach.get(n)
        if q and all(N1.hg(o) in ds["b"] for o in q["pa"].values()):
            text = " ".join(x for _, x in q["luot"])
            if not any(N1.co_tu_khoa(t, text) for o in q["pa"].values() for t in ds["b"][N1.hg(o)]):
                tin.append((n, "không phương án nào có từ khóa trong lời thoại (D10 chỉ ghi chú, không chặn)"))
    for n in range(11, 15):
        q = sach.get(n)
        if q and not co_sach:
            text = N1.hg(" ".join(x for _, x in q["luot"]))
            for o in q["pa"].values():
                if N1.hg(o) and N1.hg(o) in text:
                    tin.append((n, f"phương án '{o}' nằm nguyên văn trong lời thoại (chưa biết có phải đáp án)"))
    for n in (22, 23, 24):
        q = dn.get(n)
        if q and q["luot"]:
            bad = [w for w in N1.CAM_22_24 if w in " ".join(x for _, x in q["luot"])]
            if bad:
                thuc.append((n, f"không dùng {', '.join(bad)}"))
    q29 = dn.get(29)
    if q29 and q29["luot"]:
        text = " ".join(x for _, x in q29["luot"])
        for x in N1.SO_LOAI:
            text = text.replace(x, " ")
        so = [m.group(0) for m in N1.SO.finditer(text)]
        tin.append((29, f"{len(so)} con số trong lời thoại {so}"))
        if len(so) > 3:
            thuc.append((29, f"{len(so)} con số {so}, luật D10 tối đa 3"))
    return len(sach), len(dung), thuc, nhieu, tin, (29 in dn and bool(dn[29]["luot"])), co_sach


def tu_cau(qs, bo=()):
    out = []
    for n, q in qs.items():
        if n in bo:
            continue
        out += D.tu_noi_dung(D.van_ban(q, False) if 40 <= n <= 42 else D.van_ban(q))
    return out


def kiem_doc(goc, ky, ds):
    dd = doc_sach(goc, ky)
    co_sach = bool(dd)
    dd = dd or doc(goc, ky)
    ok = dict(dd) if co_sach else {n: q for n, q in dd.items() if q["ok4"] and not any(bi_nhieu(o) for o in q["pa"].values())}
    thuc, tin = [], []
    for x, y, s in D.kiem(ok if co_sach else {n: q for n, q in ok.items() if n <= 33 or n >= 43}, ds):
        thuc.append((x if x == y else f"{x}–{y}", s))
    if co_sach:                                       # D.kiem đã kiểm cơ cấu 34–39, bài giáo trình của đáp án và các số đo bằng đáp án đúng
        tin += [(n, s) for n, s in D.ghi_chu(ok, ds)]
    elif all(n in ok for n in range(34, 40)):
        lop = {}
        for n in range(34, 40):
            cl = collections.Counter(D.loai_tu(ok[n]["stem"], o)[0] for o in ok[n]["pa"].values())
            lop[n] = cl.most_common(1)[0][0]
        if collections.Counter(lop.values()) != collections.Counter(D.CO_CAU):
            thuc.append(("34–39", f"cơ cấu loại chỗ trống (theo 4 phương án) {lop} khác 1 trợ từ + 1 danh từ + 1 phó từ + 1 tính từ + 2 động từ"))
    else:
        tin.append(("34–39", "thiếu câu " + ", ".join(str(n) for n in range(34, 40) if n not in ok) + ": không kiểm được cơ cấu"))
    for (a, b), ng in (((31, 33), D.NGUONG_31_33), ((34, 39), D.NGUONG_34_39)):
        if all(n in ok for n in range(a, b + 1)):
            w = sum((D.tu_noi_dung(D.van_ban(ok[n])) for n in range(a, b + 1)), [])
            if D.ty_le(w) > ng:
                thuc.append((f"{a}–{b}", f"{D.ty_le(w):.1f}% số từ khác nhau từ quyển 2 trở đi, ngưỡng {ng:.0f}%: {D.liet_ke(w)}"))
    w = tu_cau(ok)
    if w:
        tin.append(("gộp", f"{len(ok)} câu có dữ liệu: {D.ty_le(w):.1f}% số từ khác nhau từ quyển 2 trở đi (ngưỡng gộp {D.NGUONG_GOP:.0f}%)"))
        if len(ok) >= 12 and D.ty_le(w) > D.NGUONG_GOP:
            thuc.append(("gộp", f"{D.ty_le(w):.1f}% > {D.NGUONG_GOP:.0f}% trên {len(ok)} câu"))
    return len(ok), len(dd), thuc, tin, co_sach


def so_sanh(goc, kys, n_minh):
    def gop(qs):
        w = tu_cau(qs)
        kho = [(a, b) for a, b in w if b < 99]
        ty = {a: b for a, b in kho}
        return (100.0 * sum(b > 15 for b in ty.values()) / len(ty), 100.0 * sum(b > 15 for _, b in kho) / len(kho), len(ty)) if kho else None
    dong = []
    p = os.path.join(ROOT, "standard", "pbt", "_work", "topik1_items.jsonl")
    if os.path.exists(p):
        its = collections.defaultdict(dict)
        with open(p, encoding="utf-8") as fh:
            for l in fh:
                r = json.loads(l)
                if 31 <= r["q"] <= 48:
                    its[r["ky"]][r["q"]] = dict(stem=" ".join((r["passage"] + " " + r["stem"]).split()), pa={i + 1: o for i, o in enumerate(r["options"])})
        for ky in sorted(its):
            dong.append((f"{ky} (hiệu chuẩn, {len(its[ky])} câu)", gop(its[ky])))
    for ky in kys:
        ds_ = doc_sach(goc, ky)
        ok = ds_ or {n: q for n, q in doc(goc, ky).items() if q["ok4"] and not any(bi_nhieu(o) for o in q["pa"].values())}
        if ok:
            dong.append((f"{ky} (kiểm chứng, {'dữ liệu sạch' if ds_ else 'OCR'}, {len(ok)} câu)", gop(ok)))
    for f in sorted(glob.glob(os.path.join(ROOT, "exams", "pbt", "PBT-T1-*", "de-nhap.md")))[-n_minh:]:
        de = D.doc_de(f)
        if de:
            dong.append((f"mình {f.split(os.sep)[-2][-4:]} ({len(de)} câu)", gop(de)))
    print("\n% từ quyển 2 trở đi (chỉ từ trong kho; câu 31–48 gộp, gồm phương án 40–42)")
    print(f"{'':42}| số từ khác nhau | số lần xuất hiện | #từ khác nhau")
    for ten, m in dong:
        print(f"{ten:42}| " + (f"{m[0]:9.1f}       | {m[1]:10.1f}       | {m[2]:4d}" if m else "   (không có dữ liệu)"))
    print(f"Ngưỡng D11 gộp: {D.NGUONG_GOP:.0f}% (theo số từ khác nhau). Đếm theo số lần xuất hiện nhạy với từ chủ đề bị lặp (kỳ 96: 에어컨 ×7).")


POS_DOAN = [q for q in range(49, 71) if q not in (63, 64)]      # 63–64 là văn bản dạng hình, không có chữ để đo
NHOM_DOAN = [(49, 50), (51, 52), (53, 54), (55, 56), (57, 58), (59, 60), (61, 62), (63, 64), (65, 66), (67, 68), (69, 70)]


def doan_that(goc):
    """{kỳ: {câu 49–70: số chữ Hàn của đoạn dùng chung + câu hỏi riêng}} cho các kỳ thật có dữ liệu: 4 kỳ hiệu chuẩn (topik1_measures.tsv, cột
    body_chars) và các kỳ có tệp <Ky>-bosung.json (đoạn + câu hỏi; câu 57–58 chỉ gồm bốn câu (가)–(라))."""
    out = collections.defaultdict(dict)
    p = os.path.join(ROOT, "standard", "pbt", "_work", "topik1_measures.tsv")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                if 49 <= int(r["q"]) <= 70:
                    out[r["ky"]][int(r["q"])] = float(r["body_chars"])
    H = lambda s: len(re.findall(r"[가-힣]", s))
    for ky in KY_MAC_DINH:
        d = NM.doc_bosung(goc, ky)
        if not d:
            continue
        for a, b in NHOM_DOAN:
            doan = d["doc"][str(a)].get("doan", "")
            for n in (a, b):
                out[ky][n] = float(H(doan) + H(d["doc"][str(n)]["stem"])) if n not in (57, 58) else float(H(d["doc"][str(n)]["stem"]))
    return out


def bang_doan(goc):
    R = doan_that(goc)
    rows = []
    for q in POS_DOAN:
        v = [R[k][q] for k in sorted(R) if q in R[k]]
        if len(v) >= 6:
            rows.append((q, sum(v) / len(v), min(v), max(v), len(v)))
    return rows, sorted(R)


def so_do(qs):
    """Các số đo có ngưỡng của D11 trên một bộ câu 31–48 đủ dữ liệu: gộp, nhóm 31–33, nhóm 34–39 (% số từ khác nhau từ quyển 2+), phương án 43–48."""
    if not all(n in qs for n in range(31, 49)):
        return None
    g = lambda a, b: D.ty_le(sum((D.tu_noi_dung(D.van_ban(qs[n])) for n in range(a, b + 1)), []))
    pa = sum(sum(len(N1.hg(x)) for x in qs[n]["pa"].values()) / 4 for n in range(43, 49)) / 6
    return {"gộp 31–48 (%)": D.ty_le(tu_cau(qs)), "nhóm 31–33 (%)": g(31, 33), "nhóm 34–39 (%)": g(34, 39), "phương án 43–48 (chữ)": pa}


BIEN = {"gộp 31–48 (%)": 2.5, "nhóm 31–33 (%)": 4.0, "nhóm 34–39 (%)": 2.5, "phương án 43–48 (chữ)": 0.5}
NGUONG_HIEN_TAI = {"gộp 31–48 (%)": D.NGUONG_GOP, "nhóm 31–33 (%)": D.NGUONG_31_33, "nhóm 34–39 (%)": D.NGUONG_34_39, "phương án 43–48 (chữ)": D.PHUONG_AN_43_48_TB}


def on_dinh(goc, kys, n_minh):
    """Bỏ lần lượt từng kỳ thật: ngưỡng = (lớn nhất của các kỳ còn lại) + biên; kỳ bị bỏ có vượt ngưỡng không, ngưỡng dao động bao nhiêu,
    và đề thấp nhất của mình còn bị chặn không. Dùng đủ các kỳ hiệu chuẩn (topik1_items.jsonl) và kỳ có dữ liệu sạch."""
    thuc = {}
    p = os.path.join(ROOT, "standard", "pbt", "_work", "topik1_items.jsonl")
    if os.path.exists(p):
        its = collections.defaultdict(dict)
        with open(p, encoding="utf-8") as fh:
            for l in fh:
                r = json.loads(l)
                if 31 <= r["q"] <= 48:
                    its[r["ky"]][r["q"]] = dict(stem=" ".join((r["passage"] + " " + r["stem"]).split()), pa={i + 1: o for i, o in enumerate(r["options"])})
        for ky in sorted(its):
            m = so_do(its[ky])
            if m:
                thuc[ky] = m
    for ky in kys:
        m = so_do(doc_sach(goc, ky))
        if m:
            thuc[ky] = m
    minh = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "exams", "pbt", "PBT-T1-*", "de-nhap.md")))[-n_minh:]:
        m = so_do({n: q for n, q in D.doc_de(f).items()})
        if m:
            minh[f.split(os.sep)[-2][-4:]] = m
    print(f"\nĐỘ ỔN ĐỊNH CỦA NGƯỠNG D11: bỏ lần lượt từng kỳ trong {len(thuc)} kỳ thật có dữ liệu đủ ({', '.join(thuc)}); {len(minh)} đề của mình")
    if len(thuc) < 3:
        print("  chưa đủ kỳ để kiểm tra")
        return
    for k in BIEN:
        v = {ky: m[k] for ky, m in thuc.items()}
        fold = {ky: max(x for o, x in v.items() if o != ky) + BIEN[k] for ky in v}
        vuot = [ky for ky in v if v[ky] > fold[ky]]
        mv = [m[k] for m in minh.values()]
        print(f"  {k:24}| thật {min(v.values()):5.1f}–{max(v.values()):5.1f} | ngưỡng khi bỏ 1 kỳ {min(fold.values()):5.1f}–{max(fold.values()):5.1f} "
              f"| kỳ thật vượt ngưỡng của lần bỏ nó: {len(vuot)}/{len(v)}{' ' + str(vuot) if vuot else ''} | ngưỡng đang dùng {NGUONG_HIEN_TAI[k]:g}"
              + (f" | đề mình {min(mv):.1f}–{max(mv):.1f}, bị chặn {sum(x > NGUONG_HIEN_TAI[k] for x in mv)}/{len(mv)}" if mv else ""))


def loi_thoai_that(goc):
    """{kỳ: {câu: số chữ Hàn lời thoại}} cho 11 đoạn lời thoại Nghe 17–29 của 8 kỳ thật: 4 kỳ hiệu chuẩn (topik1_items.jsonl) và các kỳ có dữ liệu
    chép tay (<Ky>.json cho 22–24 và 29, <Ky>-bosung.json cho 17–21, 25, 27). Cùng định nghĩa chữ với N1.chu_loi_thoai."""
    out = collections.defaultdict(dict)
    p = os.path.join(ROOT, "standard", "pbt", "_work", "topik1_items.jsonl")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as fh:
            for l in fh:
                r = json.loads(l)
                if r["q"] in N1.DOAN_NGHE:
                    txt = r["passage"] if r["passage"].strip() else r["stem"]
                    lt = [("", t) for t in re.split(r"(?:남자|여자)\s*:", txt)[1:]] or [("", txt)]
                    out[r["ky"]][r["q"]] = N1.chu_loi_thoai(lt)
    for ky in KY_MAC_DINH:
        d, b = NM.doc_json(goc, ky) if os.path.exists(NM.duong_dan(goc, ky)) else None, NM.doc_bosung(goc, ky)
        if not d or not b:
            continue
        for q in N1.DOAN_NGHE:
            nguon = d["nghe"] if q in (22, 23, 24, 29) else b["nghe"]
            out[ky][q] = N1.chu_loi_thoai([tuple(x) for x in nguon[str(q)]["luot"]])
    return out


def bang_loi_thoai(goc):
    R = loi_thoai_that(goc)
    rows = []
    for q in N1.DOAN_NGHE:
        v = [R[k][q] for k in sorted(R) if q in R[k]]
        if len(v) >= 6:
            rows.append((q, sum(v) / len(v), min(v), max(v), len(v)))
    return rows, sorted(R), R


def on_dinh_loi_thoai(goc, n_minh):
    """Bỏ lần lượt từng kỳ thật: trần/sàn tính từ 7 kỳ còn lại có chặn nhầm kỳ bị bỏ không; trần tổng; số đề mình bị chặn."""
    rows, kys, R = bang_loi_thoai(goc)
    full = [k for k in kys if all(q in R[k] for q in N1.DOAN_NGHE)]
    if len(full) < 4:
        print("\nĐỘ ỔN ĐỊNH LUẬT ĐỘ DÀI LỜI THOẠI NGHE 17–29: chưa đủ kỳ có dữ liệu")
        return
    vuot = thap = 0
    for k in full:
        for q in N1.DOAN_NGHE:
            o = [R[x][q] for x in full if x != k]
            vuot += R[k][q] > max(o) * N1.HE_SO_TRAN
            thap += R[k][q] < min(o) * N1.HE_SO_SAN
    tong = {k: sum(R[k][q] for q in N1.DOAN_NGHE) for k in full}
    tong_loo = [tong[k] > max(v for x, v in tong.items() if x != k) * 1.10 for k in full]
    bang = N1.doc_bang_loi_thoai()
    minh = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "exams", "pbt", "PBT-T1-*", "de-nhap.md")))[-n_minh:]:
        de = N1.doc_de(f)
        if all(q in de and de[q]["luot"] for q in N1.DOAN_NGHE):
            minh[f.split(os.sep)[-2][-4:]] = de
    chan = sum(1 for de in minh.values() if N1.kiem_loi_thoai(de, bang))
    print(f"\nĐỘ ỔN ĐỊNH LUẬT ĐỘ DÀI LỜI THOẠI NGHE 17–29 ({len(full)} kỳ thật, 11 đoạn, trần ×{N1.HE_SO_TRAN}, sàn ×{N1.HE_SO_SAN}, trần tổng {N1.TONG_TRAN}):")
    print(f"  bỏ một kỳ: số đoạn kỳ thật vượt trần của 7 kỳ còn lại {vuot}/{len(full) * 11}; thấp hơn sàn {thap}/{len(full) * 11}")
    print(f"  tổng 11 đoạn: thật {min(tong.values())}–{max(tong.values())} (trung bình {sum(tong.values()) / len(tong):.0f}); bỏ một kỳ rồi cho phép +10%: kỳ thật vượt {sum(tong_loo)}/{len(full)}")
    if minh:
        t = [sum(N1.chu_loi_thoai(de[q]["luot"]) for q in N1.DOAN_NGHE) for de in minh.values()]
        print(f"  đề mình: tổng {min(t)}–{max(t)} (trung bình {sum(t) / len(t):.0f}); bị chặn {chan}/{len(minh)}; đoạn vượt trần "
              f"{sum(len([x for x in N1.kiem_loi_thoai(de, bang) if 'trần' in x[1] and 'tổng' not in x[1]]) for de in minh.values())}/{11 * len(minh)}")


def on_dinh_doan(goc, n_minh):
    """Độ ổn định của luật độ dài đoạn Đọc 49–70 (D11): tỉ lệ độ dài / trung bình của 7 kỳ còn lại, gộp 20 vị trí; so với đề của mình."""
    R = doan_that(goc)
    pos = [q for q in POS_DOAN if sum(1 for k in R if q in R[k]) >= 6]
    full = [k for k in R if all(q in R[k] for q in pos)]
    if len(full) < 4:
        print("\nĐỘ ỔN ĐỊNH LUẬT ĐỘ DÀI ĐOẠN 49–70: chưa đủ kỳ có dữ liệu")
        return
    ratio = lambda vals, excl=None: sum(vals[q] / (sum(R[k][q] for k in R if q in R[k] and k != excl) / sum(1 for k in R if q in R[k] and k != excl)) for q in pos) / len(pos)
    thuc = {k: ratio(R[k], k) for k in full}
    minh = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "exams", "pbt", "PBT-T1-*", "de-nhap.md")))[-n_minh:]:
        de2 = D.doc_de_dai(f)
        if all(q in de2 for q in pos):
            minh[f.split(os.sep)[-2][-4:]] = ratio({q: de2[q]["dai"] for q in pos})
    ng = D.nguong_gop(len(pos))
    print(f"\nĐỘ ỔN ĐỊNH LUẬT ĐỘ DÀI ĐOẠN 49–70 ({len(full)} kỳ thật, {len(pos)} vị trí, ngưỡng gộp {ng:.2f}):")
    print(f"  kỳ thật (so với 7 kỳ còn lại): {min(thuc.values()):.3f}–{max(thuc.values()):.3f}; vượt ngưỡng: {sum(v > ng for v in thuc.values())}/{len(thuc)}")
    if minh:
        print(f"  đề mình: {min(minh.values()):.3f}–{max(minh.values()):.3f}; bị chặn: {sum(v > ng for v in minh.values())}/{len(minh)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ky", default=",".join(KY_MAC_DINH))
    ap.add_argument("--goc", default=GOC, help="thư mục chứa Ky_NN/Loi_thoai_*.txt và De_nghe_doc_*.txt")
    ap.add_argument("--so-sanh", action="store_true")
    ap.add_argument("--bang-loi-thoai", action="store_true", help="in bảng độ dài lời thoại Nghe 17–29 của 8 kỳ thật (dán vào design-guide/pbt/topik1-nghe-loi-thoai.md)")
    ap.add_argument("--bang-doan", action="store_true", help="in bảng độ dài trung bình đoạn Đọc 49–70 theo vị trí (dán vào design-guide/pbt/topik1-doc-doan.md)")
    ap.add_argument("--on-dinh", action="store_true", help="kiểm tra độ ổn định của ngưỡng D11 bằng cách bỏ lần lượt từng kỳ")
    ap.add_argument("--de-minh", type=int, default=10)
    a = ap.parse_args()
    if a.bang_loi_thoai:
        rows, kys_, _ = bang_loi_thoai(a.goc)
        print(f"| Câu | TB thật ({len(kys_)} kỳ: {', '.join(k[-2:] for k in kys_)}) | Nhỏ nhất | Lớn nhất |\n|---|---|---|---|")
        for q, tb, lo, hi, n in rows:
            print(f"| {q} | {tb:.1f} | {lo} | {hi} |")
        return 0
    if a.bang_doan:
        rows, kys_ = bang_doan(a.goc)
        print(f"| Câu | TB thật ({len(kys_)} kỳ: {', '.join(k[-2:] for k in kys_)}) | Nhỏ nhất | Lớn nhất |\n|---|---|---|---|")
        for q, tb, lo, hi, n in rows:
            print(f"| {q} | {tb:.1f} | {lo:.0f} | {hi:.0f} |")
        return 0
    ds = N1.doc_danh_sach()
    kys = [k.strip() for k in a.ky.split(",") if k.strip()]
    tong = 0
    for ky in kys:
        print("=" * 90 + f"\n{ky}")
        if not os.path.isdir(os.path.join(a.goc, ky)):
            print("  (không có thư mục)")
            continue
        dung, tong14, thuc, nhieu, tin, co29, sach_n = kiem_nghe(a.goc, ky, ds)
        print(f"Nghe 1–14 [{'dữ liệu sạch, có đáp án' if sach_n else 'OCR, không đáp án'}]: kiểm {dung}/{tong14} câu"
              + ("" if sach_n else " tách được (còn lại nhiễu OCR)") + f"; câu 29 {'có' if co29 else 'KHÔNG có'} lời thoại"
              + ("" if co29 else " (luật ≤ 3 con số chưa được thử)"))
        for n, s in thuc:
            print(f"  [D10 CHẶN] câu {n}: {s}")
        for n, s in nhieu:
            print(f"  (nhiễu OCR) câu {n}: {s}")
        for n, s in tin:
            print(f"  (thông tin) câu {n}: {s}")
        dung_d, tong_d, thuc_d, tin_d, sach_d = kiem_doc(a.goc, ky, ds)
        print(f"Đọc 31–48 [{'dữ liệu sạch, có đáp án' if sach_d else 'OCR, không đáp án'}]: dùng được {dung_d}/{tong_d} câu"
              + ("" if sach_d else " tách được"))
        for c, s in thuc_d:
            print(f"  [D11 CHẶN] câu {c}: {s[:230]}")
        for c, s in tin_d:
            print(f"  (thông tin) {c}: {s}")
        tong += len(thuc) + len(thuc_d)
    if a.so_sanh:
        so_sanh(a.goc, kys, a.de_minh)
    if a.on_dinh:
        on_dinh(a.goc, kys, a.de_minh)
        on_dinh_doan(a.goc, a.de_minh)
        on_dinh_loi_thoai(a.goc, a.de_minh)
    print("\n" + ("KẾT LUẬN: có %d lỗi CHẶN trên đề thật chưa dùng để hiệu chuẩn: chỉnh luật hoặc bảng." % tong if tong else
                  "KẾT LUẬN: không có lỗi CHẶN trên đề thật (ngoài nhiễu OCR)."))
    return 1 if tong else 0


if __name__ == "__main__":
    sys.exit(main())
