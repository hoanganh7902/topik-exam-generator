#!/usr/bin/env python3
"""Bước 7b: tạo tranh A và nền minh họa B bằng AI, dùng lại cho mọi đề.

  IMAGE_API_KEY=... python3 skill/scripts/b7_make_scene_images.py <mã đề> [--cau 15,16] [--tep 15_3.png] [--so-de ...] [--song-song 3]

Khóa API đọc từ biến môi trường IMAGE_API_KEY (KHÔNG ghi khóa vào file); IMAGE_BASE_URL (mặc định https://ai.sgroupvietnam.com/v1) và
IMAGE_MODEL (mặc định gpt-image-2.6-sunburst) tùy chọn. Xem skill nano-banana.
Đọc các khối [HÌNH | câu N | loại A/B | tệp ten.png | WxH px] trong de-nhap.md. Mỗi tranh: prompt = khối phong cách cố định đọc từ
standard/media-standard.md (mục 2.3, khối ``` sau "Khối phong cách cố định") + cảnh, nhân vật, chi tiết cần đo của khối đó; tranh ghi
"như tranh ①" thì lấy cảnh và nhân vật từ tranh đầu của cùng câu. Mỗi tranh một ảnh riêng, size 1536x1024 (3:2), lưu bản gốc ở
images/_raw/, rồi resize về kích thước ghi trong khối (mặc định 715x475) vào images/<tên tệp>. Không dùng ảnh tham chiếu.
Nền B lưu riêng ở images/_background/, chừa vùng trắng theo kịch bản, rồi ghép chữ bằng b7_make_text_images. Không cắt vật ở chân quảng cáo.
Ảnh AI có thể vẽ sai chi tiết cần đo: PHẢI xem từng ảnh sau khi tạo (media-standard 2.3 quy tắc 9); --tep tạo lại một tranh.
"""
import argparse, base64, concurrent.futures as cf, hashlib, json, os, re, sys, time
import requests
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
BD = "<!-- BẮT ĐẦU TỰ SINH -->"
HEAD = re.compile(r"^\[HÌNH \| câu (\d+) \| loại ([AB]) \| tệp ([^\s|]+) \| (\d+)x(\d+) px\]")


def style_block():
    t = open(os.path.join(ROOT, "standard", "media-standard.md"), encoding="utf-8").read()
    i = t.index("**Khối phong cách cố định**")
    m = re.search(r"```\n(.*?)\n```", t[i:], re.S)
    lines = m.group(1).strip().split("\n")
    if len(lines) < 4 or "Landscape 3:2." not in lines[1]:
        sys.exit("Khối phong cách trong media-standard.md sai khuôn (cần 4 dòng, dòng 2 có 'Landscape 3:2.')")
    return lines


