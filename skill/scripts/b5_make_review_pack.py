#!/usr/bin/env python3
"""Tầng 3 của evals vòng 1: soạn GÓI DUYỆT cho người bản ngữ / giáo viên tiếng Hàn.

  python3 skill/scripts/b5_make_review_pack.py <mã đề> [--so-de <thư mục exams/pbt>] [--doc-ky 15,46,57]

Chạy SAU khi tầng 1 và tầng 2 không còn lỗi CHẶN. Ghi exams/pbt/<mã>/goi-duyet-ban-ngu.md gồm:
  1. Tóm tắt kết quả evals và mã phiên bản nội dung (chữ ký chỉ có hiệu lực với đúng phiên bản này).
  2. Hướng dẫn và danh sách việc cần đọc kỹ (tự nhiên, mẫu mực, lịch sự, định kiến, đáp án duy nhất...).
  3. Bảng CẢNH BÁO còn mở: mỗi dòng có trích câu, gợi ý của hệ thống, ô "Quyết định" để người duyệt điền.
  4. Bảng "Phát hiện thêm" để ghi lỗi người duyệt tự thấy.
  5. Khối kết luận và chữ ký.
Người duyệt trả lại chính file này (đã điền). Việc chuyển kết quả thành vong1/tang3.json do bước nhập đảm nhiệm.
"""
import argparse, hashlib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import b5_run_evals as R  # noqa: E402

BD = "<!-- BẮT ĐẦU TỰ SINH -->"
CAU = re.compile(r"^###\s+câu\s+(\d+)", re.M)
NHOM = re.compile(r"^##\s+Nhóm\s+(\d+)(?:\s*[–-]\s*(\d+))?\s*$", re.M)


def version_code(text):
    h = R.hash_cau(text)
    return hashlib.sha1("".join(h[n] for n in sorted(h)).encode("utf-8")).hexdigest()[:8]


