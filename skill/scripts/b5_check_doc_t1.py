#!/usr/bin/env python3
"""Kiểm khuôn đề thật cho TOPIK I Đọc câu 31–48 (mục D11, người dùng duyệt 2026-12-18 sau phản hồi "đề khó").

  python3 skill/scripts/b5_check_doc_t1.py <mã đề> [--so-de <thư mục exams/pbt>] [--cau a-b] [--json] [--luon]

Chỉ áp cho đề từ PBT-T1-0088 (cùng mốc với b5_check_nghe_t1.py); đề cũ in "không áp dụng" và thoát 0 (--luon để thử).
Đọc exams/pbt/<mã>/de-nhap.md. Bảng phạm trù đọc từ design-guide/pbt/topik1-nghe-dap-an.md (bảng C, dùng chung với Nghe 11–14).
Căn cứ: 4 kỳ thật 41, 47, 52, 60 (`standard/pbt/_work/topik1_items.jsonl`); xem design-guide/pbt/topik1-doc.md.

Kiểm (mọi lỗi là CHẶN; nhóm chưa viết đủ thì chưa kiểm các số đo của nhóm đó):
  câu 31–33 : đáp án đúng thuộc bảng C và không nằm nguyên văn trong đoạn; phương án nhiễu ngoài bảng C chỉ GHI CHÚ.
  câu 34–39 : sáu đáp án đúng có đúng cơ cấu 1 trợ từ + 1 danh từ + 1 phó từ + 1 tính từ + 2 động từ (đúng ở cả 8 kỳ thật; vị trí từng loại
              tự do: câu 39 là động từ ở 7/8 kỳ, kỳ 83 là trợ từ, nên KHÔNG có luật riêng cho câu 39);
              mỗi đáp án có trong kho phải thuộc bài 1–15 (quyển 1); từ ngoài kho do B1/B3 báo. Loại từ xác định bằng kiwipiepy TRONG NGỮ CẢNH câu
              (thay chỗ trống bằng đáp án), vì kiwi phân loại từ đơn lẻ không đáng tin (이 → IC, 도 → NNG).
  từ vựng   : tỉ lệ SỐ TỪ KHÁC NHAU (danh từ, động từ, tính từ, phó từ có trong kho) xuất hiện đầu từ quyển 2 trở đi:
              câu 31–33 ≤ 12%, câu 34–39 ≤ 8%, gộp câu 31–48 ≤ 10%. Đếm theo từ khác nhau, không theo số lần xuất hiện, vì đề thật
              cố ý lặp từ chủ đề (kỳ 96 câu 47 lặp 에어컨 7 lần: đếm theo lần xuất hiện cho 9,1% và sẽ chặn nhầm đề thật).
              Từ ngoài kho không tính ở đây (B1/B3 báo riêng). Hiệu chuẩn trên 4 kỳ và kiểm chứng ngoài mẫu trên kỳ 91, 96 (2026-12-23):
              đề thật 31–33: 0–8,0%; 34–39: 5,0–5,6%; gộp (gồm phương án 40–42): 5,3–7,3% ở 4 kỳ hiệu chuẩn, 1,9–5,9% ở kỳ 91 và 96
              (hai kỳ này chỉ có 12 câu đủ dữ liệu OCR); đề mình 0078–0087: gộp 11,8–24,2%.
  câu 43–48 : độ dài trung bình phương án ≤ 15,5 chữ Hàn (đề thật 8 kỳ: 12,2–14,5, cao nhất ở kỳ 52; đề mình 14,2–17,3; biên 1,0 trên kỳ cao nhất).
Mã thoát: 0 đạt hoặc không áp dụng, 1 có lỗi.
"""
import argparse, csv, json, os, re, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import b5_check_nghe_t1 as N1  # noqa: E402

KHO = os.path.join(ROOT, "vocab", "vocab_final.tsv")
NGUONG_31_33, NGUONG_34_39, NGUONG_GOP = 12.0, 8.0, 10.0
PHUONG_AN_43_48_TB = 15.5      # nâng từ 15,0 (người dùng chốt 2026-12-23): kỳ 52 (14,5) sát mép 15,0 khi tính ngưỡng bỏ-một-kỳ
CO_CAU = {"trợ từ": 1, "danh từ": 1, "phó từ": 1, "tính từ": 1, "động từ": 2}
PHO_TU_PHU = {"처음", "먼저", "아까", "제일", "모두", "함께", "같이", "다시", "아직", "벌써", "가끔", "별로", "아마"}   # kiwi gắn NNG
NUM = "①②③④"
BLANK = re.compile(r"\(\s*\)")
_cache = {}


