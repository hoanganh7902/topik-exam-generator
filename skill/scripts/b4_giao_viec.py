#!/usr/bin/env python3
"""Sinh lời giao việc cho các phần soạn TOPIK II (5 phần) và TOPIK I (2 phần), cắt sẵn tệp đầu vào.

Mục đích (2026-12-17): giảm lượng ngữ cảnh mỗi tác nhân soạn phải đọc và bỏ việc
phiên chính tự viết/sao chép lời giao việc từ đề trước (làm quy tắc cũ "kiểm sau
MỖI nhóm" cứ chép tiếp qua các lô, trái với nhịp 3–4 nhóm đã chốt 2026-12-15).

  python3 skill/scripts/b4_giao_viec.py <mã đề> --ke-hoach <topic-plan.json>
  python3 skill/scripts/b4_giao_viec.py <mã đề> --chi-cat

Phần: T2 = nghe-a, nghe-b, viet, doc-a, doc-b; T1 = nghe (câu 1–30), doc (câu 31–70).
Ghi vào exams/pbt/<mã>/:
  goi/<phần>/khung.tsv      các dòng khung của đúng phần (theo số câu phẳng)
  goi/<phần>/tu-goi-y.md    các mục tu-goi-y.md của đúng phần (+ phần đầu, kho bối cảnh, từ nền)
  goi/<phần>/doc-het-k.md   gói gộp nguyên văn mọi tài liệu cần đọc (b4_goi_doc.py), đọc một lượt
  giao-viec/<phần>.md       lời giao việc theo skill/giao-viec-mau/<phần>.md (T1: t1-<phần>.md)
  giao-viec/topic-plan.json

Nguyên tắc an toàn: mục tu-goi-y không nhận ra được (tiêu đề lạ, phần đầu) LUÔN được giữ
cho mọi phần; chỉ bỏ mục đã nhận ra đúng kỹ năng nhưng khoảng câu không giao với phần.
Tệp gốc khung.tsv, tu-goi-y.md và bước part-check không bị đổi. Không ghi đè lời giao việc
đã có trừ khi có --ghi-de.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAU = ROOT / "skill" / "giao-viec-mau"

# phần -> (câu phẳng từ, đến, nhãn kỹ năng trong tu-goi-y, số thật từ, đến)
PHAN_T2 = {
    "nghe-a": (1, 30, "Nghe", 1, 30),
    "nghe-b": (31, 50, "Nghe", 31, 50),
    "viet": (51, 54, "Viết", 51, 54),
    "doc-a": (55, 79, "Đọc", 1, 25),
    "doc-b": (80, 104, "Đọc", 26, 50),
}
# TOPIK I: tu-goi-y đánh số phẳng 1–70 (Nghe 1–30, Đọc 31–70), số thật = số phẳng
PHAN_T1 = {
    "nghe": (1, 30, "Nghe", 1, 30),
    "doc": (31, 70, "Đọc", 31, 70),
}

_TIEU_DE = re.compile(r"^## (Nghe|Viết|Đọc) (\d+)(?:-(\d+))?(?: \(.*\))?\s*$")


class Loi(Exception):
    pass


def bang_cua(ma):
    """Bảng phần của đề theo mã; mã không hợp lệ thì báo lỗi."""
    if re.fullmatch(r"PBT-T2-\d{4,}", ma or ""):
        return PHAN_T2
    if re.fullmatch(r"PBT-T1-\d{4,}", ma or ""):
        return PHAN_T1
    raise Loi("mã đề phải dạng PBT-T1-xxxx hoặc PBT-T2-xxxx")


def ten_mau(ma, phan):
    return ("t1-" + phan if "-T1-" in ma else phan) + ".md"


def tach_muc(van_ban):
    """Tách tu-goi-y.md thành [(tiêu đề hoặc None, nội dung gồm cả dòng tiêu đề)].
    Phần trước tiêu đề `## ` đầu tiên có tiêu đề None."""
    muc, hien, buf = [], None, []
    for dong in van_ban.splitlines(keepends=True):
        if dong.startswith("## "):
            muc.append((hien, "".join(buf)))
            hien, buf = dong.rstrip("\n"), [dong]
        else:
            buf.append(dong)
    muc.append((hien, "".join(buf)))
    return muc


def _nhan_dang(tieu_de):
    """(nhãn, từ, đến) nếu nhận ra, ngược lại None."""
    if tieu_de is None:
        return None
    m = _TIEU_DE.match(tieu_de)
    if not m:
        return None
    lo = int(m.group(2))
    hi = int(m.group(3)) if m.group(3) else lo
    return m.group(1), lo, hi


def muc_thuoc_phan(tieu_de, phan, bang=None):
    """Giữ mục nếu không nhận ra được, hoặc nhận ra và giao với khoảng thật của phần."""
    _, _, nhan, tl, th = (bang or PHAN_T2)[phan]
    nd = _nhan_dang(tieu_de)
    if nd is None:
        return True
    n, lo, hi = nd
    return n == nhan and lo <= th and hi >= tl


def cat_tu_goi_y(van_ban, phan, bang=None):
    return "".join(nd for td, nd in tach_muc(van_ban) if muc_thuoc_phan(td, phan, bang))


def cat_khung(van_ban, phan, bang=None):
    dong = van_ban.splitlines(keepends=True)
    if not dong:
        raise Loi("khung.tsv rỗng")
    lo, hi = (bang or PHAN_T2)[phan][0], (bang or PHAN_T2)[phan][1]
    giu = [dong[0]]
    for d in dong[1:]:
        if not d.strip():
            continue
        so = d.split("\t", 1)[0].strip()
        if not so.isdigit():
            raise Loi(f"khung.tsv: cột so_cau không phải số: {so!r}")
        if lo <= int(so) <= hi:
            giu.append(d if d.endswith("\n") else d + "\n")
    return "".join(giu)


def kiem_phu(khung_van_ban, tu_goi_y_van_ban, bang=None):
    """Mọi dòng khung phải nằm trong đúng một phần; mọi mục tu-goi-y nhận ra được phải
    nằm trong ít nhất một phần. Lỗi thì raise Loi."""
    bang = bang or PHAN_T2
    so_cau = [int(d.split("\t", 1)[0]) for d in khung_van_ban.splitlines()[1:] if d.strip()]
    dem = {}
    for so in so_cau:
        for v in bang.values():
            if v[0] <= so <= v[1]:
                dem[so] = dem.get(so, 0) + 1
    thieu = [s for s in so_cau if dem.get(s, 0) != 1]
    if thieu:
        raise Loi(f"câu khung không thuộc đúng một phần: {thieu[:10]}")
    mat = []
    for td, _ in tach_muc(tu_goi_y_van_ban):
        if _nhan_dang(td) is not None and not any(muc_thuoc_phan(td, p, bang) for p in bang):
            mat.append(td)
    if mat:
        raise Loi(f"mục tu-goi-y không thuộc phần nào: {mat[:5]}")


def doc_ke_hoach(duong_dan, ma, bang=None):
    bang = bang or bang_cua(ma)
    du_lieu = json.loads(Path(duong_dan).read_text(encoding="utf-8"))
    if set(du_lieu) & set(bang):
        ke_hoach = du_lieu
    elif ma in du_lieu:
        ke_hoach = du_lieu[ma]
    else:
        raise Loi(f"kế hoạch không có phần nào của {ma}")
    thieu = [p for p in bang if p not in ke_hoach]
    thua = [p for p in ke_hoach if p not in bang]
    if thieu or thua:
        raise Loi(f"kế hoạch phải có đúng {len(bang)} phần {list(bang)}; thiếu {thieu}, thừa {thua}")
    for p, v in ke_hoach.items():
        if not isinstance(v, str) or not v.strip():
            raise Loi(f"chủ đề phần {p} trống")
    return {p: ke_hoach[p] for p in bang}


def sinh_giao_viec(ma, ke_hoach, mau=MAU):
    """{phần: nội dung lời giao việc}."""
    ra = {}
    for phan, chu_de in ke_hoach.items():
        tep = Path(mau) / ten_mau(ma, phan)
        if not tep.exists():
            raise Loi(f"thiếu mẫu {tep}")
        mau_van = tep.read_text(encoding="utf-8")
        if mau_van.count("{CHU_DE}") != 1:
            raise Loi(f"mẫu {phan} phải có đúng một {{CHU_DE}}")
        khac = "; ".join(f"{p}: {v}" for p, v in ke_hoach.items() if p != phan)
        khoi = f"{chu_de.strip()}. Tránh chủ đề phần khác: {khac}."
        # replace, không format: mẫu có dấu ngoặc nhọn của JSON
        ra[phan] = mau_van.replace("{CHU_DE}", khoi).replace("{MA}", ma)
    return ra


def _dung_goi_doc(ma, phan, thu_muc_de):
    """Dựng goi/<phần>/doc-het-k.md (gộp mọi tài liệu cần đọc) bằng b4_goi_doc.py."""
    here = str(Path(__file__).resolve().parent)
    if here not in sys.path:
        sys.path.insert(0, here)
    import b4_goi_doc
    try:
        b4_goi_doc.tao(ma, phan, thu_muc_de)
    except b4_goi_doc.Loi as e:
        raise Loi(f"không dựng được gói đọc gộp của phần {phan}: {e}") from e


def chay(ma, thu_muc_de, ke_hoach_tep=None, chi_cat=False, ghi_de=False, mau=MAU, chi_phan=None):
    """chi_phan: chỉ ghi goi/ và lời giao việc của MỘT phần (dùng khi nâng cấp đúng phần sắp giao,
    không đụng lời giao việc của các phần đã giao, vì biên nhận lưu mã băm của từng tệp)."""
    thu_muc_de = Path(thu_muc_de)
    bang = bang_cua(ma)
    if chi_phan is not None and chi_phan not in bang:
        raise Loi(f"phần không hợp lệ: {chi_phan}")
    cac_phan = [chi_phan] if chi_phan else list(bang)
    khung_tep = thu_muc_de / "khung.tsv"
    tgy_tep = thu_muc_de / "tu-goi-y.md"
    for t in (khung_tep, tgy_tep):
        if not t.exists():
            raise Loi(f"thiếu {t}")
    khung = khung_tep.read_text(encoding="utf-8")
    tgy = tgy_tep.read_text(encoding="utf-8")
    kiem_phu(khung, tgy, bang)

    giao_viec = {}
    if not chi_cat:
        if not ke_hoach_tep:
            raise Loi("thiếu --ke-hoach (hoặc dùng --chi-cat)")
        ke_hoach = doc_ke_hoach(ke_hoach_tep, ma, bang)
        giao_viec = sinh_giao_viec(ma, ke_hoach, mau)
        giao_viec = {p: nd for p, nd in giao_viec.items() if p in cac_phan}
        if not ghi_de:
            co = [p for p in giao_viec if (thu_muc_de / "giao-viec" / f"{p}.md").exists()]
            if co:
                raise Loi(f"lời giao việc đã có, không ghi đè khi thiếu --ghi-de: {co}")

    for phan in cac_phan:
        thu = thu_muc_de / "goi" / phan
        thu.mkdir(parents=True, exist_ok=True)
        (thu / "khung.tsv").write_text(cat_khung(khung, phan, bang), encoding="utf-8")
        (thu / "tu-goi-y.md").write_text(cat_tu_goi_y(tgy, phan, bang), encoding="utf-8")
        _dung_goi_doc(ma, phan, thu_muc_de)
    if giao_viec:
        gv = thu_muc_de / "giao-viec"
        gv.mkdir(parents=True, exist_ok=True)
        for phan, nd in giao_viec.items():
            (gv / f"{phan}.md").write_text(nd, encoding="utf-8")
        if chi_phan is None:
            (gv / "topic-plan.json").write_text(
                json.dumps(ke_hoach, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return sorted(giao_viec)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ma")
    ap.add_argument("--ke-hoach", help="topic-plan.json: {phần: chủ đề} hoặc {mã: {phần: chủ đề}}")
    ap.add_argument("--chi-cat", action="store_true", help="chỉ cắt tệp đầu vào, không sinh lời giao việc")
    ap.add_argument("--ghi-de", action="store_true", help="cho ghi đè lời giao việc đã có")
    ap.add_argument("--thu-muc-de", help="mặc định exams/pbt/<mã>")
    a = ap.parse_args(argv)
    thu_muc = a.thu_muc_de or (ROOT / "exams" / "pbt" / a.ma)
    try:
        da = chay(a.ma, thu_muc, a.ke_hoach, a.chi_cat, a.ghi_de)
    except Loi as e:
        print(f"LỖI: {e}", file=sys.stderr)
        return 1
    print(f"{a.ma}: đã cắt đầu vào cho {len(bang_cua(a.ma))} phần"
          + (f"; sinh lời giao việc: {', '.join(da)}" if da else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
