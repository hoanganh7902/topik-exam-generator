#!/usr/bin/env python3
"""Bước 7b: dựng hình có chữ (loại B, C, D) bằng code PIL, dùng lại cho mọi đề. Không gọi AI.

  python3 skill/scripts/b7_make_text_images.py <mã đề> [--cau 40,41] [--so-de <thư mục exams/pbt>] [--out <thư mục>]

Đọc các khối [HÌNH | câu N | loại B/C/D | tệp ten.png | WxH px] trong de-nhap.md, lấy "Lớp chữ (code ghép)" nguyên văn:
  [k] "chữ" | vị trí: … | cỡ: tiêu đề/thân/nhỏ | đậm: có/không | gạch chân: có/không
Bố cục theo từ khóa trong "vị trí": "trên cùng" (tiêu đề), "dưới cùng" (chân trang), "hàng N"/"dòng N" (các hàng, có bảng kẻ), "bong bóng" (khung tin nhắn),
"dưới thanh tiêu đề" (dòng người gửi), "biểu tượng nắng/mưa/mây" (biểu tượng thời tiết bên trái hàng). Hàng có "tên căn trái, giá căn phải"
hoặc kết thúc bằng giá (số + 원) thì tách tên trái, giá phải.
Bảng màu và font theo standard/media-standard.md mục 2.3, 2.5: chữ #222222, nền #FFFFFF, viền #333333; Noto Sans CJK KR. Xuất PNG RGB vào
exams/pbt/<mã>/images/<tên tệp>. Chữ lấy đúng từng ký tự từ bản nháp; hình tạo xong không đổi chữ.
Cần: Pillow và font Noto Sans CJK (đặt NOTO_CJK_REGULAR / NOTO_CJK_BOLD nếu ở chỗ khác).
"""
import argparse, glob, os, re, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
BD = "<!-- BẮT ĐẦU TỰ SINH -->"
INK, PAPER, LINE = "#222222", "#FFFFFF", "#333333"
BUBBLE, BAR = "#EDEDED", "#DCE6F2"
SUN, RAIN, CLOUD = "#E8943A", "#4A7FB5", "#8C8C8C"
SIZE = {"tiêu đề": 54, "thân": 42, "nhỏ": 32}
HEAD = re.compile(r"^\[HÌNH \| câu (\d+) \| loại ([A-E]) \| tệp ([^\s|]+) \| (\d+)x(\d+) px\]")
LAYER = re.compile(r'^\s*\[([\w]+)\]\s*"(.*?)"\s*\|\s*vị trí:\s*(.*?)\s*\|\s*cỡ:\s*(.*?)\s*\|\s*đậm:\s*(.*?)\s*\|\s*gạch chân:\s*(.*?)\s*$')


def find_font(bold):
    env = os.environ.get("NOTO_CJK_BOLD" if bold else "NOTO_CJK_REGULAR")
    cand = [env] if env else []
    kind = "Bold" if bold else "Regular"
    cand += glob.glob(f"/usr/share/fonts/opentype/noto/NotoSansCJK-{kind}.ttc") + glob.glob(f"/usr/share/fonts/**/NotoSansCJK*{kind}*", recursive=True)
    cand += glob.glob(f"/System/Library/Fonts/**/NotoSansCJK*{kind}*", recursive=True) + glob.glob(os.path.expanduser(f"~/Library/Fonts/NotoSansCJK*{kind}*"))
    for p in cand:
        if p and os.path.exists(p):
            return p
    sys.exit("Không thấy font Noto Sans CJK; cài font hoặc đặt biến NOTO_CJK_REGULAR / NOTO_CJK_BOLD")


_FONTS = {}


def font(size, bold):
    k = (size, bold)
    if k not in _FONTS:
        p = find_font(bold)
        try:
            _FONTS[k] = ImageFont.truetype(p, size, index=1) if p.lower().endswith(".ttc") else ImageFont.truetype(p, size)  # chỉ số 1 = bản KR
        except OSError:
            _FONTS[k] = ImageFont.truetype(p, size)
    return _FONTS[k]


def parse(text):
    if BD in text:
        text = text.split(BD)[0]
    out, cur = [], None
    for raw in text.split("\n"):
        l = raw.rstrip()
        m = HEAD.match(l)
        if m:
            cur = dict(cau=int(m.group(1)), loai=m.group(2), tep=m.group(3), w=int(m.group(4)), h=int(m.group(5)), layers=[], cau_truc="")
            out.append(cur)
            continue
        if l.startswith("```"):
            cur = None
            continue
        if cur is None:
            continue
        if l.startswith("Cấu trúc:"):
            cur["cau_truc"] = l
        m = LAYER.match(l)
        if m:
            cur["layers"].append(dict(id=m.group(1), text=m.group(2), pos=m.group(3), size=m.group(4), bold=m.group(5).startswith("có"), ul=m.group(6).startswith("có")))
    return [b for b in out if b["loai"] in "BCD"]


def fit(draw, text, size, bold, maxw):
    s = size
    while s > 18 and draw.textlength(text, font=font(s, bold)) > maxw:
        s -= 2
    return font(s, bold)


