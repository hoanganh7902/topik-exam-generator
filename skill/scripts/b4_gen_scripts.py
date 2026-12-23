#!/usr/bin/env python3
"""Bước 4 (cuối): kiểm bản nháp `de-nhap.md` và tự sinh kịch bản voice theo từng tệp vào chính file đó.

Chạy được cho MỌI đề PBT (TOPIK I hoặc II), không gắn với một đề cụ thể.
  python3 -I skill/scripts/b4_gen_scripts.py <mã đề> [--so-de <thư mục exams/pbt>] [--ep]

Đọc  : exams/pbt/<mã>/khung.tsv và de-nhap.md (một file duy nhất, soạn tay các câu hỏi, khối [VOICE] và khối [HÌNH]).
Ghi  : thêm/thay phần "Kịch bản voice theo tệp (tự sinh)" ở CUỐI de-nhap.md, giữa hai dòng
       <!-- BẮT ĐẦU TỰ SINH --> và <!-- HẾT TỰ SINH -->. Chạy lại bao nhiêu lần cũng được.
In   : báo cáo kiểm (thêm --chi-kiem để chỉ kiểm, không ghi). Có lỗi thì KHÔNG ghi (trừ khi thêm --ep) và thoát mã 1.

Quy tắc voice lấy từ standard/media-standard.md Phần 1 (mục 1.3 tốc độ, 1.4 số lần đọc,
1.5 khoảng nghỉ, 1.6 lời dẫn). Nếu tiêu chuẩn đổi, sửa các hằng số ở đầu file này.
Khuôn khối nháp: skill/SKILL.md mục "Định dạng kịch bản trong bản nháp".
"""
import argparse, csv, glob, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import t2num as T  # noqa: E402

# ---------------- hằng số lấy từ media-standard.md ----------------
MO_DAU_THONG_BAO = ("다음은 듣기 평가를 위한 시험 녹음 부분입니다. 감독관과 수험생은 녹음된 내용을 들으면서 "
                    "음성 파일의 상태가 좋은지, 소리의 크기가 적당한지, 시험장 주변에 소음이 없는지 등을 확인해 주시기 바랍니다. "
                    "문제가 있을 때에는 재생을 정지시키는 조치를 취해 주십시오. 음악이 끝난 후에 듣기 평가가 시작될 예정입니다.")
KET = "듣기 시험이 끝났습니다. 수고하셨습니다."
LAI = "다시 들으십시오."
INTRO = {
    "T1": ["지금부터 한국어능력시험 TOPIK I 듣기 시험을 시작하겠습니다.",
           "1번부터 30번까지는 듣기 문제입니다. 잘 듣고 알맞은 답을 고르십시오.",
           "문제는 한 번호마다 두 번씩 읽겠습니다."],
    "T2": ["지금부터 한국어능력시험 TOPIK II 듣기 시험을 시작하겠습니다.",
           "1번부터 50번까지는 듣기 문제입니다. 문제를 잘 듣고 질문에 맞는 답을 고르십시오."],
}
SO_NGHE = {"T1": 30, "T2": 50}
GAP_LUOT = "1,5 s"          # nghỉ giữa các lượt thoại
GAP_SAU_SO = "2,3 s"        # sau khi đọc số câu
GAP_2LAN_NGAN, GAP_2LAN_DAI = ("1 s", "1 s"), ("2,5 s", "2,2 s")  # quanh "다시 들으십시오" (câu ngắn / đoạn dài)
GAP_2LAN_KHONG_LOI = "4 s"  # giữa hai lần đọc khi chưa có "다시 들으십시오" (TOPIK I câu 1–4)


