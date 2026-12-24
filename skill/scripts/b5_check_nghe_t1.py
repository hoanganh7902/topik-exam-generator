#!/usr/bin/env python3
"""Kiểm khuôn đề thật cho TOPIK I Nghe (mục D10, người dùng duyệt 2026-12-18 sau phản hồi "câu nghe khó").

  python3 skill/scripts/b5_check_nghe_t1.py <mã đề> [--so-de <thư mục exams/pbt>] [--cau a-b] [--json] [--luon]

Chỉ áp cho đề từ PBT-T1-0088 (TU_SO); đề cũ in "không áp dụng" và thoát 0 (thêm --luon để kiểm thử đề cũ).
Đọc exams/pbt/<mã>/de-nhap.md. Danh sách đáp án đọc thẳng từ design-guide/pbt/topik1-nghe-dap-an.md (bảng A, B, C).
Căn cứ: 4 kỳ thật 41, 47, 52, 60 (`standard/pbt/_work/topik1_items.jsonl`); xem design-guide/pbt/topik1-nghe.md.

Kiểm (CHẶN, trừ khi ghi GHI CHÚ):
  câu 1–2  : câu hỏi có/không (không có từ nghi vấn); 4 phương án 2 "네," + 2 "아니요,"; một danh từ của câu hỏi (kể cả câu hỏi một từ
             như "학생이에요?") có ở cả 4 phương án.
  câu 3–4  : câu hỏi có từ nghi vấn cơ bản.
  câu 1–4  : không dùng 제일, 가장, 쯤, 동안, -아도 되다, -ㄹ까요.
  câu 5–6  : lượt 1 chỉ một câu (cho phép "여보세요." hoặc "여보세요," ở đầu); ĐÁP ÁN ĐÚNG ở cột "Đáp án đúng" của bảng A (bỏ "네, "/"아니요, "
             đứng đầu khi so). Phương án nhiễu ngoài bảng A chỉ GHI CHÚ.
  câu 7–10 : ĐÁP ÁN ĐÚNG là địa điểm trong bảng B; nhiễu ngoài bảng chỉ ghi chú. Cũng ghi chú khi lời thoại không có từ khóa/đồ vật gợi ý của
             đáp án đúng: đề thật gợi bằng đồ vật (오렌지 → 시장, 구두 → 백화점) nên danh sách từ khóa không bao hết được.
  câu 11–14: ĐÁP ÁN ĐÚNG là phạm trù trong bảng C và không nằm nguyên văn trong lời thoại; nhiễu ngoài bảng chỉ ghi chú.
  Lý do chỉ chặn đáp án: đáp án ngoài bảng (địa điểm lạ, phạm trù lạ) là nguyên nhân làm đề khó hơn đề thật, còn nhiễu thì đề thật cũng
  dùng từ ngoài bảng (kiểm chứng 8 kỳ: bảng bỏ sót trung bình 4 phương án mỗi kỳ mới, 7,7%, chủ yếu là nhiễu).
  câu 22–24: không dùng 어떨까요, 관련, 스스로.
  câu 29–30: lời thoại có tối đa 3 con số (giờ, tuổi, ngày, giá...).
  câu 17–29 : ĐỘ DÀI LỜI THOẠI (2026-12-24, người dùng duyệt): mỗi đoạn (17–25, 27, 29; 26/28/30 dùng chung đoạn của câu đứng trước) có số chữ Hàn
              (không tính nhãn 남자/여자 và chú thích trong ngoặc) trong [sàn, trần] của bảng 8 kỳ thật ở design-guide/pbt/topik1-nghe-loi-thoai.md
              (trần = lớn nhất × 1,15; sàn = nhỏ nhất × 0,70); khi đủ 11 đoạn, tổng không quá 1250 (đề thật 914–1184, đề mình trước đây 1158–1282).
Mã thoát: 0 đạt hoặc không áp dụng, 1 có lỗi CHẶN (GHI CHÚ không làm đổi mã thoát).
Kiểm chứng ngoài mẫu (2026-12-23, kỳ 83, 91, 96 chưa dùng để hiệu chuẩn): skill/scripts/b5_kiem_chung_de_that.py.
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
DANH_SACH = os.path.join(ROOT, "design-guide", "pbt", "topik1-nghe-dap-an.md")
TU_SO = 88          # áp từ PBT-T1-0088; PBT-T1-0087 đang chạy theo quy tắc cũ lúc đổi
NUM = "①②③④"
NGHI_VAN = ("언제", "어디", "몇", "어떻게", "어때", "어떤", "어느", "무슨", "누구", "누가", "뭐", "뭘", "무엇", "얼마", "왜")
CAM_1_4 = ("제일", "가장", "쯤", "동안", "도 돼", "도 되", "까요")
CAM_22_24 = ("어떨까요", "관련", "스스로")   # "-는 게 좋겠-" có ở đề thật (kỳ 52 câu 24) nên không cấm
TRO_TU = ("에서", "하고", "으로", "이랑", "이", "가", "을", "를", "은", "는", "에", "도", "로", "와", "과", "의")
SO = re.compile(r"(?<![가-힣])(\d+|한|두|세|네|다섯|여섯|일곱|여덟|아홉|열|스무|첫째|둘째|셋째|넷째|"
                r"[일이삼사오육칠팔구십백천만]{1,6})\s?(시간|시|살|분|원|명|개|월|일|주일|주|층|번|장|권|잔|병|달|년|째|인분|마리|송이|켤레|벌|대)(?![가-힣]*다)")
LOI_THOAI = os.path.join(ROOT, "design-guide", "pbt", "topik1-nghe-loi-thoai.md")
HE_SO_TRAN, HE_SO_SAN, TONG_TRAN = 1.15, 0.70, 1250       # trần từng đoạn, sàn từng đoạn (0,85 chặn nhầm 3/88 khi bỏ một kỳ, 0,70 thì 0/88), trần tổng 11 đoạn (đề thật 8 kỳ: 914–1184)
DOAN_NGHE = (17, 18, 19, 20, 21, 22, 23, 24, 25, 27, 29)    # 11 đoạn lời thoại khác nhau của Nghe 17–30
SO_LOAI = ("이 시간", "한 번", "한번", "이번", "저번", "지난번")   # không phải con số (이번 = lần này bị tính nhầm 이 + 번; kiểm chứng kỳ 83, 96)


def ap_dung(ma):
    m = re.fullmatch(r"PBT-T1-(\d{4,})", ma or "")
    return bool(m) and int(m.group(1)) >= TU_SO


def hg(s):
    return re.sub(r"[^가-힣]", "", s or "")


def chu_loi_thoai(luot):
    """Số chữ Hàn của một đoạn lời thoại: bỏ nhãn người nói (đã tách khỏi luot) và chú thích trong ngoặc như (전화 목소리), (딩동댕).
    Cùng định nghĩa dùng để dựng bảng đề thật (b5_kiem_chung_de_that.py --bang-loi-thoai)."""
    return sum(len(re.findall(r"[가-힣]", re.sub(r"\([^)]*\)", "", t))) for _, t in luot)


def doc_bang_loi_thoai(p=LOI_THOAI):
    """{câu: (trung bình, nhỏ nhất, lớn nhất)} đọc từ bảng markdown (| 17 | 49.0 | 35 | 65 |); {} nếu chưa có tệp."""
    if not os.path.exists(p):
        return {}
    out = {}
    with open(p, encoding="utf-8") as fh:
        for l in fh:
            m = re.match(r"\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|", l)
            if m and 17 <= int(m.group(1)) <= 30:
                out[int(m.group(1))] = (float(m.group(2)), int(m.group(3)), int(m.group(4)))
    return out


def tran_san(bang, n):
    """(sàn, trần) chữ Hàn của đoạn lời thoại câu n theo bảng; None nếu bảng không có câu đó."""
    if n not in bang:
        return None
    _, lo, hi = bang[n]
    return int(lo * HE_SO_SAN), int(hi * HE_SO_TRAN)


def bo_dap(s):
    """Chữ Hàn liền của một câu đáp, bỏ "네"/"아니요" đứng đầu (đề thật dùng cả dạng có và không có tiền tố này)."""
    return re.sub(r"^(네|아니요)(?=.)", "", hg(s))


def _o(cell):
    return [x.replace("★", "").replace("☆", "").strip() for x in cell.split(" / ") if x.strip()]


def doc_danh_sach(p=DANH_SACH):
    """Trả dict: a_dung (đáp án đúng 5–6), a_tat_ca (mọi câu được làm phương án 5–6), b {địa điểm: [từ khóa]}, c {phạm trù}."""
    with open(p, encoding="utf-8") as fh:
        t = fh.read()
    sec = {k: t[t.index(f"## {k}."):] for k in "ABC"}
    sec["A"] = sec["A"][:sec["A"].index("## B.")]
    sec["B"] = sec["B"][:sec["B"].index("## C.")]
    rows = lambda s: [[c.strip() for c in l.strip().strip("|").split("|")] for l in s.splitlines()
                      if l.startswith("|") and not l.startswith("|---") and not re.match(r"\|\s*(Tình huống|Đáp án)\s*\|", l)]
    a_dung, a_tat = set(), set()
    for r in rows(sec["A"]):
        for x in _o(r[2]):
            a_dung.add(bo_dap(x)); a_tat.add(bo_dap(x))
        for x in _o(r[1]):
            a_tat.add(bo_dap(x))
    m = re.search(r"Câu nhiễu hay dùng[^:]*:\s*(.+)", sec["A"])
    if m:
        a_tat |= {bo_dap(x) for x in m.group(1).rstrip(".").split(" / ")}
    b = {}
    for r in rows(sec["B"]):
        tu = [x.strip() for x in r[1].split(",") if x.strip() and not x.strip().startswith("(")]
        for ten in _o(r[0]):
            b[hg(ten)] = tu
    c = set()
    for r in rows(sec["C"]):
        c |= {hg(x) for x in _o(r[0])}
    return dict(a_dung=a_dung - {""}, a_tat=a_tat - {""}, b=b, c=c - {""})


def co_tu_khoa(tu, loi):
    """Từ khóa có trong lời thoại không. Bỏ 다 cuối; cụm nhiều âm tiết so trên chữ Hàn liền (bỏ dấu cách);
    gốc động từ được thử thêm khi bỏ âm tiết cuối (바꾸 → 바꿔); một âm tiết thì phải đứng thành từ (약 ≠ 약속)."""
    core = tu.strip()
    if core.endswith("다") and len(hg(core)) > 2:
        core = core[:-1]
    h = hg(core)
    if len(h) == 1:
        return re.search(rf"(?<![가-힣]){h}(?:{'|'.join(TRO_TU)}|이요|요)?(?![가-힣])", loi) is not None
    L = hg(loi)
    return h in L or (tu.strip().endswith("다") and len(h) >= 3 and h[:-1] in L)


def doc_de(p):
    """{n: dict(dap, luot=[(vai, câu)], pa={số: văn bản})} cho câu 1–30 của de-nhap.md (hoặc phần nghe)."""
    with open(p, encoding="utf-8") as fh:
        t = fh.read()
    if "<!-- BẮT ĐẦU TỰ SINH -->" in t:
        t = t[:t.index("<!-- BẮT ĐẦU TỰ SINH -->")]
    out = {}
    # Khối [VOICE | câu a–b] gắn cho MỌI câu từ a đến b, dù nằm trong thân câu a hay ngay dưới tiêu đề "## Nhóm" trước câu đầu nhóm (đề 0081–0086
    # đặt ở dưới tiêu đề nhóm; bộ đọc cũ chỉ tìm trong thân từng câu nên bỏ sót câu 25, 27, 29 và luật "câu 29 tối đa 3 con số" không chạy, 2026-12-24)
    voice = {}
    for vm in re.finditer(r"\[VOICE \| câu (\d+)(?:\s*[–-]\s*(\d+))?[^\]]*\]\n(.*?)\n```", t, re.S):
        lt = []
        for l in vm.group(3).splitlines():
            mm = re.match(r"\s*(남자|여자)\s*:\s*(.*)", l)
            if mm:
                lt.append((mm.group(1), mm.group(2).strip()))
        for n in range(int(vm.group(1)), int(vm.group(2) or vm.group(1)) + 1):
            voice[n] = lt
    for m in re.finditer(r"^### câu (\d+)\s*\(([^)]*)\)\s*\n(.*?)(?=^##|\Z)", t, re.S | re.M):
        n = int(m.group(1))
        if n > 30:
            continue
        da = re.search(r"đáp án\s*([①②③④])", m.group(2))
        body = m.group(3)
        luot = list(voice.get(n, []))
        rest = re.sub(r"```.*?```", "", body, flags=re.S)
        rest = re.split(r"\n(?:Nhiễu|Giải thích|Đáp án)\s*:", rest)[0]
        i = rest.find("①")
        pa = {}
        if i >= 0:
            for k, val in re.findall(r"([①②③④])\s*([^①②③④\n]*(?:\n(?![①②③④\n])[^①②③④\n]*)*)", rest[i:]):
                pa[NUM.index(k) + 1] = " ".join(val.split())
        out[n] = dict(dap=NUM.index(da.group(1)) + 1 if da else None, luot=luot, pa=pa)
    return out


def kiem_loi_thoai(de, bang, cau=None):
    """Độ dài lời thoại Nghe 17–29 (CHẶN). Trả [(câu, mô tả)]. Bảng rỗng (chưa có tệp) thì không kiểm."""
    loi, dai = [], {}
    for n in DOAN_NGHE:
        q = de.get(n)
        ts = tran_san(bang, n)
        if not q or not q["luot"] or not ts:
            continue
        L = chu_loi_thoai(q["luot"])
        dai[n] = L
        if cau and not cau[0] <= n <= cau[1]:
            continue
        tb, lo, hi = bang[n]
        if L > ts[1]:
            loi.append((n, f"lời thoại dài {L} chữ Hàn, trần {ts[1]} (đề thật 8 kỳ: {lo}–{hi}, trung bình {tb:.0f}); rút gọn, nên bám trung bình"))
        elif L < ts[0]:
            loi.append((n, f"lời thoại chỉ {L} chữ Hàn, sàn {ts[0]} (đề thật 8 kỳ: {lo}–{hi}, trung bình {tb:.0f})"))
    if all(n in dai for n in DOAN_NGHE) and (not cau or (cau[0] <= DOAN_NGHE[0] and cau[1] >= DOAN_NGHE[-1])):
        tong = sum(dai.values())
        if tong > TONG_TRAN:
            tb = sum(bang[n][0] for n in DOAN_NGHE)
            loi.append((17, f"tổng lời thoại 11 đoạn câu 17–29 = {tong} chữ Hàn, trần {TONG_TRAN} (đề thật 8 kỳ: 914–1184, trung bình {tb:.0f}); "
                            f"rút ngắn các đoạn đang vượt trung bình của bảng ở design-guide/pbt/topik1-nghe-loi-thoai.md"))
    return loi


def lap_danh_tu(hoi, pa):
    """Một danh từ của câu hỏi có ở cả 4 phương án: từ đã bỏ trợ từ (책을 → 책; đề thật đổi trợ từ giữa các phương án: 책을/책이) hoặc tiền tố
    từ 2 âm tiết trở lên của một từ. Tính cả từ cuối, vì đề thật có câu hỏi một từ như "학생이에요?" (kiểm chứng ngoài mẫu 2026-12-23)."""
    outs = [hg(x) for x in pa.values()]
    for w in hoi.split():
        w = hg(w)
        cand = [w[:L] for L in range(len(w), 1, -1)]
        for tt in sorted(TRO_TU, key=len, reverse=True):
            if w.endswith(tt) and len(w) > len(tt):
                cand.append(w[:-len(tt)])
                break
        if any(c and all(c in x for x in outs) for c in cand):
            return True
    return False


def kiem(de, ds, cau=None):
    loi = []
    add = lambda n, s: loi.append((n, s))
    for n, q in sorted(de.items()):
        if cau and not cau[0] <= n <= cau[1]:
            continue
        luot, pa, dap = q["luot"], q["pa"], q["dap"]
        hoi = luot[0][1] if luot else ""
        tat_ca_loi = " ".join(x for _, x in luot)
        if 1 <= n <= 4:
            nv = [w for w in NGHI_VAN if w in hoi]
            if n <= 2:
                if nv:
                    add(n, f"câu 1–2 phải là câu hỏi có/không, đang có từ nghi vấn {', '.join(nv)}")
                dau = [("네" if hg(x).startswith("네") else "아니요" if hg(x).startswith("아니요") else "khác") for x in pa.values()]
                if sorted(dau) != ["네", "네", "아니요", "아니요"]:
                    add(n, f"4 phương án phải là 2 câu mở bằng '네,' và 2 câu mở bằng '아니요,' (đang: {', '.join(dau)})")
                if pa and not lap_danh_tu(hoi, pa):
                    add(n, "phương án phải lặp lại danh từ của câu hỏi ở cả 4 phương án (như 네, 사람이 많아요 / 아니요, 사람이 좋아요)")
            elif not nv:
                add(n, "câu 3–4 phải hỏi bằng một từ nghi vấn cơ bản (언제, 어디, 몇 시, 어떻게, 무슨, 누구, 뭐...)")
            cam = [w for w in CAM_1_4 if w in hoi or any(w in x for x in pa.values())]
            if cam:
                add(n, f"câu 1–4 không dùng {', '.join(cam)} (ngữ pháp/ý khó hơn đề thật)")
        elif n in (5, 6):
            t1 = re.sub(r"^\([^)]*\)\s*", "", hoi)
            t1 = re.sub(r"^여보세요\s*[,.]\s*", "", t1)
            t1 = re.sub(r"^[가-힣]{1,4}\s*씨\s*,\s*", "", t1)
            so_cau = len(re.findall(r"[.?!](?=\s|$)", t1)) or 1
            if so_cau > 1:
                add(n, f"lượt 1 phải là MỘT câu xã giao, đang có {so_cau} câu")
            # CHỈ đáp án đúng bị chặn khi ngoài bảng; phương án nhiễu ngoài bảng chỉ là GHI CHÚ (xem ghi_chu): đề thật có nhiễu ngoài bảng
            # (kiểm chứng 8 kỳ: bảng bỏ sót trung bình 4 phương án mỗi kỳ mới, chủ yếu là nhiễu)
            if dap and pa.get(dap) and bo_dap(pa[dap]) not in ds["a_dung"]:
                add(n, f"đáp án đúng '{pa[dap]}' không có ở cột 'Đáp án đúng' của bảng A của topik1-nghe-dap-an.md")
        elif 7 <= n <= 10:
            if dap and pa.get(dap) and hg(pa[dap]) not in ds["b"]:
                add(n, f"đáp án đúng '{pa[dap]}' phải là địa điểm trong bảng B của topik1-nghe-dap-an.md (nhiễu ngoài bảng chỉ ghi chú)")
        elif 11 <= n <= 14:
            if dap and pa.get(dap) and hg(pa[dap]) not in ds["c"]:
                add(n, f"đáp án đúng '{pa[dap]}' phải là phạm trù trong bảng C của topik1-nghe-dap-an.md (nhiễu ngoài bảng chỉ ghi chú)")
            if dap and pa.get(dap) and hg(pa[dap]) and hg(pa[dap]) in hg(tat_ca_loi):
                add(n, f"đáp án đúng '{pa[dap]}' nằm nguyên văn trong lời thoại: phải là danh từ khái quát, không phải từ vừa nghe")
        elif 22 <= n <= 24:
            cam = [w for w in CAM_22_24 if w in tat_ca_loi or any(w in x for x in pa.values())]
            if cam:
                add(n, f"không dùng {', '.join(cam)} (câu 22–24 là lựa chọn cá nhân, ý nói thẳng)")
        elif n == 29:
            loi_29 = tat_ca_loi
            for x in SO_LOAI:
                loi_29 = loi_29.replace(x, " ")
            so = [m.group(0) for m in SO.finditer(loi_29)]
            if len(so) > 3:
                add(n, f"hội thoại 29–30 có {len(so)} con số ({', '.join(so)}), tối đa 3")
    return loi


def ghi_chu(de, ds, cau=None):
    """Điểm cần người duyệt xem, không chặn: (1) phương án NHIỄU câu 5–14 ngoài bảng A/B/C; (2) lời thoại câu 7–10 không có từ khóa/đồ vật
    nào của bảng B gợi đáp án đúng."""
    out = []
    for n, q in sorted(de.items()):
        if not 5 <= n <= 14 or (cau and not cau[0] <= n <= cau[1]):
            continue
        dap, pa = q["dap"], q["pa"]
        trong = (lambda x: bo_dap(x) in ds["a_tat"]) if n <= 6 else (lambda x: hg(x) in ds["b"]) if n <= 10 else (lambda x: hg(x) in ds["c"])
        bang = "A" if n <= 6 else "B" if n <= 10 else "C"
        la = [x for i, x in pa.items() if i != dap and not trong(x)]
        if la:
            out.append((n, f"phương án nhiễu ngoài bảng {bang}: {' / '.join(la)} (đề thật cũng có nhiễu ngoài bảng; chỉ ghi chú, đáp án đúng vẫn phải thuộc bảng)"))
        if not 7 <= n <= 10 or not (dap and pa.get(dap)) or hg(pa[dap]) not in ds["b"]:
            continue
        tu = ds["b"][hg(pa[dap])]
        text = " ".join(x for _, x in q["luot"])
        if tu and not any(co_tu_khoa(x, text) for x in tu):
            out.append((n, f"lời thoại không có từ khóa/đồ vật nào trong bảng B gợi '{pa[dap]}' ({', '.join(tu[:6])}...); "
                           f"xem lời thoại có gợi rõ địa điểm không (đề thật gợi bằng đồ vật: 오렌지 → 시장)"))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--cau", default=None, help="khoảng câu, ví dụ 1-14")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--luon", action="store_true", help="kiểm cả đề trước PBT-T1-0088 (chỉ để thử)")
    a = ap.parse_args()
    if not (ap_dung(a.ma_de) or (a.luon and "-T1-" in a.ma_de)):
        print("[]" if a.json else f"{a.ma_de}: không áp dụng (khuôn Nghe T1 mới áp từ PBT-T1-{TU_SO:04d}).")
        return 0
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    p = os.path.join(root, a.ma_de, "de-nhap.md")
    cau = None
    if a.cau:
        b = [int(x) for x in a.cau.split("-")]
        cau = (b[0], b[-1])
    de, ds = doc_de(p), doc_danh_sach()
    loi, notes = kiem(de, ds, cau), ghi_chu(de, ds, cau)
    loi += kiem_loi_thoai(de, doc_bang_loi_thoai(), cau)
    sua = "Sửa theo khuôn đề thật ở design-guide/pbt/topik1-nghe.md và danh sách topik1-nghe-dap-an.md."
    if a.json:
        print(json.dumps([dict(ma_muc="D10", cau=n, muc="CHẶN", mo_ta=s, sua=sua) for n, s in loi]
                         + [dict(ma_muc="D10", cau=n, muc="GHI CHÚ", mo_ta=s, sua=sua) for n, s in notes], ensure_ascii=False))
    else:
        for n, s in loi:
            print(f"CHẶN câu {n}: {s}")
        for n, s in notes:
            print(f"GHI CHÚ câu {n}: {s}")
        print(f"{a.ma_de}: {len(loi)} lỗi khuôn Nghe T1 (D10), {len(notes)} ghi chú." if loi else f"{a.ma_de}: khuôn Nghe T1 đạt ({len(notes)} ghi chú).")
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())
