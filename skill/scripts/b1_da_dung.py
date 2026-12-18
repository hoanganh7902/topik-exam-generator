#!/usr/bin/env python3
"""Kho "ĐÃ DÙNG": đáp án đúng đã xuất hiện ở từng nhóm câu của các đề đã có, để tác nhân soạn tránh trùng NGAY từ đầu
(thay cho việc tự grep, hay bỏ sót; lỗi J1 lặp ở nhóm câu cơ bản T1 liên từ 55/69, thông báo T2 59–62; riêng Nghe T1 1–14 và Đọc T1 31–39 từ PBT-T1-0088 được miễn, xem MIEN_TU_DEN).

  python3 skill/scripts/b1_da_dung.py tao  <T1|T2> [--ma <mã đề đang soạn, bỏ qua đề này>] [--so-de <thư mục exams/pbt>] [--ghi <tệp.md>]
      In (và ghi nếu có --ghi) bảng theo từng nhóm câu: đáp án đã dùng + số đề đã dùng. ĐƯA bảng này vào lời giao việc soạn.
  python3 skill/scripts/b1_da_dung.py kiem <mã đề> [<phần trong parts/ hoặc đường dẫn tệp .md>] [--so-lan 2] [--so-de ...]
      Kiểm bản soạn (parts/<phần>.md hoặc de-nhap.md): báo đáp án đúng đã dùng từ --so-lan đề trở lên ở CÙNG nhóm câu.
      Mã thoát 1 nếu có cảnh báo. Chỉ ĐỌC, không ghi vào exams/.

Quy ước: một "ô" là cặp (loại đề T1/T2, nhóm dạng trong khung.tsv). Chỉ xét đáp án ngắn (đến 12 chữ Hàn); đáp án là câu dài thì
việc trùng ý do b5_check_similar/b5_check_part lo. Đáp án 1 âm tiết (trợ từ 에, 을...) và các từ chức năng phổ biến (에서, 하고, 그래서, 그리고...: danh sách HAM_CHUC_NANG) không mang thông tin nên không tính;
đáp án từ 2 âm tiết trở lên (약국, 과일) tính, vì ở nhóm từ vựng đóng (địa điểm, phạm trù) chúng chính là thứ dễ trùng.
Đề tính là "đã dùng": mọi thư mục đề có de-nhap.md hoặc parts/ (đề đang soạn song song cũng tính, để hai đề soạn cùng lúc không đụng nhau).
"""
import argparse, glob, os, re, sys, tempfile
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import b5_check_similar as S  # noqa: E402
import b5_check_nghe_t1 as N1  # noqa: E402

# TOPIK I Nghe câu 1–14 và Đọc câu 31–39 từ PBT-T1-0088 (người dùng duyệt 2026-12-18): đề thật lặp đáp án (은행, 서점, 고향, 나라, 아주...),
# nên được dùng lại đáp án (danh sách chuẩn ở design-guide/pbt/topik1-nghe-dap-an.md); không liệt kê, không cảnh báo các câu này.
MIEN_TU_DEN = ((1, 14), (31, 39))


def mien(ma, so_cau_dau):
    """Câu/nhóm (theo số câu đầu) được miễn kiểm 'đã dùng' với đề ma."""
    return N1.ap_dung(ma) and any(a <= so_cau_dau <= b for a, b in MIEN_TU_DEN)

TOI_DA = 12     # chỉ xét đáp án đến 12 chữ Hàn
TOI_THIEU = 2   # từ 2 chữ Hàn trở lên (1 âm tiết như 에, 을 không mang thông tin)
# trợ từ, liên từ, phó từ chức năng: trùng giữa các đề là bình thường, không tính
HAM_CHUC_NANG = {S.hangul(x) for x in str(
    "에서 에게 한테 에서는 으로 부터 까지 하고 보다 처럼 만큼 마다 이나 이랑 그래서 그리고 그런데 그러나 그러면 그렇지만 하지만 그래도 그러니까 "
    "또는 그렇지 그래서요 아주 매우 너무 정말 같이 함께 조금 많이 빨리 천천히 다시 먼저 아직 벌써 이미 곧 지금 오늘 어제 내일").split()}


