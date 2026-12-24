#!/usr/bin/env python3
"""Gộp mọi tài liệu mà tác nhân soạn phải đọc thành vài tệp `goi/<phần>/doc-het-k.md` (đọc một lượt).

  python3 skill/scripts/b4_goi_doc.py <mã đề> <phần> [--thu-muc-de <exams/pbt/mã>] [--kiem]

Trước đây mỗi tác nhân soạn đọc khoảng 10 tệp riêng (quy trình, chuẩn, design-guide, định dạng kịch bản,
khung, gợi ý từ vựng, đáp án đã dùng), mỗi tệp một lần gọi công cụ, mà mỗi lần gọi lại đọc lại cả ngữ cảnh.
Gói gộp làm các lần đọc đó thành một lượt. Nội dung KHÔNG đổi và không bị tóm tắt: mỗi nguồn được chép nguyên văn
(riêng SKILL.md chỉ lấy mục "Định dạng kịch bản", đúng mục lời giao việc vẫn chỉ định).
Bản đồ mục lược `skill/giao-viec-mau/ban-do-muc.json` (đã được người dùng duyệt) chỉ lược các mục KHÔNG dành cho tác nhân soạn
(việc của điều phối, ghi chú quản lý, mục của phần khác); mục không có trong bản đồ luôn được giữ, đầu gói liệt kê mục đã lược
(tên, số byte, lý do) và tệp gốc vẫn nguyên để mở khi cần.

Cách bảo vệ:
  - Mục lục ghi từng nguồn kèm số byte và mã băm; mỗi nguồn nằm giữa dòng `=== NGUỒN ... ===` và `=== HẾT NGUỒN ... ===`.
  - Mỗi tệp gói kết thúc bằng `=== HẾT TỆP k/n ===`, tệp cuối thêm `=== HẾT GÓI ===`: thiếu dòng này là chưa đọc đủ
    (công cụ đọc có thể cắt tệp lớn), nên gói được chia tệp theo giới hạn byte và số dòng.
  - `goi/<phần>/doc-het.manifest.json` lưu mã băm các nguồn; `--kiem` (hoặc `con_moi`) báo gói đã lỗi thời khi nguồn đổi.
  - Thiếu nguồn bắt buộc thì báo lỗi, không bỏ qua im lặng (riêng da-dung.md là tùy chọn, có ghi chú trong gói).
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAX_BYTES = 60_000      # giới hạn mỗi tệp gói (byte UTF-8)
MAX_DONG = 1_500        # giới hạn số dòng mỗi tệp gói (công cụ đọc mặc định 2000 dòng)

NGUON_CHUNG = ["skill/agents/soan.md", "skill/soan-song-song.md", "standard/pbt/PBT-standard.md",
               "design-guide/pbt/chung.md"]
DESIGN = {
    "PBT-T1": {"nghe": "topik1-nghe.md", "doc": "topik1-doc.md"},
    "PBT-T2": {"nghe-a": "topik2-nghe.md", "nghe-b": "topik2-nghe.md", "viet": "topik2-viet.md",
               "doc-a": "topik2-doc.md", "doc-b": "topik2-doc.md"},
}
MUC_SKILL = "### Định dạng kịch bản"


class Loi(Exception):
    pass


def sha(b):
    return hashlib.sha256(b).hexdigest()[:12]


_TIEU = re.compile(r"^(#{1,6})\s+\S")
BAN_DO = "skill/giao-viec-mau/ban-do-muc.json"


def doc_ban_do(root=ROOT):
    """Bản đồ mục lược (skill/giao-viec-mau/ban-do-muc.json). Không có tệp thì không lược gì (an toàn)."""
    tep = Path(root) / BAN_DO
    if not tep.is_file():
        return {"luoc": []}
    try:
        return json.loads(tep.read_text(encoding="utf-8"))
    except ValueError as e:
        raise Loi(f"bản đồ mục lược không đọc được: {e}")


def _tieu_de_ngoai_rao(van_ban):
    """[(vị trí ký tự, cấp, dòng tiêu đề)] của các tiêu đề Markdown nằm NGOÀI rào ``` (dòng # trong code không phải tiêu đề)."""
    ra, trong, pos = [], False, 0
    for dong in van_ban.splitlines(keepends=True):
        if dong.lstrip().startswith(("```", "~~~")):
            trong = not trong
        elif not trong:
            m = _TIEU.match(dong)
            if m:
                ra.append((pos, len(m.group(1)), dong.rstrip("\n")))
        pos += len(dong)
    return ra


def _ap_dung_phan(chon, phan):
    if chon == "*":
        return True
    if chon.startswith("tru:"):
        return phan not in chon[4:].split(",")
    if chon.startswith("chi:"):
        return phan in chon[4:].split(",")
    raise Loi(f"bản đồ mục lược: giá trị 'phan' không hợp lệ: {chon!r}")


