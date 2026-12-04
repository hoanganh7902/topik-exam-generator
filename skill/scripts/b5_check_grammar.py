#!/usr/bin/env python3
"""Evals tầng 1: kiểm ngữ pháp vượt cấp 2 trong bản nháp (mục B5 của skill/evals/evals-vong1.md).

  python3 skill/scripts/b5_check_grammar.py <mã đề> [--so-de <thư mục exams/pbt>] [--cau 31-33] [--tran 2]
  (KHÔNG dùng -I: cần kiwipiepy)

Dữ liệu: vocab/grammar_patterns.tsv do a1d_grammar_levels.py tạo (mẫu đuôi từ và quyển đầu tiên xuất hiện).
Hai loại cảnh báo:
  - CHẶN: nội dung khớp danh sách chặn tay (BLOCKLIST) gồm mẫu đã gặp là vượt cấp 2.
  - CẢNH BÁO: mẫu xuất hiện đầu tiên ở quyển > --tran (mặc định 2) trong giáo trình, tức chưa được dạy ở cấp 1–2.
  - GHI CHÚ: mẫu không thấy trong giáo trình (nhiễu phân tích hoặc cách dùng lạ), chỉ để biết.
Giới hạn: số liệu rút từ văn bản trích xuất giáo trình (có nhiễu); đây là bộ lọc để mô hình và người bản ngữ xem, không phải danh mục chính thức.
In ra màn hình; ghi exams/pbt/<mã>/bao-cao-ngu-phap.md khi chạy cả đề (không dùng --cau).
"""
import argparse, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)

# Mẫu đã gặp là vượt cấp 2 (hoặc không phù hợp TOPIK I): (regex trên văn bản, tên mẫu)
BLOCKLIST = [
    (r"더라도", "-더라도"),
    (r"[가-힣]수록", "-(으)ㄹ수록"),
    (r"다면서", "-다면서(요)"),
    (r"잖아", "-잖아(요)"),
    (r"[다라]고 (하|해|했|합|한)", "-다고 하다 (lời nói gián tiếp)"),
    (r"[다]고 해서", "-다고 해서"),
    (r"(?<![\"”’」])[다라자]고 (말|이야기)", "-다고/-자고 말하다 (lời nói gián tiếp; trích dẫn trực tiếp có ngoặc kép thì bỏ qua)"),
    (r"는데도", "-는데도"),
    (r"도록 ", "-도록"),
]
SENT = re.compile(r"[^.?!\n]+[.?!]?")
# tiền tố thì và kính ngữ: "오시+ㄹ 수 있다" = kính ngữ + mẫu "ㄹ 수 있다" đã dạy, nên so với mẫu sau khi bỏ tiền tố
EP_PREFIX = {"시", "으시", "었", "았", "였", "겠", "었었", "았었"}


def known_level(p, pats):
    """Trả (có trong bảng, quyển đầu). Thử cả mẫu đầy đủ và mẫu đã bỏ tiền tố thì/kính ngữ."""
    parts = p.split("+")
    cands = [p]
    while len(parts) > 1 and parts[0] in EP_PREFIX:
        parts = parts[1:]
        cands.append("+".join(parts))
    best = None
    for c in cands:
        if c in pats:
            fb = pats[c]
            if fb is not None and (best is None or fb < best):
                best = fb
            elif fb is None and best is None:
                best = 99
    return (best is not None), (None if best in (None, 99) else best)