def parse(text):
    text = text.split(BD)[0]
    blocks, cur = [], None
    for raw in text.split("\n"):
        l = raw.rstrip()
        m = HEAD.match(l)
        if m:
            cur = dict(cau=int(m.group(1)), loai=m.group(2), tep=m.group(3), w=int(m.group(4)), h=int(m.group(5)), canh="", canh_chung="", nv="", ct="", vung="", no_ai=False)
            blocks.append(cur)
            continue
        if l.startswith("```"):
            cur = None
            continue
        if cur is None:
            continue
        s = l.strip()
        if s.startswith("Phần AI vẽ:") and s[len("Phần AI vẽ:"):].strip():
            description = s[len("Phần AI vẽ:"):].strip()
            if description.lower().startswith("không có"):
                cur["no_ai"] = True
                continue
            nested = next((label for label in ("Cảnh chung:", "Cảnh:") if description.startswith(label)), None)
            if nested:
                cur["canh_chung" if nested == "Cảnh chung:" else "canh"] = description[len(nested):].strip()
            else:
                cur["canh"] = description
                cur["ct"] = description
        for key, name in (("Cảnh chung:", "canh_chung"), ("Cảnh:", "canh"), ("Nhân vật:", "nv"), ("Chi tiết cần đo:", "ct"), ("Vùng để trống cho chữ:", "vung")):
            if s.startswith(key):
                cur[name] = s[len(key):].strip()
        numbered_action = re.match(r"^Tranh\s*[①②③④1-4]\s*:\s*(.+)$", s)
        if numbered_action:
            cur["ct"] = numbered_action.group(1)
    # kế thừa: "như tranh ①"
    blocks = [b for b in blocks if not b["no_ai"] and not (
        b.get("loai") == "B" and "không có tranh" in b["ct"].lower()
        and b["vung"].strip().lower().rstrip(".") in ("toàn bộ", "entire canvas", "all"))]
    first = {}
    for b in blocks:
        f = first.setdefault(b["cau"], b)
        shared = f.get("canh_chung") or f["canh"]
        common = b["canh_chung"]
        if common.startswith("như tranh"):
            extra = re.sub(r"^như tranh\s*[①②③④1-4]\s*[.,;:]?\s*", "", common)
            common = " ".join(x for x in (shared, extra) if x)
        elif not common and b is not f:
            common = shared
        local = b["canh"]
        if local.startswith("như tranh"):
            local = ""
        b["canh"] = " ".join(dict.fromkeys(x for x in (common, local) if x))
        korean_reference = re.fullmatch(r"같은\s+(?:두\s+)?(?:사람|인물)(?:\s*,\s*같은\s+옷)?[.。]?", b["nv"])
        vietnamese_reference = re.fullmatch(
            r"cùng\s+(?:người|nhân vật)(?:\s+và\s+quần áo)?\s+như tranh\s*[①②③④1-4][.。]?",
            b["nv"], re.I)
        if b["nv"].startswith("như tranh") or korean_reference or vietnamese_reference or not b["nv"]:
            b["nv"] = f["nv"]
        # Keep explicit object colours from the first description, without copying
        # its positions or action into distractors that deliberately change them.
        appearances = []
        for clause in re.split(r"[;.]", f["ct"]):
            appearance = re.split(r"\s+(?:trên|dưới|bên cạnh)\s+", clause.strip(), maxsplit=1)
            if len(appearance) == 2 and re.search(r"\b(?:trắng|đen|nâu|xanh|đỏ|vàng|tím|hồng|xám)\b", appearance[0]):
                appearances.append(appearance[0])
        appearances += re.findall(
            r"\b((?:gương|hộp|khay|bàn|ghế)\s+hình\s+(?:bầu dục|tròn|vuông|chữ nhật))\b",
            f["ct"], re.I)
        b["shared_appearance"] = "; ".join(dict.fromkeys(appearances))
        # Resolve stable counted objects, never their answer-bearing positions.
        inventory = re.findall(
            r"(?:một|1)\s+(ổ\s+bánh\s+(?:lớn|nhỏ))\b", f["ct"], re.I)
        exact_inventory = re.search(r"chỉ có đúng\s+([^:;.]+):", f["ct"], re.I)
        b["shared_inventory"] = "; ".join(dict.fromkeys(inventory))
        local_count = re.search(r"\b(?:một|hai|ba|bốn|năm|sáu|bảy|tám|chín|mười|\d+)\b", b["ct"], re.I)
        if exact_inventory and (b is f or not local_count):
            b["shared_inventory"] = exact_inventory.group(1).strip()
            shelf_objects = re.findall(
                r"(?:^|[:,;])\s*([^:;,.]+?)\s+tầng\s+(?:trên|giữa|dưới)", f["ct"], re.I)
            if shelf_objects:
                b["shared_inventory"] += ": " + "; ".join(shelf_objects)
        single_props = re.findall(
            r"\bmột\s+((?:tấm|cuộn|ổ|chiếc|cái)\s+[^;,.]+)", shared, re.I)
        if single_props:
            b["shared_inventory"] = "; ".join(filter(None, (
                b["shared_inventory"], "exactly one " + "; exactly one ".join(single_props))))
        if not b["canh"] and not b["ct"]:
            raise ValueError(f"Tranh {b['tep']} thiếu mô tả cảnh và chi tiết cần đo")
    return blocks