# CHUẨN ÂM THANH MỚI (người dùng chốt 2026-12-23, sau khi đo audio thật kỳ 83 T1 và kỳ 96 T2): áp từ PBT-T1-0088 và PBT-T2-0089; đề trước giữ chuẩn cũ.
# Đo bằng ffmpeg silencedetect: đề thật T1 nói 3,1–3,3 âm tiết/giây, giọng cũ (rate 0%) 5,6–5,7; thời gian có tiếng T1 thật 16,5–16,9 phút so với 11,4–12,3
# (tỉ lệ 1,4–1,5 mỗi câu); T2 thật 34,9 phút có tiếng so với 28,5 (1,22–1,25). Nghỉ chọn đáp án đo cùng cách: T1 thật 20 / 23 / 40,6 s (mình 25 / 26 / 46),
# T2 thật 11,2–12,3 s ở mọi câu (mình 14–18); độ lệch đo +1 s so với giá trị đặt. Xem standard/media-standard.md 1.3, 1.5.
# Chọn rate bằng cách tạo thử audio thật rồi so từng câu với audio đề thật (2026-12-23): T1 −35% cho thời lượng mỗi câu bằng 0,97–1,12 lần đề thật ở câu 8–20 và 25
# (câu 21–24, 29 dài hơn 18–35% vì lời thoại của mình dài hơn đề thật); T2 −20% cho tổng ước lượng 64,5 phút vượt trần 62 của chuẩn T2, nên chọn −15%.
MOI_T1_TU, MOI_T2_TU = 88, 89
RATE_MOI = {"T1": "-35%", "T2": "-15%"}


def chuan_moi(ma):
    m = re.fullmatch(r"PBT-(T[12])-(\d+)", ma or "")
    return bool(m) and int(m.group(2)) >= (MOI_T1_TU if m.group(1) == "T1" else MOI_T2_TU)


def rate_t1(n, moi=False):
    if moi:
        return RATE_MOI["T1"]
    return "+0%"   # chuẩn cũ (2026-12-04): tốc độ bình thường; xem media-standard 1.3


def nghi_cuoi(loai, n, moi=False):
    if moi:
        if loai == "T1":
            return 40 if n == 30 else (19 if n <= 16 else 22)
        return 11 if n <= 20 else 10
    if loai == "T1":
        return 45 if n == 30 else (24 if n <= 16 else 25)
    if n == 15:
        return 17
    return 13 if n <= 12 else 15


CAU = re.compile(r"^###\s+câu\s+(\d+)", re.M)
NHOM = re.compile(r"^##\s+Nhóm\s+(\d+)(?:\s*[–-]\s*(\d+))?\s*$", re.M)
VOICE = re.compile(r"```\n\[VOICE \| câu (\d+)(?:\s*[–-]\s*(\d+))?\]\n(.*?)\n```", re.S)
HINH = re.compile(r"```\n(\[HÌNH[^\n]*)\n(.*?)\n```", re.S)
HINH_HEAD = re.compile(r"^\[HÌNH \| câu (\d+) \| loại ([A-E]) \| tệp ([\w\-.]+\.png) \| (\d+)x(\d+) px\]$")
NUM = "①②③④"


def doc_file(p):
    return open(p, encoding="utf-8").read() if os.path.exists(p) else ""


def parse_voice_lines(body):
    """Trả danh sách (vai, văn bản) với vai in {nam, nu, chuong}; lỗi trả ra ds loi."""
    out, loi = [], []
    for l in body.splitlines():
        l = l.strip()
        if not l:
            continue
        if l.startswith("남자 :"):
            out.append(("nam", l[4:].strip()))
        elif l.startswith("여자 :"):
            out.append(("nu", l[4:].strip()))
        elif l.startswith("[딩동댕]"):
            out.append(("chuong", ""))
        else:
            loi.append(l)
    # A blank response belongs on the question sheet, never in spoken audio.
    return [(role, text) for role, text in out
            if role == "chuong" or text.replace("_", "").strip()], loi


def parse_boki(block):
    """block: các dòng giữa <보기> và '### câu'. Trả (dòng đọc [(vai,txt)], số đáp án mẫu hoặc None)."""
    lines = [l.strip() for l in block.splitlines() if l.strip()]
    dap = None
    options = {}
    for l in lines:
        # Hai cách ghi đáp án mẫu của <보기>: dấu ❶ ngay đầu dòng phương án (cũ), hoặc dòng riêng "정답: ❶" / "정답: ①" (các đề từ T1-0050).
        # Bản cũ chỉ hiểu cách thứ nhất nên cách thứ hai ra "정답은 None번입니다" trong kịch bản (2026-12-10).
        mm = re.match(r"정답\s*[:：]\s*([❶❷❸❹①②③④])", l)
        if mm:
            dap = ("❶❷❸❹".index(mm.group(1)) if mm.group(1) in "❶❷❸❹" else "①②③④".index(mm.group(1))) + 1
            continue
        for marker, value in re.findall(r"([①②③④❶❷❸❹])\s*([^①②③④❶❷❸❹]*)", l):
            position = ("❶❷❸❹".index(marker) if marker in "❶❷❸❹" else NUM.index(marker)) + 1
            if value.strip():
                options[position] = value.strip()
            if marker in "❶❷❸❹":
                dap = position
    opt = options.get(dap, "")
    voice = []
    for l in lines:
        m = re.match(r"(남자|여자|가|나)\s*:\s*(.*)$", l)
        if not m:
            continue
        role = {"남자": "nam", "여자": "nu", "가": "nam", "나": "nu"}[m.group(1)]  # 가=nam, 나=nu
        txt = m.group(2).strip()
        if txt.replace("_", "") == "":
            txt = opt
        voice.append((role, txt))
    return voice, dap


