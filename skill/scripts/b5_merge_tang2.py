#!/usr/bin/env python3
"""Tầng 2 (mô hình): gộp kết quả người ĐỌC và người GIẢI ĐỘC LẬP thành vong1/tang2.json.

  python3 skill/scripts/b5_merge_tang2.py <mã đề> --doc doc.json --giai giai.json [--giai2 giai2.json] [--so-de <thư mục exams/pbt>]

doc.json (người đọc, vai skill/evals/vai/03-doc-noi-dung.md): cùng lược đồ tầng 3
  {"da_kiem": [số câu], "loi": [{"ma_muc","cau","muc":"CHẶN|CẢNH BÁO|GHI CHÚ","mo_ta","sua"}],
   "quyet_dinh": [{"ma_muc","cau","quyet_dinh":"chấp nhận|đã sửa","ly_do"}]}
giai.json / giai2.json (người giải mù, vai skill/evals/vai/02-giai-mu.md; giai2 là người giải thứ hai, độc lập, chỉ cho các câu lệch):
  {"giai": [{"cau": 12, "chon": 3, "chac_chan": "cao|vừa|thấp", "co_dap_an_thu_hai": false, "mo_ho": false, "ghi_chu": "..."}]}

Quy tắc (evals-vong1.md mục A.1):
  - Đáp án giải KHỚP đáp án khai báo (cột dap_an_dung của khung.tsv): đạt. Nếu chac_chan = thấp, hoặc co_dap_an_thu_hai, hoặc mo_ho
    thì lỗi A3 mức CẢNH BÁO.
  - LỆCH: cần người giải thứ hai. Chưa có --giai2 cho câu đó thì ghi vong1/can-giai-lai.json, KHÔNG ghi tang2.json, thoát mã 3.
    Có giai2: giai2 khớp khai báo -> A3 CẢNH BÁO (đề có thể mơ hồ, người đọc xem lại); giai2 cũng lệch -> A3 CHẶN.
  - da_kiem = các câu có trong cả doc.json và giai.json (câu chỉ một bên kiểm thì chưa tính là đã kiểm tầng 2).
Sau đó chạy: python3 skill/scripts/b5_run_evals.py <mã đề> --chi-tong-hop
"""
import argparse, csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
CIRC = {"①": 1, "②": 2, "③": 3, "④": 4, "❶": 1, "❷": 2, "❸": 3, "❹": 4}


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def load(p):
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def num(x):
    if isinstance(x, int):
        return x
    s = str(x).strip()
    if s in CIRC:
        return CIRC[s]
    return int(s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--doc", required=True)
    ap.add_argument("--giai", required=True)
    ap.add_argument("--giai2", default=None)
    ap.add_argument("--so-de", default=None)
    a = ap.parse_args()
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    vd = os.path.join(d, "vong1")
    os.makedirs(vd, exist_ok=True)

    with open(os.path.join(d, "khung.tsv"), encoding="utf-8") as fh:
        khung = {int(r["so_cau"]): (num(r["dap_an_dung"]) if r["dap_an_dung"].strip() else None) for r in csv.DictReader(fh, delimiter="\t")}   # TOPIK II Viết: không có đáp án trắc nghiệm
    D = load(a.doc)
    G = {int(x["cau"]): x for x in load(a.giai).get("giai", [])}
    G2 = {int(x["cau"]): x for x in (load(a.giai2).get("giai", []) if a.giai2 else [])}

    # mục "mềm" (văn phong, nhãn mức khó/nhiễu, logic nhẹ) của người đọc nội dung chỉ ghi nhận, không chặn
    from b5_merge_native_review import SOFT
    loi = []
    for x in D.get("loi", []):
        if x.get("ma_muc") in SOFT and x.get("muc") == "CẢNH BÁO":
            x = dict(x, muc="GHI CHÚ", mo_ta="[mềm] " + x.get("mo_ta", ""))
        loi.append(x)
    can_lai = []
    for n in sorted(G):
        g = G[n]
        if n not in khung:
            print(f"Câu {n} không có trong khung.tsv"); sys.exit(1)
        if khung[n] is None:
            continue        # câu Viết: không giải mù (bản mù không có)
        chon, dung = num(g["chon"]), khung[n]
        if chon == dung:
            nghi = []
            if str(g.get("chac_chan", "cao")) == "thấp":
                nghi.append("người giải chắc chắn thấp")
            if g.get("co_dap_an_thu_hai"):
                nghi.append("người giải thấy có phương án thứ hai cũng đúng được")
            if g.get("mo_ho"):
                nghi.append("người giải thấy câu mơ hồ")
            if nghi:
                loi.append({"ma_muc": "A3", "cau": n, "muc": "CẢNH BÁO",
                            "mo_ta": "giải độc lập khớp đáp án nhưng " + "; ".join(nghi) + f". {g.get('ghi_chu', '')}".rstrip(),
                            "sua": "làm phương án sai rõ hơn hoặc bổ sung căn cứ cho đáp án đúng"})
            continue
        # lệch
        if n not in G2:
            can_lai.append({"cau": n, "khai_bao": dung, "giai1": chon, "ghi_chu1": g.get("ghi_chu", "")})
            continue
        c2 = num(G2[n]["chon"])
        if c2 == dung:
            loi.append({"ma_muc": "A3", "cau": n, "muc": "CẢNH BÁO",
                        "mo_ta": f"giải lần 1 chọn {chon}, lần 2 chọn {c2} (khớp khai báo {dung}): đề có thể mơ hồ. {g.get('ghi_chu', '')}".rstrip(),
                        "sua": "xem lại phương án mà giải lần 1 chọn: có bảo vệ được không; nếu có thì làm rõ đáp án"})
        else:
            loi.append({"ma_muc": "A3", "cau": n, "muc": "CHẶN",
                        "mo_ta": f"hai người giải độc lập đều không chọn đáp án khai báo {dung} (lần 1: {chon}; lần 2: {c2}). {g.get('ghi_chu', '')}".rstrip(),
                        "sua": "đáp án khai báo có thể sai hoặc câu không giải được từ nội dung: xem lại căn cứ và các phương án"})

    if can_lai:
        p = os.path.join(vd, "can-giai-lai.json")
        json.dump(can_lai, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"{len(can_lai)} câu lệch đáp án khai báo, cần người giải thứ hai (--giai2) trước khi kết luận: {p}")
        print("Câu:", ",".join(str(x["cau"]) for x in can_lai))
        sys.exit(3)

    da_kiem = sorted(set(D.get("da_kiem", [])) & set(G))
    out = {"da_kiem": da_kiem, "loi": loi, "quyet_dinh": D.get("quyet_dinh", [])}
    json.dump(out, open(os.path.join(vd, "tang2.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    chan = sum(1 for x in loi if x.get("muc") == "CHẶN")
    canh = sum(1 for x in loi if x.get("muc") == "CẢNH BÁO")
    chi_mot = sorted(set(D.get("da_kiem", [])) ^ set(G))
    print(f"Đã ghi vong1/tang2.json: {len(da_kiem)} câu đã kiểm, {chan} CHẶN, {canh} CẢNH BÁO.")
    if chi_mot:
        print("Câu chỉ một bên kiểm (chưa tính là đã kiểm tầng 2):", ",".join(map(str, chi_mot)))
    sys.exit(0)


if __name__ == "__main__":
    main()
