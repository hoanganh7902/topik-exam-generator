#!/usr/bin/env python3
"""Phần B, bước 2: dựng bảng khung từng câu của một đề PBT (tầng cố định + tầng ngẫu nhiên).

Cách chạy:
  python3 -I skill/scripts/b2_build_frame.py <1|2> [--out khung.tsv] [--seed N]

TẦNG CỐ ĐỊNH (nguồn: standard/pbt/PBT-standard.md mục 1, 3, 4, 5, đã chốt 2026-11-26; trần từ vựng:
design-guide/pbt/chung.md). Dữ liệu ghi cố định trong script, kiểm lại bằng tổng số câu, tổng điểm, số liên tục.
Khi PBT-standard.md đổi thì sửa dữ liệu ở đây rồi chạy lại.

TẦNG NGẪU NHIÊN (nguồn: design-guide/pbt/chung.md mục 2, 5, 6, 7; người dùng chốt 2026-11-27, sửa 2026-11-30):
- KHÔNG gán chủ đề hay bối cảnh cụ thể cho từng câu (đề thật mỗi câu ở nhóm độc lập một địa điểm/phạm trù/bối cảnh
  riêng; chủ đề cụ thể do bước 4 chọn khi soạn, từ kho ứng viên của b4_vocab_hint.py). Cột huong_dan_chu_de chỉ ghi
  QUY TẮC của nhóm ("mỗi câu một ... khác nhau" hoặc "cả nhóm một chủ đề").
- muc_kho: Nghe T1 và Nghe/Đọc T2 theo dải nhóm câu, không chia đều/xáo toàn bài.
  Đọc T1 giữ chia đều 1/3. Phần Viết không gán mức khó.
- dap_an_dung: ①②③④ xáo ngẫu nhiên đến khi phân bố đúng mức yêu cầu (TOPIK I: Nghe mỗi đáp án 7-8 lần, Đọc 10 lần;
  TOPIK II: mỗi phần 11-14 lần) và không quá 3 câu liên tiếp cùng đáp án.
Cùng --seed thì ra cùng kết quả. Mặc định seed ngẫu nhiên, được in ra để chạy lại.
--keep-from <khung cũ.tsv>: giữ nguyên muc_kho và dap_an_dung của khung cũ (theo so_cau), chỉ đổi các cột còn lại
(dùng khi bản nháp đã soạn theo mức khó và đáp án đó).
"""
import random
import re
import sys
from pathlib import Path

# ---- Dữ liệu cố định từ PBT-standard.md ----
# (từ, đến, dạng câu, chung): chung=True nghĩa là cả nhóm dùng chung một văn bản hoặc một đoạn nghe.

T1_NGHE = [
    (1, 4, "Nghe câu hỏi, chọn câu trả lời phù hợp (có <보기>)", False),
    (5, 6, "Nghe, chọn câu nói tiếp theo (có <보기>)", False),
    (7, 10, "Đây là đâu? Chọn đáp án phù hợp (có <보기>)", False),
    (11, 14, "Nói về điều gì? Chọn đáp án phù hợp (có <보기>)", False),
    (15, 16, "Nghe hội thoại, chọn tranh phù hợp", False),
    (17, 21, "Nghe, chọn nội dung giống hội thoại (có <보기>)", False),
    (22, 24, "Nghe, chọn ý chính của người nữ", False),
    (25, 26, "Nghe một đoạn rồi trả lời hai câu hỏi", True),
    (27, 28, "Nghe một đoạn rồi trả lời hai câu hỏi", True),
    (29, 30, "Nghe một đoạn rồi trả lời hai câu hỏi", True),
]
T1_DOC = [
    (31, 33, "Đọc, nói về điều gì", False),
    (34, 39, "Điền từ phù hợp vào chỗ trống ( ) (có <보기>)", False),
    (40, 42, "Đọc, chọn nội dung không đúng", False),
    (43, 45, "Chọn nội dung giống văn bản", False),
    (46, 48, "Đọc, chọn ý chính", False),
    (49, 50, "Đọc một văn bản rồi trả lời hai câu hỏi", True),
    (51, 52, "Đọc một văn bản rồi trả lời hai câu hỏi", True),
    (53, 54, "Đọc một văn bản rồi trả lời hai câu hỏi", True),
    (55, 56, "Đọc một văn bản rồi trả lời hai câu hỏi", True),
    (57, 58, "Sắp xếp các câu theo thứ tự đúng", False),
    (59, 60, "Đọc một văn bản rồi trả lời hai câu hỏi", True),
    (61, 62, "Đọc một văn bản rồi trả lời hai câu hỏi", True),
    (63, 64, "Đọc một văn bản rồi trả lời hai câu hỏi", True),
    (65, 66, "Đọc một văn bản rồi trả lời hai câu hỏi", True),
    (67, 68, "Đọc một văn bản rồi trả lời hai câu hỏi", True),
    (69, 70, "Đọc một văn bản rồi trả lời hai câu hỏi", True),
]
T1_NGHE_4DIEM = {1, 2, 5, 10, 13, 15, 16, 26, 28, 30}  # còn lại 3 điểm
T1_DOC_3DIEM = {37, 38, 40, 41, 42, 43, 45, 46, 47, 51, 54, 56, 57, 60, 64, 66, 67, 68, 69, 70}  # còn lại 2 điểm

