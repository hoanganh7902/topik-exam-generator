#!/usr/bin/env python3
"""Bước 5, vòng 1 (cấu trúc): kiểm bản nháp `de-nhap.md` bằng script.

  python3 -I skill/scripts/b5_check_structure.py <mã đề> [--so-de <thư mục exams/pbt>]

Hiện hỗ trợ TOPIK I (PBT). Kiểm:
  1. Mỗi câu: điểm và đáp án khai báo trong tiêu đề khớp khung.tsv (cột diem, dap_an_dung).
  2. Phân bố đáp án: Nghe mỗi phương án 7-8 lần; Đọc mỗi phương án 10 lần; không quá 3 câu liên tiếp cùng đáp án.
  3. Độ dài nội dung (số chữ Hàn) nằm trong khoảng "nội dung A-B chữ Hàn" của nhóm trong design-guide.
  4. Từ vượt trần cấp 2 (tran_tu_vung trong khung) bằng kiwipiepy + vocab/vocab_final.tsv: số từ vượt trần mỗi câu
     không quá "tối đa N từ ngoài trần" của nhóm; từ vượt trần nằm ở phương án đáp án hoặc chỗ trống bị báo riêng.
Ghi báo cáo ra exams/pbt/<mã>/bao-cao-cau-truc.md. Có lỗi thì thoát mã 1.
Cần: pip install kiwipiepy (nếu thiếu, script báo rõ và bỏ qua phần 4; không đoán).
"""
import argparse, csv, os, re, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import t2num as T  # noqa: E402
import b2_build_frame as BF  # noqa: E402
import b5_check_nghe_t1 as N1  # noqa: E402
CAU = re.compile(r"^###\s+câu\s+(\d+)\s*\(([^)]*)\)", re.M)
NHOM = re.compile(r"^##\s+Nhóm\s+(\d+)(?:\s*[–-]\s*(\d+))?\s*$", re.M)
CIRC = "①②③④"
HAN = re.compile(r"[가-힣]")
KEEP = {"NNG", "NP", "VV", "VA", "VX", "MAG", "MM", "XR"}  # bỏ NNB (것, 때문, 년...): danh từ phụ thuộc, không tính


LEGACY_NGHE_17_30 = {(17, 21): (49, 101), (22, 24): (65, 129), (25, 26): (117, 141), (27, 28): (135, 196), (29, 30): (171, 230)}


def han_len(s):
    return len(HAN.findall(s))


