#!/usr/bin/env python3
"""Kiểm máy một bài cẩm nang (tệp JSON) trước khi dựng HTML và đăng Miwiz.

  PYTHONPATH=.runtime/topik-macos-py39/lib /usr/bin/python3 outputs/cam-nang-topik/kiem_bai.py <bai.json> [...]

Cấp của bài lấy từ tên tệp: cap1-* hoặc cap2-*. Kiểm:
  1. Khung: hero đủ trường; khối đầu là ô 'meo'; có đủ các mục bắt buộc; có ít nhất 2 câu mẫu; khối cuối là bộ thẻ.
  2. Văn phong Miwiz: không có từ cấm (anti-ai-writing-style.md), không có dấu chấm than trong chữ tiếng Việt.
  3. Từ vựng tiếng Hàn trong câu mẫu, hội thoại, đoạn đọc, bảng ví dụ: từ nội dung (danh, động, tính, phó từ)
     phải có trong danh mục NIKL ở cấp <= cấp bài. Từ cao hơn cấp: LỖI. Từ không có trong danh mục: CẢNH BÁO.
     Bỏ qua câu lệnh chuẩn của đề (dòng có 고르십시오 / 쓰십시오) và tên riêng.
Thoát mã 1 nếu có LỖI.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CAM = ["Ngoài ra", "Hơn nữa", "Đáng chú ý là", "Điều này cho thấy", "Điều quan trọng cần lưu ý", "Một cách toàn diện",
       "Thú vị thay", "Có thể thấy rằng", "Cuối cùng nhưng không kém", "Để hiểu rõ hơn", "Dưới đây là", "Tóm lại",
       "Nhìn chung", "Đặc biệt quan trọng", "다양한 상황에서", "중요한 것은", "효과적으로", "체계적으로", "잘 알아두세요", "다음과 같습니다"]
BAT_BUOC = ["Bản đồ bài học", "Mục tiêu", "Dạng câu", "Công thức", "Ngữ pháp", "Bẫy", "Câu mẫu", "Luyện mỗi ngày"]
HAN = re.compile(r"[가-힣]")
TAG_ND = {"NNG": "", "VV": "다", "VA": "다", "MAG": "", "XR": ""}
KINH_NGU = {"계시다": ("계시", "계세", "계십", "계셨", "계셔"), "드시다": ("드시", "드세", "드십", "드셨", "드셔"),
            "주무시다": ("주무시", "주무세", "주무십", "주무셨", "주무셔")}
BO_QUA_TU = {"이다", "아니다", "있다", "없다", "하다", "되다"}  # từ chức năng đã nằm trong danh mục ngữ pháp 1급


def ngoai_danh_muc():
    """du-lieu/ngoai-danh-muc.tsv: từ \t trạng thái (duyet | de-xuat) \t lý do. Chỉ 'duyet' mới hết cảnh báo."""
    out = {"duyet": {}, "de-xuat": {}}
    p = os.path.join(HERE, "du-lieu", "ngoai-danh-muc.tsv")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            c = line.rstrip("\n").split("\t")
            if len(c) >= 3 and not line.startswith("#") and c[1] in out:
                out[c[1]][c[0]] = c[2]
    return out


NGOAI = ngoai_danh_muc()


def nikl_levels():
    lv = {}
    for line in open(os.path.join(HERE, "du-lieu", "nikl-tu-vung-cap.tsv"), encoding="utf-8"):
        c = line.rstrip("\n").split("\t")
        if len(c) < 4 or not re.fullmatch(r"[1-6]급", c[2]):
            continue
        n = int(c[2][0])
        for f in c[3].split("/"):
            w = re.sub(r"\d+$", "", f.strip())
            lv[w] = min(lv.get(w, 9), n)
    return lv


def chu_viet(spec):
    """Mọi chuỗi trong bài (để kiểm văn phong)."""
    out = []
    def walk(x):
        if isinstance(x, str):
            out.append(x)
        elif isinstance(x, list):
            for y in x: walk(y)
        elif isinstance(x, dict):
            for y in x.values(): walk(y)
    walk(spec)
    return out


def chu_han_vi_du(spec):
    """Chuỗi tiếng Hàn trong phần ví dụ: hội thoại, đoạn đọc, ô bảng có tiếng Hàn."""
    out = []
    for k in spec["khoi"]:
        t = k["loai"]
        if t == "hoithoai":
            out += [b for _, b in k["luot"]] + list(k["pa"])
        elif t == "doan":
            out += [k.get("tieu_de", ""), k["chu"], k.get("hoi", "")] + list(k.get("pa", []))
        elif t == "bang":
            for d in k["dong"]:
                out += [x for x in d if HAN.search(x)]
        elif HAN.search(k.get("chu", "")):
            out.append(k["chu"])
    sach = []
    for s in out:
        s = re.sub(r"<[^>]+>", " ", s).replace("&lt;", "<").replace("&gt;", ">")
        if "고르십시오" in s or "쓰십시오" in s or "답하십시오" in s or "Nguồn:" in s:
            continue
        # phương án chỉ là một trợ từ, vĩ tố ngắn (을, 에서, 처럼): không phải từ nội dung
        if re.fullmatch(r"\s*[①-④]?\s*[가-힣]{1,2}\s*", s):
            continue
        # ô giải thích chứa ký hiệu ngữ pháp (-을, -으시-) hoặc khung mẫu (○○, …): không phải câu ví dụ
        if re.search(r"(?<![가-힣0-9])-[가-힣]", s) or "○" in s or "…" in s:
            continue
        # ký hiệu ngữ pháp (-아/어요, 이 / 가 아니에요, 이에요 / 예요): không phải câu ví dụ
        if s.strip().startswith(("-", "~")) or re.fullmatch(r"[가-힣 ]{1,6}( ?/ ?[가-힣 ]{1,8})+( \+ .*)?", s.strip()):
            continue
        sach.append(s)
    return sach


def kiem(path, kiwi, lv):
    loi, cb = [], []
    spec = json.load(open(path, encoding="utf-8"))
    m = re.search(r"cap(\d)", os.path.basename(path))
    cap = int(m.group(1)) if m else None
    if cap is None:
        loi.append("Tên tệp phải có capN")
    h = spec.get("hero", {})
    for f in ("nhan", "ten", "thong_ke"):
        if not h.get(f):
            loi.append(f"hero thiếu {f}")
    if not h.get("ten_miwiz"):
        loi.append("hero thiếu ten_miwiz (tên bài đăng Miwiz)")
    k = spec["khoi"]
    if k[0]["loai"] != "meo":
        loi.append("Khối đầu phải là ô 'meo' (cách dùng)")
    if "Bộ thẻ" not in k[-1].get("chu", ""):
        loi.append("Khối cuối phải là ô bộ thẻ")
    h3 = " | ".join(x["chu"] for x in k if x["loai"] == "h3")
    bat_buoc = [("Lỗi" if b == "Bẫy" else b) for b in BAT_BUOC] if "-viet-" in os.path.basename(path) else BAT_BUOC
    for b in bat_buoc:
        if b not in h3:
            loi.append(f"Thiếu mục: {b}")
    n_mau = sum(1 for x in k if x["loai"] in ("hoithoai", "doan"))
    if n_mau < 2:
        loi.append("Cần ít nhất 2 câu mẫu (hoithoai/doan)")
    for s in chu_viet(spec):
        for w in CAM:
            if w in s:
                loi.append(f"Từ cấm văn phong: {w!r}")
        if "!" in s and not HAN.search(s):
            cb.append(f"Dấu chấm than: {s[:60]!r}")
    tran = h.get("tran_tu_vung", cap)
    if cap and not (cap <= tran <= min(cap + 1, 6)):
        loi.append(f"tran_tu_vung={tran} không hợp lệ (chỉ được từ {cap} đến {cap + 1})")
        tran = cap
    bang_txt = " ".join(x for b in k if b["loai"] == "bang" for d in b["dong"] for x in d)
    vuot, la, tren, tt = {}, {}, {}, []
    for s in chu_han_vi_du(spec):
        # động từ kính ngữ Kiwi hay tách sai (계세요 → 계/NNG, 드세요 → 드세/VA): nhận theo cụm, rồi bỏ khỏi câu
        for goc, bo in KINH_NGU.items():
            for m in re.finditer(r"(?<![가-힣])(" + "|".join(bo) + r")[가-힣]*", s):
                n = lv.get(goc)
                if n is None:
                    la.setdefault(goc, s.strip()[:40])
                elif cap and n > cap:
                    vuot.setdefault(goc, (n, s.strip()[:40]))
            s = re.sub(r"(?<![가-힣])(" + "|".join(bo) + r")[가-힣]*", " ", s)
        s = re.sub(r"\[[^\]]*\]", " ", s)              # phiên âm [업써요]
        # nhãn câu, nhãn chỗ trống của đề: (가)(나)(다)(라), ㉠㉡, ①②
        s = re.sub(r"\([가-하]\)|[㉠-㉣①-④]", " ", s)
        toks = kiwi.tokenize(s)
        for i, tok in enumerate(toks):
            tag = tok.tag.split("-")[0]  # VV-I, VA-I (bất quy tắc) vẫn phải kiểm
            if tag not in TAG_ND:
                continue
            w = tok.form + TAG_ND[tag]
            # gốc + 하 (따뜻/XR + 하/XSA) là một từ: 따뜻하다
            if tag == "XR" and i + 1 < len(toks) and toks[i + 1].form == "하":
                w = tok.form + "하다"
                if w == "이러하다":
                    continue  # 이러한: từ chỉ định, đã có trong ngữ pháp sơ cấp
            # danh từ + 님 (부모님, 선생님) là một mục từ riêng trong danh mục
            if tag == "NNG" and i + 1 < len(toks) and toks[i + 1].form == "님" and tok.form + "님" in lv:
                w = tok.form + "님"
            if w in BO_QUA_TU:
                continue
            n = lv.get(w)
            if n is None:
                la.setdefault(w, s.strip()[:40])
            elif cap and n > tran:
                vuot.setdefault(w, (n, s.strip()[:40]))
            elif cap and n > cap:
                tren.setdefault(w, (n, s.strip()[:40]))
    for w, (n, s) in tren.items():
        goc = w[:-1] if w.endswith("다") and len(w) > 2 else w
        if goc not in bang_txt:
            loi.append(f"Từ trên cấp bài {w} ({n}급) phải có trong bảng từ vựng kèm nghĩa: «{s}»")
        else:
            tt.append(f"{w} ({n}급)")
    for w, (n, s) in vuot.items():
        loi.append(f"Từ vượt cấp: {w} ({n}급) trong «{s}»")
    for w, s in la.items():
        if w in NGOAI.get("duyet", {}):
            continue
        ly_do = NGOAI.get("de-xuat", {}).get(w)
        cb.append(f"Từ không có trong danh mục NIKL: {w} trong «{s}»" + (f" [đề xuất cho phép: {ly_do}]" if ly_do else ""))
    return loi, cb, tt


def main():
    from kiwipiepy import Kiwi
    kiwi, lv = Kiwi(), nikl_levels()

    tong = 0
    for p in sys.argv[1:]:
        if os.path.basename(p) == "da-dang.json":
            continue
        loi, cb, tt = kiem(p, kiwi, lv)
        tong += len(loi)
        print(f"== {os.path.basename(p)}: {'ĐẠT' if not loi else 'CHẶN'} ({len(loi)} lỗi, {len(cb)} cảnh báo)"
              + (f" · từ trên cấp đã giải nghĩa: {', '.join(tt)}" if tt else ""))
        for x in loi: print("  LỖI", x)
        for x in cb: print("  CB ", x)
    sys.exit(1 if tong else 0)


if __name__ == "__main__":
    main()