T2_NGHE = [
    (1, 2, "Nghe, chọn tranh phù hợp", False),
    (3, 3, "Nghe bản tin, chọn đồ thị hoặc bảng phù hợp", False),
    (4, 8, "Nghe đối thoại, chọn câu nói tiếp theo", False),
    (9, 12, "Nghe đối thoại, chọn hành động người nữ sẽ làm tiếp", False),
    (13, 16, "Nghe, chọn nội dung giống", False),
    (17, 20, "Nghe, chọn ý chính của người nam", False),
] + [(a, a + 1, "Nghe rồi trả lời hai câu hỏi", True) for a in range(21, 37, 2)] + [
    (37, 38, "Chương trình giáo dưỡng (교양 프로그램)", True),
    (39, 40, "Đối thoại chuyên đề (대담)", True),
    (41, 42, "Bài giảng (강연)", True),
    (43, 44, "Phim tài liệu (다큐멘터리)", True),
    (45, 46, "Bài giảng (강연)", True),
    (47, 48, "Đối thoại chuyên đề (대담)", True),
    (49, 50, "Bài giảng (강연)", True),
]
T2_DOC = [
    (1, 2, "Điền từ phù hợp vào ( )", False),
    (3, 4, "Chọn từ có nghĩa gần với phần gạch chân", False),
    (5, 8, "Bài viết nói về điều gì", False),
    (9, 12, "Chọn nội dung giống văn bản hoặc biểu đồ", False),
    (13, 15, "Sắp xếp các câu theo thứ tự đúng", False),
    (16, 18, "Điền nội dung phù hợp nhất vào ( )", False),
    (19, 20, "Đọc rồi trả lời hai câu hỏi", True),
    (21, 22, "Đọc rồi trả lời hai câu hỏi", True),
    (23, 24, "Đọc rồi trả lời hai câu hỏi", True),
    (25, 27, "Chọn câu giải thích đúng nhất tiêu đề bài báo", False),
    (28, 31, "Điền nội dung phù hợp vào ( ) (đoạn dài)", False),
    (32, 34, "Chọn nội dung giống", False),
    (35, 38, "Chọn chủ đề phù hợp nhất của bài", False),
    (39, 41, "Chọn vị trí thích hợp để chèn câu <보기>", False),
    (42, 43, "Đọc đoạn dài rồi trả lời hai câu hỏi", True),
    (44, 45, "Đọc đoạn dài rồi trả lời hai câu hỏi", True),
    (46, 47, "Đọc đoạn dài rồi trả lời hai câu hỏi", True),
    (48, 50, "Đọc đoạn dài rồi trả lời ba câu hỏi", True),
]
T2_VIET = [  # (câu, dạng, điểm)
    (51, "Điền hai chỗ trống ㉠ ㉡ của văn bản thực dụng, mỗi chỗ một câu", 10),
    (52, "Điền hai chỗ trống ㉠ ㉡ của đoạn văn, mỗi chỗ một câu", 10),
    (53, "Viết bài 200–300 ký tự dựa trên thông tin, bảng, sơ đồ cho sẵn", 30),
    (54, "Trình bày suy nghĩ về chủ đề cho trước, 600–700 ký tự", 50),
]

HEADER = ["so_cau", "ky_nang", "nhom_dang", "dang_cau", "nhom_chung", "diem", "tran_tu_vung", "kieu_tra_loi",
          "muc_kho", "huong_dan_chu_de", "dap_an_dung", "do_dai_muc_tieu"]

