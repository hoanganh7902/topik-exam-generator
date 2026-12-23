#!/usr/bin/env python3
"""Evals vòng 1: chạy tầng 1 (script), gom BÁO CÁO TỔNG HỢP gửi bước 4 sửa nội dung, và chỉ test lại câu MỚI hoặc ĐÃ SỬA.

  python3 skill/scripts/b5_run_evals.py <mã đề> [--so-de <thư mục exams/pbt>] [--chi-tong-hop] [--ep-tat-ca]
  (KHÔNG dùng -I: kiwipiepy cài ở gói người dùng; -I sẽ bỏ qua nó)

Cách test lại (người dùng chốt 2026-12-01): sau khi bước 4 sửa, gọi lại lệnh trên. Mỗi câu có dấu vân (hash) của nội dung
(câu, phần dùng chung của nhóm, [VOICE], [HÌNH]). Câu có dấu vân KHÔNG đổi và đã pass một tầng thì KHÔNG test lại tầng đó;
chỉ test câu mới hoặc câu đã sửa (sửa một câu trong nhóm dùng chung đoạn văn hoặc đoạn nghe thì cả nhóm được test lại).
Các kiểm CẤP ĐỀ (phân bố đáp án, đủ câu, tổng điểm...) luôn chạy lại vì một câu đổi có thể làm lệch cả đề.
--ep-tat-ca bỏ qua ghi nhớ và test lại mọi câu ở mọi tầng.

Tầng 1 (script) chạy: b4_gen_scripts.py --chi-kiem, b5_check_structure.py, b5_check_similar.py.
Tầng 2 (mô hình), tầng 3 (người bản ngữ) ghi kết quả vào  exams/pbt/<mã>/vong1/tang2.json , tang3.json  với lược đồ:
  {"da_kiem": [số câu đã kiểm trong lượt này], "loi": [{"ma_muc":"A2","cau":12,"muc":"CHẶN|CẢNH BÁO|GHI CHÚ",
    "mo_ta":"...","sua":"... (tùy chọn)","trang_thai":"mở|chấp nhận (tùy chọn)"}]}
rồi chạy lại với --chi-tong-hop. Tầng 2 chỉ được mở khi tầng 1 hết lỗi CHẶN; tầng 3 chỉ khi tầng 2 hết lỗi CHẶN.
Output duy nhất gửi bước 4: exams/pbt/<mã>/bao-cao-vong1.md. Trạng thái lưu ở vong1/ (trang-thai.json, lich-su.json, tang1.json).
KHÔNG CÒN BƯỚC NGƯỜI DÙNG DUYỆT (người dùng chốt 2026-12-02): pass đủ evals là sang bước 7. Báo cáo có mục "Điều kiện đạt
evals vòng 1"; chỉ khi đủ (mọi câu pass cả 3 tầng, không còn lỗi CHẶN, mọi CẢNH BÁO đã có quyết định "chấp nhận" hoặc "đã sửa" do
tầng 2/3 ghi, và người duyệt bản ngữ đã ký trên đúng nội dung hiện tại) thì ghi ĐẠT EVALS VÒNG 1. Thoát mã 0 chỉ khi đạt.
Quyết định CẢNH BÁO: tang2.json/tang3.json có thêm  "quyet_dinh": [{"ma_muc":"D3","cau":12,"quyet_dinh":"chấp nhận|đã sửa","ly_do":"..."}]
(áp cho CẢNH BÁO của mọi tầng; lỗi CHẶN không được chấp nhận, chỉ hết khi câu được kiểm lại và pass).
Chữ ký tầng 3 KHÔNG còn bắt buộc (người dùng chốt 2026-12-01: người duyệt, người thật hoặc người duyệt ảo, làm đúng nguyên tắc
rồi báo pass là đủ). tang3.json có thể kèm  "ky_duyet": {"nguoi":"...","ngay":"YYYY-MM-DD","ket_luan":"đạt|đạt có chỉnh sửa|không đạt"}
để ghi nhận; chỉ khi chạy với --yeu-cau-ky (chế độ người thật) thì chữ ký trên đúng nội dung hiện tại mới là điều kiện.
Đặc tả: skill/evals/evals-vong1.md.
"""
import argparse, datetime, hashlib, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
BD = "<!-- BẮT ĐẦU TỰ SINH -->"
CAU = re.compile(r"^###\s+câu\s+(\d+)", re.M)
NHOM = re.compile(r"^##\s+Nhóm\s+(\d+)(?:\s*[–-]\s*(\d+))?\s*$", re.M)