def excerpt(text, n):
    """Trích nhóm chứa câu n: câu lệnh, đoạn chung, rồi riêng câu n (bỏ dòng Nhiễu)."""
    if BD in text:
        text = text[:text.index(BD)]
    ms = list(NHOM.finditer(text))
    for i, gm in enumerate(ms):
        sec = text[gm.end(): ms[i + 1].start() if i + 1 < len(ms) else len(text)]
        sec = re.split(r"^<!--", sec, maxsplit=1, flags=re.M)[0]
        cm = list(CAU.finditer(sec))
        for j, c in enumerate(cm):
            if int(c.group(1)) != n:
                continue
            head = sec[: cm[0].start()].strip()
            end = cm[j + 1].start() if j + 1 < len(cm) else len(sec)
            body = re.split(r"^---\s*$", sec[c.start():end], maxsplit=1, flags=re.M)[0].strip()
            return f"## Nhóm {gm.group(1)}–{gm.group(2) or gm.group(1)}\n{head}\n\n{body}"
    return "(không tìm thấy câu trong bản nháp)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--bo-cong", action="store_true", help="không đòi tầng 1–2 hết CHẶN (dùng khi mọi vai chạy cùng một đợt: b5_round.py chuan-bi)")
    ap.add_argument("--doc-ky", default="", help="các câu nên đọc kỹ thêm (ví dụ do giải độc lập thấy chắc ở mức vừa), cách nhau dấu phẩy")
    a = ap.parse_args()
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    text = open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read()
    vd = os.path.join(d, "vong1")
    st = R.load_json(os.path.join(vd, "trang-thai.json"), {})
    if not st:
        sys.exit("Chưa có vong1/trang-thai.json: chạy b5_run_evals.py trước")
    chan_mo = [x for t in ("1", "2", "3") for x in st["loi"].get(t, []) if x.get("muc") == "CHẶN"]
    chua_pass = [n for n, r in st["cau"].items() if not (r["pass"]["1"] and r["pass"]["2"])]
    if (chan_mo or chua_pass) and not a.bo_cong:
        sys.exit(f"Chưa đủ điều kiện soạn gói duyệt: còn lỗi CHẶN ({len(chan_mo)}) hoặc câu chưa pass tầng 1–2 ({len(chua_pass)}).")
    items = R.load_json(os.path.join(vd, "tang1.json"), []) + st["loi"].get("2", []) + st["loi"].get("3", [])
    qd = st.get("qd", {})
    canh = [i for i in items if i["muc"] == "CẢNH BÁO" and f"{i['ma_muc']}|{i['cau']}" not in qd]
    canh.sort(key=lambda i: (i["cau"] if i["cau"] is not None else 0, i["ma_muc"]))
    doc_ky = [int(x) for x in a.doc_ky.split(",") if x.strip().isdigit()]
    ver = version_code(text)
    n_cau = len(st["cau"])
    t2 = "-T2-" in a.ma_de
    cap = "3–6" if t2 else "1–2"
    tran = 6 if t2 else 2

    L = [f"# Gói duyệt cho người bản ngữ: {a.ma_de}", "",
         f"- Đề: {'TOPIK II' if '-T2-' in a.ma_de else 'TOPIK I'} (PBT), {n_cau} câu. Bản nháp đầy đủ: `exams/pbt/{a.ma_de}/de-nhap.md`.",
         f"- **Mã phiên bản nội dung: `{ver}`** (chữ ký chỉ có hiệu lực với đúng phiên bản này; đề đổi thì cần duyệt lại).",
         ("- Gói này soạn khi mọi vai chạy cùng một đợt: tầng 1 (script) đã chạy; tầng 2 (giải mù, đọc nội dung) đang chạy song song, nên các CẢNH BÁO "
          "do tầng 2 phát hiện chưa có trong bảng; người phân xử sẽ quyết các mục đó sau."
          if a.bo_cong else
          "- Kết quả evals trước khi tới bạn: tầng 1 (script) và tầng 2 (mô hình đọc, kèm một mô hình giải độc lập không thấy đáp án) "
          "**không còn lỗi CHẶN**. Còn lại các CẢNH BÁO và phần cần con người đánh giá dưới đây."), "",
         "## 1. Việc bạn cần làm (khoảng ba việc)", "",
         "1. **Quyết định từng CẢNH BÁO** ở mục 3: ghi `chấp nhận — lý do` hoặc `sửa — nội dung cần sửa`.",
         "2. **Đọc toàn đề** (`de-nhap.md`) theo bảng kiểm ở mục 2 và ghi lỗi bạn thấy thêm vào mục 4.",
         "3. **Kết luận** ở mục 5 (chữ ký không bắt buộc).", "",
         f"Bạn không cần kiểm các việc máy đã kiểm: số câu, điểm, đáp án khớp khung, từ vượt trần cấp {tran}, độ dài, phân bố đáp án.", "",
         "## 2. Bảng kiểm khi đọc toàn đề", "",
         "| # | Hỏi | Chú ý đặc biệt |", "|---|---|---|",
         "| 1 | Tiếng Hàn có **tự nhiên** như người bản ngữ nói hoặc viết ở tình huống đó không? | hội thoại phần Nghe, tin nhắn, thông báo |",
         "| 2 | **Mức lịch sự và xưng hô** có nhất quán trong cùng một văn bản hoặc hội thoại không? | câu 해요체 lẫn 합쇼체 |",
         "| 3 | Có câu nào **dạy cách nói sai** hoặc khẩu ngữ lệch chuẩn mà người học dễ bắt chước không? | |",
         f"| 4 | Ngữ pháp và từ vựng có hợp **cấp {cap}** không? | máy chỉ lọc mẫu đã biết; bạn nhìn bằng kinh nghiệm dạy |",
         "| 5 | **Đáp án có duy nhất** không, các phương án sai có sai rõ không? | câu điền liên từ, vĩ tố, sắp xếp câu |",
         "| 6 | Có **định kiến** (giới, tuổi, nghề, vùng miền) hoặc tên, địa danh, thương hiệu thật không? | vai nam nữ, nghề nghiệp trong hội thoại |",
         "| 7 | Nội dung có **phù hợp mọi lứa tuổi**, trung lập, không phản cảm không? | |",
         "| 8 | Phần Nghe: lời đọc (trong khối `[VOICE]`) có **dễ nghe nhầm** hai nghĩa hoặc đáp án thứ hai khi chỉ nghe không? | số, giờ, giá, từ gần âm |",
         f"| 9 | Mức khó **dễ, vừa, khó** của từng câu có hợp lý với người học cấp {cap} không? | |", ""]
    if doc_ky:
        L += [f"Các câu mô hình giải độc lập thấy chắc ở mức vừa, nên đọc kỹ thêm: **{', '.join(map(str, sorted(doc_ky)))}**.", ""]

    L += [f"## 3. CẢNH BÁO còn mở ({len(canh)} mục): cần bạn quyết", "",
          "Với mỗi mục: đọc đoạn trích, xem gợi ý, rồi điền cột **Quyết định**. Chỉ dùng hai dạng: `chấp nhận — lý do` hoặc `sửa — nội dung cần sửa`.", ""]
    if not canh:
        L += ["(không có CẢNH BÁO nào còn mở)", ""]
    else:
        L += ["| STT | Câu | Mã mục | Vấn đề | Gợi ý của hệ thống | Quyết định |", "|---|---|---|---|---|---|"]
        for k, i in enumerate(canh, 1):
            suggestion = i.get("sua") or ""
            if t2 and i["ma_muc"] == "B5":
                suggestion = "Xét mẫu trong ngữ cảnh TOPIK II cấp 3–6; ngoài bảng giáo trình chỉ là cảnh báo. Sửa khi sai ngữ pháp hoặc vượt trần cấp 6; không áp danh sách chặn TOPIK I."
            L.append("| {} | {} | {} | {} | {} | |".format(
                k, i["cau"] if i["cau"] is not None else "đề", i["ma_muc"],
                i["mo_ta"].replace("|", "/").replace("\n", " "), suggestion.replace("|", "/").replace("\n", " ")))
        L += ["", "### Trích các câu liên quan", ""]
        seen = set()
        for i in canh:
            n = i["cau"]
            if n is None or n in seen:
                continue
            seen.add(n)
            L += [f"#### câu {n}", "", "```", excerpt(text, n), "```", ""]

    L += ["## 4. Phát hiện thêm của người duyệt", "",
          "Ghi các lỗi bạn thấy ngoài danh sách trên. Mức: `CHẶN` (phải sửa trước khi dùng) hoặc `CẢNH BÁO` (nên cân nhắc).", "",
          "| Câu | Mức | Mô tả lỗi | Đề xuất sửa |", "|---|---|---|---|", "| | | | |", "| | | | |", "| | | | |", "",
          "## 5. Kết luận (chữ ký không bắt buộc)", "",
          f"- Mã phiên bản nội dung đã duyệt (chép lại từ đầu file): `{ver}`",
          "- Người duyệt (họ tên, chức danh):",
          "- Ngày duyệt:",
          "- Kết luận (chọn một): `đạt` / `đạt có chỉnh sửa` / `không đạt`",
          "- Ghi chú chung:", ""]
    p = os.path.join(d, "goi-duyet-ban-ngu.md")
    open(p, "w", encoding="utf-8").write("\n".join(L))
    print(f"Đã ghi {p}: {len(canh)} CẢNH BÁO cần quyết, phiên bản {ver}")


if __name__ == "__main__":
    main()
