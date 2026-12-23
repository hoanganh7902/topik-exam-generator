#!/usr/bin/env python3
"""Kiểm dữ liệu đề thật TOPIK I chép tay từ ảnh PDF (các kỳ ngoài mẫu hiệu chuẩn), trước khi dùng cho b5_kiem_chung_de_that.py.

  python3 skill/scripts/b5_nap_ngoai_mau.py kiem <Ky_64|Ky_83|Ky_91|Ky_96|all> [--goc <thư mục TOPIK_I>]
  python3 skill/scripts/b5_nap_ngoai_mau.py mau            # in khuôn JSON

Dữ liệu: exams/pbt/_text/TOPIK_I/_ngoai_mau/<Ky>.json (thư mục _text nằm trong .gitignore: đề thật không lên git). Khuôn:
  {"ky": "Ky_91",
   "dap_an": {"nghe": [30 số 1–4], "doc": [40 số 1–4]},            # đáp án đúng câu 1–30 và 31–70
   "diem":   {"nghe": [30 số],     "doc": [40 số]},                # cột 배점 của bảng đáp án
   "nghe": {"1": {"luot": [["남자", "..."], ["여자", "____"]], "pa": ["...", "...", "...", "..."]},   # câu 1–14 và 22–24
            "29": {"luot": [["여자", "..."], ["남자", "..."]]}},                                          # câu 29: chỉ lời thoại
   "doc":  {"31": {"stem": "...", "pa": ["...", "...", "...", "..."]},                                    # câu 31–48; chỗ trống viết "( )"
            "40": {"stem": "", "pa": [...]}}}                                                              # câu 40–42 là hình: stem rỗng

Vì sao phải kiểm kỹ: dữ liệu chép bằng mắt nên có thể sai. Các tổng kiểm dùng được vì đề thật có cấu trúc cố định:
  - điểm từng câu bằng điểm của 4 kỳ hiệu chuẩn (khung đánh giá cố định); tổng Nghe 100, tổng Đọc 100;
  - mỗi đáp án ①–④ xuất hiện 6–9 lần ở Nghe (30 câu) và 8–12 lần ở Đọc (40 câu);
  - phương án không được chứa ký hiệu ①②③④; câu 34–39 có đúng một chỗ trống; đủ câu, đủ 4 phương án;
  - đối chiếu OCR (chỉ thông tin): phương án nào có chữ Hàn liền khớp nguyên văn với văn bản OCR của kỳ thì được xác nhận hai nguồn.
Mã thoát 1 nếu có lỗi cấu trúc hoặc tổng kiểm.

PHẦN BỔ SUNG (2026-12-23): <Ky>-bosung.json, câu Nghe 15–30 và Đọc 49–70 (dùng cho D12 độ dài đoạn Đọc 49–70 và luật chỗ trống ㉠):
  python3 skill/scripts/b5_nap_ngoai_mau.py mau-bosung        # in khuôn
  python3 skill/scripts/b5_nap_ngoai_mau.py kiem <Ky>         # kiểm cả hai tệp khi có tệp bổ sung
Đáp án đúng và điểm của câu 15–30 và 49–70 đã có trong tệp chính (dap_an, diem), không chép lại.
"""
import argparse, collections, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
GOC = os.path.join(ROOT, "exams", "pbt", "_text", "TOPIK_I")
DIEM = os.path.join(ROOT, "standard", "pbt", "_work", "topik_i_points.tsv")        # điểm từng câu của các kỳ hiệu chuẩn (đủ 70 câu)
NGHE_CO = list(range(1, 15)) + [22, 23, 24, 29]
KY = ["Ky_64", "Ky_83", "Ky_91", "Ky_96"]
MAU = {"ky": "Ky_XX", "dap_an": {"nghe": [0] * 30, "doc": [0] * 40}, "diem": {"nghe": [0] * 30, "doc": [0] * 40},
       "nghe": {"1": {"luot": [["남자", "..."], ["여자", "____"]], "pa": ["", "", "", ""]}, "29": {"luot": [["여자", "..."]]}},
       "doc": {"31": {"stem": "...", "pa": ["", "", "", ""]}, "40": {"stem": "", "pa": ["", "", "", ""]}}}