def parse_nghe(text):
    """Trả (groups, loi). group: dict(a,b,lenh,boki,dap_boki,voices{n_start:(end,lines)})."""
    groups, loi = [], []
    ms = list(NHOM.finditer(text))
    for i, m in enumerate(ms):
        sec = text[m.end(): ms[i + 1].start() if i + 1 < len(ms) else len(text)]
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        lm = re.search(r"\*\*Câu lệnh:\*\*\s*(.+)", sec)
        lenh = lm.group(1).strip() if lm else ""
        lenh = re.sub(r"\s*\(\d+\..*$", "", lenh)  # bỏ phần câu hỏi trong ngoặc của nhóm đọc chung
        gm = re.search(r"\*\*Câu giới thiệu:\*\*\s*(.+)", sec)       # TOPIK II câu 37-48: "다음은 교양 프로그램입니다. 잘 듣고 ..." đọc sau câu lệnh
        gioi_thieu = gm.group(1).strip() if gm else ""
        boki, dap = None, None
        bm = re.search(r"<보기>\n(.*?)(?=\n###|\n```)", sec, re.S)
        first_question = re.search(r"^###\s+câu\s+\d+", sec, re.M)
        # A listening example belongs to the group introduction. A <보기>
        # inside a reading insertion question is the sentence to insert.
        if bm and (first_question is None or bm.start() < first_question.start()):
            boki, dap = parse_boki(bm.group(1))
            if dap is None:   # không có đáp án mẫu thì lời dẫn thành "정답은 None번입니다": báo lỗi thay vì sinh kịch bản sai
                loi.append(f"nhóm {a}–{b}: <보기> không có đáp án mẫu (cần dòng '정답: ❶' hoặc dấu ❶ ở phương án)")
            elif any(not text.strip() for _, text in boki):
                loi.append(f"nhóm {a}–{b}: <보기> thiếu văn bản đáp án đọc, không được sinh lượt thoại rỗng")
        voices = {}
        for vm in VOICE.finditer(sec):
            s = int(vm.group(1))
            e = int(vm.group(2) or vm.group(1))
            lines, bad = parse_voice_lines(vm.group(3))
            for x in bad:
                loi.append(f"câu {s}: dòng voice không có nhãn 남자/여자: {x[:40]}")
            voices[s] = (e, lines)
        groups.append(dict(a=a, b=b, lenh=lenh, gioi_thieu=gioi_thieu, boki=boki, dap_boki=dap, voices=voices))
    return groups, loi


def speakers(lines):
    return {r for r, _ in lines if r in ("nam", "nu")}


def render(lines):
    tag = {"nam": "(nam)", "nu": "(nữ)", "chuong": "(chuông 딩동댕)"}
    return [f"{tag[r]} {t}".rstrip() for r, t in lines]


