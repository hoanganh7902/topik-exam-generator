#!/usr/bin/env python3
"""Evals vòng 1, tầng 1: các kiểm còn lại ở mục L của skill/evals/evals-vong1.md (TOPIK I).

  python3 skill/scripts/b5_check_extra.py <mã đề> [--json] [--so-de <thư mục exams/pbt>]
  (KHÔNG dùng -I nếu muốn kiểm từ ngoài kho B3: cần kiwipiepy ở gói người dùng; thiếu thì B3 tự bỏ qua)

Chỉ ĐỌC de-nhap.md và khung.tsv, không ghi file. Mặc định in báo cáo ra màn hình; --json in danh sách lỗi dạng JSON
(do b5_run_evals.py gọi). Mã thoát 1 nếu có CHẶN, ngược lại 0.

Kiểm theo mã mục (mức nêu ở evals-vong1.md; mục có nguy cơ báo nhầm được hạ xuống CẢNH BÁO):
  A8  ngày–thứ nhất quán trong một câu (cùng năm), tháng/ngày/giờ/phút hợp lệ, tổng tiền khớp; H8 áp cho lớp chữ của hình
  A11 câu lệnh nhóm đúng nguyên văn design-guide
  B3  từ ngoài kho (kèm cấp KRDICT)                      B4 từ khóa mang đáp án lặp quá 2 câu
  B8  số Hán Hàn / thuần Hàn dùng đúng với đơn vị đếm     G3 chữ số trong lời đọc; cách đọc số
  C6  phủ đủ mục tiêu đánh giá (đủ câu như bảng 평가틀)
  D1  tổng điểm Nghe 100, Đọc 100, cả đề 200             D4 ma trận điểm ngưỡng (ước lượng)
  D6  đáp án đúng không lộ qua độ dài / từ tuyệt đối      D8 cân bằng loại chỗ trống (mỗi loại tối đa 40%)
  F1  chủ đề cấm   F2 tên/thương hiệu/địa danh thật   F3 thông tin cá nhân   F5 cân bằng nam/nữ trong lời đọc
  G5  số lượt thoại đúng design-guide                      G6 ước lượng thời lượng audio
  I4  ký tự lạ, khoảng trắng lỗi, chú thích soạn lọt vào đề
  J2  trùng đề thật (standard/pbt/_work/topik1_items.jsonl)   J3 trùng giáo trình (textbooks/extracted)
Kiểm cấp đề (D1, D4, D6, D8, F5, G6, C6) chỉ chạy khi khung đủ 70 câu (đề TOPIK I hoàn chỉnh).
Giới hạn: H5 (lớp chữ khớp từng ký tự với phương án) và H6 (đồ thị loại E) cần hiểu nghĩa nên do tầng 2 kiểm.
"""
import argparse, csv, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import b5_check_structure as S  # noqa: E402
import t2num as T  # noqa: E402

LOAI = "T1"        # đặt lại trong main(): "T1" hoặc "T2" (TOPIK II chạy từng PHẦN, xem main_t2)
PART = None        # phần đang kiểm khi LOAI == "T2": "nghe" | "doc" | "viet"

BD = "<!-- BẮT ĐẦU TỰ SINH -->"
HG = re.compile(r"[가-힣]")
CIRC = "①②③④"
SKIP_PREFIX = ("Nhiễu", "Ghi chú", "Đáp án đúng", "Chiến lược", "Phần AI vẽ", "Cấu trúc", "Vùng để", "Trạng thái", "Khối ")

# ---- hằng số có thể chỉnh (ước lượng, hiệu chỉnh khi có audio thật ở vòng 2)
SYL_PER_SEC_BASE = 3.3      # âm tiết/giây của giọng edge-tts ở tốc độ gốc (đo 2026-12-02 trên audio thật PBT-T1-0001: ước 35,4 phút so với 42,6 phút thật)
PAUSE_PER_LINE = 0.5        # giây nghỉ tự nhiên cuối mỗi dòng đọc
GIO_TOI_THIEU, GIO_TOI_DA = 34.0, 46.0      # phút: ngoài khoảng này thì CẢNH BÁO (đề thật 41,8; thời gian làm bài 40)
P_NGUONG = {  # xác suất làm đúng giả định của thí sinh ngưỡng (evals-vong1.md D.1)
    1: {"dễ": 0.85, "vừa": 0.45, "khó": 0.15},
    2: {"dễ": 0.95, "vừa": 0.80, "khó": 0.50},
}
NGUONG_DIEM = {1: 80, 2: 140}
# TOPIK II (evals-topik2.md mục 2b, chốt 2026-12-03): ngưỡng tổng 300, xác suất của thí sinh ngưỡng theo dễ/vừa/khó
P_NGUONG_T2 = {
    3: {"dễ": 0.75, "vừa": 0.40, "khó": 0.10},
    4: {"dễ": 0.85, "vừa": 0.50, "khó": 0.15},
    5: {"dễ": 0.90, "vừa": 0.70, "khó": 0.30},
    6: {"dễ": 0.95, "vừa": 0.85, "khó": 0.50},
}
NGUONG_DIEM_T2 = {3: 120, 4: 150, 5: 190, 6: 230}
GIO_T2_THIEU, GIO_T2_DA = 50.0, 64.0   # phút (đề thật 62,0; thời gian làm bài 60); hiệu chỉnh khi có audio thật
DO_LECH_NGUONG = 15         # độ lệch mặc định của evals-vong1.md D.1: vượt thì ghi GHI CHÚ
DO_LECH_CANH_BAO = 30       # CẢNH BÁO chỉ khi lệch vượt mức này (khung chia đều dễ/vừa/khó vốn cho ngưỡng cấp 1 cao hơn ~18 điểm)
TY_LE_DAI_NHAT = 0.45       # D6: trên mức này số câu đáp án đúng luôn dài nhất (hoặc ngắn nhất) thì CẢNH BÁO
TY_LE_LOAI_TRONG = 0.40     # D8

