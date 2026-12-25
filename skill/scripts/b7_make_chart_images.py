#!/usr/bin/env python3
"""Bước 7b: dựng đồ thị và bảng số liệu (loại E) bằng code, dùng lại cho mọi đề. Không gọi AI.

  python3 skill/scripts/b7_make_chart_images.py <mã đề> [--cau 3,10] [--so-de <thư mục exams/pbt>] [--out <thư mục>]

Đọc các khối loại E trong de-nhap.md (khuôn ghi ở skill/SKILL.md, mục "Định dạng kịch bản"):

  [HÌNH | câu N | loại E | tệp ten.png | WxH px]
  Loại đồ thị: cột | đường | tròn | bảng
  Tiêu đề: <chữ>
  Đơn vị: <chữ, ví dụ %, 명, 원>              (tùy chọn)
  Trục ngang: <chữ>   Trục dọc: <chữ>          (tùy chọn; chỉ cột, đường)
  Chuỗi: <tên chuỗi 1> | <tên chuỗi 2> ...      (cột, đường, bảng: tên các cột giá trị; tròn: bỏ qua)
  Số liệu:
    <nhãn> | <giá trị 1> | <giá trị 2> ...
  Đáp án đúng: ...                              (câu có 4 đồ thị: đánh dấu phương án đúng)

Tất cả chữ và số lấy NGUYÊN VĂN từ khối; hình không tự thêm hay đổi số. Kiểm tra số liệu: mỗi hàng đủ số giá trị, giá trị là số; đồ thị tròn đơn vị %
thì tổng phải bằng 100 (sai lệch quá 0,5 thì dừng, mã thoát 2). Bảng màu theo standard/media-standard.md (navy #1F3A5F, xanh #4A7FB5, cam #E8943A,
vàng nhạt #F4E3A1; chữ #222222; nền trắng; khung #333333), thêm họa tiết để phân biệt được khi in đen trắng. Font Noto Sans CJK KR.
Xuất PNG RGB đúng WxH vào exams/pbt/<mã>/images/<tên tệp>. Cần: matplotlib, numpy.
"""
import argparse, glob, os, re, sys, textwrap, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
BD = "<!-- BẮT ĐẦU TỰ SINH -->"
HEAD = re.compile(r"^\[HÌNH \| câu (\d+) \| loại E \| tệp ([^\s|]+) \| (\d+)x(\d+) px\]")
INK, LINE = "#222222", "#333333"
COLORS = ["#1F3A5F", "#4A7FB5", "#E8943A", "#F4E3A1"]
HATCH = ["", "///", "...", "xx"]


class DataError(Exception):
    pass


def parse(text):
    if BD in text:
        text = text.split(BD)[0]
    blocks, cur, in_data = [], None, False
    for raw in text.split("\n"):
        l = raw.rstrip()
        m = HEAD.match(l)
        if m:
            cur = dict(cau=int(m.group(1)), tep=m.group(2), w=int(m.group(3)), h=int(m.group(4)), loai="", tieu_de="", don_vi="",
                       ngang="", doc="", chuoi=[], rows=[], layers=[])
            blocks.append(cur)
            in_data = False
            continue
        if l.startswith("```"):
            cur, in_data = None, False
            continue
        if cur is None:
            continue
        s = l.strip()
        if not s:
            in_data = False
            continue
        # Lớp chú thích là dữ liệu đề thi, không được bỏ khi vẽ đồ thị.
        import b7_make_text_images as text_images
        layer = text_images.LAYER.match(l)
        if layer:
            cur["layers"].append(dict(text=layer.group(2).replace("\\n", "\n"), pos=layer.group(3),
                                      size=layer.group(4), bold=layer.group(5).startswith("có"),
                                      ul=layer.group(6).startswith("có")))
            in_data = False
            continue
        if in_data and not re.match(r"^[A-Za-zÀ-ỹ ]+:", s):
            cur["rows"].append([c.strip() for c in s.split("|")])
            continue
        in_data = False
        for key, name in (("Loại đồ thị:", "loai"), ("Tiêu đề:", "tieu_de"), ("Đơn vị:", "don_vi"), ("Trục ngang:", "ngang"), ("Trục dọc:", "doc")):
            if s.startswith(key):
                cur[name] = s[len(key):].strip()
        if s.startswith("Chuỗi:"):
            cur["chuoi"] = [c.strip() for c in s[len("Chuỗi:"):].split("|") if c.strip()]
        if s.startswith("Số liệu:"):
            in_data = True
    return blocks


