#!/usr/bin/env python3
"""Bước 8: ghép PDF đề thi, đáp án và script Nghe từ de-nhap.md + images (TOPIK I và II; TOPIK II xuất HAI tệp đề như đề thật: de-thi-nghe-viet.pdf (Nghe + Viết) và de-thi-doc.pdf (Đọc), kèm dap-an-nghe-viet.pdf, dap-an-doc.pdf).

  python3 skill/scripts/b8_build_pdf.py <mã đề> [--so-de <thư mục exams/pbt>] [--out <thư mục>]

Đầu vào: exams/pbt/<mã>/de-nhap.md (phần trước kịch bản tự sinh), khung.tsv, images/*.png.
Đầu ra (exams/pbt/<mã>/pdf/):
  de-thi.pdf       đề in: A4, câu lệnh, <보기>, đoạn văn, phương án, hình (đúng kích thước media-standard 2.6); KHÔNG đáp án, nhãn nhiễu, kịch bản
  dap-an.pdf       bảng đáp án và điểm từng câu, tổng điểm Nghe, Đọc, cả đề
  script-nghe.pdf  lời đọc của từng câu Nghe (khối [VOICE]) kèm đáp án
Font Noto Sans CJK KR: trích tập con theo đúng ký tự dùng, đổi sang TrueType rồi nhúng (ReportLab không nhúng được CFF). Kiểm: đáp án và điểm trong de-nhap.md
phải khớp khung.tsv; mọi hình trong khối [HÌNH] phải có tệp; ký tự thiếu glyph được báo; đề in không được chứa chữ Việt của ghi chú soạn.
Cần: reportlab, fontTools, Pillow.
"""
import argparse, csv, io, os, re, sys
from xml.sax.saxutils import escape as xesc

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import t2num as T  # noqa: E402
BD = "<!-- BẮT ĐẦU TỰ SINH -->"
NHOM = re.compile(r"^##\s+Nhóm\s+(\d+)(?:\s*[–-]\s*(\d+))?\s*$")
PHAN = re.compile(r"^#\s+PHẦN\s+(NGHE|VIẾT|ĐỌC)\b", re.I)
VIET_LABEL = re.compile(r"^(?:Văn bản(?:\s*/\s*Tài liệu\s*/\s*Đề)?|Tài liệu|Đề)\s*:\s*")
CAU = re.compile(r"^###\s+câu\s+(\d+)\s*\(([^)]*)\)")
HINH = re.compile(r"^\[HÌNH \| câu (\d+) \| loại ([A-E]) \| tệp ([^\s|]+) \| (\d+)x(\d+) px\]")
OPT = re.compile(r"([①②③④❶❷❸❹])\s*(.*?)(?=\s*[①②③④❶❷❸❹]|\s*$)")
SKIP = ("Giải thích", "**Giải thích", "Nhiễu", "Loại chỗ trống:", "[VIẾT", "**Câu giới thiệu",  "Ghi chú", "Đáp án đúng", "Chiến lược", "Mỗi câu:", "Mỗi nhóm", "Trạng thái", "Phạm trù", "Hình dùng chung")
CIRC = "①②③④"
SCALE_TRANH, SCALE_VAN_BAN = 1.0, 1.25     # 300 ppi nhân hệ số: tranh theo media-standard 2.6, hình chữ phóng nhẹ cho dễ đọc
RENDERER_TEXT = "Ý chính Viết Barem mức A-F × 채점 기준 등급 내용 및 과제 수행 글의 전개 언어 사용 문맥 맞춤법 격식 각 문항 빈칸 한 문장"