CHU_DE_CAM_CHAN = ["정치", "선거", "대통령", "종교", "하나님", "도박", "카지노", "폭력", "전쟁", "살인", "자살", "마약", "담배"]
CHU_DE_CAM_CANH_BAO = ["술", "맥주", "소주", "와인", "교회", "성당", "수술", "암", "피", "총"]
THUONG_HIEU = ["삼성", "현대", "롯데", "스타벅스", "맥도날드", "이마트", "카카오", "네이버", "구글", "유튜브", "인스타", "페이스북",
               "애플", "나이키", "아디다스", "코카콜라", "펩시", "다이소", "쿠팡", "배달의민족", "올림픽", "월드컵"]
DIA_DANH = ["한국", "서울", "부산", "제주", "인천", "대구", "대전", "광주", "미국", "중국", "일본", "베트남", "영국", "프랑스", "독일",
            "한강", "남산", "경복궁", "명동", "강남", "홍대", "동대문", "인사동"]
LOAI_TRU_DIA_DANH = r"(?!어|말|어능력|음식|요리|사람|인|돈)"   # 한국어, 한국 음식... không tính là địa danh cụ thể gây nhầm
STOP_B4 = {"여자", "남자", "오전", "오후", "우리", "사람", "오늘", "내일", "어제", "시", "분", "일", "월"}
TUYET_DOI = ["항상", "모두", "절대", "전혀", "반드시", "언제나", "아무도", "누구나", "무조건"]


# ---------------------------------------------------------------- tiện ích
def hlen(s):
    return len(HG.findall(s))


def hangul(s):
    return re.sub(r"[^가-힣0-9]", "", s)


def bigrams(s):
    s = hangul(s)
    return {s[i:i + 2] for i in range(len(s) - 1)} if len(s) > 1 else ({s} if s else set())


