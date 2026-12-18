#!/usr/bin/env python3
"""Bước 4 (soạn song song): gộp các file phần trong exams/pbt/<mã>/parts/ thành de-nhap.md.

  python3 skill/scripts/b4_gop_phan.py <mã đề> [--so-de <thư mục exams/pbt>] [--tieu-de "..."] [--ghi-de]

Mỗi file phần chỉ chứa các khối `## Nhóm a–b` (không có dòng '# PHẦN'). Tên file quyết định phần và thứ tự:
  TOPIK II: nghe*.md -> PHẦN NGHE, viet*.md -> PHẦN VIẾT, doc*.md -> PHẦN ĐỌC (sắp theo tên trong cùng phần)
  TOPIK I : đúng hai file nghe.md (câu 1–30) + doc.md (câu 31–70) -> '# PHẦN NGHE' / '# PHẦN ĐỌC' (từ 2026-12-17);
            tên file khác thì mọi *.md xếp theo số câu, không có dòng '# PHẦN' (cách cũ)
Quy tắc gộp:
  - nhóm bị chia đôi giữa hai file (khối đầu của file sau có khoảng câu nằm TRONG khoảng của khối cuối file trước, ví dụ
    '## Nhóm 79–81' rồi '## Nhóm 80–81') thì bỏ dòng '## Nhóm' và dòng '**Câu lệnh:**' của khối đầu file sau, nối các câu vào nhóm trước;
  - báo lỗi nếu hai phần trùng số câu, hoặc số câu nằm ngoài khoảng của phần (t2num.PART_RANGE).
Không đè de-nhap.md đã có trừ khi thêm --ghi-de (tránh mất bản đã qua evals); mặc định in ra màn hình số liệu và ghi `de-nhap.gop.md`.
Dùng cùng `skill/soan-song-song.md` (mẫu giao việc cho từng phần) và `b5_check_chu_de.py` (kiểm trùng chủ đề sau khi gộp).
"""
import argparse, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import t2num as T  # noqa: E402

NHOM = re.compile(r"^##\s+Nhóm\s+(\d+)(?:\s*[–-]\s*(\d+))?\s*$", re.M)
CAU = re.compile(r"^###\s+câu\s+(\d+)", re.M)
TIEU = {"nghe": "# PHẦN NGHE", "viet": "# PHẦN VIẾT", "doc": "# PHẦN ĐỌC"}
T1_RANGE = {"nghe": (1, 30), "doc": (31, 70)}


def phan_cua(ten):
    t = ten.lower()
    for k in ("nghe", "viet", "doc"):
        if t.startswith(k):
            return k
    return None


def kiem_cau_truc_phan(ten, noi_dung):
    """Mỗi file phần phải bắt đầu bằng '## Nhóm a–b' và mọi '### câu' phải nằm sau một '## Nhóm' (tác nhân soạn hay làm mất tiêu đề nhóm,
    kéo theo câu lệnh/đoạn chung không gắn được vào câu)."""
    loi = []
    dong_dau = next((l for l in noi_dung.splitlines() if l.strip()), "")
    if not NHOM.match(dong_dau.strip()):
        loi.append(f"{ten}: dòng đầu phải là '## Nhóm a–b' (đang là: {dong_dau[:50]!r})")
    pos_nhom = [m.start() for m in NHOM.finditer(noi_dung)]
    for m in CAU.finditer(noi_dung):
        if not pos_nhom or m.start() < pos_nhom[0]:
            loi.append(f"{ten}: câu {m.group(1)} nằm trước mọi dòng '## Nhóm'")
            break
    return loi