def la_thong_tin(h):
    """Đáp án chuẩn hóa có mang thông tin để so không: đủ dài, không phải từ chức năng, không phải hoán vị (가)(나)(다)(라) của câu sắp xếp."""
    return TOI_THIEU <= len(h) <= TOI_DA and h not in HAM_CHUC_NANG and not set(h) <= set("가나다라")


def loai_cua(ma):
    m = re.match(r"PBT-(T[12])-\d+$", ma)
    return m.group(1) if m else None


def ghep_parts(d):
    """Đề đang soạn song song: ghép parts/*.md thành văn bản (theo tên); trả '' nếu không có."""
    ps = sorted(glob.glob(os.path.join(d, "parts", "*.md")))
    return "\n\n".join(open(p, encoding="utf-8").read() for p in ps)


def doc_de(d):
    """{so_cau: {'dap_an': str, 'nhom': str}} của một thư mục đề (de-nhap.md hoặc parts/)."""
    src = d
    tmp = None
    if not os.path.isfile(os.path.join(d, "de-nhap.md")):
        txt = ghep_parts(d)
        if not txt:
            return {}
        tmp = tempfile.TemporaryDirectory()
        src = tmp.name
        with open(os.path.join(src, "de-nhap.md"), "w", encoding="utf-8") as fh:
            fh.write(txt)
    try:
        cau = S.parse_exam(src)
    finally:
        if tmp:
            tmp.cleanup()
    nhom = S.nhom_map(d)
    return {n: {"dap_an": q["dap_an"], "nhom": nhom.get(n, "?")} for n, q in cau.items()}


def thu_thap(root, loai, bo_qua=None):
    """{(nhom, dap_an chuẩn hóa): [(mã đề, số câu, dap_an gốc)]} cho mọi đề cùng loại, trừ đề bo_qua."""
    kho = defaultdict(list)
    n_de = 0
    for d in sorted(glob.glob(os.path.join(root, "PBT-*"))):
        ma = os.path.basename(d)
        if ma == bo_qua or loai_cua(ma) != loai or not os.path.isdir(d):
            continue
        cau = doc_de(d)
        if not cau:
            continue
        n_de += 1
        for n, q in cau.items():
            h = S.hangul(q["dap_an"])
            if la_thong_tin(h):
                kho[(q["nhom"], h)].append((ma, n, q["dap_an"]))
    return kho, n_de


def cmd_tao(a):
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    kho, n_de = thu_thap(root, a.loai, a.ma)
    theo_nhom = defaultdict(list)
    for (nhom, h), lst in kho.items():
        theo_nhom[nhom].append((len({m for m, _, _ in lst}), lst[0][2], sorted({m for m, _, _ in lst})))
    dong = [f"# Đáp án ĐÃ DÙNG ({a.loai}, {n_de} đề đã có" + (f", bỏ qua {a.ma}" if a.ma else "") + ")", "",
            "Không dùng lại các đáp án đúng dưới đây cho cùng nhóm câu (đã xuất hiện ở các đề khác). Chọn đáp án/chủ đề CHƯA có trong danh sách. "
            "Số trong ngoặc là số đề đã dùng. Chỉ liệt kê đáp án ngắn (đến 12 chữ Hàn) đã dùng từ 2 đề trở lên; nhóm không có mục nào thì không liệt kê (đáp án mở).", ""]
    for nhom in sorted(theo_nhom, key=lambda x: [int(p) for p in re.findall(r"\d+", x)] or [999]):
        so = [int(p) for p in re.findall(r"\d+", nhom)]
        if so and mien(a.ma, so[0]):
            continue        # Nghe T1 1–14 từ 0088: đáp án lấy từ danh sách chuẩn, được dùng lại
        tat_ca = sorted(theo_nhom[nhom], key=lambda x: (-x[0], x[1]))
        muc = [x for x in tat_ca if x[0] >= 2]   # chỉ liệt kê đáp án đã dùng từ 2 đề trở lên (đáp án dùng 1 lần là đáp án mở, liệt kê chỉ làm file phình: 47 KB cho 1493 đáp án)
        if not muc:
            continue
        dong.append(f"## Nhóm {nhom}")
        dong.append("; ".join(f"{t} ({n})" for n, t, _ in muc))
        if tat_ca[0][0] >= 3:   # nhóm từ vựng đóng (một đáp án đã dùng ở ≥ 3 đề): gợi ý các đáp án ÍT dùng nhất để chọn trước
            thap = sorted(tat_ca, key=lambda x: (x[0], x[1]))[:8]
            dong.append("ÍT DÙNG NHẤT (ưu tiên chọn, hoặc đáp án chưa có trong danh sách): " + "; ".join(f"{t} ({n})" for n, t, _ in thap))
        dong.append("")
    out = "\n".join(dong)
    if a.ghi:
        with open(a.ghi, "w", encoding="utf-8") as fh:
            fh.write(out + "\n")
        print(f"Đã ghi {a.ghi} ({len(theo_nhom)} nhóm, {sum(len(v) for v in theo_nhom.values())} đáp án).")
    else:
        print(out)
    return 0


