#!/usr/bin/env python3
"""Sinh bộ thẻ Miwiz của một đề từ de-nhap.md: MỖI CÂU MỘT THẺ, đúng loại câu của đề. TOPIK I: hai bộ Nghe, Đọc. TOPIK II: ba bộ Nghe (1-50), Đọc (1-50), Viết (51-54; thẻ loại 1 Nhớ/Quên: mặt trước là đề, mặt sau là đáp án mẫu kèm ý chính gạch đầu dòng).

  python3 skill/scripts/b10_build_deck.py <mã đề> [--so-de <thư mục exams/pbt>] [--ouput <thư mục>]

Ghi HAI bộ thẻ (người dùng chốt 2026-12-02: mỗi kỹ năng một bộ, như hai phần thi riêng của đề thật):
  ouput/<mã đề>/bo-the-nghe.json (câu Nghe 1-30) và bo-the-doc.json (câu Đọc 31-70), đầu vào của skill/miwiz/automation/tests/deck-exam-create.spec.ts.
Quy tắc:
  - tên bộ thẻ = tiêu đề bài học (b10_lesson_title.py) có chèn Nghe hoặc Đọc ngay sau số đề, trước tiêu đề PDF:
    "[Mã đề] Đề tham khảo số N - Nghe - <tiêu đề trong PDF>" (người dùng chốt 2026-12-02)
  - mọi câu là trắc nghiệm 4 phương án -> thẻ loại 2 "Trắc nghiệm"; câu chọn tranh (khối [HÌNH] loại A, 4 tranh) -> thẻ loại 8 "Trắc nghiệm hình ảnh"
    với 4 ảnh làm 4 đáp án, đúng thứ tự ①②③④
  - câu Nghe: đính kèm audio của câu (ouput/<mã>/voice/1-NN.mp3); câu thứ hai của nhóm dùng chung đoạn nghe (26, 28, 30...) đính kèm
    audio của câu đầu nhóm vì tệp riêng của nó chỉ có số câu và quãng nghỉ
  - câu có hình (loại B, C, D): đính kèm ảnh vào câu hỏi (ảnh dùng chung của nhóm, ví dụ 63-64, đính kèm cho cả hai câu)
  - nội dung câu hỏi gồm câu lệnh của nhóm, <보기>, đoạn văn dùng chung, câu lệnh riêng và đoạn của câu: thẻ đọc độc lập được như đề in
  - giải thích: đáp án đúng; câu Nghe kèm lời đọc (script)
Đường dẫn tệp trong JSON tính từ thư mục ouput/<mã đề>/. Chỉ đọc, không sửa de-nhap.md.
"""
import argparse, csv, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import b8_build_pdf as B  # noqa: E402
import b10_lesson_title as TT  # noqa: E402
import t2num as T2  # noqa: E402

CIRC = "①②③④"


def shared_picture_sources(groups, explicit, loai):
    """Thông báo TOPIK I 63–64 dùng chung ảnh, dù khối ảnh đặt trong câu 63."""
    result = dict(explicit)
    if loai == "T1":
        for group in groups:
            if group["a"] == 63 and group["b"] == 64:
                result.setdefault(64, 63)
    return result


def listening_source(group, item):
    """Nguồn audio của câu thứ hai có thể nằm trong câu đầu của cặp."""
    if item["voice"]:
        return item["n"], item["voice"]
    if group.get("voice_g"):
        return group["a"], group["voice_g"]
    if group["b"] == group["a"] + 1 and len(group["items"]) == 2:
        first = group["items"][0]
        if first["voice"]:
            return first["n"], first["voice"]
    return item["n"], []


def lines_of(g, c):
    q = []
    if g["lenh"]:
        rng = f"{g['a']}~{g['b']}" if g["a"] != g["b"] else str(g["a"])
        q.append(f"※ [{rng}] {g['lenh']}")
    if g["boki"]:
        q.append("<보기>")
        for x in g["boki"]:
            if B.OPT.findall(x):      # dòng phương án mẫu của <보기> (❶ ② ③ ④) là đáp án: không đưa vào câu hỏi
                continue
            q.append(x)
    if g["passage"]:
        q.append("\n".join(g["passage"]))
    q.append(f"{c['n']}." + (f" {c['lenh']}" if c["lenh"] else ""))
    q += c["stem"]
    text = "\n".join(x for x in q if x is not None)
    # <보기> viết cùng dòng với câu mẫu có thể được parser đưa vào passage.
    # Dòng phương án mẫu vẫn phải nằm ngoài câu hỏi, bất kể được phân loại ở đâu.
    text = "\n".join(line for line in text.splitlines() if not (
        re.match(r"^[ \t]*[①②③④❶❷❸❹]", line) and len(B.OPT.findall(line)) >= 2
    ))
    return re.sub(r"</?u>", "", text)