def gop_hai(truoc, sau):
    """Nối nội dung của file sau vào truoc; xử lý nhóm bị chia đôi. Trả (văn bản, ghi chú)."""
    ghi = []
    ms_t = list(NHOM.finditer(truoc))
    ms_s = list(NHOM.finditer(sau))
    if ms_t and ms_s:
        a1, b1 = int(ms_t[-1].group(1)), int(ms_t[-1].group(2) or ms_t[-1].group(1))
        a2, b2 = int(ms_s[0].group(1)), int(ms_s[0].group(2) or ms_s[0].group(1))
        if a1 <= a2 and b2 <= b1 and (a1, b1) != (a2, b2):
            seg_end = ms_s[1].start() if len(ms_s) > 1 else len(sau)
            seg = sau[ms_s[0].end():seg_end]
            seg = re.sub(r"^\s*\*\*Câu lệnh:\*\*[^\n]*\n", "\n", seg, count=1)
            sau = seg.lstrip("\n") + sau[seg_end:]
            ghi.append(f"nối nhóm bị chia đôi: ## Nhóm {a2}–{b2} vào ## Nhóm {a1}–{b1}")
    return truoc.rstrip("\n") + "\n\n" + sau.lstrip("\n"), ghi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--tieu-de", default=None, help="đoạn đầu de-nhap.md (mặc định: tiêu đề ngắn)")
    ap.add_argument("--ghi-de", action="store_true", help="ghi thẳng vào de-nhap.md (đè bản đã có)")
    a = ap.parse_args()
    m = re.match(r"PBT-(T[12])-\d+$", a.ma_de)
    if not m:
        sys.exit("Mã đề phải dạng PBT-T1-0001 hoặc PBT-T2-0001")
    loai = m.group(1)
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    pd = os.path.join(d, "parts")
    files = sorted(f for f in os.listdir(pd) if f.endswith(".md")) if os.path.isdir(pd) else []
    if not files:
        sys.exit(f"Không có file phần nào trong {pd}")
    nhom = {"nghe": [], "viet": [], "doc": [], None: []}
    # TOPIK I soạn theo hai phần nghe.md (câu 1–30) và doc.md (câu 31–70): gộp có dòng '# PHẦN NGHE/ĐỌC' như de-nhap.md T1
    # (2026-12-17). Tên file khác (cách cũ) thì giữ nguyên hành vi: một khối, không dòng '# PHẦN'.
    t1_phan = loai == "T1" and all(f in ("nghe.md", "doc.md") for f in files)
    for f in files:
        nhom[phan_cua(f) if (loai == "T2" or t1_phan) else None].append(f)
    if loai == "T1":
        # TOPIK I: thứ tự theo SỐ CÂU nhỏ nhất trong file (nghe 1–30 trước đọc 31–70), không theo tên file
        # (2026-12-10: tên doc-a.md xếp trước nghe-a.md theo bảng chữ cái làm Đọc chạy lên trước Nghe)
        def so_dau(f):
            ns = [int(x) for x in CAU.findall(open(os.path.join(pd, f), encoding="utf-8").read())]
            return (min(ns) if ns else 10 ** 6, f)
        nhom[None].sort(key=so_dau)
    if loai == "T2" and nhom[None]:
        sys.exit("TOPIK II: tên file phần phải bắt đầu bằng nghe, viet hoặc doc: " + ", ".join(nhom[None]))
    loi, ghi_chu, out = [], [], []
    seen = {}
    for part in (("nghe", "viet", "doc") if loai == "T2" else ("nghe", "doc") if t1_phan else (None,)):
        txt = ""
        for f in nhom[part]:
            noi_dung = open(os.path.join(pd, f), encoding="utf-8").read().strip() + "\n"
            loi += kiem_cau_truc_phan(f, noi_dung)
            for n in map(int, CAU.findall(noi_dung)):
                if part and loai == "T2" and T.out_of_range(part, n):
                    loi.append(f"{f}: câu {n} ngoài khoảng của phần {part} {T.PART_RANGE[part]}")
                if part and t1_phan and not T1_RANGE[part][0] <= n <= T1_RANGE[part][1]:
                    loi.append(f"{f}: câu {n} ngoài khoảng của phần {part} {T1_RANGE[part]}")
                if n in seen:
                    loi.append(f"câu {n} trùng giữa {seen[n]} và {f}")
                seen[n] = f
            if txt:
                txt, g = gop_hai(txt, noi_dung)
                ghi_chu += [f"{f}: {x}" for x in g]
            else:
                txt = noi_dung
        if txt:
            out.append((TIEU[part] + "\n\n" if part else "") + txt.rstrip("\n") + "\n")
    if loi:
        print("LỖI:")
        for x in loi:
            print(" -", x)
        sys.exit(1)
    tieu = a.tieu_de or f"# {a.ma_de}: Bản nháp tổng\n\nTrạng thái: **bản nháp chưa qua evals (bước 5).** Gộp từ parts/ bằng b4_gop_phan.py.\n\n---\n"
    text = tieu.rstrip("\n") + "\n\n" + "\n".join(out)
    dest = os.path.join(d, "de-nhap.md" if a.ghi_de else "de-nhap.gop.md")
    if a.ghi_de and os.path.exists(dest):
        print("Cảnh báo: đè de-nhap.md đã có")
    open(dest, "w", encoding="utf-8").write(text)
    print(f"Đã gộp {len(files)} file, {len(seen)} câu -> {dest}")
    for x in ghi_chu:
        print(" -", x)


if __name__ == "__main__":
    main()
