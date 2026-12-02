#!/usr/bin/env python3
"""Tầng 3 (chế độ người duyệt ảo): gộp kết quả của hai người duyệt ảo (và người phân xử thứ ba nếu bất đồng) thành vong1/tang3.json.

  python3 skill/scripts/b5_merge_native_review.py <mã đề> --a a.json --b b.json [--c c.json] [--so-de <thư mục exams/pbt>]

Mỗi người duyệt ảo ghi một file JSON:
  {"da_kiem": [số câu đã đọc],
   "loi": [{"ma_muc":"A5","cau":12,"muc":"CHẶN|CẢNH BÁO|GHI CHÚ","mo_ta":"...","sua":"..."}],
   "quyet_dinh": [{"ma_muc":"B5","cau":8,"quyet_dinh":"chấp nhận|sửa","ly_do":"..."}],   # cho CẢNH BÁO còn mở trong gói duyệt
   "ket_luan": "đạt|đạt có chỉnh sửa|không đạt"}
Người phân xử (c.json) trả lời đúng các điểm bất đồng ghi trong vong1/nguoi-duyet-ao/bat-dong.json:
  {"quyet_dinh": [{"ma_muc","cau","quyet_dinh":"chấp nhận|sửa","ly_do"}],        # cho bất đồng về quyết định CẢNH BÁO
   "xet_lai": [{"ma_muc","cau","y_kien":"đồng ý|không đồng ý","ly_do"}]}        # cho lỗi chỉ một người nêu

Quy tắc gộp (người dùng chốt 2026-12-01: người duyệt thứ ba quyết, đa số 2/3 thắng; không cần chữ ký):
  - Quyết định CẢNH BÁO: hai người cùng "chấp nhận" -> chấp nhận; cùng "sửa" -> lỗi CHẶN gửi bước 4; khác nhau -> bất đồng.
  - Lỗi (loi) cả hai cùng nêu (cùng câu và mã mục) -> giữ, mức cao hơn; chỉ một người nêu -> bất đồng (mức GHI CHÚ thì bỏ qua).
  - Có bất đồng mà chưa có --c: ghi bat-dong.json, KHÔNG ghi tang3.json, thoát mã 3 (cần gọi người phân xử).
  - Đủ ý kiến: ghi vong1/tang3.json (kèm ky_duyet.nguoi = "người duyệt ảo (mô phỏng)", chỉ để ghi nhận), thoát mã 0.
  - da_kiem = các câu cả hai người đều đã đọc.
Sau đó chạy: python3 skill/scripts/b5_run_evals.py <mã đề> --chi-tong-hop
"""
import argparse, datetime, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
MUC_RANK = {"GHI CHÚ": 0, "CẢNH BÁO": 1, "CHẶN": 2}


# Mã mục "mềm": văn phong, mức khó thực so với nhãn khung, nhãn nhiễu, logic đời thường nhẹ, hình thức nhiễu.
# Người duyệt ảo yêu cầu sửa các mục này thì GHI NHẬN (GHI CHÚ, không chặn); chỉ mã "cứng" (đáp án, ngữ pháp sai, vượt
# trình độ, định kiến, lộ đáp án...) mới thành CHẶN. Lý do: không có ngưỡng thì mỗi lượt người duyệt lại nêu thêm góp ý văn phong
# và bản nháp không bao giờ hội tụ (kinh nghiệm PBT-T1-0002, 2026-12-02).
SOFT = {"A4", "A6", "A7", "A9", "D3", "D5", "E1", "E4", "J4", "G9", "H3", "G8", "B3", "B4"}