def prompt_of(b, style):
    l0, l1, l2, l3 = style[0], style[1], style[2], style[3]
    head, _, tail = l1.partition("Landscape 3:2.")
    scene = (f" Scene: {b['canh']} Characters (identical in every picture of this set): {b['nv']} "
             f"Action that must be clearly and unambiguously depicted: {b['ct']}")
    if b.get("visual_baseline"):
        scene += (" VISUAL CONTINUITY: The following appearance was visually checked in the existing set. "
                  "Use these exact appearances, never substitute clothing, furniture or object types. "
                  + b["visual_baseline"] + " Preserve the local action, positions and object substitutions stated above; "
                  "these appearance notes do not change the question or its action.")
    if b.get("shared_appearance"):
        scene += (" Baseline object appearance (reuse unless explicitly changed by the local action above): "
                  + b["shared_appearance"] + ".")
    if b.get("shared_inventory"):
        scene += (" Baseline object inventory from the first picture: " + b["shared_inventory"]
                  + ". Reuse only attributes not explicitly changed by the action above; "
                  "the local action overrides any changed quantities, types or positions. "
                  "An unnumbered singular object is one object, not a row of repeated objects. "
                  "An 'ổ bánh' is a plain bread loaf or bread roll, never an iced cake or a cupcake.")
    if re.search(r"màu\s+xanh\s+sẫm", b["canh"] + " " + b["ct"], re.I):
        scene += " Palette clarification for this set: 'màu xanh sẫm' means navy blue; use that same navy blue in every picture."
    if b.get("loai") == "A":
        scene += (" Honor the stated object counts. Do not add a second copy of the object being moved or transformed "
                  "as background decoration; depict its required current state only.")
        # A map beside/above a board belongs on the adjacent wall, not on a
        # similarly positioned part of the board's writing surface.
        if re.search(r"\bbản đồ\b", b["ct"], re.I):
            if re.search(r"\bphía\s+trên\s+bảng\b", b["ct"], re.I):
                scene += (" SPATIAL REQUIREMENT: mount the map on exposed wall completely ABOVE the board's top border. "
                          "Show enough wall above the board and a visible gap; the map must not overlap the board's writing surface. "
                          "Make the map compact enough for both hands to hold its top edge close together, with exactly two complete, "
                          "continuously connected arms visible from the hanging person's shoulders to the hands. "
                          "Do not draw detached arms or hands on the map.")
            else:
                side = re.search(r"\bbên\s+(trái|phải)\s+bảng\b", b["ct"], re.I)
                if side:
                    direction = "LEFT" if side.group(1).lower() == "trái" else "RIGHT"
                    scene += (" SPATIAL REQUIREMENT: mount the map on exposed wall to the " + direction
                              + " of the board, as seen by the viewer. Keep the entire map outside the board's frame "
                              "with a visible wall gap; do not place it on that side of the board's writing surface.")
    if any(word in b["ct"].lower() for word in ("주머니", "pocket", "túi áo", "túi rách của áo")):
        scene += (" Make the named clothing pocket unmistakable: show its complete rectangular sewn outline as a separate patch on the garment. "
                  "Any described pocket tear or repair must be inside that pocket fabric, with the surrounding garment intact; "
                  "do not replace a pocket tear with a long rip across the body of the garment.")
    if b.get("loai") == "B":
        scene += (f" This is the illustration background of a text advertisement. Reserved blank area: {b.get('vung') or 'upper two thirds'}. "
                  "Keep the upper two thirds pure white and place the requested illustration in the lower third. "
                  "Do not draw the text, frames or typography; code adds them later.")
        if not b["nv"].strip() or re.fullmatch(r"(?:không có|none|no people)[.!。]?", b["nv"].strip(), re.I):
            scene += (" CHARACTER OVERRIDE: no human figures anywhere, including small background people. "
                      "The generic style's description of adults does not request people in this image. "
                      "Depict only the requested subject and setting, without inventing an unrelated scene. "
                      f"Required subject and setting: {b['canh']} Required details: {b['ct']}")
    return "\n".join([l0, head + "Landscape 3:2." + scene + tail, l2, l3])


