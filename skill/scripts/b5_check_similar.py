#!/usr/bin/env python3
"""Bước 5, kiểm "câu cùng ý" giữa đề đang soạn và các đề đã có trong sổ đề.

Quy tắc (design-guide/pbt/chung.md mục 5, quy tắc 7): tỉ lệ câu cùng ý với một câu của đề khác
(cùng tình huống, cùng thông tin, cùng đáp án đúng, dù diễn đạt khác) không quá 20% so với
BẤT KỲ đề nào trong sổ đề.

Script chỉ LỌC các cặp nghi ngờ bằng độ giống ký tự Hàn (bigram); việc kết luận "cùng ý"
là của người đọc (mô hình) trên các cặp được in ra.

Dùng:
  python3 -I skill/scripts/b5_check_similar.py <mã đề> [--nguong 0.45] [--so-de ../exams/pbt]
Đọc exams/pbt/<mã>/de-nhap.md và khung.tsv; so với mọi thư mục đề khác có de-nhap.md
(trừ TOPIK_De_thi và _text). Ghi báo cáo ra exams/pbt/<mã>/bao-cao-cung-y.md.
"""
import argparse, csv, glob, os, re, sys

CAU = re.compile(r"^###\s+câu\s+(\d+)\s*\(([^)]*)\)", re.M)
DAP_AN = re.compile(r"đáp án\s*([①②③④])")
OPT = re.compile(r"([①②③④❶❷❸❹])\s*(.*?)(?=\s*[①②③④❶❷❸❹]|\s*$)", re.S)
MAP = {"❶": "①", "❷": "②", "❸": "③", "❹": "④"}


def hangul(s):
    return re.sub(r"[^가-힣0-9]", "", s)


def bigrams(s):
    s = hangul(s)
    if len(s) < 2:
        return {s} if s else set()
    return {s[i:i + 2] for i in range(len(s) - 1)}


def jac(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def parse_exam(dirpath):
    """Trả {so_cau: {'noi_dung': str, 'dap_an': str, 'goc': str}}."""
    out = {}
    for f in sorted(glob.glob(os.path.join(dirpath, "de-nhap.md"))):
        t = open(f, encoding="utf-8").read()
        ms = list(CAU.finditer(t))
        for i, m in enumerate(ms):
            end = ms[i + 1].start() if i + 1 < len(ms) else len(t)
            body = t[m.end():end]
            body = re.split(r"^(?:---|## )", body, maxsplit=1, flags=re.M)[0]
            da = DAP_AN.search(m.group(2))
            if not da:
                continue
            body = re.sub(r"^Nhiễu:.*$", "", body, flags=re.M)
            body = re.sub(r"\[VOICE[^\]]*\]|```|\[HÌNH[^\]]*\]", " ", body)
            # tách dòng phương án (chứa ①②③④)
            lines = body.splitlines()
            opt_lines = [l for l in lines if "①" in l and "②" in l]
            content = "\n".join(l for l in lines if l not in opt_lines)
            opts = {}
            for l in opt_lines:
                for mo in OPT.finditer(l):
                    opts[MAP.get(mo.group(1), mo.group(1))] = mo.group(2).strip()
            n = int(m.group(1))
            out[n] = {"noi_dung": content.strip(), "dap_an": opts.get(da.group(1), ""),
                      "goc": os.path.basename(f)}
    return out


def nhom_map(dirpath):
    p = os.path.join(dirpath, "khung.tsv")
    if not os.path.exists(p):
        return {}
    with open(p, encoding="utf-8") as fh:
        return {int(r["so_cau"]): r["nhom_dang"] for r in csv.DictReader(fh, delimiter="\t")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--nguong", type=float, default=0.45)
    ap.add_argument("--so-de", default=None, help="thư mục chứa các đề (mặc định exams/pbt)")
    a = ap.parse_args()
    root = a.so_de or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "exams", "pbt")
    root = os.path.normpath(root)
    cur_dir = os.path.join(root, a.ma_de)
    cur = parse_exam(cur_dir)
    if not cur:
        sys.exit(f"Không đọc được câu nào ở {cur_dir}/de-nhap.md")
    cur_nhom = nhom_map(cur_dir)
    loai = a.ma_de.split("-")[1] if "-" in a.ma_de else ""
    others = [d for d in sorted(glob.glob(os.path.join(root, "*")))
              if os.path.isdir(d) and os.path.basename(d) not in (a.ma_de, "TOPIK_De_thi", "_text")
              and glob.glob(os.path.join(d, "de-nhap.md"))
              and (not loai or f"-{loai}-" in os.path.basename(d))]
    rep = [f"# Báo cáo câu cùng ý: {a.ma_de}", "",
           f"Ngưỡng lọc: {a.nguong}. Số câu đề này: {len(cur)}. Số đề trong sổ để so: {len(others)}.", ""]
    if not others:
        rep.append("Sổ đề chưa có đề nào khác cùng loại: không có gì để so (đạt mặc nhiên).")
    for d in others:
        old = parse_exam(d)
        old_nhom = nhom_map(d)
        limit = int(0.2 * len(cur))  # số câu cùng ý tối đa (không quá 20%)
        flagged = []
        for n, q in cur.items():
            bq, ba = bigrams(q["noi_dung"]), bigrams(q["dap_an"])
            best = None
            for m, o in old.items():
                if cur_nhom and old_nhom and cur_nhom.get(n) != old_nhom.get(m):
                    continue  # chỉ so cùng nhóm dạng
                sc_c = jac(bq, bigrams(o["noi_dung"]))
                sc_a = jac(ba, bigrams(o["dap_an"]))
                # Đáp án trùng được tính khi: nội dung có ít nhiều chung (>= 0.15), hoặc đáp án đủ dài/cụ thể
                # (>= 6 chữ Hàn) mà trùng gần hết (>= 0.8); đáp án ngắn kiểu một từ thì chỉ trùng thôi chưa đủ.
                ans_ok = sc_c >= 0.15 or (sc_a >= 0.8 and len(hangul(o["dap_an"])) >= 6)
                sc = max(sc_c, 0.5 * sc_c + 0.5 * sc_a if ans_ok else 0.0)
                if sc >= a.nguong and (best is None or sc > best[0]):
                    best = (sc, m, o, sc_c, sc_a)
            if best:
                flagged.append((n, q, best))
        rep += [f"## So với {os.path.basename(d)}", "",
                f"Cặp nghi ngờ: {len(flagged)}. Giới hạn cùng ý: tối đa {limit} câu (20% của {len(cur)}).", ""]
        for n, q, (sc, m, o, sc_c, sc_a) in flagged:
            rep += [f"### câu {n} ↔ câu {m} (điểm {sc:.2f}; nội dung {sc_c:.2f}, đáp án {sc_a:.2f})", "",
                    f"- Đề này: {' '.join(q['noi_dung'].split())} → **{q['dap_an']}**",
                    f"- Đề cũ: {' '.join(o['noi_dung'].split())} → **{o['dap_an']}**", ""]
        rep += ["Việc cần làm: đọc từng cặp, đánh dấu cặp CÙNG Ý (cùng tình huống, cùng thông tin, cùng đáp án đúng). "
                f"Nếu số cặp cùng ý > {limit} thì viết lại các câu cùng ý của đề này (chỉ câu đó).", ""]
    out = os.path.join(cur_dir, "bao-cao-cung-y.md")
    open(out, "w", encoding="utf-8").write("\n".join(rep))
    print(f"Đã ghi {out}")
    print("\n".join(rep[:6]))


if __name__ == "__main__":
    main()