def cmd_kiem(a):
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    loai = loai_cua(a.ma_de)
    if not loai:
        sys.exit("Mã đề phải dạng PBT-T1-0001 hoặc PBT-T2-0001")
    src = os.path.join(root, a.ma_de)
    p = None
    if a.phan:
        p = a.phan if os.path.isfile(a.phan) else os.path.join(src, "parts", a.phan if a.phan.endswith(".md") else a.phan + ".md")
        if not os.path.isfile(p):
            sys.exit(f"Không thấy phần soạn: {p}")
    with tempfile.TemporaryDirectory() as tmp:
        if p:
            with open(os.path.join(tmp, "de-nhap.md"), "w", encoding="utf-8") as fh:
                fh.write(open(p, encoding="utf-8").read())
            kh = os.path.join(src, "khung.tsv")
            if os.path.isfile(kh):
                with open(os.path.join(tmp, "khung.tsv"), "w", encoding="utf-8") as fh:
                    fh.write(open(kh, encoding="utf-8").read())
            cur = doc_de(tmp)
        else:
            cur = doc_de(src)
    if not cur:
        sys.exit(f"Không đọc được câu nào của {a.ma_de}" + (f" ({a.phan})" if a.phan else ""))
    kho, n_de = thu_thap(root, loai, a.ma_de)
    canh_bao = []
    for n, q in sorted(cur.items()):
        h = S.hangul(q["dap_an"])
        if mien(a.ma_de, n) or not la_thong_tin(h):
            continue
        lst = kho.get((q["nhom"], h), [])
        so_de = sorted({m for m, _, _ in lst})
        if len(so_de) >= a.so_lan:
            canh_bao.append((n, q["nhom"], q["dap_an"], so_de))
    print(f"{a.ma_de}{' ' + a.phan if a.phan else ''}: {len(cur)} câu, so với {n_de} đề {loai} (ngưỡng: đã dùng ở ≥ {a.so_lan} đề cùng nhóm).")
    for n, nhom, da, so_de in canh_bao:
        print(f"CẢNH BÁO câu {n} (nhóm {nhom}): đáp án đúng \"{da}\" đã dùng ở {len(so_de)} đề: {', '.join(so_de[:6])}{'...' if len(so_de) > 6 else ''}")
    if canh_bao:
        print("Đổi đáp án/ngữ cảnh sang chỗ chưa dùng (xem `b1_da_dung.py tao " + loai + " --ma " + a.ma_de + "`).")
    else:
        print("Không có đáp án nào trùng nhiều đề.")
    return 1 if canh_bao else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="lenh", required=True)
    t = sub.add_parser("tao")
    t.add_argument("loai", choices=["T1", "T2"])
    t.add_argument("--ma", default=None)
    t.add_argument("--so-de", default=None)
    t.add_argument("--ghi", default=None)
    k = sub.add_parser("kiem")
    k.add_argument("ma_de")
    k.add_argument("phan", nargs="?", default=None)
    k.add_argument("--so-lan", type=int, default=2)
    k.add_argument("--so-de", default=None)
    a = ap.parse_args()
    sys.exit(cmd_tao(a) if a.lenh == "tao" else cmd_kiem(a))


if __name__ == "__main__":
    main()
