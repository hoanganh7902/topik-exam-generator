#!/usr/bin/env python3
"""Dựng thumbnail Sổ tay từ ảnh mẫu của người dùng (mau-goc.png, 1344x756).

  PYTHONPATH=.runtime/topik-macos-py39/lib /usr/bin/python3 outputs/cam-nang-topik/thumb-demo/dung_thumb.py "<dạng câu>" <ra.png> [mau.png] ["Cấp N"] [xanh]

Việc làm trên mẫu:
  1. Xóa dòng phụ đề cũ và danh sách gạch đầu dòng.
  2. Viết dạng câu của bài vào thanh phụ đề (tự co chữ, xuống hai dòng nếu quá dài).
  3. Căn đều khoảng cách dọc giữa 4 khối bên trái: nhãn, tiêu đề, thanh dạng câu, nút.
  4. Thay mũ tốt nghiệp bằng logo Miwiz.
Nền được dựng lại bằng nội suy theo cột (không vá màu phẳng) nên không lộ khung.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = __file__.rsplit("/", 1)[0]
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

# Toạ độ đo trên mẫu 1344x756
PILL = (76, 133)          # nhãn MIWIZ • NỀN TẢNG ÔN THI THÔNG MINH (giữ nguyên chỗ)
TITLE = (141, 332)        # hai dòng SỔ TAY / ÔN THI TOPIK II
TITLE_X = (66, 683)
OLD_BAR = (340, 626)      # thanh phụ đề cũ + danh sách gạch đầu dòng
CTA = (644, 709)          # nút NHẬN NGAY SỔ TAY (giữ nguyên chỗ)
LEFT = 78                 # lề trái chung của nhãn, thanh dạng câu, nút
BAR_W = 452               # bằng bề rộng nhãn
CAP = (1176, 152, 1296, 250)   # vùng mũ tốt nghiệp
LOGO_SRC = (1096, 30, 1312, 74)   # chỉ mũ + chữ miwiz, bỏ dòng khẩu hiệu quá nhỏ


def erase_vertical(a, x0, x1, ytop, ybot):
    """Xóa vùng [x0,x1)x(ytop,ybot) bằng nội suy dọc giữa hai hàng sạch ngay trên/dưới."""
    top = a[ytop - 1, x0:x1].astype(float)
    bot = a[ybot + 1, x0:x1].astype(float)
    n = ybot - ytop + 1
    for i in range(n):
        t = (i + 1) / (n + 1)
        a[ytop + i, x0:x1] = (top * (1 - t) + bot * t).round().astype(np.uint8)


def erase_horizontal(a, x0, x1, y0, y1):
    left = a[y0:y1, x0 - 2].astype(float)
    right = a[y0:y1, x1 + 1].astype(float)
    n = x1 - x0
    for i in range(n):
        t = (i + 1) / (n + 1)
        a[y0:y1, x0 + i] = (left * (1 - t) + right * t).round().astype(np.uint8)


def alpha_from_bg(fg, bg, lo=10, hi=60):
    d = np.abs(fg.astype(int) - bg.astype(int)).max(axis=2)
    return np.clip((d - lo) / (hi - lo), 0, 1)


def paste_alpha(base, fg, bg, x, y):
    h, w = fg.shape[:2]
    al = alpha_from_bg(fg, bg)[..., None]
    region = base[y:y + h, x:x + w].astype(float)
    base[y:y + h, x:x + w] = (fg * al + region * (1 - al)).round().astype(np.uint8)


def wrap(draw, text, font, maxw):
    if draw.textlength(text, font=font) <= maxw:
        return [text]
    words, lines, cur = text.split(" "), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def fit_text(text, maxw):
    """Một dòng nếu vừa; không thì tách phần '(Nghe 21–36)' xuống dòng riêng; cuối cùng mới ngắt theo từ."""
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    def fits(t, size):
        return probe.textlength(t, font=ImageFont.truetype(FONT, size)) <= maxw
    for size in (32, 30):   # một dòng chỉ khi chữ còn to; nhỏ hơn thì tách phần (Nghe …) xuống dòng riêng
        if fits(text, size):
            return ImageFont.truetype(FONT, size), [text]
    if " (" in text:
        main_part, rest = text.split(" (", 1)
        rest = "(" + rest
        for size in (30, 28, 26, 24, 22):
            if fits(main_part, size) and fits(rest, size):
                return ImageFont.truetype(FONT, size), [main_part, rest]
    f = ImageFont.truetype(FONT, 24)
    return f, wrap(probe, text, f, maxw)


def main():
    text = sys.argv[1]
    out = sys.argv[2]
    mau = sys.argv[3] if len(sys.argv) > 3 else HERE + "/mau-goc.png"
    src = np.array(Image.open(mau).convert("RGB"))
    a = src.copy()

    # --- 1. xóa thanh phụ đề cũ + danh sách gạch đầu dòng (nội suy dọc, không đụng tiêu đề và thẻ bên phải)
    erase_vertical(a, 0, 576, OLD_BAR[0], OLD_BAR[1])

    # --- 2. bố cục đều: nhãn + tiêu đề là một cụm đầu trang; thanh dạng câu nằm giữa tiêu đề và nút, hai khoảng bằng nhau
    font, lines = fit_text(text, BAR_W - 40)
    cap_txt = sys.argv[4].upper() if len(sys.argv) > 4 else None     # ví dụ "Cấp 1" → dòng CẤP 1 phía trên
    xanh = len(sys.argv) > 5 and sys.argv[5] == "xanh"               # TOPIK I: thanh đổi sang tông xanh như mẫu
    fcap = ImageFont.truetype(FONT, 24)
    asc0, desc0 = font.getmetrics()
    block0 = (asc0 + desc0) * len(lines) + 4 * (len(lines) - 1)
    cap_h = (sum(fcap.getmetrics()) + 8) if cap_txt else 0
    bar_h = max(66, round(block0 + cap_h + 36)) if cap_txt else {1: 66, 2: 100}.get(len(lines), 134)
    gap = ((CTA[0] - TITLE[1]) - bar_h) / 2.0
    new_by = round(TITLE[1] + gap)
    new_ty, title_h = TITLE[0], TITLE[1] - TITLE[0] + 1

    img = Image.fromarray(a)

    # --- 4. thanh dạng câu: gradient hồng → cam, góc bo, chữ trắng căn giữa
    bar = Image.new("RGB", (BAR_W, bar_h))
    bd = ImageDraw.Draw(bar)
    ca, cb = (243, 100, 106), (251, 131, 81)
    if xanh:
        ca, cb = (29, 136, 154), (45, 173, 160)          # đo trên thanh phụ đề của ảnh mẫu xanh gốc (mau-goc-t1-that.png)
    for x in range(BAR_W):
        t = x / (BAR_W - 1)
        bd.line([(x, 0), (x, bar_h)], fill=tuple(round(ca[i] + (cb[i] - ca[i]) * t) for i in range(3)))
    mask = Image.new("L", (BAR_W, bar_h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, BAR_W - 1, bar_h - 1), radius=bar_h // 2 if bar_h < 70 else 30, fill=255)
    img.paste(bar, (LEFT, new_by), mask)
    d = ImageDraw.Draw(img)
    asc, desc = font.getmetrics()
    lh = asc + desc
    block = lh * len(lines) + 4 * (len(lines) - 1)
    y = new_by + (bar_h - block - cap_h) / 2 - 2
    if cap_txt:
        wc = d.textlength(cap_txt, font=fcap)
        d.text((LEFT + (BAR_W - wc) / 2, y), cap_txt, font=fcap, fill=(232, 255, 249) if xanh else (255, 238, 230))
        y += cap_h
    for ln in lines:
        w = d.textlength(ln, font=font)
        d.text((LEFT + (BAR_W - w) / 2, y), ln, font=font, fill=(255, 255, 255))
        y += lh + 4

    # --- 5. thay mũ tốt nghiệp bằng logo Miwiz
    arr = np.array(img)
    cx0, cy0, cx1, cy1 = CAP
    erase_vertical(arr, cx0, cx1, cy0, cy1)
    lx0, ly0, lx1, ly1 = LOGO_SRC
    logo = Image.fromarray(src[ly0:ly1, lx0:lx1])
    cream = src[ly0 + 2, lx0 + 2].astype(int)       # màu nền quanh logo gốc
    lw = 140
    lh2 = round(lw * logo.height / logo.width)
    logo = logo.resize((lw, lh2), Image.LANCZOS)
    lg = np.array(logo)
    px = 1178
    py = (cy0 + cy1) // 2 - lh2 // 2
    al = alpha_from_bg(lg, np.broadcast_to(cream, lg.shape), lo=8, hi=70)[..., None]
    region = arr[py:py + lh2, px:px + lw].astype(float)
    arr[py:py + lh2, px:px + lw] = (lg * al + region * (1 - al)).round().astype(np.uint8)

    Image.fromarray(arr).save(out)
    print(f"nhãn {PILL[0]}-{PILL[1]} | tiêu đề {new_ty}-{new_ty + title_h} | thanh {new_by}-{new_by + bar_h} | nút {CTA[0]}-{CTA[1]}")
    print(f"khoảng cách: tiêu đề→thanh {new_by - (new_ty + title_h)}, thanh→nút {CTA[0] - (new_by + bar_h)}")


if __name__ == "__main__":
    main()
