#!/usr/bin/env python3
"""Áp một bản vá JSON vào de-nhap.md: thay ĐÚNG các khối câu/nhóm được nêu, giữ nguyên từng byte phần còn lại.

  python3 skill/scripts/b4_ap_dung_sua.py <mã đề> --va <va.json> [--cho-phep 7,8,9] [--thu] [--bo-qua-gen]
                                           [--cho-doi-tieu-de] [--so-de <thư mục exams/pbt>]

Dùng cho bước 4 (sửa theo phiếu sửa của evals): agent sửa lỗi chỉ ghi MỘT tệp va.json rồi chạy script này
thay vì sửa từng câu bằng Edit. Định dạng va.json:

  {"cau":  {"8": "### câu 8 (3점; khó; đáp án ①)\\n\\n```\\n[VOICE | câu 8]\\n...\\n```\\n\\n① ...\\n\\nNhiễu: ...\\nGiải thích: ...\\n"},
   "nhom": {"7-10": "## Nhóm 7–10\\n\\n**Câu lệnh:** ...\\n"}}

Khối câu = từ dòng '### câu N' tới trước dòng '### câu', '## Nhóm' hoặc '# PHẦN' kế tiếp (gồm cả khối VOICE/HÌNH,
phương án, Nhiễu, Giải thích). Khối nhóm = từ dòng '## Nhóm a–b' tới trước câu đầu tiên của nhóm.

Chặn bằng máy (lỗi thì KHÔNG ghi gì, hoặc trả lại bản cũ):
  - khóa không có trong đề, hoặc trùng; câu/nhóm ngoài danh sách được phép (mặc định: các câu có trong phiếu sửa
    của bao-cao-vong1.md; hoặc --cho-phep);
  - đổi dòng tiêu đề câu (điểm, mức khó, đáp án) trừ khi có --cho-doi-tieu-de;
  - khối chứa thêm tiêu đề khác, rào ``` lẻ, thiếu dòng 'Nhiễu:' hoặc 'Giải thích:' mà bản gốc có,
    đổi số khối [VOICE ...] / [HÌNH ...];
  - sau khi ghi: sinh lại phần tự sinh (b4_gen_scripts.py, bỏ bằng --bo-qua-gen) và kiểm cấu trúc khoảng câu đã vá
    (b5_check_structure.py); lỗi thì khôi phục bản cũ.
Bản cũ luôn được lưu ở exams/pbt/<mã>/vong1/luot/de-nhap.truoc-va.md. --thu chỉ kiểm, không ghi.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
BD = "<!-- BẮT ĐẦU TỰ SINH -->"
HEAD = re.compile(r"^(# PHẦN[^\n]*|## Nhóm[^\n]*|### câu\s+(\d+)[^\n]*)$", re.M)
NHOM = re.compile(r"^##\s+Nhóm\s+(\d+)(?:\s*[–-]\s*(\d+))?\s*$")
TIEU_KHAC = re.compile(r"^(# PHẦN|## Nhóm|### câu)", re.M)


class Loi(Exception):
    pass


def khoa_nhom(a, b=None):
    return f"{int(a)}-{int(b if b is not None else a)}"


def chuan_khoa_nhom(k):
    m = re.fullmatch(r"\s*(\d+)\s*(?:[–-]\s*(\d+))?\s*", str(k))
    if not m:
        raise Loi(f"khóa nhóm không hợp lệ: {k!r} (dạng 7-10)")
    return khoa_nhom(m.group(1), m.group(2))


def tach(text):
    """[(loại, khóa, văn bản)] mà ghép lại đúng bằng `text`. Loại: pre, phan, nhom, cau, tu-sinh."""
    cut = text.find(BD)
    body, tail = (text[:cut], text[cut:]) if cut >= 0 else (text, "")
    ms = list(HEAD.finditer(body))
    blocks = []
    if not ms:
        blocks.append(("pre", "", body))
    else:
        if ms[0].start() > 0:
            blocks.append(("pre", "", body[:ms[0].start()]))
        for i, m in enumerate(ms):
            end = ms[i + 1].start() if i + 1 < len(ms) else len(body)
            dong = m.group(0)
            if dong.startswith("### câu"):
                loai, khoa = "cau", str(int(m.group(2)))
            elif dong.startswith("## Nhóm"):
                nm = NHOM.match(dong.strip())
                loai, khoa = "nhom", (khoa_nhom(nm.group(1), nm.group(2)) if nm else dong.strip())
            else:
                loai, khoa = "phan", dong.strip()
            blocks.append((loai, khoa, body[m.start():end]))
    if tail:
        blocks.append(("tu-sinh", "", tail))
    if "".join(b[2] for b in blocks) != text:
        raise Loi("không tách khối được đúng (nội bộ)")
    return blocks


def _dem_khoi(van_ban, nhan):
    return len(re.findall(r"^\[" + nhan + r"\b", van_ban, re.M))


def kiem_khoi_cau(n, goc, moi, cho_doi_tieu_de=False):
    dong = moi.strip("\n").split("\n")
    if not re.match(rf"^### câu {n}\b", dong[0]):
        raise Loi(f"câu {n}: khối phải bắt đầu bằng dòng '### câu {n} (...)'")
    if not cho_doi_tieu_de and dong[0].rstrip() != goc.split("\n", 1)[0].rstrip():
        raise Loi(f"câu {n}: không được đổi dòng tiêu đề (điểm; mức khó; đáp án). Cũ: {goc.split(chr(10), 1)[0]!r}")
    if TIEU_KHAC.search("\n".join(dong[1:])):
        raise Loi(f"câu {n}: khối chứa thêm tiêu đề câu/nhóm/phần; mỗi khối chỉ một câu")
    if moi.count("```") % 2:
        raise Loi(f"câu {n}: rào ``` không cân")
    for nhan in ("Nhiễu:", "Giải thích:"):          # nhiều câu (chọn tranh, viết) vốn không có hai dòng này
        if nhan in goc and nhan not in moi:
            raise Loi(f"câu {n}: bản gốc có dòng '{nhan}', khối mới thiếu")
    for nhan in ("VOICE", "HÌNH"):
        if _dem_khoi(goc, nhan) != _dem_khoi(moi, nhan):
            raise Loi(f"câu {n}: đổi số khối [{nhan} | ...] ({_dem_khoi(goc, nhan)} → {_dem_khoi(moi, nhan)})")


def kiem_khoi_nhom(khoa, goc, moi):
    dong = moi.strip("\n").split("\n")
    nm = NHOM.match(dong[0].strip())
    if not nm or khoa_nhom(nm.group(1), nm.group(2)) != khoa:
        raise Loi(f"nhóm {khoa}: khối phải bắt đầu bằng dòng '## Nhóm {khoa.replace('-', '–')}'")
    if TIEU_KHAC.search("\n".join(dong[1:])):
        raise Loi(f"nhóm {khoa}: khối nhóm không được chứa tiêu đề câu hoặc nhóm khác")
    if moi.count("```") % 2:
        raise Loi(f"nhóm {khoa}: rào ``` không cân")
    if "**Câu lệnh:**" in goc and "**Câu lệnh:**" not in moi:
        raise Loi(f"nhóm {khoa}: thiếu dòng **Câu lệnh:**")


def _noi_duoi(goc, moi):
    """Giữ đúng khoảng trắng cuối của khối gốc để các khối khác không dịch chuyển."""
    duoi = goc[len(goc.rstrip()):] or "\n"
    return moi.strip("\n").rstrip() + duoi


def cau_trong_nhom(blocks):
    """{khóa nhóm: [số câu]} theo thứ tự trong đề."""
    ra, hien = {}, None
    for loai, khoa, _ in blocks:
        if loai == "nhom":
            hien = khoa
            ra[hien] = []
        elif loai == "cau" and hien is not None:
            ra[hien].append(int(khoa))
    return ra


VOICE_CHUNG = re.compile(r"^\[VOICE\s*\|\s*câu\s+(\d+)\s*[–-]\s*(\d+)\b", re.M)


def mo_rong_cho_phep(blocks, cho_phep):
    """Câu dùng chung một đoạn nghe có khối [VOICE | câu a-b] nằm ở câu đầu: câu nào trong phiếu sửa thì cả khoảng a-b
    được phép vá (để sửa đoạn nghe chung)."""
    ra = set(cho_phep or ())
    for loai, khoa, van in blocks:
        if loai != "cau":
            continue
        for m in VOICE_CHUNG.finditer(van):
            a, b = int(m.group(1)), int(m.group(2))
            if ra & set(range(a, b + 1)):
                ra |= set(range(a, b + 1))
    return ra


def ap_dung(text, va, cho_phep, cho_doi_tieu_de=False):
    """Trả về (văn bản mới, danh sách câu đã vá, danh sách nhóm đã vá)."""
    if not isinstance(va, dict) or not set(va) <= {"cau", "nhom"} or not va:
        raise Loi("va.json phải là đối tượng chỉ có khóa 'cau' và/hoặc 'nhom'")
    cau_va, nhom_va = va.get("cau") or {}, va.get("nhom") or {}
    if not isinstance(cau_va, dict) or not isinstance(nhom_va, dict):
        raise Loi("'cau' và 'nhom' phải là đối tượng {khóa: khối}")
    if not cau_va and not nhom_va:
        raise Loi("va.json không có khối nào để vá")
    if cho_phep is None:
        raise Loi("không có danh sách câu được phép: cần phiếu sửa trong bao-cao-vong1.md hoặc --cho-phep")
    blocks = tach(text)
    cho_phep = mo_rong_cho_phep(blocks, cho_phep)
    dem = {}
    for loai, khoa, _ in blocks:
        if loai in ("cau", "nhom"):
            dem[(loai, khoa)] = dem.get((loai, khoa), 0) + 1
    trong_nhom = cau_trong_nhom(blocks)
    thay = {}
    da_cau, da_nhom = [], []
    for k, moi in cau_va.items():
        if not re.fullmatch(r"\s*\d+\s*", str(k)):
            raise Loi(f"khóa câu không hợp lệ: {k!r}")
        n = str(int(k))
        if not isinstance(moi, str) or not moi.strip():
            raise Loi(f"câu {n}: khối trống")
        if dem.get(("cau", n), 0) != 1:
            raise Loi(f"câu {n}: " + ("không có trong đề" if not dem.get(("cau", n)) else "xuất hiện nhiều lần trong đề"))
        if int(n) not in cho_phep:
            raise Loi(f"câu {n}: không nằm trong danh sách câu được sửa {sorted(cho_phep)}")
        goc = next(b[2] for b in blocks if b[0] == "cau" and b[1] == n)
        kiem_khoi_cau(n, goc, moi, cho_doi_tieu_de)
        thay[("cau", n)] = _noi_duoi(goc, moi)
        da_cau.append(int(n))
    for k, moi in nhom_va.items():
        khoa = chuan_khoa_nhom(k)
        if not isinstance(moi, str) or not moi.strip():
            raise Loi(f"nhóm {khoa}: khối trống")
        if dem.get(("nhom", khoa), 0) != 1:
            raise Loi(f"nhóm {khoa}: " + ("không có trong đề" if not dem.get(("nhom", khoa)) else "xuất hiện nhiều lần"))
        if not set(trong_nhom.get(khoa, [])) & set(cho_phep):
            raise Loi(f"nhóm {khoa}: không có câu nào của nhóm nằm trong danh sách câu được sửa")
        goc = next(b[2] for b in blocks if b[0] == "nhom" and b[1] == khoa)
        kiem_khoi_nhom(khoa, goc, moi)
        thay[("nhom", khoa)] = _noi_duoi(goc, moi)
        da_nhom.append(khoa)
    moi_text = "".join(thay.get((loai, khoa), van) if loai in ("cau", "nhom") else van for loai, khoa, van in blocks)
    # kiểm: mọi khối không được vá phải y nguyên từng byte
    sau = tach(moi_text)
    if len(sau) != len(blocks):
        raise Loi("sau khi vá số khối đổi; hủy")
    for (l1, k1, v1), (l2, k2, v2) in zip(blocks, sau):
        if (l1, k1) != (l2, k2) or ((l1, k1) not in thay and v1 != v2):
            raise Loi(f"sau khi vá khối {l1} {k1} bị đổi ngoài ý muốn; hủy")
    return moi_text, sorted(da_cau), da_nhom


def doc_cho_phep(thu_muc_de):
    """Câu được sửa = các câu có mục '### câu N' trong phiếu sửa của bao-cao-vong1.md; None nếu không đọc được."""
    tep = os.path.join(thu_muc_de, "bao-cao-vong1.md")
    if not os.path.isfile(tep):
        return None
    t = open(tep, encoding="utf-8").read()
    pos = t.find("## 2. Phiếu sửa")
    if pos >= 0:
        sau = re.search(r"^## (?!2\.)", t[pos + 5:], re.M)
        t = t[pos: pos + 5 + sau.start()] if sau else t[pos:]
    ds = {int(x) for x in re.findall(r"^### câu (\d+)", t, re.M)}
    return ds or None


def _chay(script, args):
    r = subprocess.run([sys.executable, os.path.join(HERE, script)] + args, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


_B5 = re.compile(r"^- câu (\d+): mẫu '([^']+)' xuất hiện đầu ở quyển (\d+) \(> (\d+)\)", re.M)


def lay_canh_bao_ngu_phap(ma, de_nhap_text, khung_tep):
    """{(câu, mẫu)} các cảnh báo 'mẫu ngoài quyển 1–2' cộng các mục CHẶN của báo cáo ngữ pháp, tính trên văn bản đã cho
    (dựng trong thư mục tạm, không ghi vào exams/). Trả None nếu không kiểm được (thiếu thư viện hoặc không có báo cáo)."""
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        d = os.path.join(tmp, ma)
        os.makedirs(d)
        with open(os.path.join(d, "de-nhap.md"), "w", encoding="utf-8") as f:
            f.write(de_nhap_text)
        if khung_tep and os.path.isfile(khung_tep):
            shutil.copyfile(khung_tep, os.path.join(d, "khung.tsv"))
        _chay("b5_check_grammar.py", [ma, "--so-de", tmp])
        bao_cao = os.path.join(d, "bao-cao-ngu-phap.md")
        if not os.path.isfile(bao_cao):
            return None
        t = open(bao_cao, encoding="utf-8").read()
    ra = {(int(c), m) for c, m, _, _ in _B5.findall(t)}
    muc_chan = re.search(r"## CHẶN[^\n]*\n(.*?)(?=\n## |\Z)", t, re.S)
    if muc_chan:
        ra |= {(0, x.strip()) for x in re.findall(r"^- (.+)$", muc_chan.group(1), re.M) if "không có" not in x}
    return ra


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ma_de")
    ap.add_argument("--va", required=True, help="tệp va.json")
    ap.add_argument("--cho-phep", default=None, help="danh sách câu được sửa, ví dụ 7,8,9 (mặc định: phiếu sửa)")
    ap.add_argument("--cho-doi-tieu-de", action="store_true", help="cho đổi dòng tiêu đề câu (điểm, mức khó, đáp án)")
    ap.add_argument("--thu", action="store_true", help="chỉ kiểm, không ghi")
    ap.add_argument("--bo-qua-gen", action="store_true", help="không chạy lại b4_gen_scripts.py (đề thiếu câu, chỉ dùng khi thử)")
    ap.add_argument("--so-de", default=None)
    a = ap.parse_args(argv)
    if not re.fullmatch(r"PBT-T[12]-\d{4,}", a.ma_de):
        print("LỖI: mã đề không hợp lệ", file=sys.stderr)
        return 1
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    thu_muc = os.path.join(root, a.ma_de)
    de_nhap = os.path.join(thu_muc, "de-nhap.md")
    try:
        if not os.path.isfile(de_nhap):
            raise Loi(f"không thấy {de_nhap}")
        va_tep = a.va if os.path.isabs(a.va) else os.path.join(ROOT, a.va)
        if not os.path.isfile(va_tep):
            va_tep = os.path.abspath(a.va)
        try:
            va = json.load(open(va_tep, encoding="utf-8"))
        except (OSError, ValueError) as e:
            raise Loi(f"không đọc được {a.va}: {e}")
        if a.cho_phep:
            if not re.fullmatch(r"\d+(,\d+)*", a.cho_phep.replace(" ", "")):
                raise Loi("--cho-phep phải dạng 7,8,9")
            cho_phep = {int(x) for x in a.cho_phep.replace(" ", "").split(",")}
        else:
            cho_phep = doc_cho_phep(thu_muc)
        goc = open(de_nhap, encoding="utf-8").read()
        moi, da_cau, da_nhom = ap_dung(goc, va, cho_phep, a.cho_doi_tieu_de)
    except Loi as e:
        print(f"LỖI: {e}", file=sys.stderr)
        return 1
    tom_tat = f"câu {', '.join(map(str, da_cau)) or '-'}; nhóm {', '.join(da_nhom) or '-'}"
    if a.thu:
        print(f"[thử] vá hợp lệ: {tom_tat}; không ghi gì")
        return 0
    luot = os.path.join(thu_muc, "vong1", "luot")
    os.makedirs(luot, exist_ok=True)
    sao_luu = os.path.join(luot, "de-nhap.truoc-va.md")
    shutil.copyfile(de_nhap, sao_luu)
    open(de_nhap, "w", encoding="utf-8").write(moi)

    def khoi_phuc(ly_do, chi_tiet):
        shutil.copyfile(sao_luu, de_nhap)
        print(f"LỖI: {ly_do}. Đã khôi phục de-nhap.md như trước khi vá.", file=sys.stderr)
        if chi_tiet:
            print(chi_tiet, file=sys.stderr)
        return 1

    # Chặn hồi quy ngữ pháp: một lượt sửa không được thêm mẫu ngoài quyển 1–2 (hoặc mẫu trong danh sách chặn) vào câu đã vá,
    # vì người duyệt luôn nâng cảnh báo loại này thành CHẶN và buộc thêm một vòng đánh giá.
    ds_vá = set(da_cau)
    for k in da_nhom:
        ds_vá |= set(cau_trong_nhom(tach(moi)).get(k, []))
    khung_tep = os.path.join(thu_muc, "khung.tsv")
    truoc, sau = lay_canh_bao_ngu_phap(a.ma_de, goc, khung_tep), lay_canh_bao_ngu_phap(a.ma_de, moi, khung_tep)
    if truoc is None or sau is None:
        print("Lưu ý: không kiểm được hồi quy ngữ pháp (thiếu thư viện hoặc báo cáo); bỏ qua bước này.")
    else:
        moi_them = sorted(x for x in sau - truoc if x[0] in ds_vá or x[0] == 0)
        if moi_them:
            return khoi_phuc("lượt sửa thêm cảnh báo ngữ pháp mới: " + "; ".join(
                (f"câu {c} mẫu '{m}'" if c else f"CHẶN {m}") for c, m in moi_them),
                "Sửa lại các câu đó để không dùng mẫu ngoài quyển 1–2, rồi chạy lại.")
    so_de = ["--so-de", root] if a.so_de else []
    if not a.bo_qua_gen:
        rc, out = _chay("b4_gen_scripts.py", [a.ma_de] + so_de)
        if rc != 0:
            return khoi_phuc("b4_gen_scripts.py báo lỗi sau khi vá", out)
    ds = list(da_cau)
    blocks = tach(moi)
    tn = cau_trong_nhom(blocks)
    for k in da_nhom:
        ds += tn.get(k, [])
    lo, hi = min(ds), max(ds)
    rc, out = _chay("b5_check_structure.py", [a.ma_de, "--cau", f"{lo}-{hi}"] + so_de)
    if rc != 0:
        return khoi_phuc(f"kiểm cấu trúc câu {lo}-{hi} báo lỗi sau khi vá", out)
    print(f"Đã vá: {tom_tat}. Các khối khác giữ nguyên từng byte. Bản cũ: {os.path.relpath(sao_luu, ROOT)}")
    print(out.splitlines()[0] if out else f"Kiểm cấu trúc câu {lo}-{hi}: đạt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