MAU_BOSUNG = {
    "ky": "Ky_XX",
    "nghe": {"15": {"luot": [["남자", "..."], ["여자", "..."]], "pa": []},            # 15–16 chọn tranh: không có chữ ở phương án
             "17": {"luot": [["남자", "..."]], "pa": ["", "", "", ""]},                 # 17–21 (hội thoại, 4 phương án)
             "25": {"luot": [["여자", "..."]], "pa": ["", "", "", ""]},                 # 25: thông báo (một người nói), bỏ [딩동댕]
             "26": {"pa": ["", "", "", ""]},                                           # 26, 28, 30: chỉ phương án
             "27": {"luot": [["남자", "..."]], "pa": ["", "", "", ""]},
             "29": {"pa": ["", "", "", ""]}},                                          # 29: chỉ phương án (lời thoại đã có ở tệp chính)
    "doc": {"49": {"doan": "đoạn văn dùng chung của nhóm 49–50, giữ nguyên ㉠", "stem": "㉠에 들어갈 말로 가장 알맞은 것을 고르십시오.", "pa": ["", "", "", ""]},
            "50": {"stem": "윗글의 내용과 같은 것을 고르십시오.", "pa": ["", "", "", ""]}}}
NHOM_DOC = [(49, 50), (51, 52), (53, 54), (55, 56), (57, 58), (59, 60), (61, 62), (63, 64), (65, 66), (67, 68), (69, 70)]
NGHE_BS = [15, 16, 17, 18, 19, 20, 21, 25, 26, 27, 28, 29, 30]


def hg(s):
    return re.sub(r"[^가-힣]", "", s or "")


def duong_dan(goc, ky):
    return os.path.join(goc, "_ngoai_mau", ky + ".json")


def duong_dan_bs(goc, ky):
    return os.path.join(goc, "_ngoai_mau", ky + "-bosung.json")


def doc_bosung(goc, ky):
    p = duong_dan_bs(goc, ky)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def kiem_bosung(goc, ky):
    """Kiểm tệp bổ sung (Nghe 15–30 không gồm 22–24, Đọc 49–70). Trả (lỗi, thông tin)."""
    loi, tin = [], []
    p = duong_dan_bs(goc, ky)
    if not os.path.exists(p):
        return [f"thiếu tệp {p}"], tin
    try:
        d = doc_bosung(goc, ky)
    except ValueError as e:
        return [f"JSON hỏng: {e}"], tin
    nghe, docs = d.get("nghe", {}), d.get("doc", {})
    thieu = [n for n in NGHE_BS if str(n) not in nghe]
    if thieu:
        loi.append(f"thiếu câu nghe {thieu}")
    for k, q in nghe.items():
        n = int(k)
        pa = q.get("pa", [])
        if n in (15, 16):
            if pa:
                tin.append(f"nghe câu {n}: là tranh, pa nên để []")
        elif len(pa) != 4 or any(not str(x).strip() for x in pa):
            loi.append(f"nghe câu {n}: cần đúng 4 phương án không rỗng")
        if n in (15, 16, 17, 18, 19, 20, 21, 25, 27):
            lt = q.get("luot", [])
            if not lt or any(len(x) != 2 or x[0] not in ("남자", "여자") or not str(x[1]).strip() for x in lt):
                loi.append(f"nghe câu {n}: thiếu lời thoại hoặc sai dạng [[남자|여자, văn bản], ...]")
            elif n in (17, 18, 19, 20, 21, 27) and len(lt) < 3:
                loi.append(f"nghe câu {n}: hội thoại chỉ có {len(lt)} lượt (đề thật 3 lượt trở lên)")
    thieu = [n for n in range(49, 71) if str(n) not in docs]
    if thieu:
        loi.append(f"thiếu câu đọc {thieu}")
    dau_nhom = {a for a, b in NHOM_DOC if a not in (57,)}
    for k, q in docs.items():
        n = int(k)
        if len(q.get("pa", [])) != 4 or any(not str(x).strip() for x in q["pa"]):
            loi.append(f"đọc câu {n}: cần đúng 4 phương án không rỗng")
        if not q.get("stem", "").strip():
            loi.append(f"đọc câu {n}: thiếu stem")
        if n in dau_nhom and not q.get("doan", "").strip():
            loi.append(f"đọc câu {n}: câu đầu nhóm phải có 'doan' (đoạn văn hoặc văn bản dùng chung)")
        if n in (49, 51, 53, 55, 61, 65, 67, 69) and "㉠" not in q.get("doan", ""):
            loi.append(f"đọc câu {n}: 'doan' phải có chỗ trống ㉠")
        if n == 59 and not all(c in q.get("doan", "") for c in "㉠㉡㉢㉣"):
            loi.append("đọc câu 59: 'doan' phải có đủ ㉠㉡㉢㉣")
        if n in (57, 58) and not all(c in q.get("stem", "") for c in ("(가)", "(나)", "(다)", "(라)")):
            loi.append(f"đọc câu {n}: stem phải có đủ (가)(나)(다)(라)")
        for x in list(q.get("pa", [])) + [q.get("doan", ""), q.get("stem", "")]:
            if re.search(r"[①②③④❶❷❸❹]", str(x)):
                loi.append(f"đọc câu {n}: còn ký hiệu ①②③④: {str(x)[:30]}")
    for k, q in nghe.items():
        for x in list(q.get("pa", [])) + [t for _, t in q.get("luot", [])]:
            if re.search(r"[①②③④❶❷❸❹]", str(x)):
                loi.append(f"nghe câu {k}: còn ký hiệu ①②③④: {str(x)[:30]}")
    ocr = ""
    for f in glob.glob(os.path.join(goc, ky, "*.txt")):
        if "link_da_gui" not in f:
            with open(f, encoding="utf-8") as fh:
                ocr += hg(fh.read())
    pa = [x for dd in (nghe, docs) for q in dd.values() for x in q.get("pa", []) if len(hg(x)) >= 3]
    tin.append(f"bổ sung: đối chiếu OCR {sum(1 for x in pa if hg(x) in ocr)}/{len(pa)} phương án (≥ 3 âm tiết) khớp nguyên văn")
    return loi, tin