MUC = {
    "A1": ("A. Đúng đắn", "Sửa điểm hoặc đáp án khai báo trong tiêu đề câu cho khớp khung.tsv; nếu nội dung đang khớp đáp án khác thì sửa nội dung, không sửa khung."),
    "A12": ("A. Đúng đắn", "Câu phải có đúng 4 phương án ①②③④ (trừ câu chọn tranh); kiểm dòng phương án."),
    "B1": ("B. Phạm vi kiến thức", "Thay từ vượt trần bằng từ trong kho cấp ≤ trần (xem tu-goi-y.md) hoặc diễn đạt lại; tổng từ vượt trần của câu phải ≤ giới hạn của nhóm."),
    "B2": ("B. Phạm vi kiến thức", "Từ vượt trần không được nằm ở phương án đáp án hoặc chỗ trống: thay bằng từ trong kho cấp ≤ trần."),
    "B9": ("B. Phạm vi kiến thức", "Chỉnh độ dài nội dung (số chữ Hàn) vào khoảng của nhóm trong design-guide: thêm hoặc bớt câu, chi tiết."),
    "B5": ("B. Phạm vi kiến thức", "Thay mẫu ngữ pháp vượt cấp 2 bằng mẫu cấp 1–2 đơn giản hơn (câu đơn, -고, -아/어서, -(으)면, -지만...); lời nói gián tiếp thì đổi sang câu trực tiếp hoặc diễn đạt khác; sửa cả lời đọc và phương án nếu có."),
    "D2": ("D. Phân loại trình độ", "Điều chỉnh đáp án đúng theo khung.tsv (cột dap_an_dung); đổi thứ tự phương án trong các câu liên quan để phân bố đạt 7–8 (Nghe), 10 (Đọc), không quá 3 câu liên tiếp."),
    "D10": ("D. Phân loại trình độ", "Sửa câu theo khuôn đề thật ở design-guide/pbt/topik1-nghe.md; đáp án câu 5–14 lấy từ design-guide/pbt/topik1-nghe-dap-an.md."),
    "D11": ("D. Phân loại trình độ", "Sửa câu theo khuôn đề thật ở design-guide/pbt/topik1-doc.md; phạm trù câu 31–33 lấy từ bảng C của design-guide/pbt/topik1-nghe-dap-an.md; thay từ quyển 2 trở đi bằng từ quyển 1."),
    "D3": ("D. Phân loại trình độ", "Mức khó thực của câu lệch mức khó khung: chỉnh đòn bẩy (độ dài, mức suy luận, độ gần của nhiễu) cho khớp cột muc_kho."),
    "G1": ("G. Kịch bản voice", "Bổ sung khối [VOICE | câu N] còn thiếu hoặc sửa nhãn 남자 :/여자 : cho đúng khuôn."),
    "H1": ("H. Kịch bản ảnh", "Sửa khối [HÌNH] đúng khuôn: [HÌNH | câu N | loại A-E | tệp ten.png | WxH px] và các trường bắt buộc của loại."),
    "I1": ("I. Hình thức", "Soạn bổ sung các câu còn thiếu hoặc xóa câu ngoài khung; đánh số liên tục đúng khung.tsv."),
    "J1": ("J. Chống trùng", "Viết lại câu cùng ý với đề khác (đổi tình huống, thông tin cần tìm và đáp án đúng, không chỉ đổi cách diễn đạt)."),
    "A8": ("A. Đúng đắn", "Sửa ngày, thứ, giờ, tổng tiền cho nhất quán và đúng lịch."),
    "A11": ("A. Đúng đắn", "Chép nguyên văn câu lệnh chuẩn của nhóm từ design-guide."),
    "B3": ("B. Phạm vi kiến thức", "Chỉ để biết: từ ngoài kho giáo trình."),
    "B4": ("B. Phạm vi kiến thức", "Đổi từ khóa đáp án lặp quá 2 câu ở các câu thừa."),
    "B8": ("B. Phạm vi kiến thức", "Dùng số Hán Hàn hoặc thuần Hàn đúng với đơn vị đếm."),
    "C6": ("C. Phạm vi năng lực", "Soạn các câu còn thiếu so với bảng mục tiêu đánh giá."),
    "D1": ("D. Phân loại trình độ", "Sửa điểm trong khung hoặc dựng lại khung cho tổng điểm đúng."),
    "D4": ("D. Phân loại trình độ", "Cân lại phân bố mức khó nếu điểm kỳ vọng lệch quá nhiều (chỉ là ước lượng)."),
    "D6": ("D. Phân loại trình độ", "Cân độ dài phương án, bỏ từ tuyệt đối lộ đáp án."),
    "D8": ("D. Phân loại trình độ", "Đổi loại chỗ trống ở một số câu cho cân bằng."),
    "F1": ("F. Đạo đức", "Đổi sang chủ đề không thuộc danh mục cấm (chung.md mục 8)."),
    "F2": ("F. Đạo đức", "Thay tên, thương hiệu, địa danh thật bằng tên chung hoặc hư cấu."),
    "F3": ("F. Đạo đức", "Dùng dữ liệu cá nhân rõ ràng hư cấu."),
    "F5": ("F. Đạo đức", "Cân vai nam và nữ trong cả đề."),
    "G3": ("G. Kịch bản voice", "Viết số trong lời đọc thành chữ Hàn đúng cách đọc."),
    "G5": ("G. Kịch bản voice", "Chỉnh số lượt thoại cho đúng nhóm."),
    "G6": ("G. Kịch bản voice", "Chỉnh khoảng nghỉ hoặc số lần đọc cho tổng thời lượng hợp lý (ước lượng)."),
    "I4": ("I. Hình thức", "Xóa ký tự thừa, khoảng trắng lỗi, chú thích soạn."),
    "J2": ("J. Chống trùng", "Viết lại câu trùng hoặc gần trùng đề thật."),
    "J3": ("J. Chống trùng", "Diễn đạt lại câu chép từ giáo trình."),
    "X": ("Khác", "Xem mô tả."),
}