def validate(b):
    if b["loai"] not in ("cột", "đường", "tròn", "bảng"):
        raise DataError(f"câu {b['cau']}: 'Loại đồ thị' phải là cột, đường, tròn hoặc bảng (thấy '{b['loai']}')")
    if not b["rows"]:
        raise DataError(f"câu {b['cau']}: thiếu 'Số liệu'")
    n = len(b["rows"][0]) - 1
    if b["loai"] == "tròn":
        n = 1
    if b["loai"] != "tròn" and len(b["chuoi"]) != n:
        raise DataError(f"câu {b['cau']}: 'Chuỗi' có {len(b['chuoi'])} tên nhưng mỗi hàng có {n} giá trị")
    for r in b["rows"]:
        if len(r) != n + 1:
            raise DataError(f"câu {b['cau']}: hàng '{r[0]}' có {len(r) - 1} giá trị, cần {n}")
        if b["loai"] != "bảng":
            for v in r[1:]:
                try:
                    float(v.replace(",", ""))
                except ValueError:
                    raise DataError(f"câu {b['cau']}: giá trị '{v}' ở hàng '{r[0]}' không phải số")
    if b["loai"] == "tròn" and b["don_vi"] == "%":
        tot = sum(float(r[1].replace(",", "")) for r in b["rows"])
        if abs(tot - 100) > 0.5:
            raise DataError(f"câu {b['cau']}: đồ thị tròn đơn vị % có tổng {tot:g}, cần 100")


def font_setup():
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import font_manager as fm
    env = os.environ.get("NOTO_CJK_REGULAR")
    cand = ([env] if env else []) + glob.glob("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc") + \
        glob.glob("/usr/share/fonts/**/NotoSansCJK*Regular*", recursive=True) + glob.glob("/System/Library/Fonts/**/NotoSansCJK*Regular*", recursive=True) + \
        glob.glob(os.path.expanduser("~/Library/Fonts/NotoSansCJK*Regular*"))
    for p in cand:
        if p and os.path.exists(p):
            fm.fontManager.addfont(p)
            name = fm.FontProperties(fname=p).get_name()
            matplotlib.rcParams["font.family"] = name
            matplotlib.rcParams["axes.unicode_minus"] = False
            return
    sys.exit("Không thấy font Noto Sans CJK; cài font hoặc đặt biến NOTO_CJK_REGULAR")


def render_annotated(b, out):
    """Dành vùng riêng cho khảo sát/nguyên nhân; giữ nguyên chữ và số của khối E."""
    from PIL import Image, ImageDraw
    import b7_make_text_images as T
    W, H = b["w"], b["h"]
    page = Image.new("RGB", (W, H), "white")
    draw = ImageDraw.Draw(page)
    pad, gap = max(12, round(W * .035)), max(6, round(H * .012))
    scale = W / 1654
    groups = {"top": [], "bottom": []}
    if b["tieu_de"] and not any(
        "".join(layer["text"].split()) == "".join(b["tieu_de"].split())
        for layer in b["layers"]
    ):
        groups["top"].append(dict(text=b["tieu_de"], size="tiêu đề", bold=True, pos="trên giữa", ul=False))
    for layer in b["layers"]:
        groups["bottom" if "dưới" in layer["pos"] else "top"].append(layer)
    laid = {}
    for name, layers in groups.items():
        laid[name] = []
        for layer in layers:
            f = T.font(max(18, round(T.SIZE.get(layer["size"], 42) * scale)), layer["bold"])
            lines = T.wrap(draw, layer["text"], f, W - 2 * pad)
            if any(draw.textlength(line, font=f) > W - 2 * pad for line in lines):
                raise DataError(f"câu {b['cau']}: chú thích có từ dài hơn vùng chữ")
            laid[name].append((layer, f, lines, round(f.size * 1.4)))
    heights = {k: sum(len(lines) * lh + gap for _, _, lines, lh in rows) for k, rows in laid.items()}
    chart_y = pad + heights["top"]
    chart_h = H - chart_y - heights["bottom"] - pad
    if chart_h < H * .35:
        raise DataError(f"câu {b['cau']}: chú thích chiếm quá nhiều chỗ, không đủ vùng đồ thị")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with tempfile.TemporaryDirectory(dir=os.path.dirname(out)) as tmp:
        chart = os.path.join(tmp, "chart.png")
        render({**b, "layers": [], "tieu_de": "", "h": chart_h}, chart)
        with Image.open(chart) as inner:
            page.paste(inner.convert("RGB"), (0, chart_y))
    for name, start in (("top", pad), ("bottom", chart_y + chart_h)):
        y = start
        for layer, f, lines, lh in laid[name]:
            for line in lines:
                width = draw.textlength(line, font=f)
                x = (W - width) / 2 if "giữa" in layer["pos"] else pad
                draw.text((x, y), line, font=f, fill=INK)
                if layer["ul"]:
                    draw.line((x, y + f.size * 1.2, x + width, y + f.size * 1.2), fill=INK, width=2)
                y += lh
            y += gap
    draw.rectangle((1, 1, W - 2, H - 2), outline=LINE, width=3)
    page.save(out, "PNG", dpi=(300, 300))