def load_kho():
    kho = {}
    with open(os.path.join(ROOT, "vocab", "vocab_final.tsv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            try:
                lv = int(r["level"])
            except ValueError:
                continue
            w = r["word"]
            kho[w] = min(lv, kho.get(w, 99))
    return kho


def load_limits(loai):
    """Trả {(a,b): dict(min,max,ngoai)} từ design-guide topik1-nghe.md và topik1-doc.md."""
    lim = {}
    t2 = loai == "T2"
    for f in (("topik2-nghe.md", "topik2-doc.md") if t2 else ("topik1-nghe.md", "topik1-doc.md")):
        off = T.DOC_OFFSET if (t2 and f.endswith("doc.md")) else 0
        t = open(os.path.join(ROOT, "design-guide", "pbt", f), encoding="utf-8").read()
        for m in re.finditer(r"^### Câu (\d+)[–-](\d+):.*?(?=^### |^## |\Z)", t, re.M | re.S):
            a, b = int(m.group(1)) + off, int(m.group(2)) + off
            seg = m.group(0)
            g = re.search(r"\*\*Giới hạn:\*\*([^\n]*)", seg)
            if not g:
                continue
            g = g.group(1)
            d = {"min": None, "max": None, "ngoai": None}
            n = re.search(r"nội dung (\d+)[–-](\d+) chữ Hàn", g)
            if n:
                d["min"], d["max"] = int(n.group(1)), int(n.group(2))
            if "không có từ ngoài trần" in g:
                d["ngoai"] = 0
            else:
                n = re.search(r"tối đa (\d+) từ ngoài trần", g) or re.search(r"từ ngoài kho tối đa (\d+) từ", g)
                if n:
                    d["ngoai"] = int(n.group(1))
            lim[(a, b)] = d
        if t2:
            continue
        # bảng nhóm đoạn dài có chỗ trống ㉠
        for r in re.finditer(r"^\|\s*(\d+)[–-](\d+)\s*\|[^|]*\|[^|]*\|\s*(\d+)[–-](\d+)\s*\|[^|]*\|\s*(\d+)\s*\|", t, re.M):
            a, b = int(r.group(1)), int(r.group(2))
            lim[(a, b)] = {"min": int(r.group(3)), "max": int(r.group(4)), "ngoai": int(r.group(5))}
    return lim


def load_chia(loai="T1"):
    """{(a,b): (ngắn_max, dài_min)} từ 'ngắn ≤ X; vừa X–Y; dài ≥ Y' trong design-guide; cả bảng nhóm 49–70."""
    out = {}
    t2 = loai == "T2"
    for f in (("topik2-nghe.md", "topik2-doc.md") if t2 else ("topik1-nghe.md", "topik1-doc.md")):
        off = T.DOC_OFFSET if (t2 and f.endswith("doc.md")) else 0
        t = open(os.path.join(ROOT, "design-guide", "pbt", f), encoding="utf-8").read()
        for m in re.finditer(r"^### Câu (\d+)[–-](\d+):.*?(?=^### |^## |\Z)", t, re.M | re.S):
            c = re.search(r"ngắn ≤ (\d+)[^;]*;\s*vừa [^;]*;\s*dài ≥ (\d+)", m.group(0))
            if c:
                out[(int(m.group(1)) + off, int(m.group(2)) + off)] = (int(c.group(1)), int(c.group(2)))
        if t2:
            continue
        for r in re.finditer(r"^\|\s*(\d+)[–-](\d+)\s*\|.*?ngắn ≤ (\d+) chữ;[^;]*;\s*dài ≥ (\d+)", t, re.M):
            out[(int(r.group(1)), int(r.group(2)))] = (int(r.group(3)), int(r.group(4)))
    return out


def _parse_section(text, part=None):
    """Trả {n: dict(diem, muc, dap_an, noi_dung_cau, options, dap_an_text, group_passage)}."""
    out = {}
    ms = list(NHOM.finditer(text))
    for i, gm in enumerate(ms):
        sec = text[gm.end(): ms[i + 1].start() if i + 1 < len(ms) else len(text)]
        sec = re.split(r"^---\s*$", sec, maxsplit=1, flags=re.M)[0] if False else sec
        a, b = int(gm.group(1)), int(gm.group(2) or gm.group(1))
        cm = list(CAU.finditer(sec))
        if not cm:
            continue
        head = sec[: cm[0].start()]
        # đoạn văn chung của nhóm: phần sau dòng Câu lệnh, bỏ <보기> và mô tả
        head = re.sub(r"\*\*Câu lệnh:\*\*[^\n]*", "", head)
        head = re.sub(r"<보기>.*?(?=\n\n|\Z)", "", head, flags=re.S)
        head = "\n".join(l for l in head.splitlines() if not l.startswith("Mỗi câu:") and not l.startswith("["))
        group_passage = head.strip()
        for j, c in enumerate(cm):
            end = cm[j + 1].start() if j + 1 < len(cm) else len(sec)
            body = sec[c.end(): end]
            body = re.split(r"^(?:---|<!--)", body, maxsplit=1, flags=re.M)[0]
            hd = c.group(2)
            da = re.search(r"đáp án\s*([①②③④])", hd)
            pt = re.search(r"(\d+)점", hd)
            lines = [l.rstrip() for l in body.splitlines()]
            opt_lines = [l for l in lines if "①" in l and "②" in l and not l.startswith("Nhiễu")]
            opts = {}
            for l in opt_lines:
                for mo in re.finditer(r"([①②③④])\s*(.*?)(?=\s*[①②③④]|\s*$)", l):
                    opts[mo.group(1)] = mo.group(2).strip()
            stem = []
            infence = False
            for l in lines:
                if l.startswith("```"):
                    infence = not infence
                    continue
                if infence:
                    if l.startswith("[VOICE") or l.startswith("[딩동댕]") or l.startswith("[HÌNH"):
                        continue
                    stem.append(re.sub(r"^(남자|여자)\s*:\s*", "", l))
                    continue
                if l.startswith("Nhiễu") or l in opt_lines or l.startswith("Ghi chú") or l.startswith("**Câu lệnh") or l.strip() == "":
                    continue
                stem.append(l)
            out[int(c.group(1))] = dict(
                diem=int(pt.group(1)) if pt else None,
                dap_an=da.group(1) if da else None,
                stem="\n".join(stem), options=opts, raw=body, group=(a, b), group_passage=group_passage,
                dap_an_text=opts.get(da.group(1), "") if da else "")
    return out


def parse_cau(text, loai="T1"):
    """TOPIK I: khóa = số câu. TOPIK II: khóa theo t2num (Nghe n, Viết n, Đọc n+100)."""
    if loai != "T2":
        return _parse_section(text)
    out = {}
    for part, seg in T.split_parts(text):
        sec = _parse_section(seg, part)
        bad = [n for n in sec if T.out_of_range(part, n)]
        if bad:
            sys.exit(f"TOPIK II: câu {', '.join(map(str, bad))} nằm ngoài khoảng số phẳng của PHẦN {part.upper()} "
                     f"{T.PART_RANGE[part]} (Đọc đánh số phẳng 55-104, xem t2num.py)")
        out.update(sec)
    return out


def layout_errors(text, wanted=None):
    """Check the source sequence before dictionaries hide ordering or duplicate IDs."""
    group, previous, seen, errors = None, None, set(), []
    tokens = sorted([(m.start(), 'group', m) for m in NHOM.finditer(text)] +
                    [(m.start(), 'question', m) for m in CAU.finditer(text)])
    for _, kind, match in tokens:
        if kind == 'group':
            group = (int(match[1]), int(match[2] or match[1]))
            continue
        n = int(match[1])
        selected = wanted is None or wanted[0] <= n <= wanted[1]
        if selected:
            if n in seen:
                errors.append(f'câu {n}: trùng số câu trong thứ tự câu của bản nháp')
            if previous is not None and n <= previous:
                errors.append(f'câu {n}: sai thứ tự câu, xuất hiện sau câu {previous}; chuyển về đúng vị trí tăng dần')
            if group is None or not group[0] <= n <= group[1]:
                label = f'{group[0]}–{group[1]}' if group else 'chưa khai báo'
                errors.append(f'câu {n}: nằm ngoài nhóm {label}; chuyển toàn bộ câu về đúng nhóm và thứ tự câu')
        seen.add(n)
        previous = n
    return errors


def parse_voice_groups(text, loai="T1"):
    if loai == "T2":
        res = {}
        for part, seg in T.split_parts(text):
            if part == "nghe":
                res.update(_voice_groups(seg))
        return res
    return _voice_groups(text)


def _voice_groups(text):
    """Với nhóm Nghe dùng chung đoạn nghe: gán nội dung đoạn cho cả hai câu."""
    res = {}
    for m in re.finditer(r"```\n\[VOICE \| câu (\d+)(?:\s*[–-]\s*(\d+))?\]\n(.*?)\n```", text, re.S):
        s = int(m.group(1)); e = int(m.group(2) or m.group(1))
        body = "\n".join(re.sub(r"^(남자|여자)\s*:\s*", "", l) for l in m.group(3).splitlines() if not l.startswith("["))
        for n in range(s, e + 1):
            res[n] = body
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--cau", default=None, help="chỉ kiểm khoảng câu này, ví dụ 31-33 hoặc 40; dùng lúc soạn từng nhóm "
                    "(không kiểm cấp đề, không ghi file báo cáo)")
    a = ap.parse_args()
    mm = re.match(r"PBT-(T[12])-\d+$", a.ma_de)
    if not mm:
        sys.exit("Mã đề phải dạng PBT-T1-0001 hoặc PBT-T2-0001")
    loai = mm.group(1)
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    text = open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read()
    BD = "<!-- BẮT ĐẦU TỰ SINH -->"
    if BD in text:
        text = text[:text.index(BD)]
    khung = T.load_khung(os.path.join(d, "khung.tsv"), loai)
    cau = parse_cau(text, loai)
    voice = parse_voice_groups(text, loai)
    lo_hi = None
    if a.cau:
        sp = a.cau.strip().lower()
        if sp == "all":
            lo_hi = (0, 10 ** 6)
        else:
            m = re.match(r"^(?:(nghe|doc|đọc|viet|viết):)?(\d+)(?:[-–](\d+))?$", sp)
            if not m:
                sys.exit("--cau phải dạng 31-33, 40, all; TOPIK II: nghe:1-3, doc:5-8, viet:51-52")
            off = T.DOC_OFFSET if m.group(1) in ("doc", "đọc") else 0
            if loai == "T2" and not m.group(1) and int(m.group(2)) <= 0:
                sys.exit("TOPIK II: --cau dạng nghe:1-3, doc:5-8 (số thật của Đọc), viet:51-52, 55-58 (số phẳng) hoặc all")
            lo_hi = (int(m.group(2)) + off, int(m.group(3) or m.group(2)) + off)
        cau = {n: c for n, c in cau.items() if lo_hi[0] <= n <= lo_hi[1]}
        if not cau:
            sys.exit(f"Không thấy câu nào trong khoảng {a.cau} của de-nhap.md")
    lim = load_limits(loai)
    if loai == "T1" and not N1.ap_dung(a.ma_de):
        # Đề trước PBT-T1-0088 giữ khoảng độ dài lời thoại cũ của Nghe 17–30 (guide nay dùng bảng 8 kỳ thật, 2026-12-24)
        for k, (lo, hi) in LEGACY_NGHE_17_30.items():
            if k in lim:
                lim[k]["min"], lim[k]["max"] = lo, hi
    loi, ghi = layout_errors(text, lo_hi), []

    t2 = loai == "T2"
    lab = lambda n: T.label(n, loai)  # noqa: E731
    nghe_of = lambda n: T.part_from_key(n) == "nghe" if t2 else n <= 30  # noqa: E731
    viet_of = lambda n: t2 and T.part_from_key(n) == "viet"  # noqa: E731
    # 1. điểm, đáp án khớp khung
    for n, c in sorted(cau.items()):
        k = khung.get(n)
        if not k:
            loi.append(f"{lab(n)}: không có trong khung")
            continue
        if c["diem"] != int(k["diem"]):
            loi.append(f"{lab(n)}: điểm {c['diem']} khác khung {k['diem']}")
        if viet_of(n):
            continue
        if c["dap_an"] != k["dap_an_dung"]:
            loi.append(f"{lab(n)}: đáp án {c['dap_an']} khác khung {k['dap_an_dung']}")
        co_hinh = re.search(r"\[HÌNH \| câu %d \| loại %s" % (n, "[A-E]" if t2 else "A"), text)
        if len(c["options"]) != 4 and not co_hinh:
            loi.append(f"{lab(n)}: có {len(c['options'])} phương án (cần 4)")
    thieu = [n for n in khung if n not in cau]
    if thieu and not lo_hi:
        loi.append("chưa có câu: " + ", ".join(lab(n) for n in thieu))

    # 2. phân bố đáp án
    if t2:
        phan_bo = (("Nghe", 1, 50, (11, 14)), ("Đọc", 55, 104, (11, 14)))
    else:
        phan_bo = (("Nghe", 1, 30, (7, 8)), ("Đọc", 31, 70, (10, 10)))
    for ten, lo, hi, tar in (() if lo_hi else phan_bo):
        ns = [n for n in range(lo, hi + 1) if n in cau]
        if len(ns) != hi - lo + 1:
            ghi.append(f"phân bố đáp án {ten}: chưa đủ câu ({len(ns)}/{hi - lo + 1}), bỏ qua")
            continue
        cnt = Counter(cau[n]["dap_an"] for n in ns)
        bad = {x: cnt.get(x, 0) for x in CIRC if not (tar[0] <= cnt.get(x, 0) <= tar[1])}
        if bad:
            loi.append(f"phân bố đáp án {ten} lệch (cần {tar[0]}-{tar[1]} mỗi phương án): {dict(cnt)}")
        run = 1
        for p, q in zip(ns, ns[1:]):
            run = run + 1 if cau[p]["dap_an"] == cau[q]["dap_an"] else 1
            if run > 3:
                loi.append(f"{ten}: quá 3 câu liên tiếp cùng đáp án tới {lab(q)}")
                break

    # 3. độ dài
    def group_lim(n):
        for (x, y), v in lim.items():
            if x <= n <= y:
                return v
        return None

    seen = set()
    chia = load_chia(loai)
    for n, c in sorted(cau.items()):
        v = group_lim(n)
        if not v or v["min"] is None:
            continue
        if viet_of(n):
            continue
        if nghe_of(n):
            nd = voice.get(n, "")
            key = ("nghe", nd)
        else:
            has_shared = bool(c["group_passage"].strip())
            nd = c["group_passage"] if has_shared else c["stem"]
            key = ("doc", nd)
        if key in seen or not nd.strip():
            continue
        seen.add(key)
        L = han_len(nd)
        if not (v["min"] <= L <= v["max"]):
            loi.append(f"{lab(n)}: nội dung {L} chữ Hàn ngoài khoảng {v['min']}–{v['max']}")
        # ghi chú: độ dài so với mức khó mục tiêu (chỉ là một trong các đòn bẩy, không phải lỗi)
        ch = next((x for (p, q), x in chia.items() if p <= n <= q), None)
        if ch and n in khung:
            muc = khung[n]["muc_kho"].strip()
            # nhóm dùng chung một văn bản: độ dài là đòn bẩy của cả văn bản, so với mức chung của nhóm (BF.muc_nhom:
            # T1 từ PBT-T1-0088 lấy mức trung bình, còn lại mức cao nhất); khung của đề T1 cũ được dựng theo mức cao nhất
            g = (khung[n].get("nhom_chung") or "").strip()
            if g:
                cung = [khung[m]["muc_kho"].strip() for m in khung if (khung[m].get("nhom_chung") or "").strip() == g]
                cung = [x for x in cung if x in ("dễ", "vừa", "khó")] or [muc]
                muc = BF.muc_nhom(cung, "1" if (not t2 and N1.ap_dung(a.ma_de)) else "2")
            bac = "dễ" if L <= ch[0] else ("khó" if L >= ch[1] else "vừa")
            if muc in ("dễ", "vừa", "khó") and bac != muc:
                ghi.append(f"{lab(n)}: mức khó khung '{muc}', độ dài {L} chữ thuộc khoảng '{bac}' (kiểm các đòn bẩy khác ở vòng 2)")

    # 3b. Viết (TOPIK II): đáp án mẫu câu 53 trong 200-300 ký tự, câu 54 trong 600-700 (cả dấu cách, dấu câu)
    if t2:
        for k2 in (53, 54):
            if k2 not in cau:
                continue
            body = cau[k2]["raw"]
            m2 = re.search(r"Đáp án mẫu:\s*\n(.*?)(?=\nLỗi thường gặp:|\nÝ chính|\Z)", body, re.S)
            if not m2:
                loi.append(f"câu {k2} (Viết): thiếu khối 'Đáp án mẫu:'")
                continue
            sample = re.sub(r"\s*\n\s*", "", m2.group(1).strip())
            lo2, hi2 = (200, 300) if k2 == 53 else (600, 700)
            if not lo2 <= len(sample) <= hi2:
                loi.append(f"câu {k2} (Viết): đáp án mẫu {len(sample)} ký tự, ngoài {lo2}–{hi2}")
            if re.search(r"(?m)^\s*[-•·]", m2.group(1)):
                loi.append(f"câu {k2} (Viết): đáp án mẫu có gạch đầu dòng (cần văn xuôi)")
            if re.search(r"(니다|[어아]요)[.?!]", sample):
                loi.append(f"câu {k2} (Viết): đáp án mẫu dùng đuôi -ㅂ/습니다 hoặc -아/어요 (cần -ㄴ/는다)")
            if "Ý chính" not in body:
                ghi.append(f"câu {k2} (Viết): thiếu dòng 'Ý chính' cho thẻ Miwiz")
        for k2 in (51, 52):
            if k2 not in cau:
                continue
            body = cau[k2]["raw"]
            for ch in ("㉠", "㉡"):
                if not re.search(ch + r"\s*[^\n]*\|\s*Chấp nhận", body) and not re.search(r"(?m)^\s*" + ch, body):
                    loi.append(f"câu {k2} (Viết): đáp án mẫu thiếu {ch}")
            if "Ý chính" not in body:
                ghi.append(f"câu {k2} (Viết): thiếu dòng 'Ý chính' cho thẻ Miwiz")

    # 4. từ vượt trần
    try:
        from kiwipiepy import Kiwi
        kiwi = Kiwi()
        kho = load_kho()
    except Exception as e:  # noqa
        kiwi = None
        ghi.append("THIẾU kiwipiepy: bỏ qua kiểm từ vượt trần (cài bằng: pip install kiwipiepy)")
    if kiwi:
        for n, c in sorted(cau.items()):
            if viet_of(n):
                continue
            tran = int(khung[n]["tran_tu_vung"]) if n in khung else 2
            v = group_lim(n)
            maxn = v["ngoai"] if v and v["ngoai"] is not None else 1
            nd = voice.get(n, "") if nghe_of(n) else (c["group_passage"] + "\n" + c["stem"])
            opts_text = "\n".join(c["options"].values())
            vuot, vuot_opt = set(), set()
            for src, bucket in ((nd, vuot), (opts_text, vuot_opt)):
                toks = [t for t in kiwi.tokenize(re.sub(r"[㉠㉡㉢㉣_]", " ", src)) if t.tag in KEEP]
                i = 0
                while i < len(toks):
                    t = toks[i]
                    lem = t.form + ("다" if t.tag in ("VV", "VA", "VX") else "")
                    lv = kho.get(lem)
                    if lv is None and t.tag == "NNG" and i + 1 < len(toks) and toks[i + 1].tag == "NNG":
                        j = kho.get(t.form + toks[i + 1].form)
                        if j is not None:
                            lv = j; i += 1
                    if lv is None and t.tag == "NNG" and len(t.form) >= 3:
                        # danh từ ghép không có trong kho nhưng tách được thành hai từ trong kho cấp <= trần (vd 영화표 = 영화 + 표)
                        for k in range(1, len(t.form)):
                            a1, a2 = kho.get(t.form[:k]), kho.get(t.form[k:])
                            if a1 is not None and a2 is not None and max(a1, a2) <= tran:
                                lv = max(a1, a2)
                                break
                    if lv is None:
                        bucket.add(f"{lem}(ngoài kho)")
                    elif lv > tran:
                        bucket.add(f"{lem}(cấp {lv})")
                    i += 1
            # từ vượt trần chỉ là lỗi nếu nằm ở phương án; ở nội dung thì đếm theo giới hạn
            if vuot_opt:
                loi.append(f"{lab(n)}: từ vượt trần trong phương án: {', '.join(sorted(vuot_opt))}")
            if len(vuot) > maxn:
                loi.append(f"{lab(n)}: {len(vuot)} từ vượt trần (tối đa {maxn}): {', '.join(sorted(vuot))}")
            elif vuot:
                ghi.append(f"{lab(n)}: {len(vuot)}/{maxn} từ vượt trần cho phép: {', '.join(sorted(vuot))}")

    if lo_hi:
        # chế độ soạn từng nhóm: chỉ in ra màn hình, không ghi file (tránh đè báo cáo đầy đủ của evals)
        print(f"Kiểm riêng câu {a.cau} ({len(cau)} câu): {len(loi)} lỗi, {len(ghi)} ghi chú"
              + ("; từ vượt trần chưa kiểm vì thiếu kiwipiepy" if kiwi is None else ""))
        for x in loi:
            print(" - LỖI:", x)
        for x in ghi:
            print(" - ghi chú:", x)
        sys.exit(1 if loi else 0)
    rep = [f"# Báo cáo cấu trúc: {a.ma_de}", "", f"Số câu đọc được: {len(cau)}/{len(khung)}.", ""]
    rep += ["## Lỗi", ""] + ([f"- {x}" for x in loi] or ["(không có)"]) + ["", "## Ghi chú", ""] + ([f"- {x}" for x in ghi] or ["(không có)"]) + [""]
    p = os.path.join(d, "bao-cao-cau-truc.md")
    open(p, "w", encoding="utf-8").write("\n".join(rep))
    print(f"Đã ghi {p}: {len(loi)} lỗi, {len(ghi)} ghi chú")
    for x in loi[:40]:
        print(" -", x)
    sys.exit(1 if loi else 0)


if __name__ == "__main__":
    main()