def hinh_thanh_chu(raw, n):
    """Nội dung chữ của các khối [HÌNH | câu n ...] trong phần Viết: lớp chữ (loại D) hoặc tiêu đề + số liệu (loại E)."""
    seg = raw.split("# PHẦN VIẾT", 1)[-1].split("# PHẦN ĐỌC", 1)[0]
    import b7_make_text_images as TextImages
    import b7_make_chart_images as Charts
    out = []
    # Dùng cùng bộ đọc với bước dựng ảnh: khối có hoặc không có hàng rào Markdown đều hợp lệ.
    for block in TextImages.parse(seg):
        if block["cau"] == n:
            out += [layer["text"] for layer in block["layers"]]
    for block in Charts.parse(seg):
        if block["cau"] != n:
            continue
        if block["tieu_de"]:
            out.append(block["tieu_de"])
        if block["don_vi"]:
            out.append("단위: " + block["don_vi"])
        if block["chuoi"]:
            out.append("(" + " | ".join(block["chuoi"]) + ")")
        out += [" | ".join(row) for row in block["rows"]]
        out.append("")
    return "\n".join(out).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--ouput", default=None, help="thư mục gốc của file cuối (mặc định ouput/Topik1 hoặc ouput/Topik2)")
    a = ap.parse_args()
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    out_dir = T2.ouput_dir(ROOT, a.ma_de, a.ouput)
    raw = open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read()
    mm = re.match(r"PBT-(T[12])-\d+$", a.ma_de)
    if not mm:
        sys.exit("Mã đề phải dạng PBT-T1-0001 hoặc PBT-T2-0001")
    loai = mm.group(1)
    t2 = loai == "T2"
    groups = B.parse(raw, loai)
    raw_viet = raw
    pre = "2" if t2 else "1"
    kk = (lambda c: T2.key(c["part"], c["n"])) if t2 else (lambda c: c["n"])  # noqa: E731
    pt = lambda c: c["part"] if t2 else ("nghe" if c["n"] <= 30 else "doc")  # noqa: E731
    # "Hình dùng chung câu X–Y (khối [HÌNH] đặt ở câu X)": hình của câu X cũng gắn cho các câu còn lại của cặp
    chung = {}
    for m in re.finditer(r"Hình dùng chung câu (\d+)\s*[–-]\s*(\d+)", raw):
        for k in range(int(m.group(1)) + 1, int(m.group(2)) + 1):
            chung[k] = int(m.group(1))     # số câu như viết trong de-nhap.md (TOPIK II: số phẳng), khớp khóa kk(c)
    chung = shared_picture_sources(groups, chung, loai)
    own = {kk(c): c["imgs"] for g in groups for c in g["items"]}
    khung = T2.load_khung(os.path.join(d, "khung.tsv"), loai)
    titles = ({"nghe": TT.title_of(a.ma_de, root, "nghe-viet", False), "viet": TT.title_of(a.ma_de, root, "nghe-viet", False), "doc": TT.title_of(a.ma_de, root, "doc", False)}
              if t2 else {"nghe": TT.title_of(a.ma_de, root, None, False), "doc": TT.title_of(a.ma_de, root, None, False)})
    cards, loi = [], []
    for g in groups:
        for c in g["items"]:
            n = c["n"]
            key_c = kk(c)
            if t2 and c["part"] == "viet":
                front = lines_of(g, c)
                if c["imgs"] or g["imgs"]:
                    # thẻ loại 1 không đính kèm ảnh: đưa nội dung chữ/số liệu của hình vào mặt trước
                    image_text = hinh_thanh_chu(raw_viet, n)
                    if not image_text:
                        loi.append(f"Viết {n}: chưa chuyển được nội dung hình thành chữ cho mặt trước")
                    front += "\n" + image_text
                back = "Đáp án mẫu:\n" + "\n".join(c["mau"])
                if c["y"]:
                    back += "\n\nÝ chính:\n" + "\n".join("- " + x for x in c["y"])
                if not c["mau"]:
                    loi.append(f"Viết {n}: thiếu đáp án mẫu")
                cards.append({"cau": n, "_k": key_c, "diem": c["diem"], "type": 1, "front": front, "back": back})
                continue
            if len(c["opts"]) != 4 and not [i for i in (c["imgs"] or g["imgs"]) if i["loai"] in "AE"]:   # TOPIK II Nghe 3: 4 đồ thị loại E làm phương án
                loi.append(f"câu {n}: không có đúng 4 phương án")
                continue
            ans_i = CIRC.index(c["dap_an"]) if c["dap_an"] in CIRC else -1
            if ans_i < 0 or c["dap_an"] != khung[key_c]["dap_an_dung"]:
                loi.append(f"{T2.label(key_c, loai)}: đáp án {c['dap_an']} không khớp khung {khung[key_c]['dap_an_dung']}")
                continue
            pics = [i for i in (c["imgs"] or g["imgs"]) if i["loai"] in "AE"]
            card = {"cau": n, "_k": key_c, "diem": c["diem"]}
            # audio (câu Nghe)
            if pt(c) == "nghe":
                tr, script = listening_source(g, c)
                card["audio"] = f"voice/{pre}-{tr:02d}.mp3"
                gi = "Đáp án đúng: " + c["dap_an"]
                sc = " / ".join(x.strip() for x in script if x.strip())
                card["giai_thich"] = gi + (f". Script: {sc}" if sc else "")
            else:
                card["giai_thich"] = "Đáp án đúng: " + c["dap_an"]
            if len(pics) == 4:
                card.update(type=8, question=lines_of(g, c))
                card["answers"] = [{"image": f"anh/{p['tep']}", "correct": k == ans_i} for k, p in enumerate(pics)]
            else:
                card.update(type=2, question=lines_of(g, c))
                card["answers"] = [{"text": t, "correct": k == ans_i} for k, (_, t) in enumerate(c["opts"])]
                im = [i for i in (c["imgs"] or g["imgs"] or (own.get(chung[key_c], []) if key_c in chung else [])) if i["loai"] in "BCDE"]
                if im:
                    card["image"] = f"anh/{im[0]['tep']}"
            for k in ("audio", "image"):
                if k in card and not os.path.isfile(os.path.join(out_dir, card[k])):
                    loi.append(f"câu {n}: thiếu tệp {card[k]} trong ouput/{a.ma_de} (chạy b10_export_output.py)")
            for ans in card["answers"]:
                if "image" in ans and not os.path.isfile(os.path.join(out_dir, ans["image"])):
                    loi.append(f"câu {n}: thiếu tệp {ans['image']}")
            cards.append(card)
    cards.sort(key=lambda x: x["_k"])
    if sorted(x["_k"] for x in cards) != sorted(khung):
        loi.append("số thẻ không khớp số câu trong khung")
    if loi:
        sys.exit("Không sinh được bộ thẻ:\n  - " + "\n  - ".join(loi[:15]))
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)
    old = os.path.join(out_dir, "bo-the.json")
    if os.path.exists(old):
        os.remove(old)                      # bản gộp 70 thẻ cũ không còn dùng
    print("\n".join(sorted(set(titles.values()))))
    if t2:
        bo = (("nghe", "Nghe", lambda c: c["_k"] <= 50), ("doc", "Đọc", lambda c: c["_k"] > 54), ("viet", "Viết", lambda c: 50 < c["_k"] <= 54))
    else:
        bo = (("nghe", "Nghe", lambda c: c["_k"] <= 30), ("doc", "Đọc", lambda c: c["_k"] > 30))
    for key, ten, sel in bo:
        part = [c for c in cards if sel(c)]
        if not part:
            continue
        title = titles[key]
        m = re.match(r"^(\[.+?\] Đề tham khảo số \d+) - (.+)$", title)
        name = f"{m.group(1)} - {ten} - {m.group(2)}" if m else f"{title} - {ten}"
        deck = {"deckName": name, "ma_de": a.ma_de, "ky_nang": key, "cau_dau": part[0]["cau"], "cards": [{k: v for k, v in c.items() if k != "_k"} for c in part]}
        json.dump(deck, open(os.path.join(out_dir, f"bo-the-{key}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"  {deck['deckName']}: {len(part)} thẻ ({sum(c['type'] == 8 for c in part)} hình ảnh, {sum('audio' in c for c in part)} audio, "
              f"{sum('image' in c for c in part)} ảnh trong câu hỏi) -> bo-the-{key}.json")


if __name__ == "__main__":
    main()