def chia_theo_ban_do(van_ban, tep, phan, ban_do):
    """[(loại 'giu'|'luoc', văn bản, tiêu đề, lý do)] mà ghép lại đúng bằng `van_ban`.
    Một mục bị lược = từ dòng tiêu đề khớp tới trước tiêu đề cùng cấp hoặc cao hơn kế tiếp (gồm cả mục con)."""
    quy_tac = [r for r in ban_do.get("luoc", []) if r.get("tep") == tep and _ap_dung_phan(r.get("phan", "*"), phan)]
    if not quy_tac:
        return [("giu", van_ban, "", "")]
    tieu = _tieu_de_ngoai_rao(van_ban)
    bo = []
    for i, (pos, cap, dong) in enumerate(tieu):
        for r in quy_tac:
            if any(dong.startswith(truoc) for truoc in r["tieu_de"]):
                ket = next((p2 for p2, c2, _ in tieu[i + 1:] if c2 <= cap), len(van_ban))
                bo.append((pos, ket, dong, r.get("ly_do", "")))
                break
    bo.sort()
    gop = []
    for b in bo:
        if gop and b[0] < gop[-1][1]:        # nằm trong một mục đã bị lược
            continue
        gop.append(b)
    ra, hien = [], 0
    for s, e, dong, ly_do in gop:
        if s > hien:
            ra.append(("giu", van_ban[hien:s], "", ""))
        ra.append(("luoc", van_ban[s:e], dong, ly_do))
        hien = e
    if hien < len(van_ban):
        ra.append(("giu", van_ban[hien:], "", ""))
    return ra or [("giu", van_ban, "", "")]


def _cat_skill(van_ban):
    """Mục 'Định dạng kịch bản' của SKILL.md: từ dòng tiêu đề tới trước tiêu đề cấp `## ` kế tiếp."""
    vi_tri = van_ban.find("\n" + MUC_SKILL)
    if vi_tri < 0:
        raise Loi(f"SKILL.md không còn mục '{MUC_SKILL}...'; gói không thể trích đúng mục")
    sau = re.search(r"^## ", van_ban[vi_tri + 1:], re.M)
    ket = vi_tri + 1 + sau.start() if sau else len(van_ban)
    return van_ban[vi_tri + 1:ket].rstrip("\n") + "\n"


def danh_sach_nguon(ma, phan, thu_muc_de, root=ROOT):
    """[(nhãn hiển thị, đường dẫn thật, bắt buộc, loại)] theo đúng thứ tự đọc."""
    root, thu_muc_de = Path(root), Path(thu_muc_de)
    m = re.fullmatch(r"(PBT-T[12])-\d{4,}", ma)
    if not m or phan not in DESIGN.get(m.group(1), {}):
        raise Loi(f"phần {phan!r} không hợp lệ cho {ma}")
    ra = [(p, root / p, True, "tep") for p in NGUON_CHUNG]
    ra.append(("design-guide/pbt/" + DESIGN[m.group(1)][phan], root / "design-guide/pbt" / DESIGN[m.group(1)][phan], True, "tep"))
    if m.group(1) == "PBT-T1":
        # danh sách đáp án chuẩn: Nghe 5–14 (D10) và Đọc 31–33 (D11), người dùng duyệt 2026-12-18; tệp chưa có thì bỏ qua
        ra.append(("design-guide/pbt/topik1-nghe-dap-an.md", root / "design-guide/pbt/topik1-nghe-dap-an.md", False, "tep"))
        if phan == "nghe":     # độ dài lời thoại Nghe 17–29 (D10, 2026-12-24)
            ra.append(("design-guide/pbt/topik1-nghe-loi-thoai.md", root / "design-guide/pbt/topik1-nghe-loi-thoai.md", False, "tep"))
        if phan == "doc":      # độ dài đoạn Đọc 49–70 và cơ cấu chỗ trống ㉠ (D11, 2026-12-23)
            ra.append(("design-guide/pbt/topik1-doc-doan.md", root / "design-guide/pbt/topik1-doc-doan.md", False, "tep"))
    ra.append(("standard/media-standard.md", root / "standard/media-standard.md", True, "tep"))
    ra.append(("skill/SKILL.md (mục Định dạng kịch bản)", root / "skill/SKILL.md", True, "skill"))
    ra.append((f"exams/pbt/{ma}/goi/{phan}/khung.tsv", thu_muc_de / "goi" / phan / "khung.tsv", True, "tep"))
    ra.append((f"exams/pbt/{ma}/goi/{phan}/tu-goi-y.md", thu_muc_de / "goi" / phan / "tu-goi-y.md", True, "tep"))
    ra.append((f"exams/pbt/{ma}/da-dung.md", thu_muc_de / "da-dung.md", False, "tep"))
    return ra