# ---------------------------------------------------------------- phân tích
def parse(text, loai="T1"):
    if BD in text:
        text = text.split(BD)[0]
    if loai == "T2":
        # A writing block can include its model response inside one code fence.
        # Feed those lines through the same section parser as unfenced writing;
        # image/voice fences keep their own handling below.
        text = re.sub(r"(?ms)^```[^\n]*\n(\[VIẾT[^\n]*\n.*?)^```[ \t]*$", r"\1", text)
    lines = text.split("\n")
    groups, g, c, fence, fbuf = [], None, None, None, []
    mode = None          # None | 'boki' | 'passage'
    unfenced_image = False
    part = None          # TOPIK II: nghe | viet | doc theo dòng '# PHẦN ...'
    vsec = None          # phần Viết: None (đề) | 'mau' | 'loi' | 'y'
    for raw in lines:
        l = raw.rstrip()
        pm = PHAN.match(l) if fence is None else None
        if pm:
            part = T.part_of(pm.group(1)) if loai == "T2" else None
            g = None; c = None; mode = None; unfenced_image = False; vsec = None
            continue
        m = NHOM.match(l)
        if m:
            unfenced_image = False
            dl = T.DOC_OFFSET if part == "doc" else 0      # TOPIK II: de-nhap.md dùng số phẳng, đề in hiện số thật
            g = dict(a=int(m.group(1)) - dl, b=int(m.group(2) or m.group(1)) - dl, lenh="", boki=[], passage=[], imgs=[], items=[], skipped=[], part=part)
            groups.append(g); c = None; mode = None; fence = None; vsec = None
            continue
        if g is None:
            continue
        m = CAU.match(l)
        if m and not fence:
            unfenced_image = False
            hd = m.group(2)
            da = re.search(r"đáp án\s*([①②③④])", hd)
            pt = re.search(r"(\d+)점", hd)
            c = dict(n=int(m.group(1)) - (T.DOC_OFFSET if part == "doc" else 0), diem=int(pt.group(1)) if pt else None, dap_an=da.group(1) if da else None,
                     lenh="", stem=[], opts=[], imgs=[], voice=[], part=part, mau=[], y=[])
            g["items"].append(c); mode = None; vsec = None
            continue
        if l.strip().startswith("```"):
            if fence is None:
                fence = "?"; fbuf = []
            else:
                kind = fbuf[0] if fbuf else ""
                tgt = c if c is not None else g
                if kind.startswith("[HÌNH"):
                    hm = HINH.match(kind)
                    if hm:
                        image_n = int(hm.group(1)) - (T.DOC_OFFSET if part == "doc" else 0)
                        tgt = next((item for item in g["items"] if item["n"] == image_n), g)
                        tgt["imgs"].append(dict(tep=hm.group(3), loai=hm.group(2), w=int(hm.group(4)), h=int(hm.group(5))))
                elif kind.startswith("[VOICE") and c is not None:
                    c["voice"] = fbuf[1:]
                elif kind.startswith("[VOICE") and c is None:
                    g.setdefault("voice_g", fbuf[1:])
                fence = None
            continue
        if fence is not None:
            fbuf.append(l)
            continue
        s = l.strip()
        hm = HINH.match(s)
        if hm:
            image_n = int(hm.group(1)) - (T.DOC_OFFSET if part == "doc" else 0)
            tgt = next((item for item in g["items"] if item["n"] == image_n), g)
            tgt["imgs"].append(dict(tep=hm.group(3), loai=hm.group(2), w=int(hm.group(4)), h=int(hm.group(5))))
            unfenced_image = True
            continue
        if unfenced_image:
            if not s or l.startswith((" ", "\t")) or s.startswith((
                "Phần AI", "Lớp chữ", "Cấu trúc", "Đáp án đúng", "Chiến lược",
                "Loại đồ thị:", "Tiêu đề:", "Đơn vị:", "Trục ngang:", "Trục dọc:", "Chuỗi:", "Số liệu:"
            )):
                continue
            unfenced_image = False
        if part == "viet" and c is not None and s:
            if s.startswith(("Ghi chú", "Barem:", "Giải thích", "**Giải thích")):
                continue
            if s.startswith("Đáp án mẫu:"):
                vsec = "mau"; continue
            if s.startswith("Lỗi thường gặp:"):
                vsec = "loi"; continue
            if s.startswith("Ý chính"):
                vsec = "y"; continue
            if vsec == "mau":
                c["mau"].append(s); continue
            if vsec == "y":
                c["y"].append(s.lstrip("-•· ").strip()); continue
            if vsec == "loi":
                continue
            command_label = next((label for label in ("Câu lệnh:", "**Câu lệnh:**") if s.startswith(label)), None)
            if command_label:
                if not g["lenh"]:
                    c["lenh"] = s[len(command_label):].strip()      # đã có câu lệnh của nhóm thì không in lại
                continue
            s = VIET_LABEL.sub("", s)
            if not s:
                continue
            if re.match(r"\(?(?:xem )?(?:hai )?hình\b", s, re.I):
                continue        # ghi chú soạn: hình thật được in từ khối [HÌNH]
            if not s.startswith("---") and not s.startswith("<!--") and not s.startswith("["):
                c["stem"].append(s)
                continue
        if not s or s.startswith("---") or s.startswith("<!--"):
            if mode == "boki" and (not s or s.startswith("---")):
                mode = None
            if s.startswith("---"):
                mode = None
            continue
        if s.startswith(SKIP):
            mode = None
            continue
        tgt = c if c is not None else g
        label = next((prefix for prefix in ("**Câu lệnh:**", "**Câu hỏi:**") if s.startswith(prefix)), None)
        if label:
            tgt["lenh"] = s[len(label):].strip(); mode = None
            continue
        if s.startswith("**Đoạn văn"):
            mode = "passage"
            continue
        if s == "<보기>":
            mode = "boki"
            g["boki"] = []
            continue
        if mode == "boki" and c is None:
            g["boki"].append(s)
            continue
        if "①" in s and "②" in s and "③" in s:
            tgt = c if c is not None else g
            if c is not None:
                c["opts"] = OPT.findall(s)
            elif g["boki"] is not None:
                g["boki"].append(s)
            continue
        if c is None:
            if mode == "passage" or re.search(r"[가-힣]", s):
                g["passage"].append(s)
                mode = "passage"
            else:
                g["skipped"].append(s)
            continue
        c["stem"].append(s)
    for group in groups:
        for item in group["items"]:
            # Tranh và bốn đồ thị lựa chọn đã có số phương án ở lưới hình;
            # dòng giữ chỗ bằng chữ không phải một hàng đáp án để in.
            if (any(im["loai"] == "A" for im in item["imgs"])
                    or (len(item["imgs"]) == 4 and all(im["loai"] == "E" for im in item["imgs"]))):
                item["opts"] = []
    return groups