def build_files(loai, groups, moi=False):
    """Sinh danh sách tệp: [(tên, header, [dòng])]."""
    files = []
    mo_dau = ["(dẫn) " + MO_DAU_THONG_BAO, "(nghỉ 1 s)", "(nhạc 24 s)", "(nghỉ 3 s)"]
    prefix = "1" if loai == "T1" else "2"
    rate0 = "+0%"
    files.append((f"{prefix}-00", f"[TỆP {prefix}-00 | rate {rate0} | tệp mở đầu]", mo_dau))
    last = SO_NGHE[loai]
    for g in groups:
        for n in range(g["a"], g["b"] + 1):
            # tìm khối voice bao n
            blk = next(((s, e, ls) for s, (e, ls) in g["voices"].items() if s <= n <= e), None)
            if not blk:
                continue
            s, e, lines = blk
            hai_lan = (loai == "T1") or (g["a"] >= 21)
            if loai == "T1":
                rate = rate_t1(n, moi)
            else:
                rate = RATE_MOI["T2"] if moi else "+0%"      # chuẩn cũ T2: tốc độ bình thường (2026-12-03); xem media-standard 1.3
            nghi = nghi_cuoi(loai, n, moi)
            body = []
            if n == 1:
                body += ["(dẫn) " + x for x in INTRO[loai]]
            if n == g["a"]:
                rng = f"{g['a']}번부터 {g['b']}번까지 " if loai == "T1" else ""
                body.append("(dẫn) " + rng + g["lenh"])
                if loai == "T2":
                    if g.get("gioi_thieu"):
                        body.append("(dẫn) " + g["gioi_thieu"])
                    body.append("(dẫn) " + ("두 번 읽겠습니다." if hai_lan else "한 번 읽겠습니다."))
                if loai == "T1" and g["boki"]:
                    for _ in range(2):
                        body += render(g["boki"]) + ["(nghỉ 1 s)"]
                    body.append(f"(dẫn) 정답은 {g['dap_boki']}번입니다.")
            body.append(f"(dẫn) {n}번.")
            if n == s:
                body.append(f"(nghỉ {GAP_SAU_SO})")
                dai = e > s or len(lines) > 4
                body += render(lines)
                if hai_lan:
                    if loai == "T1" and n < 5:
                        body.append(f"(nghỉ {GAP_2LAN_KHONG_LOI})")
                    else:
                        g1, g2 = GAP_2LAN_DAI if dai else GAP_2LAN_NGAN
                        body += [f"(nghỉ {g1})", "(dẫn) " + LAI, f"(nghỉ {g2})"]
                    body += render(lines)
            body.append(f"(nghỉ chọn đáp án {nghi} s)")
            if n == last:
                body.append("(dẫn) " + KET)
            head = f"[TỆP {prefix}-{n:02d} | rate {rate} | nghỉ giữa lượt {GAP_LUOT}]"
            files.append((f"{prefix}-{n:02d}", head, body))
    return files


def check_hinh(texts):
    """Gom khối [HÌNH]; trả (ds khối, lỗi)."""
    blocks, loi = [], []
    names, per_cau = {}, {}
    for src, t in texts:
        for m in HINH.finditer(t):
            head, body = m.group(1).strip(), m.group(2)
            hm = HINH_HEAD.match(head)
            if not hm:
                loi.append(f"[HÌNH] sai khuôn (cần: [HÌNH | câu N | loại A-E | tệp ten.png | WxH px]): {head[:70]}")
                blocks.append((head, body, None))
                continue
            n, loai_h, name, w, h = int(hm.group(1)), hm.group(2), hm.group(3), int(hm.group(4)), int(hm.group(5))
            if name in names:
                loi.append(f"tên tệp ảnh trùng: {name}")
            names[name] = n
            per_cau.setdefault((n, loai_h), []).append(name)
            if loai_h == "A" and (w, h) not in ((715, 475), (715, 477)):
                loi.append(f"{name}: tranh loại A phải 715x475 (hoặc 715x477 ở TOPIK II), thấy {w}x{h}")
            if loai_h in "BCD" and "Lớp chữ" not in body:
                loi.append(f"{name}: loại {loai_h} thiếu 'Lớp chữ'")
            if loai_h == "E":
                for fld in ("Loại đồ thị:", "Số liệu:"):
                    if fld not in body:
                        loi.append(f"{name}: loại E thiếu '{fld[:-1]}'")
            if loai_h in "ABD" and "Phần AI vẽ" not in body:
                loi.append(f"{name}: loại {loai_h} thiếu 'Phần AI vẽ'")
            blocks.append((head, body, hm))
    for (n, lh), ns in per_cau.items():
        if lh == "A" and len(ns) != 4:
            loi.append(f"câu {n}: loại A cần đúng 4 tranh, thấy {len(ns)}")
    return blocks, loi


