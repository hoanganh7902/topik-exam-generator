#!/usr/bin/env python3
"""Bước 5, kiểm "câu cùng ý" giữa đề đang soạn và các đề đã có trong sổ đề.

Quy tắc (design-guide/pbt/chung.md mục 5, quy tắc 7): tỉ lệ câu cùng ý với một câu của đề khác
(cùng tình huống, cùng thông tin, cùng đáp án đúng, dù diễn đạt khác) không quá 20% so với
BẤT KỲ đề nào trong sổ đề.

Script chỉ LỌC các cặp nghi ngờ bằng độ giống ký tự Hàn (bigram); việc kết luận "cùng ý"
là của người đọc (mô hình) trên các cặp được in ra.

Dùng:
  python3 -I skill/scripts/b5_check_similar.py <mã đề> [--nguong 0.45] [--so-de ../exams/pbt]
Đọc exams/pbt/<mã>/de-nhap.md và khung.tsv; so với mọi thư mục đề khác có de-nhap.md
(trừ TOPIK_De_thi và _text). Ghi báo cáo ra exams/pbt/<mã>/bao-cao-cung-y.md.
"""
import argparse, csv, glob, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b5_check_nghe_t1 as N1  # noqa: E402

# TOPIK I Nghe câu 1–14 và Đọc câu 31–39 từ PBT-T1-0088 (người dùng duyệt 2026-12-18): đáp án được dùng lại như đề thật,
# lời thoại và đoạn văn ngắn theo khuôn; chỉ tính cùng ý khi nội dung gần như y hệt (độ giống nội dung >= NGUONG_KHUON), không cộng điểm đáp án.
NGUONG_KHUON = 0.85
CAU_KHUON = ((1, 14), (31, 39))

CAU = re.compile(r"^###\s+câu\s+(\d+)\s*\(([^)]*)\)", re.M)
DAP_AN = re.compile(r"đáp án\s*([①②③④])")
OPT = re.compile(r"([①②③④❶❷❸❹])\s*(.*?)(?=\s*[①②③④❶❷❸❹]|\s*$)", re.S)
MAP = {"❶": "①", "❷": "②", "❸": "③", "❹": "④"}


def hangul(s):
    return re.sub(r"[^가-힣0-9]", "", s)


def bigrams(s):
    s = hangul(s)
    if len(s) < 2:
        return {s} if s else set()
    return {s[i:i + 2] for i in range(len(s) - 1)}