ROOT = Path(__file__).resolve().parents[2]
# Hướng dẫn chủ đề riêng của từng nhóm (đã đo từ đề thật kỳ 41–60 và ghi ở design-guide); nhóm không có ở đây dùng
# câu mặc định theo nhom_chung. Không ghi chủ đề hay bối cảnh cụ thể.
HD_RIENG = {
    ("1", "Nghe", "7-10"): "mỗi câu một địa điểm khác nhau; không lặp địa điểm đáp án trong nhóm",
    ("1", "Nghe", "11-14"): "mỗi câu một phạm trù khác nhau",
    ("1", "Nghe", "15-16"): "hai câu hai tình huống khác nhau (mỗi câu cùng địa điểm tổng thể và nhân vật ở cả 4 tranh)",
    ("1", "Nghe", "17-21"): "năm câu năm bối cảnh khác nhau",
    ("1", "Đọc", "31-33"): "mỗi câu một phạm trù khác nhau",
    ("1", "Đọc", "46-48"): "ba câu ba chủ đề khác nhau",
}
HD_CHUNG = "cả nhóm một chủ đề (dùng chung một văn bản hoặc đoạn nghe)"
HD_DOC_LAP = "mỗi câu một chủ đề hoặc tình huống khác nhau trong nhóm"
BAC = ["dễ", "vừa", "khó"]
ANSWERS = ["①", "②", "③", "④"]
# Yêu cầu phân bố đáp án: (số lần tối thiểu, tối đa) của mỗi phương án
ANS_RANGE = {("1", "Nghe"): (7, 8), ("1", "Đọc"): (10, 10), ("2", "Nghe"): (11, 14), ("2", "Đọc"): (11, 14)}


def rows_for(level):
    rows = []
    if level == "1":
        tran = 2
        for sk, groups, p_hi in (("Nghe", T1_NGHE, T1_NGHE_4DIEM), ("Đọc", T1_DOC, T1_DOC_3DIEM)):
            for a, b, dang, chung in groups:
                for q in range(a, b + 1):
                    if sk == "Nghe":
                        diem = 4 if q in p_hi else 3
                    else:
                        diem = 3 if q in p_hi else 2
                    rows.append([q, sk, f"{a}-{b}", dang, f"{a}-{b}" if chung else "", diem, tran, "trắc nghiệm ①②③④"])
    else:
        tran = 6
        for sk, groups in (("Nghe", T2_NGHE), ("Viết", None), ("Đọc", T2_DOC)):
            if sk == "Viết":
                for q, dang, diem in T2_VIET:
                    kieu = "điền 2 chỗ trống (tự luận)" if q in (51, 52) else "viết đoạn (tự luận)"
                    rows.append([q, sk, str(q), dang, "", diem, tran, kieu])
                continue
            for a, b, dang, chung in groups:
                for q in range(a, b + 1):
                    rows.append([q, sk, f"{a}-{b}", dang, f"{a}-{b}" if chung else "", 2, tran, "trắc nghiệm ①②③④"])
    return rows


def check(level, rows):
    errs = []
    by = {}
    for r in rows:
        by.setdefault(r[1], []).append(r)
    expect = {"1": {"Nghe": (30, 100), "Đọc": (40, 100)},
              "2": {"Nghe": (50, 100), "Viết": (4, 100), "Đọc": (50, 100)}}[level]
    for sk, (n, pts) in expect.items():
        got = by.get(sk, [])
        if len(got) != n:
            errs.append(f"{sk}: {len(got)} câu, cần {n}")
        if sum(r[5] for r in got) != pts:
            errs.append(f"{sk}: tổng điểm {sum(r[5] for r in got)}, cần {pts}")
        nums = [r[0] for r in got]
        start = {"1": {"Nghe": 1, "Đọc": 31}, "2": {"Nghe": 1, "Viết": 51, "Đọc": 1}}[level][sk]
        if nums != list(range(start, start + n)):
            errs.append(f"{sk}: số câu không liên tục từ {start}")
    if level == "1":
        if sum(1 for r in by["Nghe"] if r[5] == 4) != 10:
            errs.append("Nghe: cần đúng 10 câu 4 điểm")
        if sum(1 for r in by["Đọc"] if r[5] == 3) != 20:
            errs.append("Đọc: cần đúng 20 câu 3 điểm")
    return errs