def kiwi():
    if "kiwi" not in _cache:
        from kiwipiepy import Kiwi
        _cache["kiwi"] = Kiwi()
    return _cache["kiwi"]


def bai_giao_trinh():
    """{từ: số thứ tự bài xuất hiện đầu}, quyển 1 = bài 1–15, quyển 2 = 16–30 ..."""
    if "fl" not in _cache:
        fl = {}
        with open(KHO, encoding="utf-8") as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                m = re.match(r"book(\d+)L(\d+)", r["first_lesson"])
                if m:
                    fl.setdefault(r["word"], (int(m.group(1)) - 1) * 15 + int(m.group(2)))
        _cache["fl"] = fl
    return _cache["fl"]


def lemma(tok):
    return tok.lemma if tok.tag.startswith(("VV", "VA")) else tok.form


def tu_noi_dung(text):
    """[(từ gốc, bài)] của danh từ, động từ, tính từ, phó từ; bài = 99 nếu ngoài kho.
    Chỉ tính các thẻ NNG, MAG, VV, VA (không tính động/tính từ bất quy tắc VV-I, VA-I...): kho `vocab_final.tsv` thiếu nhiều từ
    bất quy tắc rất cơ bản (쉽다 không có mục nào, 덥다 bị gắn NNP) nên tính chúng sẽ cộng "ngoài kho" giả. Ngưỡng ở đầu tệp
    được hiệu chuẩn đúng theo cách đếm này trên 4 kỳ thật."""
    fl = bai_giao_trinh()
    out = []
    for t in kiwi().tokenize(re.sub(r"[㉠㉡㉢㉣()_]", " ", text)):
        if t.tag in ("NNG", "MAG", "VV", "VA"):
            w = lemma(t)
            out.append((w, fl.get(w, 99)))
    return out


def doc_de(p):
    """{n: dict(dap, stem, pa{1..4})} cho câu 31–48."""
    with open(p, encoding="utf-8") as fh:
        t = fh.read()
    if "<!-- BẮT ĐẦU TỰ SINH -->" in t:
        t = t[:t.index("<!-- BẮT ĐẦU TỰ SINH -->")]
    out = {}
    for m in re.finditer(r"^### câu (\d+)\s*\(([^)]*)\)\s*\n(.*?)(?=^##|\Z)", t, re.S | re.M):
        n = int(m.group(1))
        if not 31 <= n <= 48:
            continue
        da = re.search(r"đáp án\s*([①②③④])", m.group(2))
        body = re.sub(r"```.*?```", "", m.group(3), flags=re.S)
        body = re.split(r"\n(?:Nhiễu|Giải thích|Đáp án)\s*:", body)[0]
        i = body.find("①")
        stem = (body[:i] if i >= 0 else body).strip()
        pa = {}
        if i >= 0:
            for k, val in re.findall(r"([①②③④])\s*([^①②③④\n]*(?:\n(?![①②③④\n])[^①②③④\n]*)*)", body[i:]):
                pa[NUM.index(k) + 1] = " ".join(val.split())
        out[n] = dict(dap=NUM.index(da.group(1)) + 1 if da else None, stem=" ".join(stem.split()), pa=pa)
    return out