def doc_json(goc, ky):
    with open(duong_dan(goc, ky), encoding="utf-8") as fh:
        return json.load(fh)


def diem_chuan():
    """{(phần, số câu 1..70): điểm} lấy theo đa số các kỳ hiệu chuẩn trong topik_i_points.tsv (điểm theo khung cố định)."""
    c = collections.defaultdict(collections.Counter)
    with open(DIEM, encoding="utf-8") as fh:
        next(fh)
        for l in fh:
            f = l.rstrip("\n").split("\t")
            if len(f) >= 5 and f[4].isdigit():
                c[("nghe" if int(f[2]) <= 30 else "doc", int(f[2]))][int(f[4])] += 1
    return {k: v.most_common(1)[0][0] for k, v in c.items()}


def kiem(goc, ky):
    loi, tin = [], []
    p = duong_dan(goc, ky)
    if not os.path.exists(p):
        return [f"thiếu tệp {p}"], tin
    try:
        d = doc_json(goc, ky)
    except ValueError as e:
        return [f"JSON hỏng: {e}"], tin
    for part, n in (("nghe", 30), ("doc", 40)):
        da = d.get("dap_an", {}).get(part)
        di = d.get("diem", {}).get(part)
        if not isinstance(da, list) or len(da) != n or any(x not in (1, 2, 3, 4) for x in da):
            loi.append(f"dap_an.{part} phải là {n} số 1–4"); continue
        if not isinstance(di, list) or len(di) != n:
            loi.append(f"diem.{part} phải là {n} số"); continue
        if sum(di) != 100:
            loi.append(f"tổng điểm {part} = {sum(di)}, phải là 100")
        ref = diem_chuan()
        off = 0 if part == "nghe" else 30
        sai = [(off + i + 1, di[i], ref.get((part, off + i + 1))) for i in range(n) if di[i] != ref.get((part, off + i + 1))]
        if sai:
            loi.append(f"điểm {part} lệch khung ở câu (số câu, chép, khung): {sai}")
        cnt = collections.Counter(da)
        lo, hi = (6, 9) if part == "nghe" else (8, 12)
        bat = {k: cnt.get(k, 0) for k in (1, 2, 3, 4) if not lo <= cnt.get(k, 0) <= hi}
        if bat:
            loi.append(f"phân bố đáp án {part} {dict(sorted(cnt.items()))} có đáp án ngoài {lo}–{hi} lần: {bat}")
        tin.append(f"đáp án {part}: " + " ".join(f"①②③④"[k - 1] + f"×{cnt.get(k, 0)}" for k in (1, 2, 3, 4)))
    nghe, docs = d.get("nghe", {}), d.get("doc", {})
    thieu = [n for n in NGHE_CO if str(n) not in nghe]
    if thieu:
        loi.append(f"thiếu câu nghe {thieu}")
    thieu = [n for n in range(31, 49) if str(n) not in docs]
    if thieu:
        loi.append(f"thiếu câu đọc {thieu}")
    for k, q in nghe.items():
        n = int(k)
        if not q.get("luot") or any(len(x) != 2 or x[0] not in ("남자", "여자") for x in q["luot"]):
            loi.append(f"nghe câu {n}: lượt thoại phải là [[남자|여자, văn bản], ...]")
        if n != 29 and (len(q.get("pa", [])) != 4 or any(not str(x).strip() for x in q["pa"])):
            loi.append(f"nghe câu {n}: cần đúng 4 phương án không rỗng")
        if n == 29 and len(q.get("luot", [])) < 4:
            loi.append("nghe câu 29: hội thoại dài, cần từ 4 lượt thoại")
        if n in (22, 23, 24) and len(q.get("luot", [])) != 4:
            tin.append(f"nghe câu {n}: {len(q.get('luot', []))} lượt (đề thật thường 4)")
    for k, q in docs.items():
        n = int(k)
        if len(q.get("pa", [])) != 4 or any(not str(x).strip() for x in q["pa"]):
            loi.append(f"đọc câu {n}: cần đúng 4 phương án không rỗng")
        if 40 <= n <= 42:
            if q.get("stem"):
                tin.append(f"đọc câu {n}: là hình, stem nên để rỗng")
        else:
            if not q.get("stem", "").strip():
                loi.append(f"đọc câu {n}: thiếu stem")
            if 34 <= n <= 39 and len(re.findall(r"\(\s*\)", q.get("stem", ""))) != 1:
                loi.append(f"đọc câu {n}: phải có đúng một chỗ trống ( )")
    for part, dd in (("nghe", nghe), ("doc", docs)):
        for k, q in dd.items():
            for x in list(q.get("pa", [])) + [t for _, t in q.get("luot", [])] + [q.get("stem", "")]:
                if re.search(r"[①②③④❶❷❸❹]", str(x)):
                    loi.append(f"{part} câu {k}: còn ký hiệu ①②③④ trong văn bản: {str(x)[:30]}")
    # đối chiếu OCR (thông tin)
    ocr = ""
    for f in glob.glob(os.path.join(goc, ky, "*.txt")):
        if "link_da_gui" not in f:
            with open(f, encoding="utf-8") as fh:
                ocr += hg(fh.read())
    pa = [(part, k, x) for part, dd in (("nghe", nghe), ("doc", docs)) for k, q in dd.items() for x in q.get("pa", []) if len(hg(x)) >= 3]
    kh = sum(1 for _, _, x in pa if hg(x) in ocr)
    tin.append(f"đối chiếu OCR: {kh}/{len(pa)} phương án (≥ 3 âm tiết) khớp nguyên văn với văn bản OCR (OCR hỏng nên không khớp hết là bình thường)")
    return loi, tin


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lenh", choices=["kiem", "mau", "mau-bosung"])
    ap.add_argument("ky", nargs="?", default="all")
    ap.add_argument("--goc", default=GOC)
    a = ap.parse_args()
    if a.lenh == "mau":
        print(json.dumps(MAU, ensure_ascii=False, indent=1))
        return 0
    if a.lenh == "mau-bosung":
        print(json.dumps(MAU_BOSUNG, ensure_ascii=False, indent=1))
        return 0
    kys = KY if a.ky == "all" else [a.ky]
    tong = 0
    for ky in kys:
        loi, tin = kiem(a.goc, ky)
        if os.path.exists(duong_dan_bs(a.goc, ky)):
            l2, t2 = kiem_bosung(a.goc, ky)
            loi, tin = loi + [f"[bổ sung] {x}" for x in l2], tin + t2
        print(f"== {ky}: " + ("ĐẠT" if not loi else f"{len(loi)} LỖI"))
        for x in loi:
            print("  LỖI:", x)
        for x in tin:
            print("  -", x)
        tong += len(loi)
    return 1 if tong else 0


if __name__ == "__main__":
    sys.exit(main())
