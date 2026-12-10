#!/usr/bin/env python3
"""Bước 7b: tạo tranh bối cảnh (loại A) bằng AI, dùng lại cho mọi đề.

  IMAGE_API_KEY=... python3 skill/scripts/b7_make_scene_images.py <mã đề> [--cau 15,16] [--tep 15_3.png] [--so-de ...] [--song-song 3]

Khóa API đọc từ biến môi trường IMAGE_API_KEY (KHÔNG ghi khóa vào file); IMAGE_BASE_URL (mặc định https://ai.sgroupvietnam.com/v1) và
IMAGE_MODEL (mặc định gpt-image-2.6-sunburst) tùy chọn. Xem skill nano-banana.
Đọc các khối [HÌNH | câu N | loại A | tệp ten.png | WxH px] trong de-nhap.md. Mỗi tranh: prompt = khối phong cách cố định đọc từ
standard/media-standard.md (mục 2.3, khối ``` sau "Khối phong cách cố định") + cảnh, nhân vật, chi tiết cần đo của khối đó; tranh ghi
"như tranh ①" thì lấy cảnh và nhân vật từ tranh đầu của cùng câu. Mỗi tranh một ảnh riêng, size 1536x1024 (3:2), lưu bản gốc ở
images/_raw/, rồi resize về kích thước ghi trong khối (mặc định 715x475) vào images/<tên tệp>. Không dùng ảnh tham chiếu.
Ảnh AI có thể vẽ sai chi tiết cần đo: PHẢI xem từng ảnh sau khi tạo (media-standard 2.3 quy tắc 9); --tep tạo lại một tranh.
"""
import argparse, base64, concurrent.futures as cf, hashlib, json, os, re, sys, time
import requests
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
BD = "<!-- BẮT ĐẦU TỰ SINH -->"
HEAD = re.compile(r"^\[HÌNH \| câu (\d+) \| loại A \| tệp ([^\s|]+) \| (\d+)x(\d+) px\]")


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
            cur = dict(cau=int(m.group(1)), tep=m.group(2), w=int(m.group(3)), h=int(m.group(4)), canh="", nv="", ct="")
            blocks.append(cur)
            continue
        if l.startswith("```"):
            cur = None
            continue
        if cur is None:
            continue
        s = l.strip()
        for key, name in (("Cảnh chung:", "canh"), ("Cảnh:", "canh"), ("Nhân vật:", "nv"), ("Chi tiết cần đo:", "ct")):
            if s.startswith(key):
                cur[name] = s[len(key):].strip()
    # kế thừa: "như tranh ①"
    first = {}
    for b in blocks:
        f = first.setdefault(b["cau"], b)
        for k in ("canh", "nv"):
            if b[k].startswith("như tranh") or not b[k]:
                b[k] = f[k]
    return blocks


def prompt_of(b, style):
    l0, l1, l2, l3 = style[0], style[1], style[2], style[3]
    head, _, tail = l1.partition("Landscape 3:2.")
    scene = (f" Scene: {b['canh']} Characters (identical in every picture of this set): {b['nv']} "
             f"Action that must be clearly and unambiguously depicted: {b['ct']}")
    return "\n".join([l0, head + "Landscape 3:2." + scene + tail, l2, l3])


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
            im = Image.open(rawp).convert("RGB")
            tw, th = b["w"], b["h"]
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
    blocks = parse(open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read())
    if a.cau:
        want = {int(x) for x in a.cau.split(",")}
        blocks = [b for b in blocks if b["cau"] in want]
    if a.tep:
        want = {x.strip() for x in a.tep.split(",")}
        blocks = [b for b in blocks if b["tep"] in want]
    if not blocks:
        sys.exit("Không có khối [HÌNH] loại A phù hợp")
    style = style_block()
    img_dir = os.path.join(d, "images")
    os.makedirs(img_dir, exist_ok=True)
    # cache (đợt 2): bỏ qua tranh đã có mà prompt, cỡ và model không đổi; --lam-lai ép tạo lại
    hp = os.path.join(img_dir, "_hash.json")
    try:
        hashes = json.load(open(hp, encoding="utf-8"))
    except (OSError, ValueError):
        hashes = {}
    def hkey(b):
        return hashlib.sha1(f"{model}|{b['w']}x{b['h']}|{prompt_of(b, style)}".encode("utf-8")).hexdigest()[:20]
    if not a.lam_lai and not (a.tep or a.cau):   # chỉ định --tep/--cau nghĩa là muốn tạo lại đúng tranh đó
        cu = [b for b in blocks if hashes.get(b["tep"]) == hkey(b) and os.path.getsize(os.path.join(img_dir, b["tep"])) > 0
              if os.path.exists(os.path.join(img_dir, b["tep"]))]
        blocks = [b for b in blocks if b not in cu]
        if cu:
            print(f"Bỏ qua {len(cu)} tranh đã có và prompt không đổi ({', '.join(b['tep'] for b in cu[:8])}{'...' if len(cu) > 8 else ''}); thêm --lam-lai để tạo lại.")
        if not blocks:
            print("Không có tranh nào cần tạo.")
            return
    print(f"Tạo {len(blocks)} tranh AI vào {img_dir}")
    bad = 0
    with cf.ThreadPoolExecutor(a.song_song) as ex:
        futs = [ex.submit(gen, b, style, os.path.join(img_dir, b["tep"]), os.path.join(img_dir, "_raw"), key, base, model) for b in blocks]
        for f in futs:
            name, err = f.result()
            print(f"  {name}: " + ("OK" if err is None else f"LỖI {str(err)[:150]}"), flush=True)
            bad += err is not None
            if err is None:
                hashes[name] = hkey(next(b for b in blocks if b["tep"] == name))
                json.dump(hashes, open(hp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if bad:
        sys.exit(1)


if __name__ == "__main__":
    main()