def doc_nguon(ma, phan, thu_muc_de, root=ROOT):
    """[(nhãn, nội dung văn bản, mã băm của nội dung được chép)]."""
    ra = []
    ban_do = doc_ban_do(root)
    for nhan, duong, bat_buoc, loai in danh_sach_nguon(ma, phan, thu_muc_de, root):
        if not duong.is_file():
            if bat_buoc:
                raise Loi(f"thiếu nguồn bắt buộc: {nhan} ({duong})")
            ra.append((nhan, f"(không có tệp này cho {ma})\n", sha(b"")))
            continue
        van_ban = duong.read_text(encoding="utf-8")
        if loai == "skill":
            van_ban = _cat_skill(van_ban)
        elif loai == "tep":
            van_ban = "".join(v for k, v, _, _ in chia_theo_ban_do(van_ban, nhan, phan, ban_do) if k == "giu")
        ra.append((nhan, van_ban, sha(van_ban.encode("utf-8"))))
    return ra


def bang_luoc(ma, phan, thu_muc_de, root=ROOT):
    """[(nguồn, tiêu đề mục, số byte, lý do)] các mục bị lược khỏi gói theo bản đồ."""
    ban_do = doc_ban_do(root)
    ra = []
    for nhan, duong, _, loai in danh_sach_nguon(ma, phan, thu_muc_de, root):
        if loai != "tep" or not duong.is_file():
            continue
        for k, v, dong, ly_do in chia_theo_ban_do(duong.read_text(encoding="utf-8"), nhan, phan, ban_do):
            if k == "luoc":
                ra.append((nhan, dong, len(v.encode("utf-8")), ly_do))
    return ra


def _cat_theo_gioi_han(van_ban, max_bytes, max_dong):
    """Cắt một nguồn quá lớn thành các phần theo dòng, mỗi phần trong giới hạn."""
    phan, hien, b, d = [], [], 0, 0
    for dong in van_ban.splitlines(keepends=True):
        db = len(dong.encode("utf-8"))
        if hien and (b + db > max_bytes or d + 1 > max_dong):
            phan.append("".join(hien))
            hien, b, d = [], 0, 0
        hien.append(dong)
        b += db
        d += 1
    if hien:
        phan.append("".join(hien))
    return phan


def _khoi(nhan, noi_dung, ma_bam, thu_tu=None, tong=None):
    dau = f"=== NGUỒN{'' if tong is None else f' (đoạn {thu_tu}/{tong})'}: {nhan} (sha256 {ma_bam}) ==="
    if not noi_dung.endswith("\n"):          # chép nguyên văn từng byte, chỉ bảo đảm dòng cuối có xuống dòng
        noi_dung += "\n"
    return f"\n{dau}\n{noi_dung}=== HẾT NGUỒN{'' if tong is None else f' (đoạn {thu_tu}/{tong})'}: {nhan} ===\n"


def dung_noi_dung(ma, phan, nguon, max_bytes=MAX_BYTES, max_dong=MAX_DONG):
    """Danh sách nội dung các tệp gói (chưa gồm dòng kết thúc và đầu tệp)."""
    khoi = []
    for nhan, van_ban, ma_bam in nguon:
        if len(van_ban.encode("utf-8")) + 400 > max_bytes or van_ban.count("\n") + 8 > max_dong:
            phan_nho = _cat_theo_gioi_han(van_ban, max_bytes - 400, max_dong - 8)
            khoi += [_khoi(nhan, p, ma_bam, i, len(phan_nho)) for i, p in enumerate(phan_nho, 1)]
        else:
            khoi.append(_khoi(nhan, van_ban, ma_bam))
    tep, hien, b, d = [], "", 0, 0
    du_tru = 1_500   # chỗ cho đầu tệp (mục lục) và dòng kết thúc
    for k in khoi:
        kb, kd = len(k.encode("utf-8")), k.count("\n")
        if hien and (b + kb + du_tru > max_bytes or d + kd + 40 > max_dong):
            tep.append(hien)
            hien, b, d = "", 0, 0
        hien += k
        b += kb
        d += kd
    if hien:
        tep.append(hien)
    return tep