# ---------------------------------------------------------------- font
def cff_to_ttf(font):
    from fontTools.pens.cu2quPen import Cu2QuPen
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    from fontTools.ttLib import newTable
    order = font.getGlyphOrder()
    gs = font.getGlyphSet()
    quad = {}
    for name in order:
        pen = TTGlyphPen(gs)
        gs[name].draw(Cu2QuPen(pen, 1.0, reverse_direction=True))
        quad[name] = pen.glyph()
    font["loca"] = newTable("loca")
    font["glyf"] = glyf = newTable("glyf")
    glyf.glyphOrder = order
    glyf.glyphs = quad
    del font["CFF "]
    if "VORG" in font:
        del font["VORG"]
    glyf.compile(font)
    hmtx = font["hmtx"]
    for name, gl in glyf.glyphs.items():
        if hasattr(gl, "xMin"):
            hmtx[name] = (hmtx[name][0], gl.xMin)
    font["maxp"] = mp = newTable("maxp")
    mp.tableVersion = 0x00010000
    mp.maxZones = 1
    for k in ("maxTwilightPoints", "maxStorage", "maxFunctionDefs", "maxInstructionDefs", "maxStackElements", "maxSizeOfInstructions"):
        setattr(mp, k, 0)
    mp.maxComponentElements = max((len(g.components) if hasattr(g, "components") else 0) for g in glyf.glyphs.values())
    mp.compile(font)
    post = font["post"]
    post.formatType = 2.0
    post.extraNames = []
    post.mapping = {}
    post.glyphOrder = order
    font.sfntVersion = "\000\001\000\000"


def font_bytes(bold, chars):
    from fontTools import subset
    from fontTools.ttLib import TTFont, TTCollection
    import b7_make_text_images as T
    p = T.find_font(bold)
    if p.lower().endswith(".ttc"):
        coll = TTCollection(p)
        font = next((f for f in coll.fonts if "KR" in (f["name"].getDebugName(1) or "")), coll.fonts[1])
    else:
        font = TTFont(p)
    opts = subset.Options()
    opts.layout_features = ["kern"]
    opts.notdef_outline = True
    opts.name_IDs = ["*"]
    opts.hinting = False
    sb = subset.Subsetter(opts)
    sb.populate(unicodes=[ord(c) for c in set(chars) | set(RENDERER_TEXT) | set(map(chr, range(32, 127)))])
    sb.subset(font)
    cmap = font.getBestCmap()
    missing = sorted(c for c in set(chars) if ord(c) > 126 and ord(c) not in cmap and not c.isspace())
    if "CFF " in font:
        cff_to_ttf(font)
    buf = io.BytesIO()
    font.save(buf)
    return buf.getvalue(), missing