def jac(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def parse_exam(dirpath):
    """Trả {so_cau: {'noi_dung': str, 'dap_an': str, 'goc': str}}."""
    out = {}
    for f in sorted(glob.glob(os.path.join(dirpath, "de-nhap.md"))):
        t = open(f, encoding="utf-8").read()
        ms = list(CAU.finditer(t))
        # Đoạn văn dùng chung của nhóm (nằm giữa tiêu đề "## Nhóm" và "### câu" đầu) phải được ghép
        # vào nội dung từng câu của nhóm; nếu không, các câu chung đoạn chỉ còn dòng câu lệnh và
        # bị báo trùng nhầm giữa các đề.
        sec_starts = [h.start() for h in re.finditer(r"^## ", t, flags=re.M)]
        sec_of = {}
        for i, m in enumerate(ms):
            sec_of[i] = max([s for s in sec_starts if s < m.start()], default=None)
        passage = {}
        for i, m in enumerate(ms):
            s = sec_of[i]
            if s is None or s in passage:
                continue
            seg = t[s:m.start()]
            # Phần đầu nhóm (đoạn văn chung, [VOICE] chung, hình chung) thuộc về MỌI câu của nhóm, dù đề dùng dấu "**Đoạn văn**" hay
            # chỉ đặt đoạn sau dòng "**Câu lệnh:**" (2026-12-10: bản cũ bỏ sót kiểu thứ hai, nên câu thứ hai của nhóm chỉ còn câu lệnh
            # chuẩn và bị báo trùng 1,00 với mọi đề, đồng thời không so được đoạn chung). Bỏ dòng tiêu đề nhóm và dòng câu lệnh chuẩn.
            seg = re.sub(r"^## .*$|^\*\*Câu lệnh:\*\*.*$|^\*\*Đoạn văn[^\n]*$|^---.*$|^Hình dùng chung.*$", "", seg, flags=re.M)
            # ví dụ mẫu <보기> của nhóm là phần cố định của dạng bài, không phải nội dung đề: không đưa vào so sánh
            seg = re.sub(r"<보기>.*?(?:\n\s*\n|\Z)", "", seg, flags=re.S)
            passage[s] = seg.strip()
        # Đoạn nghe chung của nhiều câu (khối "[VOICE | câu 25–26]" đặt ở câu đầu): các câu còn lại trong khoảng cũng phải mang nội dung đó
        voices = [(int(a), int(b or a), txt) for a, b, txt in
                  re.findall(r"\[VOICE\s*\|\s*câu\s*(\d+)(?:\s*[–-]\s*(\d+))?[^\]]*\]\n(.*?)```", t, flags=re.S)]
        for i, m in enumerate(ms):
            end = ms[i + 1].start() if i + 1 < len(ms) else len(t)
            body = t[m.end():end]
            body = re.split(r"^(?:---|## )", body, maxsplit=1, flags=re.M)[0]
            if sec_of[i] is not None and passage.get(sec_of[i]):
                body = passage[sec_of[i]] + "\n" + body
            # hình dùng chung (khối [HÌNH] chỉ đặt ở câu đầu của nhóm, vd. 63–64): câu sau lấy lại chữ của hình
            # chỉ coi là "câu đã có hình riêng" khi có KHỐI hình thật ("[HÌNH | câu ..."); dòng ghi chú "(khối [HÌNH] đặt ở câu 63)" không tính
            # (2026-12-10: bản trước kiểm chuỗi "[HÌNH" trơn nên câu 64 của nhóm hình chung 63–64 không lấy lại chữ của hình, bị báo trùng 1,00 với mọi đề)
            if not re.search(r"\[HÌNH\s*\|", body) and sec_of[i] is not None:
                s0 = sec_of[i]
                nxt = [h for h in sec_starts if h > s0]
                sec_txt = t[s0:(nxt[0] if nxt else len(t))]
                blocks = re.findall(r"```\n(\[HÌNH.*?)```", sec_txt, flags=re.S)
                if blocks:
                    body = body + "\n" + "\n".join(blocks)
            if "[VOICE" not in body:
                for a_, b_, txt in voices:
                    if a_ <= int(m.group(1)) <= b_:
                        body = body + "\n" + txt
                        break
            da = DAP_AN.search(m.group(2))
            if not da:
                # T2 Viết có đáp án mẫu, không có phương án trắc nghiệm trong tiêu đề.
                # Vẫn so đề bài và đáp án thật; không giả một lựa chọn ① để lọt parser.
                if not re.search(r"^\[VIẾT\s*\|\s*câu\s*" + re.escape(m.group(1)) + r"\s*\|", body, re.M):
                    continue
                prompt, separator, sample = body.partition("Đáp án mẫu:")
                if not separator:
                    sample = ""
                sample = re.split(r"^Lỗi thường gặp:|^Ý chính|^Barem", sample, maxsplit=1, flags=re.M)[0]
                prompt = re.sub(r"^Câu lệnh:.*$", "", prompt, flags=re.M)
                prompt = re.sub(r"\[(?:VIẾT|HÌNH)[^\]]*\]|```", " ", prompt)
                out[int(m.group(1))] = {"noi_dung": prompt.strip(), "dap_an": sample.strip(),
                                       "goc": os.path.basename(f)}
                continue
            body = re.sub(r"^Nhiễu:.*$", "", body, flags=re.M)
            body = re.sub(r"\[VOICE[^\]]*\]|```|\[HÌNH[^\]]*\]", " ", body)
            # tách dòng phương án (chứa ①②③④)
            lines = body.splitlines()
            opt_lines = [l for l in lines if "①" in l and "②" in l]
            content = "\n".join(l for l in lines if l not in opt_lines)
            opts = {}
            for l in opt_lines:
                for mo in OPT.finditer(l):
                    opts[MAP.get(mo.group(1), mo.group(1))] = mo.group(2).strip()
            n = int(m.group(1))
            out[n] = {"noi_dung": content.strip(), "dap_an": opts.get(da.group(1), ""),
                      "goc": os.path.basename(f)}
    return out


def nhom_map(dirpath):
    p = os.path.join(dirpath, "khung.tsv")
    if not os.path.exists(p):
        return {}
    with open(p, encoding="utf-8") as fh:
        return {int(r["so_cau"]): r["nhom_dang"] for r in csv.DictReader(fh, delimiter="\t")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--nguong", type=float, default=0.45)
    ap.add_argument("--so-de", default=None, help="thư mục chứa các đề (mặc định exams/pbt)")
    a = ap.parse_args()
    root = a.so_de or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "exams", "pbt")
    root = os.path.normpath(root)
    cur_dir = os.path.join(root, a.ma_de)
    cur = parse_exam(cur_dir)
    if not cur:
        sys.exit(f"Không đọc được câu nào ở {cur_dir}/de-nhap.md")
    cur_nhom = nhom_map(cur_dir)
    loai = a.ma_de.split("-")[1] if "-" in a.ma_de else ""
    others = [d for d in sorted(glob.glob(os.path.join(root, "*")))
              if os.path.isdir(d) and os.path.basename(d) not in (a.ma_de, "TOPIK_De_thi", "_text")
              and glob.glob(os.path.join(d, "de-nhap.md"))
              and (not loai or f"-{loai}-" in os.path.basename(d))]
    rep = [f"# Báo cáo câu cùng ý: {a.ma_de}", "",
           f"Ngưỡng lọc: {a.nguong}. Số câu đề này: {len(cur)}. Số đề trong sổ để so: {len(others)}.", ""]
    if not others:
        rep.append("Sổ đề chưa có đề nào khác cùng loại: không có gì để so (đạt mặc nhiên).")
    for d in others:
        old = parse_exam(d)
        old_nhom = nhom_map(d)
        limit = int(0.2 * len(cur))  # số câu cùng ý tối đa (không quá 20%)
        flagged = []
        for n, q in cur.items():
            khuon = N1.ap_dung(a.ma_de) and any(x <= n <= y for x, y in CAU_KHUON)
            bq, ba = bigrams(q["noi_dung"]), bigrams(q["dap_an"])
            best = None
            for m, o in old.items():
                if cur_nhom and old_nhom and cur_nhom.get(n) != old_nhom.get(m):
                    continue  # chỉ so cùng nhóm dạng
                sc_c = jac(bq, bigrams(o["noi_dung"]))
                sc_a = jac(ba, bigrams(o["dap_an"]))
                # Đáp án trùng được tính khi: nội dung có ít nhiều chung (>= 0.15), hoặc đáp án đủ dài/cụ thể
                # (>= 6 chữ Hàn) mà trùng gần hết (>= 0.8); đáp án ngắn kiểu một từ thì chỉ trùng thôi chưa đủ.
                # Đáp án chỉ một hay hai âm tiết (trợ từ 에, 에서; liên từ 그래서) không mang thông tin: không đủ để tính "đáp án trùng"
                # (2026-12-10: câu 34 ↔ 39 bị 0,58 chỉ vì cùng đáp án "에" dù nội dung chỉ giống 0,17).
                ans_ok = (sc_c >= 0.15 and min(len(hangul(q["dap_an"])), len(hangul(o["dap_an"]))) >= 3) or (sc_a >= 0.8 and len(hangul(o["dap_an"])) >= 6)
                sc = max(sc_c, 0.5 * sc_c + 0.5 * sc_a if ans_ok else 0.0)
                if khuon:
                    sc = sc_c if sc_c >= NGUONG_KHUON else 0.0
                if sc >= a.nguong and (best is None or sc > best[0]):
                    best = (sc, m, o, sc_c, sc_a)
            if best:
                flagged.append((n, q, best))
        rep += [f"## So với {os.path.basename(d)}", "",
                f"Cặp nghi ngờ: {len(flagged)}. Giới hạn cùng ý: tối đa {limit} câu (20% của {len(cur)}).", ""]
        for n, q, (sc, m, o, sc_c, sc_a) in flagged:
            rep += [f"### câu {n} ↔ câu {m} (điểm {sc:.2f}; nội dung {sc_c:.2f}, đáp án {sc_a:.2f})", "",
                    f"- Đề này: {' '.join(q['noi_dung'].split())} → **{q['dap_an']}**",
                    f"- Đề cũ: {' '.join(o['noi_dung'].split())} → **{o['dap_an']}**", ""]
        rep += ["Việc cần làm: đọc từng cặp, đánh dấu cặp CÙNG Ý (cùng tình huống, cùng thông tin, cùng đáp án đúng). "
                f"Nếu số cặp cùng ý > {limit} thì viết lại các câu cùng ý của đề này (chỉ câu đó).", ""]
    out = os.path.join(cur_dir, "bao-cao-cung-y.md")
    open(out, "w", encoding="utf-8").write("\n".join(rep))
    print(f"Đã ghi {out}")
    print("\n".join(rep[:6]))


if __name__ == "__main__":
    main()