def axis_scale(label):
    """Separate an explicit numeric range/step instruction from its label."""
    match = re.search(r"\s*\(([0-9.]+)\s*[–−-]\s*([0-9.]+),\s*bước\s*([0-9.]+)\)\s*$", label)
    if not match:
        return label, None
    low, high, step = map(float, match.groups())
    if high <= low or step <= 0:
        raise ValueError("Khoảng/chia trục không hợp lệ")
    return label[:match.start()].rstrip(), (low, high, step)


def render(b, out):
    validate(b)
    if b.get("layers"):
        return render_annotated(b, out)
    import matplotlib.pyplot as plt
    import numpy as np
    validate(b)
    font_setup()
    W, H = b["w"], b["h"]
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor="white")
    fs = max(10, H / 33)
    unit = b["don_vi"]
    labels = [r[0] for r in b["rows"]]
    if b["tieu_de"]:
        title = fig.suptitle(b["tieu_de"], fontsize=fs * 1.25, fontweight="bold", color=INK, y=0.97)
        fig.canvas.draw()
        title_box = title.get_window_extent(fig.canvas.get_renderer())
        if title_box.x0 < W * .025 or title_box.x1 > W * .975:
            # The annotation layout measures and wraps text without dropping it.
            plt.close(fig)
            return render_annotated({**b, "layers": b.get("layers", [])}, out)
    if b["loai"] == "bảng":
        ax = fig.add_axes([0.04, 0.04, 0.92, 0.80 if b["tieu_de"] else 0.92])
        ax.axis("off")
        head = [f"({unit})" if unit else ""] + b["chuoi"]
        cells = [[r[0]] + r[1:] for r in b["rows"]]
        # Keep descriptive table columns wide enough for Korean text.  Equal
        # widths caused the last column to touch or cross the right border in
        # dense tables (for example câu 64), which is a visual defect in the
        # exported exam image.  Wrap only the presentation; source wording is
        # unchanged.
        if len(head) == 3:
            cells = [[r[0], r[1], textwrap.fill(r[2], width=13, break_long_words=False)] for r in b["rows"]]
            col_widths = [0.20, 0.16, 0.64]
        else:
            col_widths = None
        tb = ax.table(cellText=cells, colLabels=head, cellLoc="center", colWidths=col_widths,
                      bbox=[0.02, max(0.1, 0.72 - 0.17 * len(cells)), 0.96, min(0.8, 0.17 * (len(cells) + 1))])
        tb.auto_set_font_size(False)
        tb.set_fontsize(fs)
        for (i, j), c in tb.get_celld().items():
            c.set_edgecolor(LINE)
            c.set_linewidth(1.2)
            c.get_text().set_color(INK)
            if i == 0:
                c.set_facecolor("#F4E3A1")
                c.get_text().set_fontweight("bold")
    elif b["loai"] == "tròn":
        ax = fig.add_axes([0.24, 0.12, 0.52, 0.70 if b["tieu_de"] else 0.8])
        vals = [float(r[1].replace(",", "")) for r in b["rows"]]
        cols = [COLORS[i % 4] for i in range(len(vals))]
        label_width = max(4, int(W * .26 / (fs * 100 / 72)))
        pie_labels = [textwrap.fill(f"{l} {r[1]}{unit}", width=label_width, break_on_hyphens=False)
                      for l, r in zip(labels, b["rows"])]
        w, _ = ax.pie(vals, colors=cols, startangle=90, counterclock=False, wedgeprops=dict(edgecolor=LINE, linewidth=1.5),
                      labels=pie_labels, labeldistance=1.4, textprops=dict(fontsize=fs, color=INK))
        for k, wd in enumerate(w):
            wd.set_hatch(HATCH[k % 4])
        ax.set_aspect("equal")
    else:
        ns = len(b["chuoi"])
        bottom = 0.11 + (0.07 if b["ngang"] else 0) + (0.09 if ns > 1 else 0)
        label_width = max(3, int(W * .86 / len(labels) / (fs * 100 / 72) * .85))
        tick_labels = [textwrap.fill(l, width=label_width, break_on_hyphens=False) for l in labels]
        label_height = max(t.count("\n") + 1 for t in tick_labels) * fs * 100 / 72 * 1.2
        bottom = max(bottom, (label_height + (fs * 1.8 if b["ngang"] else 10)
                              + (fs * 1.8 if ns > 1 else 0) + 16) / H)
        top = 0.84 if b["tieu_de"] else 0.94
        ax = fig.add_axes([0.11, bottom, 0.86, top - bottom - (0.04 if (b["doc"] or unit) else 0)])
        data = np.array([[float(v.replace(",", "")) for v in r[1:]] for r in b["rows"]])
        x = np.arange(len(labels))
        if b["loai"] == "cột":
            bw = 0.8 / ns
            for k in range(ns):
                bars = ax.bar(x - 0.4 + bw * (k + .5), data[:, k], bw * 0.92, color=COLORS[k % 4], edgecolor=LINE, linewidth=1.2,
                              hatch=HATCH[k % 4], label=b["chuoi"][k])
                for r_, v in zip(bars, data[:, k]):
                    ax.text(r_.get_x() + r_.get_width() / 2, r_.get_height(), f"{v:g}", ha="center", va="bottom", fontsize=fs * .8, color=INK)
        else:
            for k in range(ns):
                ax.plot(x, data[:, k], marker=["o", "s", "^", "D"][k % 4], color=COLORS[k % 4] if k % 4 != 3 else "#B59B2E", linewidth=2.4,
                        markersize=8, label=b["chuoi"][k])
                for xi, v in zip(x, data[:, k]):
                    # A label above a low point can be struck by another series' marker.
                    clearance = (8 + fs * .8 + 4) * fig.dpi / 72
                    pixels_per_unit = ax.bbox.height / (data.max() * 1.18 or 1)
                    below = any(0 < other - v < clearance / pixels_per_unit for other in data[xi])
                    ax.annotate(f"{v:g}", (xi, v), textcoords="offset points",
                                xytext=(0, -8 if below else 8), va="top" if below else "bottom",
                                ha="center", fontsize=fs * .8, color=INK)
        ax.set_xticks(x)
        ax.set_xticklabels(tick_labels, fontsize=fs, color=INK)
        ax.tick_params(axis="y", labelsize=fs * .85, colors=INK)
        vertical_label, scale = axis_scale(b["doc"])
        if scale:
            low, high, step = scale
            if data.min() < low or data.max() > high:
                raise ValueError("Số liệu nằm ngoài khoảng trục đã khai báo")
            ax.set_ylim(low, high)
            ax.set_yticks(np.arange(low, high + step * .001, step))
        else:
            ax.set_ylim(0, data.max() * 1.18)
        ax.yaxis.grid(True, color="#BBBBBB", linewidth=0.8)
        ax.set_axisbelow(True)
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
        for sp in ("left", "bottom"):
            ax.spines[sp].set_color(LINE)
        yl = vertical_label + (f" ({unit})" if unit else "") if vertical_label else (f"({unit})" if unit else "")
        if yl:
            ax.text(0, 1.03, yl, transform=ax.transAxes, fontsize=fs * .9, color=INK, ha="left", va="bottom")
        if b["ngang"]:
            ax.set_xlabel(b["ngang"], fontsize=fs * .9, color=INK)
        if ns > 1:
            hs, ls = ax.get_legend_handles_labels()
            fig.legend(hs, ls, loc="lower center", ncol=ns, frameon=False, fontsize=fs * .9, bbox_to_anchor=(0.5, 0.01))
    fig.add_artist(plt.Rectangle((0.003, 0.003), 0.994, 0.994, fill=False, edgecolor=LINE, linewidth=2, transform=fig.transFigure))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    fig.savefig(out, dpi=100, facecolor="white", format="png")
    plt.close(fig)
    from PIL import Image
    im = Image.open(out).convert("RGB")
    if im.size != (W, H):
        im = im.resize((W, H))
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
        print("Không có khối [HÌNH] loại E (đề này không dùng đồ thị).")
        return
    for b in blocks:
        try:
            render(b, os.path.join(out, b["tep"]))
        except DataError as e:
            print("LỖI SỐ LIỆU:", e)
            sys.exit(2)
        print(f"  câu {b['cau']} loại E ({b['loai']}): {b['tep']} {b['w']}x{b['h']}")


if __name__ == "__main__":
    main()