def wrap(draw, text, f, maxw):
    lines, cur = [], ""
    for ch in text.split(" "):
        t = (cur + " " + ch).strip()
        if draw.textlength(t, font=f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines


def icon(d, kind, cx, cy, r):
    if kind == "nắng":
        d.ellipse([cx - r * .55, cy - r * .55, cx + r * .55, cy + r * .55], fill=SUN, outline=LINE, width=2)
        import math
        for k in range(8):
            a = k * math.pi / 4
            d.line([cx + math.cos(a) * r * .75, cy + math.sin(a) * r * .75, cx + math.cos(a) * r, cy + math.sin(a) * r], fill=SUN, width=4)
        return
    col = RAIN if kind == "mưa" else CLOUD
    d.ellipse([cx - r, cy - r * .2, cx - r * .1, cy + r * .6], fill=col, outline=LINE, width=2)
    d.ellipse([cx - r * .6, cy - r * .7, cx + r * .4, cy + r * .5], fill=col, outline=LINE, width=2)
    d.ellipse([cx, cy - r * .3, cx + r, cy + r * .6], fill=col, outline=LINE, width=2)
    d.rectangle([cx - r * .55, cy + r * .1, cx + r * .55, cy + r * .58], fill=col)
    if kind == "mưa":
        for dx in (-r * .5, 0, r * .5):
            d.line([cx + dx, cy + r * .75, cx + dx - r * .12, cy + r * 1.05], fill=RAIN, width=4)


def split_price(t):
    m = re.match(r"^(.*?)\s+([\d,]+\s*원)$", t)
    return (m.group(1), m.group(2)) if m else (t, None)


def render(b, out):
    W, H = b["w"], b["h"]
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    pad = 36
    L = b["layers"]
    is_top = lambda x: ("trên cùng" in x["pos"])
    is_foot = lambda x: ("dưới cùng" in x["pos"])
    is_bub = lambda x: ("bong bóng" in x["pos"])
    is_send = lambda x: ("dưới thanh tiêu đề" in x["pos"])
    rows = [x for x in L if not (is_top(x) or is_foot(x) or is_bub(x) or is_send(x))]
    top = [x for x in L if is_top(x)]
    foot = [x for x in L if is_foot(x)]
    bub = [x for x in L if is_bub(x)]
    send = [x for x in L if is_send(x)]

    def txt(x, maxw=None):
        return fit(d, x["text"], SIZE.get(x["size"], 42), x["bold"], maxw or W - 2 * pad)

    y = pad
    if b["loai"] == "D":
        bar_h = 96
        d.rectangle([0, 0, W, bar_h], fill=BAR)
        d.line([0, bar_h, W, bar_h], fill=LINE, width=2)
        for x in top:
            f = txt(x)
            d.text((W / 2, bar_h / 2), x["text"], font=f, fill=INK, anchor="mm")
        y = bar_h + 24
        for x in send:
            d.text((pad, y), x["text"], font=txt(x), fill=INK)
            y += SIZE.get(x["size"], 32) + 22
        if bub:
            bf = font(SIZE["thân"], False)
            maxw = W - 2 * pad - 60
            paras = [wrap(d, x["text"], bf, maxw) for x in bub]
            lh = SIZE["thân"] + 14
            n = sum(len(p) for p in paras)
            bh = n * lh + 44
            d.rounded_rectangle([pad, y, W - pad, y + bh], radius=26, fill=BUBBLE, outline=LINE, width=2)
            ty = y + 22
            for p in paras:
                for ln in p:
                    d.text((pad + 30, ty), ln, font=bf, fill=INK)
                    ty += lh
    else:
        for x in top:
            f = txt(x)
            d.text((W / 2, y + SIZE["tiêu đề"] / 2 + 4), x["text"], font=f, fill=INK, anchor="mm")
            y += SIZE["tiêu đề"] + 30
        has_icon = any(re.search(r"biểu tượng", x["pos"]) for x in rows)
        foot_h = (SIZE["nhỏ"] + 30) if foot else 0
        n = max(len(rows), 1)
        avail = H - y - pad - foot_h
        rh = min(avail / n, 130 if b["loai"] == "C" else 76)
        if b["loai"] == "C":
            d.line([pad, y, W - pad, y], fill=LINE, width=2)
        for x in rows:
            kind = next((k for k in ("nắng", "mưa", "mây") if "biểu tượng " + k in x["pos"]), None)
            left, price = split_price(x["text"]) if (b["loai"] == "C" and " : " not in x["text"]) else (x["text"], None)
            xl = pad
            if has_icon:
                if kind:
                    icon(d, kind, pad + 44, y + rh / 2, 30)
                xl = pad + 110
            f = fit(d, left, SIZE.get(x["size"], 42), x["bold"], (W - pad - xl) - (260 if price else 0))
            d.text((xl, y + rh / 2), left, font=f, fill=INK, anchor="lm")
            if price:
                d.text((W - pad, y + rh / 2), price, font=f, fill=INK, anchor="rm")
            if x["ul"]:
                w = d.textlength(left, font=f)
                d.line([xl, y + rh / 2 + f.size * .6, xl + w, y + rh / 2 + f.size * .6], fill=INK, width=2)
            y += rh
            if b["loai"] == "C":
                d.line([pad, y, W - pad, y], fill=LINE, width=2)
        for x in foot:
            f = txt(x)
            d.text((W / 2, H - pad - SIZE["nhỏ"] / 2), x["text"], font=f, fill=INK, anchor="mm")
    d.rectangle([1, 1, W - 2, H - 2], outline=LINE, width=3)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.save(out, "PNG", dpi=(300, 300))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--cau", default=None)
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    out = a.out or os.path.join(d, "images")
    blocks = parse(open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read())
    if a.cau:
        want = {int(x) for x in a.cau.split(",")}
        blocks = [b for b in blocks if b["cau"] in want]
    if not blocks:
        sys.exit("Không có khối [HÌNH] loại B, C, D phù hợp")
    for b in blocks:
        if not b["layers"]:
            sys.exit(f"Khối câu {b['cau']} không có lớp chữ")
        render(b, os.path.join(out, b["tep"]))
        print(f"  câu {b['cau']} loại {b['loai']}: {b['tep']} {b['w']}x{b['h']} ({len(b['layers'])} lớp chữ)")


if __name__ == "__main__":
    main()
