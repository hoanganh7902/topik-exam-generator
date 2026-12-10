#!/usr/bin/env python3
"""Kiểm nhanh bằng máy cho câu SẮP XẾP (TOPIK II 67–69 ...) và câu CHÈN CÂU (93–95 ...) trong `de-nhap.md` hoặc một phần `parts/*.md`.

  python3 skill/scripts/b5_check_mo_ho.py <mã đề> [--phan doc-b] [--so-de <thư mục exams/pbt>]   (hoặc --tep <đường dẫn .md>)

GIỚI HẠN (quan trọng): máy KHÔNG xác định được một câu có hai đáp án hợp lý hay không; việc đó chỉ người giải độc lập (vai 02-giai-mu) làm được.
Script chỉ bắt các lỗi chắc chắn, để tác nhân soạn sửa ngay khi soạn, khỏi tốn một lượt evals:
  Sắp xếp:  số phương án khác 4 hoặc trùng nhau; phương án không phải hoán vị đủ các nhãn (가)(나)...; đáp án đúng không có trong phương án;
            ĐÁP ÁN ĐÚNG mở đầu bằng câu có liên từ/đại từ cần tiền ngữ (그래서, 이렇게, 그다음에...);
            ĐÁP ÁN ĐÚNG đặt câu có "먼저/처음에/첫째" sau câu có "그다음/다음으로/둘째", hoặc "마지막으로" không ở cuối.
  Chèn câu: thiếu câu chèn (dòng bắt đầu bằng ">"), thiếu hoặc lặp ký hiệu ㉠㉡㉢㉣ trong đoạn, phương án không ánh xạ tới 4 vị trí khác nhau,
            đáp án đúng không hợp lệ.
Chỉ ĐỌC, in ra màn hình; mã thoát 1 nếu có lỗi CHẶN.
"""
import argparse, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
CAU = re.compile(r"^###\s+câu\s+(\d+)\s*\(([^)]*)\)\s*$", re.M)
DAP_AN = re.compile(r"đáp án\s*([①②③④])")
MARK = "①②③④"
NHAN = ["가", "나", "다", "라", "마", "바"]
# liên từ / đại từ cần tiền ngữ: câu mở đầu bằng chúng không thể đứng đầu đoạn
CAN_TIEN_NGU = ("그래서", "그러나", "그런데", "그러면", "그렇지만", "하지만", "그래도", "그다음", "이렇게", "그렇게", "이처럼", "그처럼",
                "이런", "그런", "그럴 때", "따라서", "그러므로", "그 때문에", "이 때문에", "그리고", "마지막으로", "다음으로", "그 후", "그 뒤")
DAU = ("먼저", "처음에", "첫째", "우선")
GIUA = ("그다음", "다음으로", "둘째", "그 후", "그 뒤")
CUOI = ("마지막으로",)


def _blocks(text):
    if "<!-- BẮT ĐẦU TỰ SINH -->" in text:
        text = text[:text.index("<!-- BẮT ĐẦU TỰ SINH -->")]
    ms = list(CAU.finditer(text))
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(text)
        body = re.split(r"^(?:---|## )", text[m.end():end], maxsplit=1, flags=re.M)[0]
        yield int(m.group(1)), m.group(2), body


def _opts(body):
    """Các dòng phương án: trả {①: nội dung, ...} từ dòng chứa ① và ②."""
    for l in body.splitlines():
        if "①" in l and "②" in l:
            parts = re.split(r"\s*([①②③④])\s*", l)
            return {parts[i]: parts[i + 1].strip() for i in range(1, len(parts) - 1, 2)}
    return {}