# ---------------------------------------------------------------- tiện ích
def classify(t):
    if "chưa có câu" in t or "ngoài khung" in t or "không có trong khung" in t or "thứ tự câu" in t or "nằm ngoài nhóm" in t:
        return "I1"
    if "mẫu vượt cấp 2" in t or "xuất hiện đầu ở quyển" in t:
        return "B5"
    if "[VOICE]" in t or "tệp voice" in t or "nhãn" in t:
        return "G1"
    if "[HÌNH]" in t or "tên tệp ảnh" in t or "tranh loại A" in t or "Lớp chữ" in t or "Phần AI vẽ" in t or "loại A cần" in t:
        return "H1"
    if "khác khung" in t:
        return "A1"
    if "phương án (cần 4)" in t:
        return "A12"
    if "phân bố đáp án" in t or "liên tiếp cùng đáp án" in t:
        return "D2"
    if "chữ Hàn ngoài khoảng" in t:
        return "B9"
    if "từ vượt trần trong phương án" in t:
        return "B2"
    if "từ vượt trần" in t:
        return "B1"
    if "mức khó khung" in t:
        return "D3"
    return "X"


def cau_of(text):
    m = re.match(r"\s*câu\s+(\d+)", text)
    return int(m.group(1)) if m else None


def run(script, args):
    p = subprocess.run([sys.executable, os.path.join(HERE, script)] + args, capture_output=True, text=True)
    return p.returncode, (p.stdout + p.stderr).strip()


def bullets(md, section):
    m = re.search(r"^## %s\s*\n(.*?)(?=^## |\Z)" % re.escape(section), md, re.M | re.S)
    if not m:
        return []
    return [l[2:].strip() for l in m.group(1).splitlines() if l.startswith("- ")]


def issue(ma, cau, muc, mo_ta, tang, sua=None):
    return dict(ma_muc=ma, cau=cau, muc=muc, mo_ta=mo_ta, tang=tang, sua=sua or MUC.get(ma, MUC["X"])[1])


def load_json(p, default):
    try:
        return json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return default


