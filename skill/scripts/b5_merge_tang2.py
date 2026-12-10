#!/usr/bin/env python3
"""Tầng 2 (mô hình): gộp kết quả người ĐỌC và người GIẢI ĐỘC LẬP thành vong1/tang2.json.

  python3 skill/scripts/b5_merge_tang2.py <mã đề> --doc doc.json --giai giai.json [--so-de <thư mục exams/pbt>]

doc.json (người đọc, vai skill/evals/vai/03-doc-noi-dung.md): cùng lược đồ tầng 3
  {"da_kiem": [số câu], "loi": [{"ma_muc","cau","muc":"CHẶN|CẢNH BÁO|GHI CHÚ","mo_ta","sua"}],
   "quyet_dinh": [{"ma_muc","cau","quyet_dinh":"chấp nhận|đã sửa","ly_do"}]}
giai.json (người giải mù, vai skill/evals/vai/02-giai-mu.md):
  {"giai": [{"cau": 12, "chon": 3, "chac_chan": "cao|vừa|thấp", "co_dap_an_thu_hai": false, "mo_ho": false, "ghi_chu": "..."}]}

Quy tắc (evals-vong1.md mục A.1):
  - Đáp án giải KHỚP đáp án khai báo (cột dap_an_dung của khung.tsv): đạt. Nếu chac_chan = thấp, hoặc co_dap_an_thu_hai, hoặc mo_ho
    thì lỗi A3 mức CẢNH BÁO.
  - LỆCH (chọn khác đáp án khai báo): A3 CHẶN ngay, câu vào phiếu sửa; sau khi sửa, câu được giải mù lại ở lượt sau (câu đã đổi
    nên người giải mới vẫn độc lập). Không còn người giải thứ hai (bỏ 2026-12-07); không còn mã thoát 3.
  - Trắc nghiệm: da_kiem là giao doc.json và giai.json. Viết TOPIK II (51–54) không có trong bản mù:
    chỉ tính đã kiểm tầng 2 khi người đọc có ghi nhận câu đó; lỗi của người đọc vẫn giữ nguyên.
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
    ap.add_argument("--giai2", default=None, help="đã bỏ (2026-12-07): bị bỏ qua")
    ap.add_argument("--so-de", default=None)
    a = ap.parse_args()
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    vd = os.path.join(d, "vong1")
    os.makedirs(vd, exist_ok=True)

    with open(os.path.join(d, "khung.tsv"), encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
        khung = {int(r["so_cau"]): (num(r["dap_an_dung"]) if r["dap_an_dung"].strip() else None) for r in rows}
        # Bản mù cố ý bỏ phần Viết. Không coi một câu trắc nghiệm bị thiếu đáp án là câu Viết.
        cau_viet = {int(r["so_cau"]) for r in rows
                    if r.get("ky_nang") == "Viết" and 51 <= int(r["so_cau"]) <= 54
                    and not r["dap_an_dung"].strip()}
    D = load(a.doc)
    G = {int(x["cau"]): x for x in load(a.giai).get("giai", [])}
    if a.giai2:
        print("Lưu ý: --giai2 đã bỏ từ 2026-12-07, bỏ qua tệp này.")

    # mục "mềm" (văn phong, nhãn mức khó/nhiễu, logic nhẹ) của người đọc nội dung chỉ ghi nhận, không chặn
    from b5_merge_native_review import SOFT
    loi = []
    for x in D.get("loi", []):
        if x.get("ma_muc") in SOFT and x.get("muc") == "CẢNH BÁO":
            x = dict(x, muc="GHI CHÚ", mo_ta="[mềm] " + x.get("mo_ta", ""))
        loi.append(x)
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
        # lệch: người giải độc lập không chọn đáp án khai báo -> đề có thể sai đáp án hoặc mơ hồ: CHẶN, sửa rồi giải mù lại ở lượt sau
        loi.append({"ma_muc": "A3", "cau": n, "muc": "CHẶN",
                    "mo_ta": f"giải mù độc lập chọn {chon}, khác đáp án khai báo {dung}. {g.get('ghi_chu', '')}".rstrip(),
                    "sua": "xem lại căn cứ: nếu đáp án khai báo sai thì sửa đáp án; nếu đúng mà người giải hiểu khác thì làm phương án người giải chọn sai rõ hơn hoặc bổ sung căn cứ cho đáp án đúng"})

    doc_da_kiem = set(D.get("da_kiem", []))
    da_kiem = sorted((doc_da_kiem & set(G)) | (doc_da_kiem & cau_viet))
    out = {"da_kiem": da_kiem, "loi": loi, "quyet_dinh": D.get("quyet_dinh", [])}
    json.dump(out, open(os.path.join(vd, "tang2.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    chan = sum(1 for x in loi if x.get("muc") == "CHẶN")
    canh = sum(1 for x in loi if x.get("muc") == "CẢNH BÁO")
    chi_mot = sorted((doc_da_kiem ^ set(G)) - cau_viet)
    print(f"Đã ghi vong1/tang2.json: {len(da_kiem)} câu đã kiểm, {chan} CHẶN, {canh} CẢNH BÁO.")
    if chi_mot:
        print("Câu chỉ một bên kiểm (chưa tính là đã kiểm tầng 2):", ",".join(map(str, chi_mot)))
    sys.exit(0)


if __name__ == "__main__":
    main()