def loai_tu(stem, ans):
    """(loại, bài) của đáp án đúng, xét trong ngữ cảnh câu. loại: trợ từ, danh từ, phó từ, tính từ, động từ hoặc ''."""
    m = BLANK.search(stem)
    if not m:
        return "", None
    pre, post = stem[:m.start()].rstrip(), stem[m.end():].lstrip()
    s = pre + ans + post
    a, b = len(pre), len(pre) + len(ans)
    toks = [t for t in kiwi().tokenize(s) if t.start >= a and t.start + t.len <= b]
    tags = [t.tag for t in toks]
    fl = bai_giao_trinh()
    if toks and all(x.startswith("J") for x in tags):
        return "trợ từ", None
    if any(x in ("VA", "VA-I", "XSA") for x in tags) and not any(x.startswith("VV") for x in tags):
        loai = "tính từ"
    elif any(x.startswith("VV") or x in ("XSV", "VX") for x in tags):
        loai = "động từ"
    elif "MAG" in tags or "MAJ" in tags or (len(toks) == 1 and toks[0].form in PHO_TU_PHU):
        loai = "phó từ"
    elif tags and all(x.startswith("NN") for x in tags):
        loai = "danh từ"
    else:
        loai = ""
    bai = None
    for t in toks:
        if t.tag in ("NNG", "NNP", "MAG", "MAJ", "XR") or t.tag.startswith(("VV", "VA")):
            w = lemma(t)
            cand = [w] + ([w + "하다"] if t.tag == "XR" else [])
            bai = next((fl[c] for c in cand if c in fl), 99)
            break
    return loai, bai


def ty_le(words):
    """% số từ KHÁC NHAU có trong kho (bài < 99) mà xuất hiện đầu từ quyển 2 trở đi (bài > 15)."""
    kho = {w: b for w, b in words if b < 99}
    return 100.0 * sum(1 for b in kho.values() if b > 15) / len(kho) if kho else 0.0


def liet_ke(words, gioi=6):
    seen, out = set(), []
    for w, b in words:
        if 15 < b < 99 and w not in seen:
            seen.add(w)
            out.append(f"{w}({b})")
    return ", ".join(out[:gioi]) + ("..." if len(out) > gioi else "")


def ghi_chu(de, ds, cau=None):
    """Không chặn: phương án nhiễu câu 31–33 ngoài bảng C (đề thật cũng có; bảng bỏ sót trung bình 4 phương án mỗi kỳ mới)."""
    out = []
    for n in range(31, 34):
        q = de.get(n)
        if not q or (cau and not cau[0] <= n <= cau[-1]):
            continue
        la = [x for i, x in q["pa"].items() if i != q["dap"] and N1.hg(x) not in ds["c"]]
        if la:
            out.append((n, f"phương án nhiễu ngoài bảng C: {' / '.join(la)} (đề thật cũng có nhiễu ngoài bảng; chỉ ghi chú, đáp án đúng vẫn phải thuộc bảng)"))
    return out


def van_ban(q, voi_stem=True):
    stem = BLANK.sub(" ", q["stem"]) if voi_stem else ""
    return stem + " " + " ".join(q["pa"].values())


