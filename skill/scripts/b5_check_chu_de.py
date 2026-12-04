#!/usr/bin/env python3
"""Kiểm TRÙNG CHỦ ĐỀ giữa các nhóm câu trong MỘT đề (soạn song song dễ lặp chủ đề, ví dụ cùng nói về giấc ngủ ở 4 nhóm).

  python3 skill/scripts/b5_check_chu_de.py <mã đề> [--so-de <thư mục exams/pbt>] [--nguong 3]   (không dùng -I: cần kiwipiepy)

Mỗi nhóm câu (`## Nhóm a–b`) lấy tập danh từ đặc trưng (NNG, từ 2 chữ Hàn trở lên, bỏ danh từ xuất hiện ở hơn 4 nhóm khác trong đề).
Hai nhóm dùng chung từ --nguong danh từ đặc trưng trở lên thì báo CẢNH BÁO chủ đề lặp; một danh từ đặc trưng xuất hiện ở từ 5 nhóm trở lên
cũng báo. Chỉ ĐỌC de-nhap.md (phần trước kịch bản tự sinh), in ra màn hình, mã thoát 1 nếu có CẢNH BÁO.
"""
import argparse, os, re, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
NHOM = re.compile(r"^##\s+Nhóm\s+(\d+)(?:\s*[–-]\s*(\d+))?\s*$", re.M)
HAN = re.compile(r"[가-힣]")
BO = ("Nhiễu", "Ghi chú", "Đáp án đúng", "Chiến lược", "Phần AI vẽ", "Cấu trúc", "Vùng để", "Mức", "Lỗi thường gặp", "Ý chính", "Mạch")


def doc_nhom(text):
    if "<!-- BẮT ĐẦU TỰ SINH -->" in text:
        text = text[:text.index("<!-- BẮT ĐẦU TỰ SINH -->")]
    ms = list(NHOM.finditer(text))
    part = None
    out = []
    for i, m in enumerate(ms):
        seg = text[m.end(): ms[i + 1].start() if i + 1 < len(ms) else len(text)]
        seg = re.split(r"^# PHẦN", seg, maxsplit=1, flags=re.M)[0]
        lines = [l for l in seg.splitlines() if l.strip() and not l.startswith(BO) and not l.startswith("###")
                 and not l.startswith("**Câu lệnh") and not l.startswith("**Câu giới thiệu")]
        out.append((f"{m.group(1)}–{m.group(2) or m.group(1)}", "\n".join(lines)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--nguong", type=int, default=3)
    a = ap.parse_args()
    try:
        from kiwipiepy import Kiwi
    except Exception:
        sys.exit("Thiếu kiwipiepy: pip install kiwipiepy")
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    text = open(os.path.join(root, a.ma_de, "de-nhap.md"), encoding="utf-8").read()
    # nhãn phần để phân biệt nhóm trùng số của Nghe và Đọc (TOPIK II đánh số phẳng nên nhãn nhóm đã khác nhau)
    nhom = doc_nhom(text)
    kiwi = Kiwi()
    ds = []
    for ten, body in nhom:
        words = {t.form for t in kiwi.tokenize(re.sub(r"[㉠㉡㉢㉣_]", " ", body)) if t.tag == "NNG" and len(HAN.findall(t.form)) >= 2}
        ds.append((ten, words))
    dem = Counter(w for _, ws in ds for w in ws)
    chung = {w for w, c in dem.items() if c > 4}          # danh từ quá phổ biến (ví dụ 사람, 시간): bỏ
    dac = [(ten, ws - chung) for ten, ws in ds]
    canh = []
    for i in range(len(dac)):
        for j in range(i + 1, len(dac)):
            ts = dac[i][1] & dac[j][1]
            if len(ts) >= a.nguong:
                canh.append(f"nhóm {dac[i][0]} và nhóm {dac[j][0]} dùng chung {len(ts)} danh từ đặc trưng: {', '.join(sorted(ts)[:8])}")
    nhieu = defaultdict(list)
    for ten, ws in dac:
        for w in ws:
            nhieu[w].append(ten)
    for w, ns in sorted(nhieu.items()):
        if len(ns) >= 5:
            canh.append(f"danh từ '{w}' xuất hiện ở {len(ns)} nhóm: {', '.join(ns)}")
    print(f"Kiểm trùng chủ đề {a.ma_de}: {len(nhom)} nhóm, {len(canh)} CẢNH BÁO")
    for x in canh:
        print(" - CẢNH BÁO:", x)
    sys.exit(1 if canh else 0)


if __name__ == "__main__":
    main()