def setup_fonts(chars):
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    miss_all = set()
    for name, bold in (("KR", False), ("KR-B", True)):
        data, missing = font_bytes(bold, chars)
        pdfmetrics.registerFont(TTFont(name, io.BytesIO(data)))
        miss_all |= set(missing)
    pdfmetrics.registerFontFamily("KR", normal="KR", bold="KR-B", italic="KR", boldItalic="KR-B")
    return miss_all


# ---------------------------------------------------------------- dựng PDF
def esc(s):
    s = xesc(s)
    s = re.sub(r"\*\*([^*\n]+)\*\*", r"<b>\1</b>", s)
    # Các agent cũng đánh dấu phần gạch chân bằng cặp __ trong bản nháp Markdown.
    # Không đụng chuỗi ____ dành cho lượt trả lời còn trống.
    s = re.sub(r"__([^_\n]+)__", r"<u>\1</u>", s)
    for t in ("u", "b"):
        s = s.replace(f"&lt;{t}&gt;", f"<{t}>").replace(f"&lt;/{t}&gt;", f"</{t}>")
    # Preserve the writing field's width and keep its marker/parentheses on one
    # line even with the CJK line-breaking style used by the exam paragraphs.
    s = re.sub(r"([㉠㉡]?)\(([ \t]{3,})\)",
               lambda m: "<nobr>" + m.group(1) + "(" + "&nbsp;" * len(m.group(2)) + ")</nobr>", s)
    return s