def jac(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0


def sec(n):
    return int(n)


class Issues:
    def __init__(self):
        self.items = []

    def add(self, ma, cau, muc, mo_ta, sua):
        self.items.append(dict(ma_muc=ma, cau=cau, muc=muc, mo_ta=mo_ta, sua=sua))


def scan_lines(text):
    """Trả danh sách (cau, loai, dong): loai in stem|opt|voice|layer|head. cau của phần dùng chung nhóm = câu đầu nhóm."""
    out = []
    cur_group_a, cur = None, None
    in_fence, fence = False, None
    for raw in text.split("\n"):
        line = raw.rstrip()
        m = S.NHOM.match(line)
        if m:
            cur_group_a, cur = int(m.group(1)), int(m.group(1))
            in_fence = False
            continue
        m = S.CAU.match(line)
        if m:
            cur = int(m.group(1))
            continue
        if line.strip().startswith("```"):
            in_fence = not in_fence
            fence = None
            continue
        if cur is None:
            continue
        if in_fence:
            if fence is None:
                fence = "voice" if line.startswith("[VOICE") else ("hinh" if line.startswith("[HÌNH") else "stem")
                if fence in ("voice", "hinh"):
                    continue
            if fence == "voice":
                out.append((cur, "voice", line))
            elif fence == "hinh":
                lm = re.match(r'\s*\[\d+\]\s*"(.*?)"', line)
                if lm:
                    out.append((cur, "layer", lm.group(1)))
            else:
                out.append((cur, "stem", line))
            continue
        if not line.strip() or line.startswith(SKIP_PREFIX) or line.startswith("---") or line.startswith("<!--") or line.startswith("#"):
            continue
        if line.startswith("**Câu lệnh"):
            out.append((cur, "head", line))
            continue
        if "①" in line and "②" in line:
            out.append((cur, "opt", line))
        else:
            out.append((cur, "stem", line))
    return out


def load_khung(d):
    with open(os.path.join(d, "khung.tsv"), encoding="utf-8") as fh:
        return {int(r["so_cau"]): r for r in csv.DictReader(fh, delimiter="\t")}


# ---------------------------------------------------------------- A8, B8, G3, F, I4: quét từng dòng
MON_DAYS = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
WD = {"월": 0, "화": 1, "수": 2, "목": 3, "금": 4, "토": 5, "일": 6}
DATE = re.compile(r"(\d{1,2})\s*월\s*(\d{1,2})\s*일\s*\(?\s*([월화수목금토일])?\s*\)?")
TIME = re.compile(r"(\d{1,2})\s*시\s*(?:(\d{1,2})\s*분)?")
MONEY = re.compile(r"(\d{1,3}(?:,\d{3})+|\d+)\s*원")
SINO = r"[일이삼사오육칠팔구십백천만]"
NAT_ONES = r"(?:한|두|세|네|다섯|여섯|일곱|여덟|아홉|하나|둘|셋|넷)"
NAT = rf"(?:(?:열|스물|스무|서른|마흔|쉰|예순|일흔|여든|아흔){NAT_ONES}?|{NAT_ONES})"
SINO_ON_NATIVE = re.compile(rf"(?<![가-힣])({SINO}+)\s?(시간|시|살|개|명|권|잔|마리|병)")
NATIVE_ON_SINO = re.compile(rf"(?<![가-힣])({NAT})\s?(월|원|층|년|호|학년)(?=$|[^가-힣]|[은는이가을를에의도와과로만])")


def check_lines(lines, I):
    by_cau = {}
    for cau, kind, line in lines:
        by_cau.setdefault(cau, []).append((kind, line))
    for cau, rows in sorted(by_cau.items()):
        body = "\n".join(l for k, l in rows if k in ("stem", "opt", "layer", "voice", "head"))
        # --- A8: ngày–thứ
        dates = []
        for m in DATE.finditer(body):
            mo, da, wd = int(m.group(1)), int(m.group(2)), m.group(3)
            if not (1 <= mo <= 12) or not (1 <= da <= MON_DAYS[mo - 1]):
                I.add("A8", cau, "CHẶN", f"ngày không hợp lệ: '{m.group(0).strip()}'", "Sửa tháng/ngày cho hợp lệ.")
                continue
            if wd:
                doy = sum(MON_DAYS[:mo - 1]) + da
                dates.append((doy, WD[wd], m.group(0).strip()))
        for i in range(len(dates)):
            for j in range(i + 1, len(dates)):
                if (dates[i][0] - dates[j][0] - (dates[i][1] - dates[j][1])) % 7:
                    I.add("A8", cau, "CHẶN", f"ngày và thứ không nhất quán (cùng năm): '{dates[i][2]}' và '{dates[j][2]}'",
                          "Sửa thứ hoặc ngày cho cùng một lịch.")
        for m in TIME.finditer(body):
            h = int(m.group(1)); mi = int(m.group(2)) if m.group(2) else 0
            if h > 24 or mi > 59:
                I.add("A8", cau, "CHẶN", f"giờ/phút không hợp lệ: '{m.group(0).strip()}'", "Sửa giờ phút cho hợp lệ.")
        # tổng tiền trong lớp chữ: dòng có 합계/총 phải bằng tổng các khoản còn lại
        layer = [l for k, l in rows if k == "layer"]
        tot = [l for l in layer if re.search(r"합계|총", l) and MONEY.search(l)]
        if len(tot) == 1:
            others = [int(MONEY.search(l).group(1).replace(",", "")) for l in layer if l not in tot and MONEY.search(l)]
            want = int(MONEY.search(tot[0]).group(1).replace(",", ""))
            if len(others) >= 2 and sum(others) != want:
                I.add("A8", cau, "CẢNH BÁO", f"tổng tiền lớp chữ {want:,}원 khác tổng các khoản {sum(others):,}원", "Sửa số tiền cho khớp phép cộng.")
        # --- B8 / G3: số Hán Hàn vs thuần Hàn với đơn vị đếm
        for kind, line in rows:
            if kind not in ("stem", "opt", "voice", "layer"):
                continue
            ma = "G3" if kind == "voice" else "B8"
            for m in SINO_ON_NATIVE.finditer(line):
                num, cnt = m.group(1), m.group(2)
                if len(num) == 1:      # một chữ (이, 일, 오, 사, 구...) quá dễ trùng từ khác: không kiểm
                    continue
                I.add(ma, cau, "CẢNH BÁO", f"số Hán Hàn '{num}' đi với đơn vị thuần Hàn '{cnt}' trong '{m.group(0)}'",
                      "Đơn vị 시, 시간, 살, 개, 명, 권, 잔, 마리, 병 đi với số thuần Hàn (한, 두, 세...).")
            for m in NATIVE_ON_SINO.finditer(line):
                I.add(ma, cau, "CẢNH BÁO", f"số thuần Hàn '{m.group(1)}' đi với đơn vị Hán Hàn '{m.group(2)}' trong '{m.group(0)}'",
                      "Đơn vị 월, 원, 층, 년, 호, 학년 đi với số Hán Hàn (일, 이, 삼...).")
            if kind == "voice" and re.search(r"\d", line):
                I.add("G3", cau, "CẢNH BÁO", f"có chữ số trong lời đọc: '{line.strip()[:40]}'", "Viết số thành chữ Hàn đúng cách đọc (삼만 오천 원, 세 시 삼십 분).")
        # --- F1, F2, F3, I4 trên mọi dòng đề
        for kind, line in rows:
            if kind not in ("stem", "opt", "layer", "voice", "head"):
                continue
            for w in CHU_DE_CAM_CHAN:
                if re.search(r"(?<![가-힣])" + w, line):
                    I.add("F1", cau, "CHẶN", f"từ thuộc chủ đề cấm '{w}' trong: {line.strip()[:50]}", "Đổi sang chủ đề không thuộc danh mục cấm (chung.md mục 8).")
            for w in CHU_DE_CAM_CANH_BAO:
                if re.search(r"(?<![가-힣])" + w + r"(?![가-힣])", line):
                    I.add("F1", cau, "CẢNH BÁO", f"từ có thể thuộc chủ đề nhạy cảm '{w}' trong: {line.strip()[:50]}", "Xem lại có thuộc danh mục cấm không; nếu có thì đổi.")
            for w in THUONG_HIEU:
                if w in line:
                    I.add("F2", cau, "CHẶN", f"thương hiệu/sự kiện thật '{w}' trong: {line.strip()[:50]}", "Thay bằng tên chung hoặc tên hư cấu.")
            for w in DIA_DANH:
                if re.search(r"(?<![가-힣])" + w + LOAI_TRU_DIA_DANH, line):   # không khớp chuỗi con (대전 trong 휴대전화)
                    I.add("F2", cau, "GHI CHÚ" if w == "한국" else "CẢNH BÁO", f"địa danh thật '{w}' trong: {line.strip()[:50]}", "Dùng tên chung (도시, 나라, 공원) nếu không cần thiết.")
            for m in re.finditer(r"\d{2,3}-\d{3,4}-\d{4}|\d{3,}-\d{2,}-\d{4,}|[\w.]+@[\w.]+", line):
                fake = re.search(r"1234|5678|0000|1111|9999", m.group(0))
                I.add("F3", cau, "GHI CHÚ" if fake else "CHẶN", f"mẫu thông tin cá nhân '{m.group(0)}'" + (" (trông hư cấu)" if fake else ""),
                      "Dùng dãy số rõ ràng hư cấu (010-1234-5678) hoặc bỏ.")
            line = re.sub(r"^\*\*[^*]*\*\*\s*", "", line)   # nhãn markdown **Câu lệnh:** không tính là lỗi
            if re.search("[\u200b-\u200f\ufeff\u00a0\ufffd]", line) or re.search(r"(?<=[가-힣]) {2,}(?=[가-힣])", line) \
                    or re.search(r"TODO|XXX|\?\?|\[\.\.\.\]|\*\*|<br>", line):
                I.add("I4", cau, "CẢNH BÁO", f"ký tự lạ, khoảng trắng lỗi hoặc chú thích soạn lọt vào đề: {line.strip()[:50]!r}", "Xóa ký tự thừa.")


# ---------------------------------------------------------------- B4, D6, D8
def tokens_dap_an(txt):
    out = set()
    for w in re.split(r"\s+", re.sub(r"[.,?!]", " ", txt)):
        w = re.sub(r"(은|는|이|가|을|를|에서|에게|에|의|도|와|과|으로|로)$", "", w) if len(w) >= 2 else w
        if len(w) >= 2 and hangul(w) == w and w not in STOP_B4 and not re.search(r"(다|요|까|니다)$", w):
            out.add(w)
    return out


def check_answers(cau, I, full):
    from collections import Counter, defaultdict
    kw = defaultdict(list)
    dai = ngan = n4 = 0
    for n, c in sorted(cau.items()):
        opts = c["options"]
        if len(opts) != 4 or not c["dap_an"]:
            continue
        for t in tokens_dap_an(c["dap_an_text"]):
            kw[t].append(n)
        L = {k: hlen(v) for k, v in opts.items()}
        right = L.get(c["dap_an"], 0)
        others = [v for k, v in L.items() if k != c["dap_an"]]
        if min(L.values()) != max(L.values()):
            n4 += 1
            dai += right > max(others)
            ngan += right < min(others)
        for w in TUYET_DOI:
            ow = [k for k, v in opts.items() if w in v]
            if ow:
                I.add("D6", n, "CẢNH BÁO", f"từ tuyệt đối '{w}' ở phương án {','.join(ow)}", "Bỏ từ tuyệt đối hoặc thêm vào cả các phương án khác để không lộ đáp án.")
    for w, ns in sorted(kw.items()):
        if len(ns) > 2:
            I.add("B4", None, "CẢNH BÁO", f"từ '{w}' là từ khóa đáp án đúng của {len(ns)} câu ({', '.join(map(str, ns))}); tối đa 2", "Đổi từ khóa ở các câu thừa.")
    if full and n4 >= 10:
        if dai / n4 > TY_LE_DAI_NHAT:
            I.add("D6", None, "CẢNH BÁO", f"đáp án đúng là phương án dài nhất ở {dai}/{n4} câu ({dai * 100 // n4}%)", "Cân lại độ dài các phương án.")
        if ngan / n4 > TY_LE_DAI_NHAT:
            I.add("D6", None, "CẢNH BÁO", f"đáp án đúng là phương án ngắn nhất ở {ngan}/{n4} câu ({ngan * 100 // n4}%)", "Cân lại độ dài các phương án.")
    return dai, ngan, n4


def check_loai_trong(text, I):
    cats = []
    for m in re.finditer(r"Loại chỗ trống:\s*([^.\n]*)", text):
        s = m.group(1)
        cat = next((k for k in ("liên từ", "vĩ tố", "trợ từ", "trạng từ", "vị ngữ", "danh từ") if k in s), "khác")
        cats.append(cat)
    if len(cats) >= 5:
        from collections import Counter
        for k, v in Counter(cats).items():
            if v / len(cats) > TY_LE_LOAI_TRONG:
                I.add("D8", None, "CẢNH BÁO", f"loại chỗ trống '{k}' chiếm {v}/{len(cats)} câu ({v * 100 // len(cats)}%), tối đa 40%", "Đổi loại chỗ trống ở một số câu.")


# ---------------------------------------------------------------- cấp đề: D1, D4, C6
def check_diem(khung, I):
    tot = {}
    for r in khung.values():
        tot[r["ky_nang"]] = tot.get(r["ky_nang"], 0) + int(r["diem"])
    for k in ("Nghe", "Đọc"):
        if tot.get(k) != 100:
            I.add("D1", None, "CHẶN", f"tổng điểm {k} = {tot.get(k)} (cần 100)", "Sửa điểm trong khung hoặc dựng lại khung.")
    s = sum(tot.values())
    if s != 200:
        I.add("D1", None, "CHẶN", f"tổng điểm cả đề = {s} (cần 200)", "Sửa điểm trong khung hoặc dựng lại khung.")
    E = {}
    for lv, p in P_NGUONG.items():
        E[lv] = sum(int(r["diem"]) * p.get(r["muc_kho"], 0.5) for r in khung.values())
        lech = abs(E[lv] - NGUONG_DIEM[lv])
        if lech > DO_LECH_NGUONG:
            I.add("D4", None, "CẢNH BÁO" if lech > DO_LECH_CANH_BAO else "GHI CHÚ", f"điểm kỳ vọng của thí sinh ngưỡng cấp {lv} = {E[lv]:.0f} (ngưỡng {NGUONG_DIEM[lv]} ± {DO_LECH_NGUONG}); "
                  "đây là ước lượng theo giả định (evals-vong1.md D.1, D9)", "Cân lại phân bố mức khó dễ/vừa/khó nếu lệch quá nhiều.")
    return E


def check_c6(cau, I):
    p = os.path.join(ROOT, "reference-docs", "item-design-docs-topik", "_text",
                     "khung-danh-gia_TOPIK-II.tsv" if LOAI == "T2" else "khung-danh-gia_TOPIK-I.tsv")
    if not os.path.exists(p):
        return
    with open(p, encoding="utf-8") as fh:
        rows = [int(r["cau"]) + (T.DOC_OFFSET if (LOAI == "T2" and PART == "doc") else 0)
                for r in csv.DictReader(fh, delimiter="\t") if LOAI != "T2" or r["phan"] == PART]
    thieu = [n for n in rows if n not in cau]
    if thieu:
        I.add("C6", None, "CHẶN", f"thiếu câu đo mục tiêu đánh giá 평가틀: {', '.join(map(str, thieu))}", "Soạn các câu còn thiếu.")


# ---------------------------------------------------------------- A11, G5
def guide_sections():
    out = {}
    off = T.DOC_OFFSET if (LOAI == "T2" and PART == "doc") else 0     # số phẳng của Đọc T2
    if LOAI == "T2":
        files = ("topik2-nghe.md",) if PART == "nghe" else ("topik2-doc.md",)
    else:
        files = ("topik1-nghe.md", "topik1-doc.md")
    for f in files:
        t = open(os.path.join(ROOT, "design-guide", "pbt", f), encoding="utf-8").read()
        for m in re.finditer(r"^### Câu (\d+)[–-](\d+):.*?(?=^### |^## |\Z)", t, re.M | re.S):
            seg = m.group(0)
            lenh = re.search(r"\*\*Câu lệnh chuẩn[^*]*\*\*\s*(.+)", seg)
            luot = re.search(r"(\d+)(?:[–-](\d+))?\s*lượt thoại", seg)
            out[(int(m.group(1)) + off, int(m.group(2)) + off)] = dict(
                lenh=lenh.group(1).strip() if lenh else None,
                luot=(int(luot.group(1)), int(luot.group(2) or luot.group(1))) if luot else None,
                trong="để trống" in seg)
    return out


def norm_lenh(s):
    s = re.sub(r"</?u>", "", s)
    s = re.sub(r"\*\*Câu lệnh:\*\*", "", s)
    return re.sub(r"\s+", " ", s).strip()


def lenh_hop_le(guide_line):
    """Tập các dạng câu lệnh được chấp nhận cho một nhóm: cả dòng, từng phần tách bởi ' / ' (bỏ số câu), từng câu đơn
    và mọi ghép liên tiếp của các câu đơn (vd '다음은 무엇에 대해 말하고 있습니까? <보기>와 같이 ...')."""
    g = norm_lenh(guide_line)
    ok = {g}
    for part in g.split(" / "):
        ok.add(re.sub(r"^[\s(]*\d+\.\s*", "", part).strip(" ()"))
    if " / " in g:   # nhóm hai câu hỏi: lời dẫn chung của nhóm (design-guide có thể không ghi riêng) cũng hợp lệ
        ok.update({"다음을 읽고 물음에 답하십시오.", "다음을 듣고 물음에 답하십시오."})
    # "X 또는 Y": design-guide ghi hai cách hỏi nối bằng 또는, đề thật chỉ in một; chấp nhận từng cách (và mọi tổ hợp của dòng nhóm)
    if " 또는 " in g and "(" in g:
        import itertools
        pre, _, inner = g.partition("(")
        opts = []
        for x in [y.strip(" /)") for y in inner.split(" / ")]:
            num = re.match(r"^\d+\.\s*", x)
            body = x[num.end():] if num else x
            vs = [v.strip() for v in body.split(" 또는 ")]
            opts.append([(num.group(0) if num else "") + v for v in vs])
        for combo in itertools.product(*opts):
            ok.add(f"{pre}({' / '.join(combo)})".strip())
            ok.update(re.sub(r"^[\s(]*\d+\.\s*", "", c).strip(" ()") for c in combo)
    sents = [x.strip(" /") for x in re.findall(r"[^.?]*?(?:십시오|습니까)[.?]", re.sub(r"\d+\.\s*", "", g))]
    for i in range(len(sents)):
        for j in range(i, len(sents)):
            ok.add(" ".join(sents[i:j + 1]))
    return ok


def check_guide(text, lines, I):
    G = guide_sections()
    for m in S.NHOM.finditer(text):
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        g = G.get((a, b))
        if not g or not g["lenh"]:
            continue
        ok = lenh_hop_le(g["lenh"])
        for cau, kind, line in lines:
            if kind == "head" and a <= cau <= b and norm_lenh(line) not in ok and not any(
                    "~" in o and re.fullmatch(re.escape(o).replace(re.escape("~로/으로"), r"[^./?]+(?:으로|로)"), norm_lenh(line)) for o in ok):
                I.add("A11", cau, "CHẶN", f"câu lệnh nhóm {a}–{b} khác design-guide: '{norm_lenh(line)}' ≠ '{norm_lenh(g['lenh'])}'",
                      "Chép nguyên văn câu lệnh chuẩn từ design-guide.")
    # G5: số lượt thoại (lượt trả lời để trống nằm ở phương án nên không có trong lời đọc)
    voice = {}
    for cau, kind, line in lines:
        if kind == "voice" and re.match(r"\s*(남자|여자)\s*:", line):
            voice[cau] = voice.get(cau, 0) + 1
    for (a, b), g in G.items():
        if not g["luot"] or (LOAI == "T1" and a > 30) or (LOAI == "T2" and PART != "nghe"):
            continue
        lo, hi = g["luot"]
        cho_phep = set(range(lo, hi + 1)) | (set(range(lo - 1, hi)) if g["trong"] else set())
        for n in range(a, b + 1):
            if n in voice and voice[n] not in cho_phep:
                I.add("G5", n, "CẢNH BÁO", f"câu {n} có {voice[n]} lượt thoại, design-guide nhóm {a}–{b} quy định {lo if lo == hi else f'{lo}–{hi}'}", "Chỉnh số lượt thoại cho đúng nhóm.")
    return voice


# ---------------------------------------------------------------- F5, G6
def check_f5(lines, I):
    nam = sum(1 for c, k, l in lines if k == "voice" and re.match(r"\s*남자\s*:", l))
    nu = sum(1 for c, k, l in lines if k == "voice" and re.match(r"\s*여자\s*:", l))
    t = nam + nu
    if t >= 20 and min(nam, nu) / t < 0.35:
        I.add("F5", None, "CẢNH BÁO", f"lời đọc nam {nam} lượt, nữ {nu} lượt: lệch quá 35/65", "Cân vai nam và nữ trong hội thoại.")
    return nam, nu


def check_g6(text, I):
    if BD not in text:
        return None
    tail = text[text.index(BD):]
    total = 0.0
    for blk in re.finditer(r"```\n(\[TỆP[^\n]*\])\n(.*?)\n```", tail, re.S):
        rate = re.search(r"rate\s*([+-]?\d+)%", blk.group(1))
        sp = SYL_PER_SEC_BASE * (1 + (int(rate.group(1)) / 100.0 if rate else 0))
        for l in blk.group(2).splitlines():
            m = re.match(r"\(nghỉ(?: chọn đáp án| giữa lượt)?\s*([\d,\.]+)\s*s\)", l)
            if m:
                total += float(m.group(1).replace(",", "."))
                continue
            m = re.match(r"\((?:nhạc|chuông)[^\d)]*([\d,\.]+)\s*s\)", l)
            if m:
                total += float(m.group(1).replace(",", "."))
                continue
            m = re.match(r"\((?:dẫn|nam|nữ)\)\s*(.*)", l)
            if m:
                total += hlen(m.group(1)) / sp * (0.80 if LOAI == "T2" else 1.0)   # T2 ở rate 0%: hiệu chỉnh trên audio thật 51,3 phút + PAUSE_PER_LINE
    phut = total / 60.0
    lo_g, hi_g, tg = (GIO_T2_THIEU, GIO_T2_DA, 60) if LOAI == "T2" else (GIO_TOI_THIEU, GIO_TOI_DA, 40)
    # TOPIK I: từ 2026-12-04 voice tốc độ bình thường, người dùng chốt lấy thời lượng tự nhiên, không còn chuẩn 40–42,5 (chỉ tính, không cảnh báo)
    if LOAI == "T2" and not (lo_g <= phut <= hi_g):
        I.add("G6", None, "CẢNH BÁO", f"thời lượng audio ước lượng {phut:.1f} phút, ngoài khoảng {lo_g:.0f}–{hi_g:.0f} phút "
              f"(thời gian làm bài {tg} phút; ước lượng sai số vài phút, đo lại ở vòng 2)", "Chỉnh khoảng nghỉ hoặc số lần đọc; xem media-standard 1.3–1.6.")
    return phut


# ---------------------------------------------------------------- J2, J3, B3
def check_j2(cau, I):
    p = os.path.join(ROOT, "standard", "pbt", "_work", "topik2_items.jsonl" if LOAI == "T2" else "topik1_items.jsonl")
    if not os.path.exists(p):
        return
    real = []
    for l in open(p, encoding="utf-8"):
        o = json.loads(l)
        if LOAI == "T2" and o.get("part") != PART:
            continue
        txt = " ".join([o.get("passage", ""), o.get("stem", "")] + list(o.get("options", [])))
        real.append((o.get("ky", ""), o.get("q"), hangul(txt), bigrams(txt)))
    for n, c in sorted(cau.items()):
        mine_txt = " ".join([c["group_passage"], c["stem"]] + list(c["options"].values()))
        if hlen(mine_txt) < 20:
            continue
        bg = bigrams(mine_txt)
        best = max(((jac(bg, r[3]), r[0], r[1]) for r in real), default=(0, "", 0))
        if best[0] >= 0.85:
            I.add("J2", n, "CHẶN", f"gần như trùng đề thật {best[1]} câu {best[2]} (độ giống {best[0]:.2f})", "Viết lại tình huống và thông tin, không chỉ đổi cách diễn đạt.")
        elif best[0] >= 0.65:
            I.add("J2", n, "CẢNH BÁO", f"giống đề thật {best[1]} câu {best[2]} (độ giống {best[0]:.2f})", "Xem lại; nếu cùng ý thì viết lại.")


def check_j3(lines, I):
    files = sorted(glob.glob(os.path.join(ROOT, "textbooks", "extracted", "book*_main.txt")) +
                   glob.glob(os.path.join(ROOT, "textbooks", "extracted", "book*_wb.txt")))
    if not files:
        return
    big = "".join(hangul(open(f, encoding="utf-8", errors="ignore").read()).replace("\n", "") for f in files)
    seen = set()
    for cau, kind, line in lines:
        if kind not in ("stem", "voice"):
            continue
        h = hangul(re.sub(r"^\s*(남자|여자)\s*:", "", line))
        if len(h) >= 14 and h in big and (cau, h) not in seen:
            seen.add((cau, h))
            I.add("J3", cau, "CẢNH BÁO", f"câu chép nguyên văn từ giáo trình: '{line.strip()[:40]}'", "Diễn đạt lại bằng tình huống khác.")


def check_b3(cau, voice_txt, I):
    try:
        from kiwipiepy import Kiwi
        kiwi = Kiwi()
        kho = S.load_kho()
    except Exception:
        return
    ngoai = {}
    for n, c in cau.items():
        src = (voice_txt.get(n, "") if (PART == "nghe" if LOAI == "T2" else n <= 30) else "") + "\n" + c["group_passage"] + "\n" + c["stem"] + "\n" + "\n".join(c["options"].values())
        for t in kiwi.tokenize(re.sub(r"[㉠㉡㉢㉣_]", " ", src)):
            if t.tag in S.KEEP:
                lem = t.form + ("다" if t.tag in ("VV", "VA", "VX") else "")
                if lem not in kho:
                    ngoai.setdefault(lem, set()).add(n)
    if not ngoai:
        return
    kr = {}
    p = os.path.join(ROOT, "vocab", "krdict_han_viet.jsonl")
    if os.path.exists(p):
        for l in open(p, encoding="utf-8"):
            try:
                o = json.loads(l)
            except ValueError:
                continue
            w = o.get("tu_tieng_Han")
            if w in ngoai and w not in kr:
                kr[w] = o.get("trinh_do", "?")
    parts = [f"{w} (câu {','.join(map(str, sorted(ns)))}; KRDICT {kr.get(w, 'không có')})" for w, ns in sorted(ngoai.items())]
    I.add("B3", None, "GHI CHÚ", f"{len(ngoai)} từ ngoài kho giáo trình: " + "; ".join(parts[:60]) + (" ..." if len(parts) > 60 else ""),
          "Chỉ để biết: ghi vào báo cáo từ ngoài giáo trình.")


# ---------------------------------------------------------------- TOPIK II
def check_diem_t2(khung, I):
    """D1 và D4 cho TOPIK II (khung khóa theo t2num). Viết không có mức khó: giả định đạt cùng tỷ lệ với ngưỡng."""
    tot = {}
    for r in khung.values():
        tot[r["_part"]] = tot.get(r["_part"], 0) + int(r["diem"])
    for k, ten in (("nghe", "Nghe"), ("doc", "Đọc"), ("viet", "Viết")):
        if tot.get(k) != 100:
            I.add("D1", None, "CHẶN", f"tổng điểm {ten} = {tot.get(k)} (cần 100)", "Sửa điểm trong khung hoặc dựng lại khung.")
    if sum(tot.values()) != 300:
        I.add("D1", None, "CHẶN", f"tổng điểm cả đề = {sum(tot.values())} (cần 300)", "Sửa điểm trong khung hoặc dựng lại khung.")
    E = {}
    for lv, p in P_NGUONG_T2.items():
        ty = NGUONG_DIEM_T2[lv] / 300.0
        e = sum(int(r["diem"]) * p.get(r["muc_kho"], ty) for r in khung.values())   # Viết: muc_kho trống -> đúng tỷ lệ ngưỡng
        E[lv] = e
        lech = abs(e - NGUONG_DIEM_T2[lv])
        if lech > DO_LECH_NGUONG * 1.5:
            I.add("D4", None, "CẢNH BÁO" if lech > DO_LECH_CANH_BAO * 1.5 else "GHI CHÚ",
                  f"điểm kỳ vọng của thí sinh ngưỡng cấp {lv} = {e:.0f} (ngưỡng {NGUONG_DIEM_T2[lv]}); ước lượng theo giả định (evals-topik2.md 2b)",
                  "Ma trận giả định cũ chưa hiệu chuẩn theo nhóm câu; không cân lại quota 1/3 để khớp điểm kỳ vọng. Đối chiếu guide và dữ liệu thí sinh khi có.")
    return E


def main_t2(a, d, raw, text):
    global LOAI, PART
    LOAI = "T2"
    khung = T.load_khung(os.path.join(d, "khung.tsv"), "T2")
    I = Issues()
    seen_parts = {}
    for part, seg in T.split_parts(text):
        seen_parts[part] = seg
    full = len(khung) == 104
    for part, seg in seen_parts.items():
        PART = part
        n0 = len(I.items)
        cau = S._parse_section(seg)
        if part != "viet":
            lines = scan_lines(seg)
            voice_txt = S._voice_groups(seg)
            check_lines(lines, I)
            check_answers(cau, I, full)
            check_loai_trong(seg, I)
            check_guide(seg, lines, I)
            check_j2(cau, I)
            check_j3(lines, I)
            check_b3(cau, voice_txt, I)
        if full:
            check_c6(cau, I)
            if part == "nghe":
                lines = scan_lines(seg)
                check_f5(lines, I)
        for x in I.items[n0:]:
            x["mo_ta"] = f"[{ {'nghe': 'Nghe', 'doc': 'Đọc', 'viet': 'Viết'}[part] }] " + x["mo_ta"]
    info = {}
    if full:
        info["diem_ky_vong"] = check_diem_t2(khung, I)
        PART = "nghe"
        info["phut_audio"] = check_g6(raw, I)
    return I, info


# ---------------------------------------------------------------- chính
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    mm = re.match(r"PBT-(T[12])-\d+$", a.ma_de)
    if not mm:
        sys.exit("Mã đề phải dạng PBT-T1-0001 hoặc PBT-T2-0001")
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    raw = open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read()
    text = raw[:raw.index(BD)] if BD in raw else raw
    if mm.group(1) == "T2":
        I, info = main_t2(a, d, raw, text)
        return xuat(a, I, info)
    khung = load_khung(d)
    full = len(khung) == 70
    cau = S.parse_cau(text)
    lines = scan_lines(text)
    voice_txt = S.parse_voice_groups(text)
    I = Issues()
    check_lines(lines, I)
    dai, ngan, n4 = check_answers(cau, I, full)
    check_loai_trong(text, I)
    check_guide(text, lines, I)
    check_j2(cau, I)
    check_j3(lines, I)
    check_b3(cau, voice_txt, I)
    info = {}
    if full:
        info["diem_ky_vong"] = check_diem(khung, I)
        check_c6(cau, I)
        info["nam_nu"] = check_f5(lines, I)
        info["phut_audio"] = check_g6(raw, I)
    return xuat(a, I, info)


def xuat(a, I, info):
    if a.json:
        print(json.dumps(I.items, ensure_ascii=False))
    else:
        for x in I.items:
            print(f"[{x['muc']}] {x['ma_muc']} câu {x['cau'] if x['cau'] is not None else 'đề'}: {x['mo_ta']}")
        print(f"\nTổng: {sum(x['muc'] == 'CHẶN' for x in I.items)} CHẶN, {sum(x['muc'] == 'CẢNH BÁO' for x in I.items)} CẢNH BÁO, "
              f"{sum(x['muc'] == 'GHI CHÚ' for x in I.items)} ghi chú. Thông tin: {info}")
    sys.exit(1 if any(x["muc"] == "CHẶN" for x in I.items) else 0)


if __name__ == "__main__":
    main()