def save_json(p, o):
    json.dump(o, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- dấu vân từng câu
def hash_cau(text):
    """{số câu: sha1} từ de-nhap.md: câu + phần dùng chung của nhóm (câu lệnh, đoạn chung, [VOICE] chung)."""
    if BD in text:
        text = text[:text.index(BD)]
    out = {}
    ms = list(NHOM.finditer(text))
    for i, gm in enumerate(ms):
        sec = text[gm.end(): ms[i + 1].start() if i + 1 < len(ms) else len(text)]
        sec = re.split(r"^<!--", sec, maxsplit=1, flags=re.M)[0]
        cm = list(CAU.finditer(sec))
        if not cm:
            continue
        head = sec[: cm[0].start()]
        shared_media = ""
        if len(cm) == 2 and int(gm.group(2) or gm.group(1)) == int(gm.group(1)) + 1:
            first_body = sec[cm[0].start():cm[1].start()]
            last_body = sec[cm[1].start():]
            for block, kind in re.findall(r"(?ms)^```[^\n]*\n(\[(VOICE|HÌNH) \|[^\n]*\n.*?)(?=^```)", first_body):
                if not re.search(r"\[" + kind + r" \|", last_body):
                    shared_media += "\n" + block
        for j, c in enumerate(cm):
            end = cm[j + 1].start() if j + 1 < len(cm) else len(sec)
            body = re.split(r"^---\s*$", sec[c.start():end], maxsplit=1, flags=re.M)[0]
            inherited = shared_media if j else ""
            out[int(c.group(1))] = hashlib.sha1((head + inherited + "\n@@\n" + body).encode("utf-8")).hexdigest()
    return out


# ---------------------------------------------------------------- tầng 1
def tang1(d, root, ma_de):
    extra = ["--so-de", root]
    info, items = [], []
    rc1, out1 = run("b4_gen_scripts.py", [ma_de, "--chi-kiem"] + extra)
    for l in out1.splitlines():
        if l.startswith(" - "):
            t = l[3:]
            items.append(issue(classify(t), cau_of(t), "CHẶN", t, 1))
    info.append(("Đủ câu, voice, khối [HÌNH]", "ĐẠT" if rc1 == 0 else "LỖI"))

    rc2, out2 = run("b5_check_structure.py", [ma_de] + extra)
    try:
        rp = open(os.path.join(d, "bao-cao-cau-truc.md"), encoding="utf-8").read()
    except OSError:
        rp = ""
    thieu_kiwi = "THIẾU kiwipiepy" in rp
    for t in bullets(rp, "Lỗi"):
        if t != "(không có)":
            items.append(issue(classify(t), cau_of(t), "CHẶN", t, 1))
    for t in bullets(rp, "Ghi chú"):
        if t == "(không có)" or "THIẾU kiwipiepy" in t:
            continue
        ma = classify(t)
        if ma == "D3":
            items.append(issue("D3", cau_of(t), "GHI CHÚ", t, 1))   # D3 là mục mềm (2026-12-02): chỉ ghi nhận, không qua người duyệt
        else:
            items.append(issue("B1", cau_of(t), "GHI CHÚ", t, 1, "Chỉ để biết: số từ vượt trần còn trong giới hạn nhóm."))
    info.append(("Điểm, đáp án, phân bố, độ dài, từ vượt trần",
                 ("ĐẠT" if rc2 == 0 else "LỖI") + (" (bỏ qua từ vượt trần: thiếu kiwipiepy)" if thieu_kiwi else "")))
    if thieu_kiwi:
        items.append(issue("B1", None, "CẢNH BÁO", "Chưa kiểm được từ vượt trần vì thiếu kiwipiepy (pip install kiwipiepy).", 1,
                           "Cài kiwipiepy rồi chạy lại."))

    # ngữ pháp vượt cấp 2 (vocab/grammar_patterns.tsv + danh sách chặn tay)
    gp = os.path.join(d, "bao-cao-ngu-phap.md")
    if os.path.exists(gp):
        os.remove(gp)
    rcg, outg = run("b5_check_grammar.py", [ma_de] + extra)
    try:
        gr = open(gp, encoding="utf-8").read()
    except OSError:
        gr = ""
    if not gr:
        info.append(("Ngữ pháp vượt cấp 2", "BỎ QUA (" + outg.splitlines()[-1][:60] + ")" if outg else "BỎ QUA"))
        items.append(issue("B5", None, "CẢNH BÁO", "Chưa kiểm được ngữ pháp vượt cấp 2: " + (outg.splitlines()[-1] if outg else "không có kết quả"), 1,
                           "Cài kiwipiepy và chạy a1d_grammar_levels.py để có vocab/grammar_patterns.tsv, rồi chạy lại."))
    else:
        chan_g = [t for t in bullets(gr, "CHẶN (mẫu trong danh sách chặn tay)") if t != "(không có)"]
        canh_g = [t for t in bullets(gr, "CẢNH BÁO (mẫu chưa được dạy ở cấp 1–2)") if t != "(không có)"]
        cau_chan = {cau_of(t) for t in chan_g}
        for t in chan_g:
            items.append(issue("B5", cau_of(t), "CHẶN", t, 1))
        for t in canh_g:
            if cau_of(t) not in cau_chan:   # câu đã có CHẶN ngữ pháp thì không lặp CẢNH BÁO
                items.append(issue("B5", cau_of(t), "CẢNH BÁO", t, 1))
        info.append(("Ngữ pháp vượt cấp 2", f"{len(chan_g)} CHẶN, {len(canh_g)} CẢNH BÁO"))

    run("b5_check_similar.py", [ma_de, "--so-de", root])
    try:
        sp = open(os.path.join(d, "bao-cao-cung-y.md"), encoding="utf-8").read()
    except OSError:
        sp = ""
    if "không có gì để so" in sp:
        info.append(("Câu cùng ý với đề khác", "chưa có đề khác để so"))
    else:
        n, cur_de = 0, ""
        for line in sp.splitlines():
            m = re.match(r"^## So với (\S+)", line)
            if m:
                cur_de = m.group(1)
            m = re.match(r"^### câu (\d+) ↔ câu (\d+) \(điểm ([\d.]+)", line)
            if m:
                n += 1
                items.append(issue("J1", int(m.group(1)), "CẢNH BÁO",
                                   f"nghi cùng ý với câu {m.group(2)} của đề {cur_de} (điểm giống {m.group(3)}); chi tiết trong bao-cao-cung-y.md; mô hình kết luận ở tầng 2", 1))
        info.append(("Câu cùng ý với đề khác", f"{n} cặp nghi ngờ (tầng 2 kết luận)"))
    # kiểm bổ sung (ngày–thứ, tổng điểm, cấm nội dung, voice, trùng đề thật...): b5_check_extra.py
    pe = subprocess.run([sys.executable, os.path.join(HERE, "b5_check_extra.py"), ma_de, "--json"] + extra, capture_output=True, text=True)
    try:
        ex = json.loads(pe.stdout)
    except ValueError:
        ex = None
    if ex is None:
        info.append(("Kiểm bổ sung (ngày–thứ, tổng điểm, cấm nội dung, voice, trùng đề thật)", "BỎ QUA (script lỗi)"))
        items.append(issue("X", None, "CẢNH BÁO", "Chưa chạy được b5_check_extra.py: " + (pe.stderr.strip().splitlines() or ["không có kết quả"])[-1], 1,
                           "Sửa lỗi script rồi chạy lại."))
    else:
        for x in ex:
            items.append(issue(x["ma_muc"], x["cau"], x["muc"], x["mo_ta"], 1, x.get("sua")))
        info.append(("Kiểm bổ sung (ngày–thứ, tổng điểm, cấm nội dung, voice, trùng đề thật)",
                     f"{sum(x['muc'] == 'CHẶN' for x in ex)} CHẶN, {sum(x['muc'] == 'CẢNH BÁO' for x in ex)} CẢNH BÁO, "
                     f"{sum(x['muc'] == 'GHI CHÚ' for x in ex)} ghi chú"))
    # D10 (Nghe) và D11 (Đọc): khuôn đề thật TOPIK I (2026-12-18); mỗi script tự bỏ qua đề trước PBT-T1-0088
    if "-T1-" in ma_de:
        for ten, nhan in (("b5_check_nghe_t1.py", "Khuôn đề thật Nghe T1 (D10)"), ("b5_check_doc_t1.py", "Khuôn đề thật Đọc T1 (D11)")):
            pk = subprocess.run([sys.executable, os.path.join(HERE, ten), ma_de, "--json"] + extra, capture_output=True, text=True)
            try:
                kh = json.loads(pk.stdout)
            except ValueError:
                kh = None
            if kh is None:
                info.append((nhan, "BỎ QUA (script lỗi)"))
                items.append(issue("X", None, "CẢNH BÁO", f"Chưa chạy được {ten}: " + (pk.stderr.strip().splitlines() or ["không có kết quả"])[-1], 1,
                                   "Sửa lỗi script rồi chạy lại."))
            else:
                for x in kh:
                    items.append(issue(x["ma_muc"], x["cau"], x["muc"], x["mo_ta"], 1, x.get("sua")))
                info.append((nhan, f"{sum(x['muc'] == 'CHẶN' for x in kh)} CHẶN, {sum(x['muc'] == 'GHI CHÚ' for x in kh)} ghi chú"))
    # hình thức dòng "Nhiễu:" (số chiến lược, nhãn đúng phương án): script làm, tầng 2 không kiểm lại
    pn = subprocess.run([sys.executable, os.path.join(HERE, "b5_check_nhan.py"), ma_de, "--json"] + extra, capture_output=True, text=True)
    try:
        nh = json.loads(pn.stdout)
    except ValueError:
        nh = None
    if nh is None:
        info.append(("Hình thức dòng Nhiễu", "BỎ QUA (script lỗi)"))
    else:
        for x in nh:
            items.append(issue(x["ma_muc"], x["cau"], x["muc"], x["mo_ta"], 1, x.get("sua")))
        info.append(("Hình thức dòng Nhiễu", f"{sum(x['muc'] == 'CẢNH BÁO' for x in nh)} CẢNH BÁO, {sum(x['muc'] == 'GHI CHÚ' for x in nh)} ghi chú"))
    # cấu trúc câu sắp xếp và câu chèn (chỉ TOPIK II có hai dạng này): b5_check_mo_ho.py, thêm 2026-12-07
    if "-T2-" in ma_de:
        rcm, outm = run("b5_check_mo_ho.py", [ma_de] + extra)
        nm = 0
        for l in outm.splitlines():
            m = re.match(r"CHẶN câu (\d+): (.*)", l)
            if m:
                nm += 1
                items.append(issue("X", int(m.group(1)), "CHẶN", f"cấu trúc câu sắp xếp/chèn: {m.group(2)}", 1))
        info.append(("Cấu trúc câu sắp xếp, câu chèn", "ĐẠT" if nm == 0 else f"{nm} lỗi CHẶN"))
    return items, info


# ---------------------------------------------------------------- báo cáo
class Cnt:
    def __init__(self):
        self.n = {"CHẶN": 0, "CẢNH BÁO": 0, "GHI CHÚ": 0}


def render(ma_de, items, info, vong, d, scope):
    op = [i for i in items if i.get("trang_thai", "mở") not in ("chấp nhận", "đã sửa")]
    chan = [i for i in op if i["muc"] == "CHẶN"]
    canh = [i for i in op if i["muc"] == "CẢNH BÁO"]
    gc = [i for i in op if i["muc"] == "GHI CHÚ"]
    dat = not chan
    L = [f"# Báo cáo tổng hợp evals vòng 1: {ma_de}", "",
         f"Ngày: {datetime.date.today().isoformat()} | Lần chạy (vòng sửa): {vong}", "",
         "**Gửi cho:** bước 4 (soạn bản nháp) để sửa nội dung các mục dưới đây. Chỉ sửa các câu trong phiếu, không viết lại cả đề. "
         "Sau khi sửa, gọi lại evals: chỉ câu mới hoặc câu đã sửa được test lại, câu đã pass không test lại.", "",
         f"## Kết luận: {'ĐẠT EVALS VÒNG 1 (sang bước 7)' if scope['san_sang'] else 'CHƯA ĐẠT EVALS VÒNG 1 (chưa pass hết evals)'}", "",
         f"- Lỗi CHẶN còn mở: **{len(chan)}**", f"- CẢNH BÁO còn mở (người duyệt quyết): **{len(canh)}**", f"- Ghi chú: {len(gc)}", ""]
    if info:
        L += ["| Tầng 1 kiểm | Kết quả |", "|---|---|"] + [f"| {a} | {b} |" for a, b in info] + [""]

    L += ["## Điều kiện đạt evals vòng 1", "",
          "Pass đủ evals là sang bước 7, không cần người dùng duyệt. Cần đủ mọi điều kiện:", ""]
    for txt, ok in scope["dk"]:
        L.append(f"- [{'x' if ok else ' '}] {txt}")
    L += ["", "## 0. Phạm vi test vòng này", ""]
    L.append(f"- Câu **mới hoặc đã sửa** (được test lại): {fmt(scope['moi'])}")
    L.append(f"- Câu **đã pass, không test lại**: {len(scope['bo_qua'])} câu" + (f" ({fmt(scope['bo_qua'])})" if scope['bo_qua'] else ""))
    for t in (2, 3):
        if scope["tang"].get(t) is None:
            L.append(f"- Tầng {t}: chưa mở" + (" (tầng trước còn lỗi CHẶN)" if t == 2 or t == 3 else ""))
        else:
            L.append(f"- Tầng {t} cần kiểm các câu: {fmt(scope['tang'][t])}"
                     + ("" if scope['tang'][t] else " (không có)"))
    L.append("")

    by = {}
    for i in op:
        by.setdefault(MUC.get(i["ma_muc"], MUC["X"])[0], Cnt()).n[i["muc"]] += 1
    if by:
        L += ["## 1. Tóm tắt theo mảng", "", "| Mảng | CHẶN | CẢNH BÁO | Ghi chú |", "|---|---|---|---|"]
        for k in sorted(by):
            c = by[k].n
            L.append(f"| {k} | {c['CHẶN']} | {c['CẢNH BÁO']} | {c['GHI CHÚ']} |")
        L.append("")

    per = [i for i in op if i["cau"] is not None and i["muc"] in ("CHẶN", "CẢNH BÁO")]
    L += ["## 2. Phiếu sửa theo câu (việc cho bước 4)", ""]
    if not per:
        L += ["(không có câu nào cần sửa)", ""]
    else:
        L += ["Với mỗi câu: đọc **Vấn đề**, sửa theo **Yêu cầu sửa**. Câu CHẶN phải sửa; câu CẢNH BÁO sửa hoặc ghi lý do chấp nhận để người duyệt quyết.", ""]
        order = {"CHẶN": 0, "CẢNH BÁO": 1}
        for cau in sorted({i["cau"] for i in per}):
            L += [f"### câu {cau}", ""]
            for i in sorted([x for x in per if x["cau"] == cau], key=lambda x: order[x["muc"]]):
                L += [f"- **[{i['muc']}] {i['ma_muc']}** (tầng {i['tang']}): {i['mo_ta']}", f"  - Yêu cầu sửa: {i['sua']}"]
            L.append("")
    de = [i for i in op if i["cau"] is None and i["muc"] in ("CHẶN", "CẢNH BÁO")]
    L += ["## 3. Vấn đề cấp đề (không gắn một câu)", ""]
    if not de:
        L += ["(không có)", ""]
    for i in de:
        L += [f"- **[{i['muc']}] {i['ma_muc']}** (tầng {i['tang']}): {i['mo_ta']}", f"  - Yêu cầu sửa: {i['sua']}"]
    if de:
        L.append("")
    L += ["## 4. CẢNH BÁO cần người duyệt quyết định", ""]
    if not canh:
        L += ["(không có)", ""]
    else:
        L += ["| Câu | Mã mục | Vấn đề | Quyết định (sửa / chấp nhận kèm lý do) |", "|---|---|---|---|"]
        for i in canh:
            L.append(f"| {i['cau'] if i['cau'] is not None else 'đề'} | {i['ma_muc']} | {i['mo_ta']} | |")
        L.append("")
    if gc:
        L += ["## 5. Ghi chú (chỉ để biết)", ""] + [f"- câu {i['cau'] if i['cau'] is not None else 'đề'} {i['ma_muc']}: {i['mo_ta']}" for i in gc] + [""]
    hist = load_json(os.path.join(d, "vong1", "lich-su.json"), [])
    L += ["## 6. Lịch sử các vòng sửa", "", "| Vòng | Ngày | Câu được test | CHẶN | CẢNH BÁO | Ghi chú |", "|---|---|---|---|---|---|"]
    for h in hist:
        L.append(f"| {h['vong']} | {h['ngay']} | {h.get('so_cau_test', '')} | {h['chan']} | {h['canh_bao']} | {h['ghi_chu']} |")
    L += ["", "## 7. Chạy lại sau khi sửa", "",
          f"`python3 skill/scripts/b5_run_evals.py {ma_de}` (không dùng -I). Chỉ câu mới hoặc đã sửa được test lại. Tối đa 3 vòng sửa mỗi tầng; quá thì dừng và báo lỗi còn lại.", ""]
    return "\n".join(L), dat, len(chan), len(canh), len(gc)


def fmt(lst):
    return ", ".join(str(x) for x in sorted(lst)) if lst else "không có"


# ---------------------------------------------------------------- chính
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--chi-tong-hop", action="store_true")
    ap.add_argument("--ep-tat-ca", action="store_true", help="bỏ qua ghi nhớ, test lại mọi câu ở mọi tầng")
    ap.add_argument("--yeu-cau-ky", action="store_true", help="bắt buộc chữ ký người duyệt trên đúng nội dung hiện tại (chế độ người thật)")
    ap.add_argument("--lai-tang1", action="store_true", help="chạy lại tầng 1 cho MỌI câu (giữ kết quả tầng 2, 3); dùng khi script tầng 1 được sửa")
    a = ap.parse_args()
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    dp = os.path.join(d, "de-nhap.md")
    if not os.path.exists(dp):
        sys.exit(f"Thiếu {dp}")
    vd = os.path.join(d, "vong1")
    os.makedirs(vd, exist_ok=True)
    stp, hp = os.path.join(vd, "trang-thai.json"), os.path.join(vd, "lich-su.json")
    hist = load_json(hp, [])
    st = {} if a.ep_tat_ca else load_json(stp, {})
    st.setdefault("cau", {}); st.setdefault("loi", {"2": [], "3": []}); st.setdefault("qd", {})
    # chuyển lỗi CHẶN cũ thuộc mục mềm (sinh trước khi có quy tắc mục cứng/mềm, 2026-12-02) thành GHI CHÚ
    from b5_merge_native_review import SOFT
    for t in ("2", "3"):
        for x in st["loi"].get(t, []):
            if x.get("muc") == "CHẶN" and x.get("ma_muc") in SOFT and "yêu cầu sửa CẢNH BÁO" in x.get("mo_ta", ""):
                x["muc"] = "GHI CHÚ"
                x["mo_ta"] = "[mềm] " + x["mo_ta"]
    raw = open(dp, encoding="utf-8").read()
    hashes = hash_cau(raw)
    # câu đổi nội dung -> xóa kết quả cũ của câu đó ở mọi tầng
    moi = []
    for n, h in hashes.items():
        rec = st["cau"].get(str(n))
        if not rec or rec["hash"] != h:
            st["cau"][str(n)] = {"hash": h, "pass": {"1": False, "2": False, "3": False}}
            moi.append(n)
            for t in ("2", "3"):
                st["loi"][t] = [x for x in st["loi"][t] if x.get("cau") != n]
            st.setdefault("qd", {})
            for k in [k for k in st["qd"] if k.endswith("|" + str(n))]:
                del st["qd"][k]
    if moi:
        # lỗi cấp đề (không gắn câu) do tầng 2, 3 ghi chỉ hết bằng cách sửa câu: khi có câu đổi thì xóa; kiểm khách quan do tầng 1 chạy lại
        for t in ("2", "3"):
            st["loi"][t] = [x for x in st["loi"][t] if x.get("cau") is not None]
    for n in [int(k) for k in st["cau"] if int(k) not in hashes]:
        del st["cau"][str(n)]          # câu đã bị xóa khỏi nháp
    if a.lai_tang1:
        for n in hashes:
            st["cau"][str(n)]["pass"]["1"] = False
        st["loi"]["1"] = []
    bo_qua_all = [n for n in hashes if n not in moi and all(st["cau"][str(n)]["pass"].values())]

    # tang2.json, tang3.json chỉ được áp dụng MỘT lần rồi chuyển vào vong1/da-xu-ly/ (tránh áp lại kết quả cũ cho câu đã sửa)
    ftang = {}
    for t in (2, 3):
        fp = os.path.join(vd, f"tang{t}.json")
        ftang[t] = load_json(fp, {})
        if os.path.exists(fp):
            os.makedirs(os.path.join(vd, "da-xu-ly"), exist_ok=True)
            os.replace(fp, os.path.join(vd, "da-xu-ly", f"tang{t}-{datetime.datetime.now().strftime('%Y%m%d-%H%M%S')}.json"))

    info = []
    if a.chi_tong_hop:
        items1 = load_json(os.path.join(vd, "tang1.json"), [])
    else:
        # tầng 1 chạy cho cả đề (rẻ), nhưng chỉ ghi nhận lỗi theo câu cho các câu cần test ở tầng 1
        items_all, info = tang1(d, root, a.ma_de)
        need1 = {n for n in hashes if not st["cau"][str(n)]["pass"]["1"]}
        fresh = [i for i in items_all if i["cau"] is None or i["cau"] in need1]
        # giữ lại CẢNH BÁO và ghi chú của các câu đã pass (không test lại) để báo cáo vẫn đủ
        st["loi"].setdefault("1", [])
        kept = [x for x in st["loi"]["1"] if x.get("cau") in hashes and x["cau"] not in need1]
        st["loi"]["1"] = kept + [i for i in fresh if i["cau"] is not None]
        items1 = [i for i in fresh if i["cau"] is None] + st["loi"]["1"]
        save_json(os.path.join(vd, "tang1.json"), items1)
        for n in hashes:
            if st["cau"][str(n)]["pass"]["1"]:
                continue
            bad = [i for i in items1 if i["cau"] == n and i["muc"] == "CHẶN"]
            st["cau"][str(n)]["pass"]["1"] = not bad
    chan1 = [i for i in items1 if i["muc"] == "CHẶN"]

    # Giữ đủ phát hiện của mọi vai chạy cùng lượt; cổng tầng trước chỉ
    # chặn việc công nhận pass, không được làm mất kết quả đã nộp.
    items = list(items1)
    scope = {"moi": moi, "bo_qua": bo_qua_all, "tang": {2: None, 3: None}}
    gate_ok = not chan1
    for t in (2, 3):
        f = ftang[t]
        if isinstance(f, list):
            f = {"da_kiem": sorted({x.get("cau") for x in f if x.get("cau") is not None}), "loi": f}
        checked = set(f.get("da_kiem", []))
        for x in f.get("loi", []):
            x["tang"] = t
            x.setdefault("trang_thai", "mở")
        st["loi"][str(t)] = [x for x in st["loi"][str(t)] if x.get("cau") not in checked] + f.get("loi", [])
        for x in st["loi"][str(t)]:
            x.setdefault("sua", MUC.get(x.get("ma_muc", "X"), MUC["X"])[1])
        items += st["loi"][str(t)]
        # Cache a clean, actually reviewed question independently of failures elsewhere.
        # The whole-exam gate below still blocks publication until every question passes.
        for n in checked:
            if str(n) not in st["cau"]:
                continue
            previous_ok = all(st["cau"][str(n)]["pass"][str(p)] for p in range(1, t))
            prior_blocked = any(x.get("muc") == "CHẶN" and x.get("cau") in (None, n)
                                and x.get("tang", 1) < t for x in items)
            bad = any(x.get("cau") in (None, n) and x["muc"] == "CHẶN" for x in st["loi"][str(t)])
            st["cau"][str(n)]["pass"][str(t)] = previous_ok and not prior_blocked and not bad
        if gate_ok:
            chan_t = [x for x in st["loi"][str(t)] if x["muc"] == "CHẶN"]
            scope["tang"][t] = sorted(n for n in hashes if not st["cau"][str(n)]["pass"][str(t)])
            gate_ok = gate_ok and not chan_t and not scope["tang"][t]
        else:
            scope["tang"][t] = None
    # CHẶN còn mở của câu chưa đủ điều kiện tầng sau không tính tầng đó
    if not a.chi_tong_hop:
        info = info
    # quyết định CẢNH BÁO (từ tầng 2, 3) và chữ ký người duyệt
    ky = None
    for t in (2, 3):
        f = ftang[t]
        if not isinstance(f, dict):
            continue
        for q in f.get("quyet_dinh", []):
            if q.get("quyet_dinh") in ("chấp nhận", "đã sửa") and q.get("ly_do"):
                st["qd"][f"{q.get('ma_muc')}|{q.get('cau')}"] = q
        if t == 3 and f.get("ky_duyet") and all(st["cau"][str(n)]["pass"]["1"] and st["cau"][str(n)]["pass"]["2"] for n in hashes):
            ky = f["ky_duyet"]
    comb = hashlib.sha1("".join(hashes[n] for n in sorted(hashes)).encode("utf-8")).hexdigest()
    if ky and ky.get("ket_luan") in ("đạt", "đạt có chỉnh sửa") and ky.get("nguoi"):
        st["ky"] = dict(ky, hash=comb)
    for i in items:
        if i["muc"] == "CẢNH BÁO" and f"{i['ma_muc']}|{i['cau']}" in st["qd"]:
            i["trang_thai"] = st["qd"][f"{i['ma_muc']}|{i['cau']}"]["quyet_dinh"]
    open_chan = [i for i in items if i["muc"] == "CHẶN"]
    open_canh = [i for i in items if i["muc"] == "CẢNH BÁO" and i.get("trang_thai") not in ("chấp nhận", "đã sửa")]
    dk = []
    for t in (1, 2, 3):
        chua = [n for n in hashes if not st["cau"][str(n)]["pass"][str(t)]]
        dk.append((f"Tầng {t}: mọi câu đã pass" + ("" if not chua else f" (còn {len(chua)} câu chưa: {fmt(chua)})"), not chua))
    dk.append((f"Không còn lỗi CHẶN mở ({len(open_chan)})", not open_chan))
    dk.append((f"Mọi CẢNH BÁO đã có quyết định chấp nhận hoặc đã sửa kèm lý do (còn {len(open_canh)} chưa)", not open_canh))
    ky_ok = bool(st.get("ky")) and st["ky"].get("hash") == comb
    if a.yeu_cau_ky:
        dk.append(("Người duyệt đã ký trên đúng nội dung hiện tại" + ("" if ky_ok or not st.get("ky") else " (có câu đổi sau chữ ký, cần ký lại)"), ky_ok))
    san_sang = all(ok for _, ok in dk)
    scope["dk"], scope["san_sang"] = dk, san_sang
    vong = (len(hist) + (0 if a.chi_tong_hop else 1)) or 1
    text, dat, nchan, ncanh, ngc = render(a.ma_de, items, info, vong, d, scope)
    if not a.chi_tong_hop:
        n_test = len({n for n in hashes if n in moi or not all(st["cau"][str(n)]["pass"].values())})
        hist.append(dict(vong=vong, ngay=datetime.date.today().isoformat(), so_cau_test=len(moi), chan=nchan, canh_bao=ncanh, ghi_chu=ngc))
        save_json(hp, hist)
        text, *_ = render(a.ma_de, items, info, vong, d, scope)
    save_json(stp, st)
    p = os.path.join(d, "bao-cao-vong1.md")
    open(p, "w", encoding="utf-8").write(text)
    print(f"Đã ghi {p}")
    print(f"  Câu mới/đã sửa được test: {len(moi)} | câu đã pass không test lại: {len(bo_qua_all)}")
    print(f"  {'ĐẠT EVALS VÒNG 1 (sang bước 7)' if scope['san_sang'] else 'CHƯA ĐẠT EVALS VÒNG 1'} | CHẶN {nchan} | CẢNH BÁO {ncanh} | Ghi chú {ngc}")
    sys.exit(0 if scope["san_sang"] else 1)


if __name__ == "__main__":
    main()