def kiem(de, ds, cau=None):
    """Trả [(câu đầu, câu cuối, mô tả)]."""
    loi = []
    co = lambda a, b: all(n in de for n in range(a, b + 1))
    trong = lambda a, b: not cau or not (b < cau[0] or a > cau[1])
    # 31–33
    for n in range(31, 34):
        q = de.get(n)
        if not q or not trong(n, n):
            continue
        dap = q["pa"].get(q["dap"], "") if q["dap"] else ""
        if dap and N1.hg(dap) not in ds["c"]:        # chỉ đáp án đúng bị chặn khi ngoài bảng; nhiễu ngoài bảng chỉ GHI CHÚ (ghi_chu)
            loi.append((n, n, f"đáp án đúng '{dap}' phải là phạm trù trong bảng C của topik1-nghe-dap-an.md (nhiễu ngoài bảng chỉ ghi chú)"))
        if dap and N1.hg(dap) in N1.hg(q["stem"]):
            loi.append((n, n, f"đáp án đúng '{dap}' nằm nguyên văn trong đoạn: phải là danh từ khái quát, không phải từ vừa đọc"))
    # 34–39: cơ cấu loại từ và bài giáo trình
    if co(34, 39) and trong(34, 39):
        dem, lop = Counter(), {}
        for n in range(34, 40):
            q = de[n]
            dap = q["pa"].get(q["dap"], "") if q["dap"] else ""
            if not dap:
                continue
            loai, bai = loai_tu(q["stem"], dap)
            if not BLANK.search(q["stem"]):
                loi.append((n, n, "câu 34–39 phải có đúng một chỗ trống ( )"))
                continue
            lop[n] = loai
            dem[loai] += 1
            if bai is not None and 15 < bai < 99:      # ngoài kho (99) do B1/B3 báo; kho thiếu cả từ rất cơ bản như 쉽다
                loi.append((n, n, f"đáp án đúng '{dap}' không thuộc bài 1–15 giáo trình quyển 1 (bài {bai}): dùng từ quyển 1"))
        if len(lop) == 6 and dem != Counter(CO_CAU):
            mo_ta = ", ".join(f"{k} {v}" for k, v in sorted(dem.items(), key=lambda kv: -kv[1]))
            loi.append((34, 39, "cơ cấu loại chỗ trống 34–39 phải là 1 trợ từ, 1 danh từ, 1 phó từ, 1 tính từ, 2 động từ (đề thật cả 8 kỳ); đang: " + mo_ta))
    # từ vựng quyển 2 trở đi
    nhom = (((31, 33), NGUONG_31_33), ((34, 39), NGUONG_34_39))
    for (a, b), nguong in nhom:
        if co(a, b) and trong(a, b):
            w = sum((tu_noi_dung(van_ban(de[n], n < 40)) for n in range(a, b + 1)), [])
            r = ty_le(w)
            if r > nguong:
                loi.append((a, b, f"{r:.0f}% số từ khác nhau từ quyển 2 trở đi, tối đa {nguong:.0f}%: {liet_ke(w)}"))
    if co(31, 48) and trong(31, 48):
        w = sum((tu_noi_dung(van_ban(de[n], n < 40 or n > 42)) for n in range(31, 49)), [])
        r = ty_le(w)
        if r > NGUONG_GOP:
            loi.append((31, 48, f"gộp câu 31–48: {r:.1f}% số từ khác nhau từ quyển 2 trở đi, tối đa {NGUONG_GOP:.0f}% (đề thật 5–8%): {liet_ke(w, 8)}"))
    # độ dài phương án 43–48
    if co(43, 48) and trong(43, 48):
        tb = sum(sum(len(N1.hg(x)) for x in de[n]["pa"].values()) / max(len(de[n]["pa"]), 1) for n in range(43, 49)) / 6
        if tb > PHUONG_AN_43_48_TB:
            loi.append((43, 48, f"phương án câu 43–48 dài trung bình {tb:.1f} chữ Hàn, tối đa {PHUONG_AN_43_48_TB} (đề thật 12,2–14,5): rút gọn phương án"))
    return loi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--cau", default=None, help="khoảng câu, ví dụ 31-39")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--luon", action="store_true", help="kiểm cả đề trước PBT-T1-0088 (chỉ để thử)")
    a = ap.parse_args()
    if not (N1.ap_dung(a.ma_de) or (a.luon and "-T1-" in a.ma_de)):
        print("[]" if a.json else f"{a.ma_de}: không áp dụng (khuôn Đọc T1 mới áp từ PBT-T1-{N1.TU_SO:04d}).")
        return 0
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    cau = None
    if a.cau:
        b = [int(x) for x in a.cau.split("-")]
        cau = (b[0], b[-1])
    de, ds = doc_de(os.path.join(root, a.ma_de, "de-nhap.md")), N1.doc_danh_sach()
    loi, notes = kiem(de, ds, cau), ghi_chu(de, ds, cau)
    sua = "Sửa theo khuôn đề thật ở design-guide/pbt/topik1-doc.md và bảng C của topik1-nghe-dap-an.md."
    if a.json:
        print(json.dumps([dict(ma_muc="D11", cau=x, muc="CHẶN", mo_ta=(f"câu {x}–{y}: " if x != y else "") + s, sua=sua) for x, y, s in loi]
                         + [dict(ma_muc="D11", cau=n, muc="GHI CHÚ", mo_ta=s, sua=sua) for n, s in notes], ensure_ascii=False))
    else:
        for x, y, s in loi:
            print(f"CHẶN câu {x}" + (f"–{y}" if x != y else "") + f": {s}")
        for n, s in notes:
            print(f"GHI CHÚ câu {n}: {s}")
        print(f"{a.ma_de}: {len(loi)} lỗi khuôn Đọc T1 (D11), {len(notes)} ghi chú." if loi else f"{a.ma_de}: khuôn Đọc T1 đạt ({len(notes)} ghi chú).")
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())
