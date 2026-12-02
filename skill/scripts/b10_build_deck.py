#!/usr/bin/env python3
"""Sinh bộ thẻ Miwiz của một đề từ de-nhap.md: MỖI CÂU MỘT THẺ, đúng loại câu của đề. Dùng lại cho mọi đề TOPIK I.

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
import b10_lesson_title as T  # noqa: E402

CIRC = "①②③④"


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
    return re.sub(r"</?u>", "", "\n".join(x for x in q if x is not None))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--ouput", default=os.path.join(ROOT, "ouput"))
    a = ap.parse_args()
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    out_dir = os.path.join(a.ouput, a.ma_de)
    raw = open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read()
    groups = B.parse(raw)
    # "Hình dùng chung câu X–Y (khối [HÌNH] đặt ở câu X)": hình của câu X cũng gắn cho các câu còn lại của cặp
    chung = {}
    for m in re.finditer(r"Hình dùng chung câu (\d+)\s*[–-]\s*(\d+)", raw):
        for k in range(int(m.group(1)) + 1, int(m.group(2)) + 1):
            chung[k] = int(m.group(1))
    own = {c["n"]: c["imgs"] for g in groups for c in g["items"]}
    khung = {int(r["so_cau"]): r for r in csv.DictReader(open(os.path.join(d, "khung.tsv"), encoding="utf-8"), delimiter="\t")}
    title = T.title_of(a.ma_de, root)
    cards, loi = [], []
    for g in groups:
        for c in g["items"]:
            n = c["n"]
            if len(c["opts"]) != 4 and not [i for i in c["imgs"] if i["loai"] == "A"]:
                loi.append(f"câu {n}: không có đúng 4 phương án")
                continue
            ans_i = CIRC.index(c["dap_an"]) if c["dap_an"] in CIRC else -1
            if ans_i < 0 or c["dap_an"] != khung[n]["dap_an_dung"]:
                loi.append(f"câu {n}: đáp án {c['dap_an']} không khớp khung {khung[n]['dap_an_dung']}")
                continue
            pics = [i for i in (c["imgs"] or g["imgs"]) if i["loai"] == "A"]
            card = {"cau": n, "diem": c["diem"]}
            # audio (câu Nghe)
            if n <= 30:
                tr = n
                if n != g["a"] and g.get("voice_g"):
                    tr = g["a"]
                card["audio"] = f"voice/1-{tr:02d}.mp3"
                script = c["voice"] or g.get("voice_g", [])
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
                im = [i for i in (c["imgs"] or g["imgs"] or own.get(chung.get(n), [])) if i["loai"] in "BCD"]
                if im:
                    card["image"] = f"anh/{im[0]['tep']}"
            for k in ("audio", "image"):
                if k in card and not os.path.isfile(os.path.join(out_dir, card[k])):
                    loi.append(f"câu {n}: thiếu tệp {card[k]} trong ouput/{a.ma_de} (chạy b10_export_output.py)")
            for ans in card["answers"]:
                if "image" in ans and not os.path.isfile(os.path.join(out_dir, ans["image"])):
                    loi.append(f"câu {n}: thiếu tệp {ans['image']}")
            cards.append(card)
    cards.sort(key=lambda x: x["cau"])
    if sorted(x["cau"] for x in cards) != sorted(khung):
        loi.append("số thẻ không khớp số câu trong khung")
    if loi:
        sys.exit("Không sinh được bộ thẻ:\n  - " + "\n  - ".join(loi[:15]))
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)
    old = os.path.join(out_dir, "bo-the.json")
    if os.path.exists(old):
        os.remove(old)                      # bản gộp 70 thẻ cũ không còn dùng
    print(title)
    for key, ten, sel in (("nghe", "Nghe", lambda c: c["cau"] <= 30), ("doc", "Đọc", lambda c: c["cau"] > 30)):
        part = [c for c in cards if sel(c)]
        if not part:
            continue
        m = re.match(r"^(\[.+?\] Đề tham khảo số \d+) - (.+)$", title)
        name = f"{m.group(1)} - {ten} - {m.group(2)}" if m else f"{title} - {ten}"
        deck = {"deckName": name, "ma_de": a.ma_de, "ky_nang": key, "cau_dau": part[0]["cau"], "cards": part}
        json.dump(deck, open(os.path.join(out_dir, f"bo-the-{key}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"  {deck['deckName']}: {len(part)} thẻ ({sum(c['type'] == 8 for c in part)} hình ảnh, {sum('audio' in c for c in part)} audio, "
              f"{sum('image' in c for c in part)} ảnh trong câu hỏi) -> bo-the-{key}.json")


if __name__ == "__main__":
    main()