def balanced_choice(rng, items, n):
    """n phần tử chia đều giữa items; phần dư rút ngẫu nhiên; xáo ngẫu nhiên."""
    out = list(items) * (n // len(items))
    out += rng.sample(list(items), n % len(items))
    rng.shuffle(out)
    return out


def muc_nghe_t1(n):
    """Dải mục tiêu biên soạn, không phải thống kê độ khó của đề thật.
    Câu 1–4 cơ bản; 5–14 giữ các phản hồi/địa điểm/phạm trù quen thuộc.
    Từ câu 15, nhãn chỉ là biến thể tương đối TRONG cùng dạng câu.
    Khuôn và giới hạn của guide ưu tiên hơn nhãn; không ép quota toàn bài.
    """
    if n <= 4:
        return ["dễ"]
    if n <= 14:
        return ["dễ", "vừa"]
    return BAC


def muc_t2(sk, n):
    """Số câu thật 1–50; dải biên soạn, không phải độ khó đo từ thí sinh.
    Cả Nghe/Đọc: đầu bài cơ bản, giữa đa dạng, cuối tăng yêu cầu xử lý.
    Không tăng từ hiếm/ngữ pháp ngoài giới hạn để đạt nhãn khó.
    """
    if sk not in ("Nghe", "Đọc") or not 1 <= n <= 50:
        raise ValueError("muc_t2 cần Nghe/Đọc và số câu thật 1–50")
    if n <= 12:
        return ["dễ", "vừa"]
    if n <= 36:
        return BAC
    return ["vừa", "khó"]


def draw_muc_theo_nhom(rng, part, allowed_for, shared_target=False):
    out = []
    start = 0
    while start < len(part):
        allowed = allowed_for(part[start])
        end = start + 1
        while (end < len(part) and part[end][2] == part[start][2]
               and allowed_for(part[end]) == allowed):
            end += 1
        if shared_target and part[start][4]:
            # Một đoạn chung có một mức nền. Không ép cặp vừa/khó rồi lấy max,
            # khiến mọi đoạn cuối bài đều bị đẩy vào bậc dài nhất.
            out.extend([rng.choice(allowed)] * (end - start))
        else:
            out.extend(balanced_choice(rng, allowed, end - start))
        start = end
    return out


def draw_muc_nghe_t1(rng, part):
    return draw_muc_theo_nhom(rng, part, lambda r: muc_nghe_t1(r[0]))


def answers_ok(seq, lo, hi):
    if any(seq.count(a) < lo or seq.count(a) > hi for a in ANSWERS):
        return False
    return all(not (seq[i] == seq[i + 1] == seq[i + 2] == seq[i + 3]) for i in range(len(seq) - 3))


def draw_answers(rng, n, lo, hi):
    base = [a for a in ANSWERS for _ in range(lo)]
    extra_slots = n - len(base)
    for _ in range(100000):
        seq = list(base)
        # phần dư: mỗi đáp án nhận thêm tối đa (hi - lo)
        pool = [a for a in ANSWERS for _ in range(hi - lo)]
        rng.shuffle(pool)
        seq += pool[:extra_slots]
        rng.shuffle(seq)
        if answers_ok(seq, lo, hi):
            return seq
    raise RuntimeError("không xáo được phân bố đáp án hợp lệ")


def guide_for(level, sk, nd, chung):
    if sk == "Viết":
        return "chủ đề do bước 4 chọn khi soạn"
    if (level, sk, nd) in HD_RIENG:
        return HD_RIENG[(level, sk, nd)]
    if chung:
        return HD_CHUNG
    return HD_DOC_LAP


def load_chia(level):
    """{(kỹ năng, a, b): (ngắn_tối_đa, dài_tối_thiểu)} từ khoảng chia độ dài trong design-guide của loại đề.
    Nhóm không có khoảng chia (chênh quá nhỏ nên guide không dùng độ dài làm đòn bẩy) thì không có trong kết quả."""
    import re as _re
    names = ("topik1-nghe.md", "topik1-doc.md") if level == "1" else ("topik2-nghe.md", "topik2-doc.md")
    out = {}
    for f in names:
        p = ROOT / "design-guide" / "pbt" / f
        if not p.exists():
            continue
        sk = "Nghe" if f.endswith("nghe.md") else "Đọc"      # số câu Nghe và Đọc của TOPIK II trùng nhau
        t = p.read_text(encoding="utf-8")
        for m in _re.finditer(r"^### Câu (\d+)[–-](\d+):.*?(?=^### |^## |\Z)", t, _re.M | _re.S):
            c = _re.search(r"ngắn ≤ (\d+)[^;]*;\s*vừa [^;]*;\s*dài ≥ (\d+)", m.group(0))
            if c:
                out[(sk, int(m.group(1)), int(m.group(2)))] = (int(c.group(1)), int(c.group(2)))
        for r in _re.finditer(r"^\|\s*(\d+)[–-](\d+)\s*\|.*?ngắn ≤ (\d+) chữ;[^;]*;\s*dài ≥ (\d+)", t, _re.M):
            out[(sk, int(r.group(1)), int(r.group(2)))] = (int(r.group(3)), int(r.group(4)))
    return out


def do_dai_muc_tieu(chia, sk, so_cau, muc):
    """Mục tiêu độ dài nội dung (chữ Hàn) theo mức khó: dễ gắn khoảng ngắn, vừa gắn khoảng vừa, khó gắn khoảng dài.
    Chỉ là đòn bẩy độ dài của design-guide; trống nếu nhóm không dùng độ dài làm đòn bẩy."""
    for (k, a, b), (ngan, dai) in chia.items():
        if k == sk and a <= int(so_cau) <= b:
            if muc == "dễ":
                return f"ngắn (≤ {ngan} chữ Hàn)"
            if muc == "vừa":
                return f"vừa ({ngan}–{dai} chữ Hàn)"
            if muc == "khó":
                return f"dài (≥ {dai} chữ Hàn)"
    return ""


def muc_nhom(mucs, level):
    """Mức khó quyết định độ dài của MỘT văn bản dùng chung cho cả nhóm câu.
    TOPIK I (từ PBT-T1-0088, người dùng duyệt 2026-12-18): mức trung bình của nhóm, làm tròn xuống (dễ + khó -> vừa; vừa + khó -> vừa;
    dễ + vừa -> dễ). Lấy mức cao nhất làm đoạn văn T1 dài hơn đề thật 5–28%. TOPIK II: mức cao nhất (chưa đo)."""
    rk = {"dễ": 0, "vừa": 1, "khó": 2}
    if level == "1":
        return BAC[sum(rk[m] for m in mucs) // len(mucs)]
    return max(mucs, key=lambda m: rk[m])


def add_random_tier(level, rows, rng, keep=None):
    """Thêm 4 cột: muc_kho, huong_dan_chu_de, dap_an_dung, do_dai_muc_tieu.
    keep: dict so_cau -> (muc_kho, dap_an_dung) của khung cũ; có thì giữ nguyên hai cột này."""
    by = {}
    for r in rows:
        by.setdefault(r[1], []).append(r)
    muc, dap = {}, {}
    if keep is None:
        for sk, part in by.items():
            if sk == "Viết":
                continue
            if level == "2":
                levels = draw_muc_theo_nhom(rng, part, lambda r: muc_t2(r[1], r[0]), shared_target=True)
            elif sk == "Nghe":
                levels = draw_muc_nghe_t1(rng, part)
            else:
                levels = balanced_choice(rng, BAC, len(part))
            muc[sk] = iter(levels)
            lo, hi = ANS_RANGE[(level, sk)]
            dap[sk] = iter(draw_answers(rng, len(part), lo, hi))
    chia = load_chia(level)
    out = []
    for r in rows:
        sk = r[1]
        hd = guide_for(level, sk, r[2], r[4] != "")
        if sk == "Viết":
            out.append(r + ["", hd, "", ""])
        elif keep is not None:
            # Khung T2 lưu Đọc bằng số phẳng 55–104, còn rows_for dùng số thật.
            key = r[0] + 54 if level == "2" and sk == "Đọc" else r[0]
            m, answer = keep[key]
            out.append(r + [m, hd, answer, do_dai_muc_tieu(chia, sk, r[0], m)])
        else:
            m = next(muc[sk])
            out.append(r + [m, hd, next(dap[sk]), do_dai_muc_tieu(chia, sk, r[0], m)])
    # Nhóm dùng chung một văn bản: độ dài là đòn bẩy của CẢ văn bản, nên mục tiêu độ dài của mọi câu trong
    # nhóm lấy theo một mức chung của nhóm (muc_nhom; tránh yêu cầu một đoạn vừa "dài" vừa "ngắn").
    rk = {"dễ": 0, "vừa": 1, "khó": 2}
    grp = {}
    for i, r in enumerate(out):
        if r[4] != "" and r[8] in rk:
            grp.setdefault((r[1], r[4]), []).append(i)    # Nghe và Đọc T2 cùng có nhóm "21-22": khóa theo kỹ năng
    for g, idx in grp.items():
        top = muc_nhom([out[i][8] for i in idx], level)
        for i in idx:
            out[i][11] = do_dai_muc_tieu(chia, out[idx[0]][1], out[idx[0]][0], top)
    return out


def check_random(level, rows, keep_existing=False):
    errs = []
    i_sk, i_dap, i_mk = 1, 10, 8
    for sk in ("Nghe", "Đọc"):
        part = [r for r in rows if r[i_sk] == sk]
        lo, hi = ANS_RANGE[(level, sk)]
        seq = [r[i_dap] for r in part]
        if not answers_ok(seq, lo, hi):
            errs.append(f"{sk}: phân bố đáp án không đạt {lo}-{hi} hoặc có hơn 3 câu liên tiếp cùng đáp án")
        cnt = [sum(1 for r in part if r[i_mk] == b) for b in BAC]
        if level == "2" or sk == "Nghe":
            if not keep_existing:
                for r in part:
                    allowed = muc_t2(sk, r[0]) if level == "2" else muc_nghe_t1(r[0])
                    if r[i_mk] not in allowed:
                        errs.append(f"{sk} câu {r[0]}: mức khó {r[i_mk]} ngoài dải mục tiêu của nhóm")
        elif max(cnt) - min(cnt) > 1:
            errs.append(f"{sk}: mức khó không chia đều ({cnt})")
    return errs


def read_keep(path):
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    head = lines[0].split("\t")
    i_q, i_m, i_d = head.index("so_cau"), head.index("muc_kho"), head.index("dap_an_dung")
    return {int(c[i_q]): (c[i_m], c[i_d]) for c in (ln.split("\t") for ln in lines[1:])}


def main(argv):
    args = [a for a in argv[1:]]
    out = None
    seed = None
    if "--out" in args:
        i = args.index("--out")
        out = args[i + 1]
        del args[i:i + 2]
    keep = None
    if "--keep-from" in args:
        i = args.index("--keep-from")
        keep = read_keep(args[i + 1])
        del args[i:i + 2]
    if "--seed" in args:
        i = args.index("--seed")
        seed = int(args[i + 1])
        del args[i:i + 2]
    if len(args) != 1 or args[0] not in ("1", "2"):
        print(__doc__)
        return 2
    level = args[0]
    rows = rows_for(level)
    errs = check(level, rows)
    if errs:
        print("KHÔNG ĐẠT, dữ liệu khung không khớp PBT-standard:")
        for e in errs:
            print("  -", e)
        return 1
    if seed is None:
        seed = random.SystemRandom().randrange(1, 10**9)
    rows = add_random_tier(level, rows, random.Random(seed), keep)
    errs = check_random(level, rows, keep_existing=keep is not None)
    if errs:
        print("KHÔNG ĐẠT, tầng ngẫu nhiên không thỏa quy tắc (seed %d):" % seed)
        for e in errs:
            print("  -", e)
        return 1
    print(f"Seed: {seed} (chạy lại với --seed {seed} để ra đúng kết quả này)")
    if out:
        with open(out, "w", encoding="utf-8") as f:
            if level == "2":
                # TOPIK II: Nghe và Đọc cùng đánh số 1-50, nên khung dùng số câu PHẲNG ở cột so_cau (Nghe 1-50, Viết 51-54, Đọc 55-104)
                # để các script kiểm và evals (khóa theo số câu) không bị trùng; số câu thật trên đề ở cột so_cau_de.
                f.write("\t".join(HEADER + ["so_cau_de"]) + "\n")
                for r in rows:
                    thuc = int(r[0])
                    flat = thuc + 54 if r[1] == "Đọc" else thuc
                    f.write("\t".join(str(x) for x in [flat] + list(r[1:]) + [thuc]) + "\n")
            else:
                f.write("\t".join(HEADER) + "\n")
                for r in rows:
                    f.write("\t".join(str(x) for x in r) + "\n")
    by = {}
    for r in rows:
        by.setdefault(r[1], []).append(r)
    print(f"ĐẠT: khung PBT TOPIK {'I' * int(level)}, {len(rows)} câu.")
    for sk, got in by.items():
        groups = len({r[2] for r in got})
        print(f"  {sk}: {len(got)} câu, {groups} nhóm dạng, tổng {sum(r[5] for r in got)} điểm, trần từ vựng cấp {got[0][6]}")
    if out:
        print(f"Đã ghi: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