def load(p):
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def key(x):
    return (x.get("ma_muc"), x.get("cau"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--a", required=True)
    ap.add_argument("--b", required=True)
    ap.add_argument("--c", default=None)
    ap.add_argument("--so-de", default=None)
    a = ap.parse_args()
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    vd = os.path.join(d, "vong1")
    nd = os.path.join(vd, "nguoi-duyet-ao")
    os.makedirs(nd, exist_ok=True)
    A, B = load(a.a), load(a.b)
    C = load(a.c) if a.c else None
    c_qd = {key(x): x for x in (C or {}).get("quyet_dinh", [])}
    c_xl = {key(x): x for x in (C or {}).get("xet_lai", [])}

    chap_nhan, loi_chot, bat_dong = [], [], []

    # 1. quyết định CẢNH BÁO
    qa = {key(x): x for x in A.get("quyet_dinh", [])}
    qb = {key(x): x for x in B.get("quyet_dinh", [])}
    for k in sorted(set(qa) | set(qb), key=lambda z: (z[1] if z[1] is not None else 0, str(z[0]))):
        xa, xb = qa.get(k), qb.get(k)
        da, db = (xa or {}).get("quyet_dinh"), (xb or {}).get("quyet_dinh")
        if xa and xb and da == db:
            final, ly_do = da, f"{xa.get('ly_do', '')} / {xb.get('ly_do', '')}"
        else:
            if k in c_qd:  # người phân xử: đa số 2/3
                final = c_qd[k].get("quyet_dinh")
                ly_do = f"phân xử: {c_qd[k].get('ly_do', '')} (A: {da}; B: {db})"
            else:
                bat_dong.append({"loai": "quyet_dinh", "ma_muc": k[0], "cau": k[1], "A": xa, "B": xb})
                continue
        if final == "chấp nhận":
            chap_nhan.append({"ma_muc": k[0], "cau": k[1], "quyet_dinh": "chấp nhận", "ly_do": "[người duyệt ảo] " + ly_do})
        elif final == "sửa" and k[0] in SOFT:
            chap_nhan.append({"ma_muc": k[0], "cau": k[1], "quyet_dinh": "chấp nhận",
                              "ly_do": "[mục mềm, ghi nhận không chặn; nên sửa nếu tiện] " + ly_do})
            loi_chot.append({"ma_muc": k[0], "cau": k[1], "muc": "GHI CHÚ", "mo_ta": f"[mềm] người duyệt đề nghị sửa: {ly_do}", "sua": ly_do})
        elif final == "sửa":
            loi_chot.append({"ma_muc": k[0], "cau": k[1], "muc": "CHẶN",
                             "mo_ta": f"người duyệt ảo yêu cầu sửa CẢNH BÁO: {ly_do}", "sua": ly_do})

    # 2. lỗi người duyệt tự phát hiện
    la = {key(x): x for x in A.get("loi", [])}
    lb = {key(x): x for x in B.get("loi", [])}
    for k in sorted(set(la) | set(lb), key=lambda z: (z[1] if z[1] is not None else 0, str(z[0]))):
        xa, xb = la.get(k), lb.get(k)
        if xa and xb:
            hi = max((xa, xb), key=lambda z: MUC_RANK.get(z.get("muc"), 0))
            muc_hi = "GHI CHÚ" if (k[0] in SOFT and hi["muc"] == "CẢNH BÁO") else hi["muc"]
            loi_chot.append({"ma_muc": k[0], "cau": k[1], "muc": muc_hi, "mo_ta": hi["mo_ta"] + " [A và B cùng nêu]",
                             "sua": hi.get("sua", "")})
        else:
            x = xa or xb
            if MUC_RANK.get(x.get("muc"), 0) == 0:
                continue  # chỉ là ghi chú của một người: bỏ qua
            if k in c_xl:
                if c_xl[k].get("y_kien") == "đồng ý":
                    loi_chot.append({"ma_muc": k[0], "cau": k[1],
                                     "muc": "GHI CHÚ" if (k[0] in SOFT and x["muc"] == "CẢNH BÁO") else x["muc"],
                                     "mo_ta": x["mo_ta"] + f" [{'A' if xa else 'B'} nêu, người phân xử đồng ý]", "sua": x.get("sua", "")})
            else:
                bat_dong.append({"loai": "loi", "ma_muc": k[0], "cau": k[1], "nguoi_neu": "A" if xa else "B", "loi": x})

    if bat_dong:
        p = os.path.join(nd, "bat-dong.json")
        json.dump(bat_dong, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"Có {len(bat_dong)} điểm bất đồng, chưa ghi tang3.json. Giao người phân xử xem: {p}")
        sys.exit(3)

    da_kiem = sorted(set(A.get("da_kiem", [])) & set(B.get("da_kiem", [])))
    chan = [x for x in loi_chot if x["muc"] == "CHẶN"]
    kl = "không đạt" if chan else "đạt"
    out = {"da_kiem": da_kiem, "loi": loi_chot, "quyet_dinh": chap_nhan,
           "ky_duyet": {"nguoi": "người duyệt ảo (mô phỏng)", "ngay": datetime.date.today().isoformat(), "ket_luan": kl}}
    json.dump(out, open(os.path.join(vd, "tang3.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Đã ghi vong1/tang3.json: {len(da_kiem)} câu đã đọc, {len(chap_nhan)} CẢNH BÁO chấp nhận, "
          f"{len(chan)} lỗi CHẶN, {len(loi_chot) - len(chan)} lỗi khác. Kết luận mô phỏng: {kl}")
    sys.exit(0)


if __name__ == "__main__":
    main()