SEC_PER_CHAR_T2 = 0.4609 * 1.03 * 0.513   # lời đọc TOPIK II ở rate 0% (tốc độ bình thường): hiệu chỉnh 2026-12-03 trên audio thật 51 tệp của PBT-T2-0001 (51,3 phút)
SEC_PER_CHAR_T1_RATE0 = 0.4609 * 1.03 * 0.68   # T1 ở rate 0%: kiểm 2026-12-23 trên 3 đề đã có audio, sai số 1–2% (35,6 / 36,4 / 37,0 ước, 36,3 / 36,7 / 37,3 thật)
SEC_PER_CHAR = 0.4609 * 1.03   # giây mỗi chữ Hàn (hồi quy trên 2 đề đã tạo audio, cộng 3% an toàn); sai số ~1–4%


def uoc_thoi_luong(files, loai="T1"):
    """Ước lượng tổng thời lượng audio (phút) từ phần kịch bản tự sinh: chữ Hàn của các dòng nói nhân SEC_PER_CHAR
    cộng tổng các quãng nghỉ, nhạc, chuông ghi trong dòng "(nghỉ … s)", "(nhạc … s)". Thời gian nói chia cho (1 + rate) của tệp
    (rate đọc từ dòng đầu "[TỆP … | rate -35% | …]"); sai số ở rate 0%: 1–2% (T1 35,6 so với 36,3 phút, T2 58,0 so với 57,1)."""
    tong = 0.0
    for _name, _head, body in files:
        mr = re.search(r"rate\s*([+-]?\d+)%", _head or "")
        he_so = 1.0 / (1.0 + int(mr.group(1)) / 100.0) if mr else 1.0
        for l in body:
            m = re.match(r"\((nghỉ[^)]*?)([\d,]+) s\)", l)
            if m:
                tong += float(m.group(2).replace(",", "."))
                continue
            if l.startswith(("(nhạc", "(chuông")):
                mm = re.search(r"([\d,]+) s", l)
                if mm:
                    tong += float(mm.group(1).replace(",", "."))
                continue
            m = re.match(r"\((dẫn|nam|nữ)\) (.*)", l)
            if m:
                tong += he_so * (SEC_PER_CHAR_T2 if loai == "T2" else SEC_PER_CHAR_T1_RATE0) * len(re.findall(r"[가-힣]", m.group(2)))
    return tong / 60


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--ep", action="store_true", help="vẫn ghi de-nhap.md dù có lỗi")
    ap.add_argument("--chi-kiem", action="store_true", help="chỉ kiểm, không ghi gì vào de-nhap.md")
    a = ap.parse_args()
    root = a.so_de or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "exams", "pbt")
    d = os.path.join(os.path.normpath(root), a.ma_de)
    m = re.match(r"PBT-(T[12])-\d+$", a.ma_de)
    if not m:
        sys.exit("Mã đề phải dạng PBT-T1-0001 hoặc PBT-T2-0001")
    loai = m.group(1)
    kp = os.path.join(d, "khung.tsv")
    if not os.path.exists(kp):
        sys.exit(f"Thiếu {kp}")
    with open(kp, encoding="utf-8") as fh:
        khung = list(csv.DictReader(fh, delimiter="\t"))
    kh_map = T.load_khung(kp, loai)
    cau_khung = list(kh_map)            # khóa nội bộ (TOPIK II: Đọc n -> n+100, xem t2num.py)
    dp = os.path.join(d, "de-nhap.md")
    raw = doc_file(dp)
    if not raw:
        sys.exit(f"Thiếu {dp}")
    BD, KT = "<!-- BẮT ĐẦU TỰ SINH -->", "<!-- HẾT TỰ SINH -->"
    if BD in raw:
        raw = raw[:raw.index(BD)].rstrip() + "\n"
    parts = [("nhap", raw)]
    loi, canh_bao = [], []
    # đủ câu so với khung
    have = {int(x) for x in CAU.findall(raw)}      # TOPIK II: số phẳng (Nghe 1-50, Viết 51-54, Đọc 55-104)
    if loai == "T2" and not T.PART_RE.search(raw):
        loi.append("TOPIK II: de-nhap.md thiếu các dòng '# PHẦN NGHE', '# PHẦN VIẾT', '# PHẦN ĐỌC'")
    thieu = [n for n in cau_khung if n not in have]
    thua = sorted(have - set(cau_khung))
    if thieu:
        loi.append("bản nháp chưa có câu: " + ", ".join(T.label(n, loai) for n in thieu))
    if thua:
        loi.append("bản nháp có câu ngoài khung: " + ", ".join(T.label(n, loai) for n in thua))
    # voice
    groups, l2 = parse_nghe(raw)
    loi += l2
    files = build_files(loai, groups, chuan_moi(a.ma_de))
    nghe_cau = sorted(n for g in groups for s, (e, _) in g["voices"].items() for n in range(s, e + 1))
    exp_nghe = [int(r["so_cau"]) for r in khung if r["ky_nang"].strip().lower().startswith("nghe")]  # Nghe: khóa = số câu
    sai = [n for n in exp_nghe if n not in nghe_cau]
    if sai:
        loi.append("câu Nghe chưa có khối [VOICE]: " + ", ".join(map(str, sai)))
    if len(files) != SO_NGHE[loai] + 1 and not sai:
        loi.append(f"số tệp voice {len(files)} khác dự kiến {SO_NGHE[loai] + 1}")
    # ảnh (kiểm tại chỗ, không chép lại)
    blocks, l3 = check_hinh(parts)
    loi += l3
    out = ["", BD, "", "## Kịch bản voice theo tệp (tự sinh)", "",
           "Giọng dẫn đề đọc dòng (dẫn); (nam) và (nữ) dùng giọng nam, nữ; (nghỉ …) là im lặng; (chuông 딩동댕) và (nhạc …) lấy từ `b7_make_signals.py`. "
           "Tiêu chí: `standard/media-standard.md` Phần 1. Phần này do `b4_gen_scripts.py` sinh, đừng sửa tay (sửa khối [VOICE] của câu rồi chạy lại).", ""]
    for name, head, body in files:
        out += ["```", head] + body + ["```", ""]
    out += [KT, ""]
    print(f"Mã đề {a.ma_de} | tệp voice: {len(files)} | khối ảnh: {len(blocks)} | câu trong khung: {len(cau_khung)}")
    uoc = uoc_thoi_luong(files, loai)
    if loai == "T1":
        # 2026-12-04: voice T1 đọc tốc độ bình thường; người dùng chốt lấy thời lượng tự nhiên, không rút/kéo cho vừa 40–42,5 (chuẩn cũ ứng với -30%/-35%)
        print(f"Ước lượng thời lượng audio: {uoc:.1f} phút (tham khảo, sai số khoảng 2%; đề thật 39,8 phút; không có chuẩn thời lượng bắt buộc)")
    else:
        print(f"Ước lượng thời lượng audio: {uoc:.1f} phút (TOPIK II: chuẩn 50–62 ở tốc độ bình thường, cảnh báo ngoài 50–64)"
              + ("  <-- CẢNH BÁO: ngoài khoảng, rút gọn hoặc bổ sung hội thoại ở phần Nghe" if not 50 <= uoc <= 64 else ""))
    if loi:
        print("LỖI:")
        for x in loi:
            print(" -", x)
    if loi and not a.ep:
        print("Không ghi vào de-nhap.md (sửa lỗi hoặc thêm --ep).")
        sys.exit(1)
    if a.chi_kiem:
        print("Chỉ kiểm (không ghi).")
        sys.exit(1 if loi else 0)
    open(dp, "w", encoding="utf-8").write(raw.rstrip() + "\n" + "\n".join(out))
    print("Đã ghi phần tự sinh vào", dp)
    # kiểm cấu trúc ngay sau mỗi lần ghi, để lỗi (độ dài, từ vượt trần, điểm, đáp án) hiện ra trước khi sang bước 5
    import subprocess
    r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "b5_check_structure.py"),
                        a.ma_de, "--cau", ("all" if loai == "T2" else f"{min(cau_khung)}-{max(cau_khung)}")] + (["--so-de", a.so_de] if a.so_de else []),
                       capture_output=True, text=True)
    dong = [l for l in r.stdout.splitlines() if "LỖI" in l or l.startswith("Kiểm riêng")]
    print("Kiểm cấu trúc tự động:", dong[0] if dong else "(không có kết quả)")
    for l in dong[1:]:
        print(l)


if __name__ == "__main__":
    main()