def tao(ma, phan, thu_muc_de, root=ROOT, max_bytes=MAX_BYTES, max_dong=MAX_DONG):
    """Ghi goi/<phần>/doc-het-k.md và manifest; trả về danh sách đường dẫn tệp gói."""
    thu_muc_de = Path(thu_muc_de)
    nguon = doc_nguon(ma, phan, thu_muc_de, root)
    thanh_phan = dung_noi_dung(ma, phan, nguon, max_bytes, max_dong)
    n = len(thanh_phan)
    ten = [f"doc-het-{k}.md" for k in range(1, n + 1)]
    muc_luc = "\n".join(f"{i}. {nhan} ({len(van.encode('utf-8'))} byte, sha256 {mb})"
                        for i, (nhan, van, mb) in enumerate(nguon, 1))
    luoc = bang_luoc(ma, phan, thu_muc_de, root)
    muc_luoc = ("\n## Mục đã lược khỏi gói (không dành cho phần của bạn; mở tệp gốc nếu thật sự cần)\n"
                + "\n".join(f"- {nhan}: {dong} ({b} byte): {ly_do}" for nhan, dong, b, ly_do in luoc) + "\n") if luoc else ""
    dau = (f"# Gói đọc gộp cho phần {phan} của {ma} (tạo bằng skill/scripts/b4_goi_doc.py; không sửa tay)\n\n"
           f"Đọc đủ {n} tệp {', '.join(ten)} trong MỘT lượt. Dòng cuối của mỗi tệp là dòng kết thúc có chữ HẾT TỆP kèm số thứ tự "
           f"tệp trên tổng số (đóng khung bằng ba dấu bằng ở hai đầu), và tệp cuối còn thêm dòng kết thúc có chữ HẾT GÓI; "
           f"thiếu các dòng này là chưa đọc đủ.\n\n## Mục lục nguồn\n{muc_luc}\n{muc_luoc}")
    dich = thu_muc_de / "goi" / phan
    dich.mkdir(parents=True, exist_ok=True)
    ra = []
    for k, noi_dung in enumerate(thanh_phan, 1):
        cuoi = f"\n=== HẾT TỆP {k}/{n} ===\n" + ("=== HẾT GÓI ===\n" if k == n else "")
        van = (dau if k == 1 else f"# Gói đọc gộp (tiếp), tệp {k}/{n}, phần {phan} của {ma}\n") + noi_dung + cuoi
        tep = dich / ten[k - 1]
        tep.write_text(van, encoding="utf-8")
        ra.append(tep)
    for cu in dich.glob("doc-het-*.md"):          # tệp thừa của lần dựng trước (nhiều tệp hơn)
        if cu.name not in ten:
            cu.unlink()
    manifest = {"ma": ma, "phan": phan, "tep": ten, "max_bytes": max_bytes, "max_dong": max_dong,
                "nguon": [{"nhan": nhan, "sha256": mb} for nhan, _, mb in nguon],
                "luoc": [{"tep": nhan, "tieu_de": dong, "byte": b} for nhan, dong, b, _ in luoc]}
    (dich / "doc-het.manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return ra


def con_moi(ma, phan, thu_muc_de, root=ROOT):
    """True nếu gói đã có, đủ tệp và mọi nguồn còn đúng mã băm; ngược lại False (cần dựng lại)."""
    dich = Path(thu_muc_de) / "goi" / phan
    mf = dich / "doc-het.manifest.json"
    if not mf.is_file():
        return False
    try:
        manifest = json.loads(mf.read_text(encoding="utf-8"))
        if not all((dich / t).is_file() for t in manifest["tep"]):
            return False
        hien_tai = [(nhan, mb) for nhan, _, mb in doc_nguon(ma, phan, thu_muc_de, root)]
        return [(x["nhan"], x["sha256"]) for x in manifest["nguon"]] == hien_tai
    except (OSError, ValueError, KeyError, Loi):
        return False


def lam_moi_neu_can(ma, phan, thu_muc_de, root=ROOT):
    """Dựng lại gói khi lỗi thời; trả về True nếu đã dựng lại."""
    if con_moi(ma, phan, thu_muc_de, root):
        return False
    tao(ma, phan, thu_muc_de, root)
    return True


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ma")
    ap.add_argument("phan")
    ap.add_argument("--thu-muc-de", help="mặc định exams/pbt/<mã>")
    ap.add_argument("--kiem", action="store_true", help="chỉ kiểm gói còn mới không (mã thoát 1 nếu lỗi thời)")
    a = ap.parse_args(argv)
    thu = Path(a.thu_muc_de) if a.thu_muc_de else ROOT / "exams" / "pbt" / a.ma
    try:
        if a.kiem:
            moi = con_moi(a.ma, a.phan, thu)
            print("gói còn mới" if moi else "gói lỗi thời hoặc chưa có")
            return 0 if moi else 1
        tep = tao(a.ma, a.phan, thu)
    except Loi as e:
        print(f"LỖI: {e}", file=sys.stderr)
        return 1
    tong = sum(t.stat().st_size for t in tep)
    print(f"{a.ma} {a.phan}: {len(tep)} tệp gói, {tong} byte: " + ", ".join(t.name for t in tep))
    return 0


if __name__ == "__main__":
    sys.exit(main())
