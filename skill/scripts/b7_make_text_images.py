#!/usr/bin/env python3
"""Bước 7b: dựng hình có chữ (loại B, C, D) bằng code PIL, dùng lại cho mọi đề. Không gọi AI.

Loại B có mô tả minh họa dùng nền images/_background/ do b7_make_scene_images tạo trước; thiếu nền thì dừng, không bỏ hình.
Ký hiệu \\n trong lớp chữ là xuống dòng và được đo cả chiều rộng lẫn chiều cao.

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
SHORT_LAYER = re.compile(r'^\s*\[(trên|giữa|dưới)\]\s+([^|]+?)\s*$')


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
            cur = dict(cau=int(m.group(1)), loai=m.group(2), tep=m.group(3), w=int(m.group(4)), h=int(m.group(5)), layers=[], cau_truc="", ai=False)
            out.append(cur)
            continue
        if l.startswith("```"):
            cur = None
            continue
        if cur is None:
            continue
        if l.startswith("Cấu trúc:"):
            cur["cau_truc"] = l
        if l.startswith("Phần AI vẽ:"):
            cur["ai"] = cur["loai"] == "B" and not l.split(":", 1)[1].strip().lower().startswith("không có")
        if l.strip().startswith("Chi tiết cần đo:"):
            cur["no_illustration"] = "không có tranh" in l.lower()
        if l.strip().startswith("Vùng để trống cho chữ:"):
            cur["blank_full"] = l.split(":", 1)[1].strip().lower() in ("toàn bộ.", "toàn bộ", "entire canvas", "all")
        m = LAYER.match(l)
        if m:
            cur["layers"].append(dict(id=m.group(1), text=m.group(2).replace("\\n", "\n"), pos=m.group(3), size=m.group(4), bold=m.group(5).startswith("có"), ul=m.group(6).startswith("có")))
        elif cur["loai"] in "BC":
            # Older drafts can specify positional layers without typography fields.
            # Keep their text verbatim and infer only layout, never answer content.
            short = SHORT_LAYER.match(l)
            if short:
                position, content = short.groups()
                top = position == "trên"
                cur["layers"].append(dict(id=str(len(cur["layers"]) + 1),
                    text=content.replace("\\n", "\n"),
                    pos="trên cùng" if top else "giữa", size="tiêu đề" if top else "thân",
                    bold=top, ul=False))
    for b in out:
        if b["loai"] == "B" and b.get("no_illustration") and b.get("blank_full"):
            b["ai"] = False  # Giấy trống hoàn toàn là nền code, không thêm minh họa ngoài kịch bản.
    return [b for b in out if b["loai"] in "BCD"]


def fit(draw, text, size, bold, maxw, maxh=None):
    s = size
    while True:
        f = font(s, bold)
        width = max((draw.textlength(line, font=f) for line in text.split("\n")), default=0)
        box = draw.multiline_textbbox((0, 0), text, font=f, spacing=4)
        if width <= maxw and (maxh is None or box[3] - box[1] <= maxh):
            return f
        if s <= 18:
            raise ValueError("Văn bản không vừa vùng chữ; cần bố cục rộng/cao hơn")
        s = max(18, s - 2)


def wrap(draw, text, f, maxw):
    lines, cur = [], ""
    for paragraph in text.split("\n"):
        cur = ""
        # Giữ khoảng trắng trong chỗ điền; coi cả ㉠(    ) là một đơn vị để không bẻ đôi ô trống.
        for ch in re.findall(r"[㉠㉡㉢㉣]\([^\n)]*\)|\S+|[ \t]+", paragraph):
            t = cur + ch
            if ch.isspace() or draw.textlength(t, font=f) <= maxw or not cur.strip():
                cur = t
            else:
                lines.append(cur.rstrip())
                cur = ch
        if cur or not paragraph:
            lines.append(cur.rstrip())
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


def render(b, out, background=None):
    W, H = b["w"], b["h"]
    if b.get("ai") and not background:
        raise ValueError(f"{b['tep']}: thiếu nền minh họa B; chạy b7_make_scene_images trước")
    if background:
        with Image.open(background) as source:
            im = source.convert("RGB")
        if im.size != (W, H):
            raise ValueError(f"{b['tep']}: kích thước nền khác khối HÌNH")
    else:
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
    drawn = 0
    if b["loai"] == "D":
        # Loại D: mọi lớp chữ đều phải được vẽ. Phân loại theo từ khóa trong "vị trí":
        #   thanh tiêu đề (không phải "dưới thanh tiêu đề") hoặc "trên cùng" -> chữ trong thanh
        #   "dưới thanh tiêu đề" -> trường thông tin (người nhận, người gửi, tiêu đề)
        #   "bong bóng" -> khung tin nhắn
        #   "góc dưới", "dưới cùng", "chân" -> chân (giờ gửi, chữ ký); có "phải" thì căn phải
        #   còn lại ("thân thư", "dòng N"...) -> các dòng thân thư căn trái
        def kind(x):
            p = x["pos"]
            if "dưới thanh tiêu đề" in p:
                return "send"
            if "bong bóng" in p:
                return "bub"
            if "trên cùng" in p or "thanh tiêu đề" in p or (p.split(",")[0].strip() == "trên" and x["size"] == "tiêu đề"):
                return "bar"
            if p.split(",")[0].strip() == "trên":
                return "send"
            if "thân thư" not in p and re.search(r"dòng \d", p) and not ("góc dưới" in p or "dưới cùng" in p):
                return "send"  # "dòng N" không thuộc thân thư = trường thông tin (người gửi, tiêu đề...)
            if "góc dưới" in p or "dưới cùng" in p or "chân" in p:
                return "foot"
            return "body"
        grp = {k: [x for x in L if kind(x) == k] for k in ("bar", "send", "bub", "foot", "body")}
        for s in [1.0 - 0.05 * i for i in range(0, 10)]:
            sz = lambda k: max(18, int(SIZE.get(k, 42) * s))
            gap = max(6, int(14 * s))
            bar_h = int(96 * s)
            h = bar_h + int(24 * s)
            h += sum(len(wrap(d, x["text"], font(sz(x["size"]), x["bold"]), W - 2 * pad))
                     * (sz(x["size"]) + gap) + 8 for x in grp["send"])
            if grp["send"] and grp["body"]:
                h += int(16 * s)
            h += sum(len(wrap(d, x["text"], font(sz(x["size"]), x["bold"]), W - 2 * pad))
                     * (sz(x["size"]) + gap) for x in grp["body"])
            if grp["bub"]:
                bf0 = font(sz("thân"), False)
                n0 = sum(len(wrap(d, x["text"], bf0, W - 2 * pad - 60)) for x in grp["bub"])
                h += n0 * (sz("thân") + gap) + 44
            h += sum(sz(x["size"]) + 14 for x in grp["foot"])
            if h <= H - pad // 2:
                break
        if h > H - pad // 2:
            raise ValueError(f"{b['tep']}: văn bản không vừa khung, cần tăng kích thước hoặc chia bố cục")
        sz = lambda k: max(18, int(SIZE.get(k, 42) * s))
        gap = max(6, int(14 * s))
        bar_h = int(96 * s)
        d.rectangle([0, 0, W, bar_h], fill=BAR)
        d.line([0, bar_h, W, bar_h], fill=LINE, width=2)
        for x in grp["bar"]:
            d.text((W / 2, bar_h / 2), x["text"], font=fit(d, x["text"], sz(x["size"]), x["bold"], W - 2 * pad), fill=INK, anchor="mm")
            drawn += 1
        y = bar_h + int(24 * s)
        for x in grp["send"]:
            f = font(sz(x["size"]), x["bold"])
            for line in wrap(d, x["text"], f, W - 2 * pad):
                d.text((pad, y), line, font=f, fill=INK)
                y += sz(x["size"]) + gap
            y += 8
            drawn += 1
        if grp["send"] and grp["body"]:
            d.line([pad, y, W - pad, y], fill=LINE, width=2)
            y += int(16 * s)
        for x in grp["body"]:
            f = font(sz(x["size"]), x["bold"])
            for line in wrap(d, x["text"], f, W - 2 * pad):
                if d.textlength(line, font=f) > W - 2 * pad:
                    raise ValueError(f"{b['tep']}: một từ dài hơn vùng chữ")
                d.text((pad, y), line, font=f, fill=INK)
                if x["ul"]:
                    w = d.textlength(line, font=f)
                    d.line([pad, y + f.size * 1.15, pad + w, y + f.size * 1.15], fill=INK, width=2)
                y += sz(x["size"]) + gap
            drawn += 1
        if grp["bub"]:
            bf = font(sz("thân"), False)
            maxw = W - 2 * pad - 60
            paras = [wrap(d, x["text"], bf, maxw) for x in grp["bub"]]
            lh = sz("thân") + gap
            n = sum(len(p) for p in paras)
            bh = n * lh + 44
            d.rounded_rectangle([pad, y, W - pad, y + bh], radius=26, fill=BUBBLE, outline=LINE, width=2)
            ty = y + 22
            for p in paras:
                for ln in p:
                    d.text((pad + 30, ty), ln, font=bf, fill=INK)
                    ty += lh
            drawn += len(grp["bub"])
        fy = H - pad // 2
        for x in reversed(grp["foot"]):
            f = fit(d, x["text"], sz(x["size"]), x["bold"], W - 2 * pad)
            if "phải" in x["pos"]:
                d.text((W - pad, fy), x["text"], font=f, fill=INK, anchor="rb")
            else:
                d.text((W / 2, fy), x["text"], font=f, fill=INK, anchor="mb")
            fy -= sz(x["size"]) + 14
            drawn += 1
    else:
        for x in top:
            f = txt(x)
            d.text((W / 2, y + SIZE["tiêu đề"] / 2 + 4), x["text"], font=f, fill=INK, anchor="mm")
            y += SIZE["tiêu đề"] + 30
        has_icon = any(re.search(r"biểu tượng", x["pos"]) for x in rows)
        foot_h = (SIZE["nhỏ"] + 30) if foot else 0
        if b["loai"] == "B":
            # Thông báo có thể ghi cả đoạn trong một lớp chữ, không chỉ các dòng ngắn.
            rows = [{**x, "text": "\n".join(wrap(d, x["text"], font(SIZE.get(x["size"], 42), x["bold"]), W - 2 * pad))}
                    for x in rows]
        units = [max(1, len(x["text"].split("\n"))) for x in rows]
        avail = (H * 2 / 3 if background else H) - y - pad - foot_h
        line_h = min(avail / max(sum(units), 1), 130 if b["loai"] == "C" else 76)
        if b["loai"] == "C":
            d.line([pad, y, W - pad, y], fill=LINE, width=2)
        for x, count in zip(rows, units):
            rh = line_h * count
            kind = next((k for k in ("nắng", "mưa", "mây") if "biểu tượng " + k in x["pos"]), None)
            left, price = split_price(x["text"]) if (b["loai"] == "C" and " : " not in x["text"]) else (x["text"], None)
            xl = pad
            if has_icon:
                if kind:
                    icon(d, kind, pad + 44, y + rh / 2, 30)
                xl = pad + 110
            # chữ không được cao quá ~62% chiều cao dòng, nếu không đường kẻ cắt qua chữ khi bảng nhiều dòng (hồi quy 2026-12-04, đề 0009 câu 42 có 9 dòng)
            f = fit(d, left, min(SIZE.get(x["size"], 42), max(24, int(line_h * 0.62))), x["bold"], (W - pad - xl) - (260 if price else 0), rh * .8)
            d.text((xl, y + rh / 2), left, font=f, fill=INK, anchor="lm")
            if price:
                d.text((W - pad, y + rh / 2), price, font=f, fill=INK, anchor="rm")
            if x["ul"]:
                box = d.multiline_textbbox((xl, y + rh / 2), left, font=f, anchor="lm", spacing=4)
                for i, line in enumerate(left.split("\n")):
                    w = d.textlength(line, font=f)
                    uy = box[1] + (i + 1) * f.size * 1.2
                    d.line([xl, uy, xl + w, uy], fill=INK, width=2)
            y += rh
            if b["loai"] == "C":
                d.line([pad, y, W - pad, y], fill=LINE, width=2)
        for x in foot:
            f = txt(x)
            d.text((W / 2, H - pad - SIZE["nhỏ"] / 2), x["text"], font=f, fill=INK, anchor="mm")
        drawn = len(top) + len(rows) + len(foot)  # bong bóng và "dưới thanh tiêu đề" chỉ vẽ ở loại D
    d.rectangle([1, 1, W - 2, H - 2], outline=LINE, width=3)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.save(out, "PNG", dpi=(300, 300))
    return drawn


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
        background = os.path.join(d, "images", "_background", b["tep"]) if b.get("ai") else None
        raw_background = os.path.join(d, "images", "_raw", b["tep"])
        if background and os.path.isfile(raw_background):
            from b7_make_scene_images import ad_background
            with Image.open(raw_background) as raw_image:
                prepared = ad_background(raw_image, b["w"], b["h"])
            os.makedirs(os.path.dirname(background), exist_ok=True)
            prepared.save(background, "PNG", dpi=(300, 300))
        drawn = render(b, os.path.join(out, b["tep"]), background=background)
        if drawn != len(b["layers"]):
            sys.exit(f"Câu {b['cau']} ({b['tep']}): chỉ vẽ {drawn}/{len(b['layers'])} lớp chữ; có lớp có 'vị trí' mà bố cục không hiểu. Sửa 'vị trí' trong de-nhap.md hoặc script.")
        print(f"  câu {b['cau']} loại {b['loai']}: {b['tep']} {b['w']}x{b['h']} ({drawn}/{len(b['layers'])} lớp chữ đã vẽ)")


if __name__ == "__main__":
    main()