def load_patterns():
    pats = {}
    with open(os.path.join(ROOT, "vocab", "grammar_patterns.tsv"), encoding="utf-8") as fh:
        next(fh)
        for line in fh:
            f = line.rstrip("\n").split("\t")
            pats[f[0]] = int(f[1]) if f[1] else None
    return pats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--cau", default=None)
    ap.add_argument("--tran", type=int, default=2)
    a = ap.parse_args()
    try:
        from kiwipiepy import Kiwi
    except Exception:
        sys.exit("Thiếu kiwipiepy: pip install kiwipiepy")
    import b5_check_structure as S
    import t2num as T
    from a1d_grammar_levels import patterns_of
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    text = open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read()
    if "<!-- BẮT ĐẦU TỰ SINH -->" in text:
        text = text[:text.index("<!-- BẮT ĐẦU TỰ SINH -->")]
    mm = re.match(r"PBT-(T[12])-\d+$", a.ma_de)
    if not mm:
        sys.exit("Mã đề phải dạng PBT-T1-0001 hoặc PBT-T2-0001")
    loai = mm.group(1)
    t2 = loai == "T2"
    if t2 and a.tran == 2:
        a.tran = 6          # TOPIK II: trần cấp 6; không có danh sách chặn tay (evals-topik2.md 2b)
    cau = S.parse_cau(text, loai)
    voice = S.parse_voice_groups(text, loai)
    if a.cau and t2:
        sys.exit("TOPIK II: --cau chưa hỗ trợ (khóa Nghe/Đọc trùng số); chạy cả đề")
    if a.cau:
        m = re.match(r"^(\d+)(?:[-–](\d+))?$", a.cau.strip())
        if not m:
            sys.exit("--cau phải dạng 31-33 hoặc 40")
        lo, hi = int(m.group(1)), int(m.group(2) or m.group(1))
        cau = {n: c for n, c in cau.items() if lo <= n <= hi}
    pats = load_patterns()
    kiwi = Kiwi()
    chan, canh, ghi = [], [], []
    for n, c in sorted(cau.items()):
        if t2 and T.part_from_key(n) == "viet":
            continue
        lab = T.label(n, loai)
        nghe = (T.part_from_key(n) == "nghe") if t2 else n <= 30
        nd = voice.get(n, "") if nghe else (c["group_passage"] + "\n" + c["stem"])
        full = nd + "\n" + "\n".join(c["options"].values())
        for rx, name in ([] if t2 else BLOCKLIST):
            m = re.search(rx, full)
            if m:
                s = max(0, m.start() - 12)
                chan.append(f"{lab}: mẫu vượt cấp 2 {name}: …{full[s:m.end() + 8].strip()}…")
        seen = set()
        for sent in SENT.findall(full):
            sent = sent.strip()
            if len(re.findall(r"[가-힣]", sent)) < 2:
                continue
            res = kiwi.analyze(sent, top_n=1)[0][0]
            for p in patterns_of([(t.form, t.tag) for t in res]):
                if p in seen:
                    continue
                seen.add(p)
                found, fb = known_level(p, pats)
                if found:
                    if fb is not None and fb > a.tran:
                        canh.append(f"{lab}: mẫu '{p}' xuất hiện đầu ở quyển {fb} (> {a.tran}): …{sent[:30]}…")
                else:
                    (canh if t2 else ghi).append(f"{lab}: mẫu '{p}' không thấy trong giáo trình: …{sent[:30]}…")
    rep = [f"# Báo cáo ngữ pháp: {a.ma_de}", "", f"Số câu kiểm: {len(cau)}.", "",
           "## CHẶN (mẫu trong danh sách chặn tay)", ""] + ([f"- {x}" for x in chan] or ["(không có)"]) + \
          ["", "## CẢNH BÁO (mẫu chưa được dạy ở cấp 1–2)", ""] + ([f"- {x}" for x in canh] or ["(không có)"]) + \
          ["", "## Ghi chú (mẫu không thấy trong giáo trình)", ""] + ([f"- {x}" for x in ghi] or ["(không có)"]) + [""]
    if not a.cau:
        p = os.path.join(d, "bao-cao-ngu-phap.md")
        open(p, "w", encoding="utf-8").write("\n".join(rep))
        print(f"Đã ghi {p}")
    print(f"Ngữ pháp: {len(chan)} CHẶN, {len(canh)} CẢNH BÁO, {len(ghi)} ghi chú")
    for x in chan:
        print(" - CHẶN:", x)
    for x in canh:
        print(" - CẢNH BÁO:", x)
    sys.exit(1 if chan else 0)


if __name__ == "__main__":
    main()