def kiem_sap_xep(cau, head, body, out):
    sents = {}
    for l in body.splitlines():
        m = re.match(r"^\(([가-힣])\)\s*(.+)$", l.strip())
        if m:
            sents[m.group(1)] = m.group(2)
    opts = _opts(body)
    da = DAP_AN.search(head)
    if len(sents) < 3 or not opts:
        return
    nhan = set(sents)
    if len(opts) != 4:
        out.append((cau, "CHẶN", f"số phương án {len(opts)} ≠ 4"))
        return
    seqs = {}
    for k, v in opts.items():
        s = re.findall(r"\(([가-힣])\)", v)
        seqs[k] = s
        if set(s) != nhan or len(s) != len(nhan):
            out.append((cau, "CHẶN", f"phương án {k} không phải hoán vị đủ các nhãn {sorted(nhan)}: {v}"))
    if len({tuple(s) for s in seqs.values()}) < 4:
        out.append((cau, "CHẶN", "có hai phương án giống nhau"))
    if not da or da.group(1) not in seqs:
        out.append((cau, "CHẶN", "đáp án đúng không nằm trong phương án"))
        return
    key = seqs[da.group(1)]
    if set(key) != nhan:
        return
    first = sents[key[0]]
    for w in CAN_TIEN_NGU:
        if first.startswith(w):
            out.append((cau, "CHẶN", f"đáp án đúng mở đầu bằng câu ({key[0]}) '{w}...' cần tiền ngữ: {first[:30]}"))
            break

    def pos(words):
        return [i for i, n in enumerate(key) if any(w in sents[n] for w in words)]
    d, g, c = pos(DAU), pos(GIUA), pos(CUOI)
    if d and g and min(g) < max(d):
        out.append((cau, "CHẶN", "đáp án đúng đặt câu '먼저/처음에/첫째' sau câu '그다음/다음으로/둘째'"))
    # "마지막으로" chỉ được báo khi sau nó còn câu bước đầu/giữa (câu kết luận không chứa các từ này vẫn được đứng sau)
    if c and any(i > max(c) for i in d + g):
        out.append((cau, "CHẶN", "đáp án đúng đặt câu '마지막으로' trước câu bước đầu/giữa"))


def kiem_chen(cau, head, body, out):
    ins = [l for l in body.splitlines() if l.lstrip().startswith(">")]
    marks = re.findall(r"\(\s*([㉠㉡㉢㉣])\s*\)", "\n".join(l for l in body.splitlines() if not l.startswith(("Nhiễu", "Ghi chú"))))
    opts = _opts(body)
    da = DAP_AN.search(head)
    if not ins:
        out.append((cau, "CHẶN", "thiếu câu chèn (dòng bắt đầu bằng '>')"))
        return
    if sorted(marks) != sorted("㉠㉡㉢㉣"):
        out.append((cau, "CHẶN", f"ký hiệu vị trí trong đoạn phải đủ ㉠㉡㉢㉣ mỗi cái một lần, hiện có: {''.join(marks)}"))
    ms = {k: re.findall(r"[㉠㉡㉢㉣]", v) for k, v in opts.items()}
    if len(opts) != 4 or any(len(v) != 1 for v in ms.values()) or len({v[0] for v in ms.values()}) != 4:
        out.append((cau, "CHẶN", "bốn phương án phải ứng với bốn vị trí ㉠㉡㉢㉣ khác nhau"))
    if not da or da.group(1) not in opts:
        out.append((cau, "CHẶN", "đáp án đúng không nằm trong phương án"))


def kiem_text(text):
    out = []
    for cau, head, body in _blocks(text):
        if re.search(r"^\(가\)", body, re.M):
            kiem_sap_xep(cau, head, body, out)
        elif re.search(r"^\s*>\s*\S", body, re.M) and re.search(r"\(\s*[㉠㉡㉢㉣]\s*\)", body):
            kiem_chen(cau, head, body, out)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de", nargs="?")
    ap.add_argument("--phan", default=None, help="tên phần trong parts/ (không cần .md)")
    ap.add_argument("--tep", default=None, help="đường dẫn tệp .md bất kỳ")
    ap.add_argument("--so-de", default=None)
    a = ap.parse_args()
    if a.tep:
        p = a.tep
    else:
        if not a.ma_de:
            sys.exit("Cần <mã đề> hoặc --tep")
        root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
        p = os.path.join(root, a.ma_de, "parts", a.phan + ".md") if a.phan else os.path.join(root, a.ma_de, "de-nhap.md")
    if not os.path.isfile(p):
        sys.exit(f"Không thấy {p}")
    out = kiem_text(open(p, encoding="utf-8").read())
    for cau, lv, msg in out:
        print(f"{lv} câu {cau}: {msg}")
    if not out:
        print("Không có lỗi chắc chắn (máy không xác định được câu có hai đáp án hay không: cần người giải độc lập).")
    sys.exit(1 if any(lv == "CHẶN" for _, lv, _ in out) else 0)


if __name__ == "__main__":
    main()