def apply_visual_baseline(blocks, directory, source):
    """Apply audited appearance notes only to the exact reviewed draft/reference assets."""
    path = os.path.join(directory, "visual-baseline.json")
    if not os.path.isfile(path):
        return
    with open(path, encoding="utf-8") as stream:
        data = json.load(stream)
    if data.get("draft_sha256") != hashlib.sha256(source.encode("utf-8")).hexdigest():
        raise ValueError("Visual baseline belongs to a different draft")
    for group in data["groups"]:
        reference = group["reference"]
        if not re.fullmatch(r"[A-Za-z0-9_-]+\.png", reference):
            raise ValueError("Unsafe visual baseline reference")
        with open(os.path.join(directory, "images", reference), "rb") as stream:
            if hashlib.sha256(stream.read()).hexdigest() != group["reference_sha256"]:
                raise ValueError("Visual baseline reference changed: " + reference)
        matches = [b for b in blocks if b["cau"] == group["question"]]
        if not matches or reference not in [b["tep"] for b in matches]:
            raise ValueError("Visual baseline reference is outside its question")
        for block in matches:
            block["visual_baseline"] = group["appearance"]


def ad_background(im, width, height):
    """Bỏ viền ngoài mỏng của nền AI; giữ trọn vùng minh họa và đặt trên canvas đúng cỡ."""
    im = opaque_white(im)
    w, h = im.size
    xs, ys = list(range(0, w, max(1, w // 100))), list(range(0, h, max(1, h // 100)))
    # Một đường viền có thể nằm lùi vào mép. Chỉ cắt qua đường tối chạy gần hết cạnh,
    # không coi viền đồ vật ở một góc là khung của quảng cáo.
    dark_col = lambda x: sum(max(im.getpixel((x, y))[:3]) < 96 for y in ys) / len(ys) >= .8
    dark_row = lambda y: sum(max(im.getpixel((x, y))[:3]) < 96 for x in xs) / len(xs) >= .8
    margin = max(2, round(min(w, h) * .03))
    left = max([x + 2 for x in range(min(margin, w)) if dark_col(x)], default=0)
    right = min([x - 1 for x in range(max(0, w - margin), w) if dark_col(x)], default=w)
    top = max([y + 2 for y in range(min(margin, h)) if dark_row(y)], default=0)
    bottom = min([y - 1 for y in range(max(0, h - margin), h) if dark_row(y)], default=h)
    if left < right and top < bottom:
        im = im.crop((left, top, right, bottom))
    im.thumbnail((width, height), Image.LANCZOS)
    page = Image.new("RGB", (width, height), "white")
    page.paste(im, ((width - im.width) // 2, height - im.height))
    return page


def opaque_white(im):
    """Nền xuất/in là trắng; không biến vùng alpha trong suốt thành đen."""
    rgba = im.convert("RGBA")
    paper = Image.new("RGBA", rgba.size, "white")
    return Image.alpha_composite(paper, rgba).convert("RGB")


def gen(b, style, out, raw_dir, key, base, model, tries=4):
    pr = prompt_of(b, style)
    err = None
    for i in range(tries):
        try:
            r = requests.post(f"{base}/images/generations", headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                              json={"model": model, "prompt": pr, "size": "1536x1024", "n": 1}, timeout=300)
            r.raise_for_status()
            it = r.json()["data"][0]
            img = base64.b64decode(it["b64_json"]) if it.get("b64_json") else requests.get(it["url"], timeout=120).content
            os.makedirs(raw_dir, exist_ok=True)
            rawp = os.path.join(raw_dir, b["tep"])
            open(rawp, "wb").write(img)
            with Image.open(rawp) as source:
                im = opaque_white(source)
            tw, th = b["w"], b["h"]
            if b.get("loai") == "B":
                # Không cắt mất vật minh họa ở chân quảng cáo khi tỷ lệ khung khác 3:2.
                ad_background(im, tw, th).save(out, "PNG", dpi=(300, 300))
                return b["tep"], None
            # cắt giữa về đúng tỷ lệ rồi resize
            w, h = im.size
            if w * th > h * tw:
                nw = int(h * tw / th); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
            else:
                nh = int(w * th / tw); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
            im = im.resize((tw, th), Image.LANCZOS)
            im.save(out, "PNG", dpi=(300, 300))
            return b["tep"], None
        except Exception as e:
            err = e
            time.sleep(3 * (i + 1))
    return b["tep"], err


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--cau", default=None)
    ap.add_argument("--tep", default=None, help="chỉ tạo các tệp này, ví dụ 15_3.png,16_2.png")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--song-song", type=int, default=3)
    ap.add_argument("--lam-lai", action="store_true", help="tạo lại cả tranh đã có và prompt không đổi")
    a = ap.parse_args()
    key = os.environ.get("IMAGE_API_KEY")
    if not key:  # dự phòng: tệp cục bộ skill/.image.env (nằm trong .gitignore)
        f = os.path.join(ROOT, "skill", ".image.env")
        if os.path.isfile(f):
            for ln in open(f, encoding="utf-8"):
                if ln.startswith("IMAGE_API_KEY="):
                    key = ln.split("=", 1)[1].strip()
    if not key:
        sys.exit("Thiếu biến môi trường IMAGE_API_KEY (không ghi khóa vào file)")
    base = os.environ.get("IMAGE_BASE_URL", "https://ai.sgroupvietnam.com/v1").rstrip("/")
    model = os.environ.get("IMAGE_MODEL", "gpt-image-2.6-sunburst")
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    source = open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read()
    blocks = parse(source)
    apply_visual_baseline(blocks, d, source)
    if a.cau:
        want = {int(x) for x in a.cau.split(",")}
        blocks = [b for b in blocks if b["cau"] in want]
    if a.tep:
        want = {x.strip() for x in a.tep.split(",")}
        blocks = [b for b in blocks if b["tep"] in want]
    if not blocks:
        sys.exit("Không có khối [HÌNH] loại A/B phù hợp")
    style = style_block()
    img_dir = os.path.join(d, "images")
    os.makedirs(img_dir, exist_ok=True)
    def target(b):
        return os.path.join(img_dir, "_background", b["tep"]) if b.get("loai") == "B" else os.path.join(img_dir, b["tep"])
    # cache (đợt 2): bỏ qua tranh đã có mà prompt, cỡ và model không đổi; --lam-lai ép tạo lại
    hp = os.path.join(img_dir, "_hash.json")
    try:
        hashes = json.load(open(hp, encoding="utf-8"))
    except (OSError, ValueError):
        hashes = {}
    def hkey(b):
        return hashlib.sha1(f"{model}|{b['w']}x{b['h']}|{prompt_of(b, style)}".encode("utf-8")).hexdigest()[:20]
    if not a.lam_lai and not (a.tep or a.cau):   # chỉ định --tep/--cau nghĩa là muốn tạo lại đúng tranh đó
        cu = [b for b in blocks if hashes.get(b["tep"]) == hkey(b) and os.path.isfile(target(b)) and os.path.getsize(target(b)) > 0
              and os.path.isfile(os.path.join(img_dir, b["tep"]))]
        blocks = [b for b in blocks if b not in cu]
        if cu:
            print(f"Bỏ qua {len(cu)} tranh đã có và prompt không đổi ({', '.join(b['tep'] for b in cu[:8])}{'...' if len(cu) > 8 else ''}); thêm --lam-lai để tạo lại.")
        if not blocks:
            print("Không có tranh nào cần tạo.")
            return
    print(f"Tạo {len(blocks)} tranh AI vào {img_dir}")
    bad = 0
    with cf.ThreadPoolExecutor(a.song_song) as ex:
        for b in blocks:
            os.makedirs(os.path.dirname(target(b)), exist_ok=True)
        futs = [ex.submit(gen, b, style, target(b), os.path.join(img_dir, "_raw"), key, base, model) for b in blocks]
        for f in futs:
            name, err = f.result()
            print(f"  {name}: " + ("OK" if err is None else f"LỖI {str(err)[:150]}"), flush=True)
            bad += err is not None
            if err is None:
                block = next(b for b in blocks if b["tep"] == name)
                if block.get("loai") == "B":
                    import b7_make_text_images as text_images
                    source = open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read()
                    text_block = next(item for item in text_images.parse(source) if item["tep"] == name)
                    text_images.render(text_block, os.path.join(img_dir, name), background=target(block))
                hashes[name] = hkey(block)
                json.dump(hashes, open(hp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if bad:
        sys.exit(1)


if __name__ == "__main__":
    main()
