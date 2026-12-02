#!/usr/bin/env python3
"""Kiểm hình thức dòng "Nhiễu:" của bản nháp (tầng 1, thay cho việc nhờ mô hình đếm nhãn).

  python3 skill/scripts/b5_check_nhan.py <mã đề> [--so-de <thư mục exams/pbt>] [--json]

Kiểm: (1) mỗi câu trắc nghiệm có dòng "Nhiễu:"; (2) nhãn chiến lược đúng dạng A1–N9 và gắn với phương án ①–④;
(3) không gắn nhãn cho phương án đáp án đúng; (4) câu có từ 3 nhiễu trở lên dùng ít nhất 2 chiến lược khác nhau
(design-guide/pbt/chung.md mục 5, quy tắc 1). Không phán đoán ý nghĩa của nhãn (việc đó là GHI CHÚ ở tầng 2, không chặn).
Câu 40–42 (chọn mệnh đề KHÔNG khớp) và câu chọn tranh (nhãn cho cả câu) được bỏ qua phần đếm chiến lược.
Với --json: in danh sách [{"ma_muc","cau","muc","mo_ta","sua"}] ra stdout."""
import argparse, json, os, re, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
CAU = re.compile(r"^###\s+câu\s+(\d+)\s*\(([^)]*)\)", re.M)
DAP = re.compile(r"đáp án\s*([①②③④])")
NHAN = re.compile(r"([①②③④])\s*([A-N]\d)\b")
CIRC = "①②③④"


def kiem(text):
    out = []
    ms = list(CAU.finditer(text))
    for i, m in enumerate(ms):
        n = int(m.group(1))
        da = DAP.search(m.group(2))
        end = ms[i + 1].start() if i + 1 < len(ms) else len(text)
        body = re.split(r"^(?:---|## )", text[m.end():end], maxsplit=1, flags=re.M)[0]
        if "loại A" in body:
            continue  # câu chọn tranh: nhãn nằm ở khối [HÌNH], không kiểm ở đây
        if "[VOICE" in body and "①" not in body and "[HÌNH" not in body:
            continue
        if not da or "①" not in body:
            continue  # không phải câu trắc nghiệm có phương án in (vd chọn tranh có nhãn ở khối [HÌNH])
        dong = [l for l in body.splitlines() if l.startswith("Nhiễu")]
        if not dong:
            out.append(dict(ma_muc="D5", cau=n, muc="CẢNH BÁO", mo_ta="câu không có dòng \"Nhiễu:\"",
                            sua="Thêm dòng Nhiễu: ghi chiến lược của từng phương án sai."))
            continue
        if "phương án sai là" in dong[0]:
            continue
        labels = NHAN.findall(" ".join(dong))
        dung = da.group(1)
        if any(p == dung for p, _ in labels):
            out.append(dict(ma_muc="D5", cau=n, muc="CẢNH BÁO", mo_ta=f"dòng Nhiễu gắn nhãn cho phương án đáp án đúng {dung}",
                            sua="Chỉ gắn nhãn cho các phương án sai."))
        sai = [p for p in CIRC if p != dung]
        thieu = [p for p in sai if p not in {q for q, _ in labels}]
        if thieu and len(labels) < len(sai):
            out.append(dict(ma_muc="D5", cau=n, muc="GHI CHÚ", mo_ta=f"dòng Nhiễu thiếu nhãn cho phương án {''.join(thieu)}", sua="Bổ sung nhãn."))
        codes = {c for _, c in labels}
        if len(labels) >= 3 and len(codes) < 2:
            # điền chỗ trống (họ F) thường cùng một cơ chế (vd 3 nhiễu trợ từ đều F2): chỉ ghi chú, không bắt sửa
            muc = "GHI CHÚ" if next(iter(codes)).startswith("F") else "CẢNH BÁO"
            out.append(dict(ma_muc="D5", cau=n, muc=muc,
                            mo_ta=f"{len(labels)} nhiễu chỉ dùng một chiến lược ({', '.join(sorted(codes))}); quy tắc: ít nhất 2 chiến lược khác nhau",
                            sua="Đổi một nhiễu sang chiến lược khác trong cùng họ (chung.md mục 4) và sửa nhãn cho đúng."))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    p = os.path.join(root, a.ma_de, "de-nhap.md")
    if not os.path.exists(p):
        sys.exit(f"Thiếu {p}")
    res = kiem(open(p, encoding="utf-8").read())
    if a.json:
        print(json.dumps(res, ensure_ascii=False))
    else:
        for x in res:
            print(f"- {x['muc']}: câu {x['cau']}: {x['mo_ta']}")
        print(f"{len(res)} mục")


if __name__ == "__main__":
    main()