def build(groups, khung, d, out_dir, ma_de, loai="T1"):
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    from reportlab.lib import colors
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether,
                                    PageBreak, CondPageBreak)
    t2 = loai == "T2"
    TK = "TOPIK II" if t2 else "TOPIK I"
    W, H = A4
    ink = colors.HexColor("#222222")
    body = ParagraphStyle("b", fontName="KR", fontSize=10.5, leading=18, textColor=ink)
    small = ParagraphStyle("s", parent=body, fontSize=9, leading=13, textColor=colors.HexColor("#555555"))
    lenh = ParagraphStyle("l", parent=body, fontName="KR-B", spaceBefore=8, spaceAfter=4)
    title = ParagraphStyle("t", parent=body, fontName="KR-B", fontSize=20, leading=28, alignment=1)
    sec = ParagraphStyle("sec", parent=body, fontName="KR-B", fontSize=14, leading=22, spaceBefore=6, spaceAfter=6)
    qn = ParagraphStyle("q", parent=body, fontName="KR-B")
    optst = ParagraphStyle("o", parent=body, leftIndent=0)
    tw = W - 40 * mm
    img_dir = os.path.join(d, "images")

    def img(info, scale):
        p = os.path.join(img_dir, info["tep"])
        if not os.path.exists(p):
            raise FileNotFoundError(p)
        return Image(p, width=info["w"] / 300 * 72 * scale, height=info["h"] / 300 * 72 * scale)

    def img_flow(imgs):
        if not imgs:
            return []
        if imgs[0]["loai"] == "A" or (len(imgs) == 4 and all(im["loai"] == "E" for im in imgs)):
            # Large source charts must fit the same two-column area as scenes.
            scale = min(SCALE_TRANH, (tw / 2 - 14) / (max(im["w"] for im in imgs) / 300 * 72))
            cells = [[Paragraph(CIRC[i], body), img(im, scale)] for i, im in enumerate(imgs)]
            cw = max(im["w"] for im in imgs) / 300 * 72 * scale + 14
            rows = []
            for i in range(0, len(cells), 2):
                pair = cells[i:i + 2]
                rows.append([c[0] for c in pair])
                rows.append([c[1] for c in pair])
            t = Table(rows, colWidths=[cw] * 2, hAlign="LEFT")
            t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
            return [Spacer(1, 4), t, Spacer(1, 6)]
        return [Spacer(1, 4)] + [x for im in imgs for x in (img(im, SCALE_VAN_BAN), Spacer(1, 4))]

    def opts_flow(opts):
        if not opts:
            return []
        txt = [f"{m} {esc(t)}" for m, t in opts]
        mx = max(len(t) for _, t in opts)
        if mx <= 7:
            t = Table([[Paragraph(x, optst) for x in txt]], colWidths=[tw / 4] * 4, hAlign="LEFT")
        elif mx <= 24:
            t = Table([[Paragraph(txt[0], optst), Paragraph(txt[1], optst)], [Paragraph(txt[2], optst), Paragraph(txt[3], optst)]], colWidths=[tw / 2] * 2, hAlign="LEFT")
        else:
            t = Table([[Paragraph(x, optst)] for x in txt], colWidths=[tw], hAlign="LEFT")
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 4), ("TOPBOTTOMPADDING", (0, 0), (-1, -1), 0)]))
        return [t]

    def box(paras):
        t = Table([[paras]], colWidths=[tw], hAlign="LEFT")
        t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.8, colors.HexColor("#333333")), ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                               ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
        return t

    def head_flow(g, nghe):
        fl = []
        if g["lenh"]:
            q = f"{g['a']}~{g['b']}" if g["a"] != g["b"] else str(g["a"])
            fl.append(Paragraph(f"※ [{q}] {esc(g['lenh'])}", lenh))
        if g["boki"]:
            ps = [Paragraph("&lt;보기&gt;", qn)]
            opts = [x for x in g["boki"] if "①" in x or "❶" in x]
            for x in g["boki"]:
                if x in opts:
                    ps += [Paragraph("&nbsp;&nbsp;&nbsp;".join(f"{m} {esc(t)}" for m, t in OPT.findall(x)), body)]
                else:
                    ps.append(Paragraph(esc(x), body))
            fl.append(box(ps))
            fl.append(Spacer(1, 6))
        if g["passage"]:
            fl.append(box([Paragraph(esc(x), body) for x in g["passage"]]))
            fl.append(Spacer(1, 6))
        fl += img_flow(g["imgs"])
        return fl

    def cau_flow(c, nghe):
        fl = [Paragraph(f"<b>{c['n']}.</b>" + (f" {esc(c['lenh'])}" if c["lenh"] else ""), body)] if (c["lenh"] or c["stem"] or not nghe) else [Paragraph(f"<b>{c['n']}.</b>", body)]
        for s in c["stem"]:
            if s.startswith(">"):                      # câu cần chèn (trích dẫn Markdown): đặt trong khung
                fl.append(box([Paragraph(esc(s.lstrip("> ").strip()), body)]))
                fl.append(Spacer(1, 4))
            else:
                fl.append(Paragraph(esc(s), body))
        fl += img_flow(c["imgs"])
        fl += opts_flow(c["opts"])
        if c.get("part") == "viet":
            fl += viet_vung(c["n"])
        fl.append(Spacer(1, 8))
        return fl

    def viet_vung(n):
        """Vùng làm bài của phần Viết: 51-52 hai ô ㉠ ㉡; 53 và 54 một khung trống đúng cỡ."""
        if n in (51, 52):
            rows = [[Paragraph(m, body), ""] for m in ("㉠", "㉡")]
            t = Table(rows, colWidths=[10 * mm, tw - 10 * mm], rowHeights=[16 * mm, 16 * mm], hAlign="LEFT")
        else:
            t = Table([[""]], colWidths=[tw], rowHeights=[(60 if n == 53 else 110) * mm], hAlign="LEFT")
        t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#777777")), ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#BBBBBB"))]))
        return [Spacer(1, 4), t]

    def doc_footer(canvas, doc):
        canvas.saveState()
        canvas.setFont("KR", 8.5)
        canvas.setFillColor(colors.HexColor("#555555"))
        canvas.drawString(20 * mm, 11 * mm, f"{TK} · Đề tham khảo {ma_de}")
        canvas.drawRightString(W - 20 * mm, 11 * mm, f"{doc.page}")
        canvas.restoreState()

    def make(path, story, ttl):
        doc = BaseDocTemplate(path, pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=18 * mm, bottomMargin=20 * mm, title=ttl, author="topik-exam-generator")
        doc.addPageTemplates([PageTemplate(id="p", frames=[Frame(20 * mm, 20 * mm, tw, H - 38 * mm, id="f", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)], onPage=doc_footer)])
        doc.build(story)

    os.makedirs(out_dir, exist_ok=True)
    def lam_de_dap(parts_, ten_phan, f_de, f_dap, vi=""):
        story = [Spacer(1, 6 * mm), Paragraph("한국어능력시험 " + TK + (" " + ten_phan if ten_phan else ""), title), Paragraph("Đề tham khảo " + ma_de + (" · " + vi if vi else ""), ParagraphStyle("st", parent=body, alignment=1, fontSize=12)), Spacer(1, 4 * mm)]
        if t2:
            allrows = {"nghe": [Paragraph("듣기 (Nghe)", body), Paragraph("1번 ~ 50번 · 60분", body)], "viet": [Paragraph("쓰기 (Viết)", body), Paragraph("51번 ~ 54번 · 50분", body)],
                       "doc": [Paragraph("읽기 (Đọc)", body), Paragraph("1번 ~ 50번 · 70분", body)]}
            rows = [allrows[x] for x in parts_] + [[Paragraph("Tổng điểm của tệp", body), Paragraph(f"{100 * len(parts_)}점", body)]]
        else:
            rows = [[Paragraph("듣기 (Nghe)", body), Paragraph("1번 ~ 30번 · 40분", body)], [Paragraph("읽기 (Đọc)", body), Paragraph("31번 ~ 70번 · 60분", body)],
                    [Paragraph("Tổng", body), Paragraph("200점 (Nghe 100, Đọc 100)", body)]]
        info = Table(rows, colWidths=[40 * mm, 80 * mm], hAlign="CENTER")
        info.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.8, ink), ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#999999"))]))
        story += [info, Spacer(1, 8 * mm)]
        TIEUDE = {"nghe": "듣기 (Nghe) · 1번 ~ 50번", "viet": "쓰기 (Viết) · 51번 ~ 54번", "doc": "읽기 (Đọc) · 1번 ~ 50번"}
        if not t2:
            story.append(Paragraph("듣기 (Nghe) · 1번 ~ 30번", sec))
        cur_part = None
        for g in groups:
            if t2 and g["part"] not in parts_:
                continue
            nghe = (g["part"] == "nghe") if t2 else g["b"] <= 30
            if t2 and g["part"] != cur_part:
                story += ([PageBreak()] if cur_part else []) + [Paragraph(TIEUDE[g["part"]], sec)]
                cur_part = g["part"]
            if not t2 and g["a"] == 31:
                story += [PageBreak(), Paragraph("읽기 (Đọc) · 31번 ~ 70번", sec)]
            first = True
            for c in g["items"]:
                fl = (head_flow(g, nghe) if first else []) + cau_flow(c, nghe)
                story.append(KeepTogether(fl) if sum(1 for _ in fl) < 14 else fl[0])
                if not (sum(1 for _ in fl) < 14):
                    story += fl[1:]
                first = False
        make(os.path.join(out_dir, f_de), story, f"{TK} Đề tham khảo {ma_de}")

        # ---- đáp án
        story = [Paragraph("정답 (Đáp án)", title), Paragraph("Đề tham khảo " + ma_de, ParagraphStyle("st", parent=body, alignment=1)), Spacer(1, 6 * mm)]
        from collections import Counter
        ptn = lambda c: c.get("part") or ("nghe" if c["n"] <= 30 else "doc")  # noqa: E731
        allq = sorted((c for g in groups for c in g["items"] if (not t2 or c["part"] in parts_)), key=lambda c: ({"nghe": 0, "viet": 1, "doc": 2}[ptn(c)], c["n"]))
        tot = {"nghe": 0, "viet": 0, "doc": 0}
        for c in allq:
            tot[ptn(c)] += c["diem"]
        TEN = {"nghe": "Nghe", "viet": "Viết", "doc": "Đọc"}
        for pt_ in (tuple(x for x in parts_ if x != "viet") if t2 else ("nghe", "doc")):
            qs = [c for c in allq if ptn(c) == pt_]
            if not qs:
                continue
            story.append(Paragraph(f"{TEN[pt_]}", sec))
            per = (len(qs) + 2) // 3
            cols = [qs[i * per:(i + 1) * per] for i in range(3)]
            rows = [["Câu", "Đáp án", "Điểm"] * 3]
            for r in range(per):
                row = []
                for col in cols:
                    row += [str(col[r]["n"]), col[r]["dap_an"], f"{col[r]['diem']}"] if r < len(col) else ["", "", ""]
                rows.append(row)
            t = Table(rows, colWidths=[tw / 9] * 9, repeatRows=1, hAlign="CENTER")
            t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "KR", 10), ("FONT", (0, 0), (-1, 0), "KR-B", 10), ("ALIGN", (0, 0), (-1, -1), "CENTER"), ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#888888")),
                                   ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F4E3A1")), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
            story += [t, Spacer(1, 4 * mm)]
            cn = Counter(c["dap_an"] for c in qs)
            story.append(Paragraph(f"Phân bố đáp án {TEN[pt_]}: " + ", ".join(f"{k} {cn.get(k, 0)}" for k in CIRC), body))
            story.append(Spacer(1, 4 * mm))
        if t2 and "viet" in parts_:
            story.append(PageBreak())
            story.append(Paragraph("쓰기 (Viết): đáp án mẫu và ý chính", sec))
            for c in (c for c in allq if ptn(c) == "viet"):
                sample = [Paragraph(f"<b>{c['n']}번</b> ({c['diem']}점)", body)]
                for x in c["mau"]:
                    sample.append(Paragraph(esc(x), body))
                if c["y"]:
                    sample.append(Paragraph("Ý chính:", small))
                    for x in c["y"]:
                        sample.append(Paragraph("· " + esc(x), body))
                sample.append(Spacer(1, 6 * mm))
                story.append(KeepTogether(sample))
            # Barem đầy đủ theo PBT-standard.md mục 5; người đọc bản xuất không cần tệp trong dự án.
            story += [PageBreak(), Paragraph("채점 기준 (Barem)", sec),
                      Paragraph("51-52번: 각 문항 10점 (㉠ 5점, ㉡ 5점). 문맥, 맞춤법, 격식. 각 빈칸에 한 문장.", body), Spacer(1, 4 * mm)]
            rubrics = (
                (53, 30, (7, 7, 16), [("A", "7", "7", "8×2"), ("B", "6", "6", "7×2"),
                                    ("C", "4-5", "4-5", "5-6×2"), ("D", "3", "3", "4×2"),
                                    ("E", "2", "2", "3×2"), ("F", "0-1", "0-1", "0-2×2")]),
                (54, 50, (12, 12, 26), [("A", "11-12", "11-12", "12-13×2"), ("B", "9-10", "9-10", "10-11×2"),
                                      ("C", "7-8", "7-8", "8-9×2"), ("D", "5-6", "5-6", "6-7×2"),
                                      ("E", "3-4", "3-4", "4-5×2"), ("F", "0-2", "0-2", "0-3×2")]))
            for n, total, maxima, bands in rubrics:
                story.append(Paragraph(f"{n}번 · {total}점", lenh))
                headers = ["등급", f"내용 및 과제 수행 ({maxima[0]}점)", f"글의 전개 ({maxima[1]}점)", f"언어 사용 ({maxima[2]}점)"]
                rows = [[Paragraph(x, small) for x in headers]] + [[Paragraph(x, body) for x in row] for row in bands]
                table = Table(rows, colWidths=[tw * .1] + [tw * .3] * 3, repeatRows=1, hAlign="LEFT")
                table.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), .4, colors.HexColor("#888888")),
                                           ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F4E3A1")),
                                           ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                                           ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
                story += [table, Spacer(1, 4 * mm)]
        if t2:
            story.append(Paragraph("Tổng điểm: " + ", ".join(f"{TEN[x]} {tot[x]}" for x in parts_) + ".", body))
        else:
            story.append(Paragraph(f"Tổng điểm: Nghe {tot['nghe']}, Đọc {tot['doc']}, cả đề {sum(tot.values())}.", body))
        make(os.path.join(out_dir, f_dap), story, f"{TK} Đáp án {ma_de}")

    if t2:
        # TOPIK II: HAI tệp đề như đề thật (người dùng chốt 2026-12-03): Nghe + Viết, và Đọc; mỗi tệp một bảng đáp án
        lam_de_dap(("nghe", "viet"), "듣기 · 쓰기", "de-thi-nghe-viet.pdf", "dap-an-nghe-viet.pdf", "Nghe + Viết")
        lam_de_dap(("doc",), "읽기", "de-thi-doc.pdf", "dap-an-doc.pdf", "Đọc")
    else:
        lam_de_dap(("nghe", "doc"), "", "de-thi.pdf", "dap-an.pdf")

    # ---- script Nghe
    story = [Paragraph("듣기 대본 (Script Nghe)", title), Paragraph("Đề tham khảo " + ma_de, ParagraphStyle("st", parent=body, alignment=1)), Spacer(1, 6 * mm)]
    for g in groups:
        if (g["part"] != "nghe") if t2 else g["b"] > 30:
            continue
        for c in g["items"]:
            fl = [Paragraph(f"<b>{c['n']}번</b> (정답 {c['dap_an']})", body)]
            for v in (c["voice"] or g.get("voice_g", [])):
                v = v.strip()
                if not v:
                    continue
                v = v.replace("[딩동댕]", "♪ 딩동댕 ♪")
                fl.append(Paragraph(esc(v), body))
            if not c["voice"] and not g.get("voice_g"):
                fl.append(Paragraph("(đoạn nghe nằm ở tệp của câu đầu nhóm)", small))
            fl.append(Spacer(1, 6))
            story.append(KeepTogether(fl))
    make(os.path.join(out_dir, "script-nghe.pdf"), story, f"{TK} Script Nghe {ma_de}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    text = open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read()
    mm = re.match(r"PBT-(T[12])-\d+$", a.ma_de)
    if not mm:
        sys.exit("Mã đề phải dạng PBT-T1-0001 hoặc PBT-T2-0001")
    loai = mm.group(1)
    groups = parse(text, loai)
    khung = T.load_khung(os.path.join(d, "khung.tsv"), loai)
    errs = []
    allq = [c for g in groups for c in g["items"]]
    kk = (lambda c: T.key(c["part"], c["n"])) if loai == "T2" else (lambda c: c["n"])  # noqa: E731
    if sorted(kk(c) for c in allq) != sorted(khung):
        errs.append("số câu trong de-nhap.md không khớp khung.tsv")
    for c in allq:
        k = khung.get(kk(c))
        if k and ((c["dap_an"] or "") != (k["dap_an_dung"] or "") or str(c["diem"]) != k["diem"]):
            errs.append(f"câu {c['n']}: đáp án/điểm {c['dap_an']}/{c['diem']} khác khung {k['dap_an_dung']}/{k['diem']}")
        if loai == "T2" and c["part"] == "viet" and not c["mau"]:
            errs.append(f"Viết {c['n']}: thiếu 'Đáp án mẫu:'")
        if c["n"] <= 30 and not c["voice"] and not any(c["n"] in range(g["a"], g["b"] + 1) and g.get("voice_g") for g in groups):
            pass
    for g in groups:
        for im in g["imgs"] + [i for c in g["items"] for i in c["imgs"]]:
            if not os.path.exists(os.path.join(d, "images", im["tep"])):
                errs.append(f"thiếu hình {im['tep']}")
        for s in g["skipped"]:
            print(f"  cảnh báo: dòng đầu nhóm {g['a']}–{g['b']} không được in: {s[:60]}")
    if errs:
        sys.exit("Không dựng PDF:\n  - " + "\n  - ".join(errs))
    texts = []
    for g in groups:
        texts += [g["lenh"]] + g["boki"] + g["passage"] + g.get("voice_g", [])
        for c in g["items"]:
            texts += [c["lenh"]] + c["stem"] + [t for _, t in c["opts"]] + c["voice"] + c["mau"] + c["y"]
    chars = set("".join(texts)) | set("①②③④❶❷❸❹㉠㉡㉢㉣※~·()[]<>:♪0123456789")
    chars |= set("쓰기 한국어능력시험 TOPIK 듣기 읽기 정답 대본 Đề tham khảo Nghe Đọc Tổng điểm Phân bố đáp án Câu Điểm Đáp án trang 번점분 Script ")
    chars |= set("ĂÂÊÔƠƯăâêôơưàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵđĐ")
    miss = setup_fonts(chars)
    if miss:
        print("  cảnh báo: font thiếu glyph cho:", "".join(sorted(miss)))
    build(groups, khung, d, a.out or os.path.join(d, "pdf"), a.ma_de, loai)
    print("Đã dựng:", ", ".join(os.listdir(a.out or os.path.join(d, "pdf"))))


if __name__ == "__main__":
    main()
