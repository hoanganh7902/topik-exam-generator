#!/usr/bin/env python3
"""A2g - Sinh toan bo design-guide PBT: chung.md (TOPIK I va II), topik1-nghe/doc, topik2-nghe/doc/viet.

Nguyen tac: chi CO DINH cau truc de theo standard + cau lenh chuan + muc tieu do + diem.
Moi thu khac (chu de, tu vung, boi canh, kieu nhieu, kieu cho trong, do kho) la LINH HOAT va phai da dang hoa.

Chay: python3 a2g_build_guides.py <thu_muc_project>
Can : a2e_build_guide_topik1.py (du lieu va ham cho TOPIK I) cung thu muc.
Doc : standard/pbt/_work/topik1_*.tsv, topik2_measures.tsv, topik1_points_test.txt,
      reference-docs/item-design-docs-topik/_text/khung-danh-gia_TOPIK-I.tsv, khung-danh-gia_TOPIK-II.tsv, vocab/topics.md
Ghi : design-guide/pbt/*.md, design-guide/.samples-hash
"""
import csv
import hashlib
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import a2e_build_guide_topik1 as t1  # noqa: E402  (du lieu va ham TOPIK I)

ROOT = t1.ROOT
W = t1.W
OUT = t1.OUT

# ---------------- du lieu TOPIK II ----------------
frame2 = {(r["phan"], int(r["cau"])): r for r in csv.DictReader(
    (ROOT / "reference-docs" / "item-design-docs-topik" / "_text" / "khung-danh-gia_TOPIK-II.tsv").open(encoding="utf-8"),
    delimiter="\t")}
meas2 = list(csv.DictReader((W / "topik2_measures.tsv").open(encoding="utf-8"), delimiter="\t"))
for m in meas2:
    for k in ("q", "points", "body_chars", "opt_chars", "sents", "turns", "n_content", "n_unk", "max_level"):
        m[k] = float(m[k])
    for k in ("share_l12", "share_l34", "share_l56", "share_unk"):
        m[k] = float(m[k])
by_g2 = defaultdict(list)
for m in meas2:
    by_g2[(m["part"], m["group"])].append(m)

rng = t1.rng


def pct(rows, key):
    v = [r[key] * 100 for r in rows]
    a, b = min(v), max(v)
    return f"{a:.0f}–{b:.0f}%" if round(a) != round(b) else f"{a:.0f}%"


# ---------------- THU VIEN NHIEU (CA HAI CAP) ----------------
FAM = {
 "A": ("Phản hồi hội thoại, câu nói tiếp theo", "TOPIK I Nghe 1–6; TOPIK II Nghe 4–8", [
    ("A1", "Lặp từ khóa của câu trước nhưng đổi vị ngữ cho sai nghĩa", "hỏi \"사람이 많아요?\" → \"아니요, 사람이 좋아요\""),
    ("A2", "Sai loại thông tin", "hỏi thời gian, đáp bằng nơi chốn hoặc người"),
    ("A3", "Sai chiều khẳng định/phủ định", "\"네,\" đi với nội dung phủ định"),
    ("A4", "Sai chức năng giao tiếp", "đáp lời an ủi bằng lời cảm ơn; đáp lời đề nghị bằng lời chào"),
    ("A5", "Sai thì hoặc ngôi", "hỏi quá khứ, đáp hiện tại"),
    ("A6", "Đúng ngữ pháp nhưng không liên quan tình huống", ""),
    ("A7", "Lặp lại một ý đã nói trong hội thoại thay vì nối tiếp", "chỉ dùng cho TOPIK II")]),
 "B": ("Địa điểm, chủ đề, phạm trù, tình huống, vai", "TOPIK I Nghe 7–14, 27; Đọc 31–33, 52; TOPIK II Nghe 23, 29, 33, 35, 43; Đọc 5–8", [
    ("B1", "Cùng nhóm nghĩa nhưng không khớp từ khóa", "đáp án là bưu điện, nhiễu là hiệu thuốc, hiệu sách, chợ"),
    ("B2", "Lấy một từ phụ trong nội dung làm phương án", ""),
    ("B3", "Phạm trù quá rộng hoặc quá hẹp so với nội dung", ""),
    ("B4", "Phạm trù của chi tiết khác trong nội dung", "nói về tên nhưng chọn \"gia đình\""),
    ("B5", "Gần âm hoặc gần nghĩa dễ nhầm", "chỉ dùng cho Nghe"),
    ("B6", "Vai hoặc hành động của nhân vật khác trong nội dung", "chỉ dùng cho câu hỏi về tình huống, vai (TOPIK II)")]),
 "C": ("Nội dung khớp, chi tiết", "TOPIK I Nghe 17–21, 26, 28, 30; Đọc 43–45, 50, 54, 56, 60, 62, 64, 66, 68, 70; TOPIK II mọi câu \"chọn nội dung khớp\" (Nghe 13–16, 22, 24, 26, 28, 30, 34, 36, 38, 40, 42, 44, 45, 47, 49; Đọc 9–12, 22, 24, 32–34, 43, 47, 50)", [
    ("C1", "Đảo chủ thể", "nam ↔ nữ; người này ↔ người kia"),
    ("C2", "Chi tiết có thật nhưng gán sai nhân vật hoặc sự kiện", ""),
    ("C3", "Trái với nội dung", "phủ định hoặc ngược lại"),
    ("C4", "Thông tin không được nhắc tới", ""),
    ("C5", "Đổi số liệu, thời gian, địa điểm hoặc đối tượng", ""),
    ("C6", "Khái quát quá mức hoặc tuyệt đối hóa", "\"luôn\", \"tất cả\""),
    ("C7", "Suy diễn sai từ một chi tiết", ""),
    ("C8", "Đảo quan hệ nguyên nhân – kết quả hoặc thứ tự", "chỉ dùng cho TOPIK II")]),
 "D": ("Ý chính, chủ đề", "TOPIK I Nghe 22–24; Đọc 46–48; TOPIK II Nghe 17–21, 25, 31, 37, 41; Đọc 20, 35–38, 45", [
    ("D1", "Chi tiết đúng nhưng không phải ý chính", ""),
    ("D2", "Ý của nhân vật hoặc người nói khác", ""),
    ("D3", "Trái với quan điểm của người nói hoặc người viết", ""),
    ("D4", "Quá hẹp hoặc quá rộng so với ý chính", ""),
    ("D5", "Dùng từ khóa của nội dung nhưng suy ra ý sai", ""),
    ("D6", "Ý chính của đoạn trước hoặc của một ví dụ minh họa", "chỉ dùng cho TOPIK II")]),
 "E": ("Mục đích, lý do, ý đồ", "TOPIK I Nghe 25, 29; Đọc 63; TOPIK II Nghe 27, 35; Đọc 48", [
    ("E1", "Mục đích hoặc lý do cùng chủ đề nhưng khác nội dung", ""),
    ("E2", "Mục đích hoặc lý do của nhân vật khác", ""),
    ("E3", "Hệ quả hoặc kết quả thay vì mục đích, lý do", ""),
    ("E4", "Mục đích gần nghĩa nhưng khác loại văn bản", "알려 주려고 / 안내하려고 / 확인하려고"),
    ("E5", "Ý có trong nội dung nhưng chỉ là chi tiết phụ", "")]),
 "F": ("Điền chỗ trống", "TOPIK I Đọc 34–39 và câu đầu của các nhóm 49–56, 61–62, 65–70; TOPIK II Đọc 1–2, 16–19, 21, 28–31, 44, 49", [
    ("F1", "Cùng từ loại, đúng ngữ pháp, sai nghĩa theo văn cảnh", "듭니다 / 납니다 / 옵니다 / 잡니다"),
    ("F2", "Đúng nghĩa nhưng sai hình thức", "trợ từ, vĩ tố hoặc dạng chia sai chức năng"),
    ("F3", "Sai quan hệ logic với câu trước và sau", "liên từ hoặc vĩ tố nối ngược nghĩa"),
    ("F4", "Gần nghĩa nhưng khác phạm vi hoặc sắc thái", ""),
    ("F5", "Từ có trong đoạn nhưng không hợp vị trí", ""),
    ("F6", "Đối nghĩa", ""),
    ("F7", "Đúng một vế nhưng mâu thuẫn với phần còn lại của câu hoặc của đoạn", "chỉ dùng cho chỗ trống là cụm hoặc mệnh đề")]),
 "G": ("Sắp xếp câu", "TOPIK I Đọc 57–58; TOPIK II Đọc 13–15", [
    ("G1", "Đảo một cặp câu liền kề", ""),
    ("G2", "Đặt câu có liên từ hoặc đại từ chỉ định ở đầu", ""),
    ("G3", "Đảo quan hệ nguyên nhân – kết quả", ""),
    ("G4", "Đảo mạch thời gian", "")]),
 "H": ("Chèn câu", "TOPIK I Đọc 59; TOPIK II Đọc 39–41", [
    ("H1", "Vị trí đứng trước câu có liên từ hoặc đại từ đối chiếu", ""),
    ("H2", "Vị trí cắt giữa cặp nguyên nhân – kết quả", ""),
    ("H3", "Vị trí chấp nhận được về nghĩa chung nhưng đứt tiền ngữ của đại từ", "")]),
 "I": ("Chọn nội dung KHÔNG khớp", "TOPIK I Đọc 40–42 (ba phương án khớp, một phương án sai)", [
    ("I1", "Phương án sai đổi giờ hoặc ngày", ""),
    ("I2", "Phương án sai đổi địa điểm", ""),
    ("I3", "Phương án sai đổi giá hoặc số lượng", ""),
    ("I4", "Phương án sai đổi đối tượng hoặc điều kiện", ""),
    ("I5", "Phương án sai nêu mục không có trong văn bản", "")]),
 "J": ("Chọn tranh, đồ thị", "TOPIK I Nghe 15–16; TOPIK II Nghe 1–3", [
    ("J1", "Tranh sai hành động", ""),
    ("J2", "Tranh sai địa điểm hoặc bối cảnh", ""),
    ("J3", "Tranh sai đối tượng hoặc số người", ""),
    ("J4", "Tranh sai đồ vật", ""),
    ("J5", "Đồ thị hoặc bảng sai số liệu, thứ hạng hoặc xu hướng", "chỉ dùng cho đồ thị")]),
 "K": ("Thái độ, tâm trạng, cách nói", "TOPIK II Nghe 32, 46, 48, 50; Đọc 23, 42, 46", [
    ("K1", "Thái độ hoặc tâm trạng trái ngược", ""),
    ("K2", "Cảm xúc đúng hướng nhưng sai mức độ", "quá mạnh hoặc quá nhẹ"),
    ("K3", "Thái độ của nhân vật hoặc người nói khác", ""),
    ("K4", "Cảm xúc chung chung hợp với tình huống nhưng không khớp ngữ cảnh cụ thể", ""),
    ("K5", "Cách nói sai (chỉ trích ↔ giải thích ↔ so sánh ↔ đề xuất)", "dùng cho câu hỏi về cách nói")]),
 "L": ("Tiêu đề bài báo", "TOPIK II Đọc 25–27", [
    ("L1", "Chỉ nêu một phần nội dung của tiêu đề", ""),
    ("L2", "Suy diễn vượt quá tiêu đề", ""),
    ("L3", "Hiểu sai từ then chốt hoặc nghĩa bóng của tiêu đề", ""),
    ("L4", "Đảo quan hệ hoặc chiều biến đổi", "tăng ↔ giảm, nguyên nhân ↔ kết quả")]),
 "M": ("Từ hoặc cấu trúc gần nghĩa", "TOPIK II Đọc 3–4", [
    ("M1", "Gần nghĩa nhưng khác sắc thái hoặc mức độ", ""),
    ("M2", "Nghĩa khác của một từ đa nghĩa", ""),
    ("M3", "Phản nghĩa hoặc nghĩa đối lập một phần", ""),
    ("M4", "Cùng từ gốc nhưng khác nghĩa ngữ pháp", "")]),
 "N": ("Hành động tiếp theo, nội dung trước hoặc sau", "TOPIK II Nghe 9–12, 39", [
    ("N1", "Hành động đã làm xong hoặc đã được nhắc ở trước", ""),
    ("N2", "Hành động của người khác", ""),
    ("N3", "Hành động đã bị từ chối hoặc thay đổi trong hội thoại", ""),
    ("N4", "Hành động không liên quan đến kết luận cuối", ""),
    ("N5", "Nội dung đã được nói trong chính đoạn hội thoại thay vì nội dung trước hoặc sau", "")]),
}
t1.FAM = FAM  # de t1.section dung thu vien moi


# ---------------- ham chung ----------------
def pts2(a, b, part):
    return ", ".join(str(int(frame2[(part, q)]["diem"])) for q in range(a, b + 1))


def limits2(rows, nghe, img):
    if img:
        s = "nội dung là hình hoặc biểu mẫu (không tính chữ)"
    else:
        bmin, bmax = min(r["body_chars"] for r in rows), max(r["body_chars"] for r in rows)
        s = f"nội dung {rng(rows, 'body_chars')} chữ Hàn"
        if bmin == 0 and bmax > 0:
            s += " (câu có nội dung là hình không tính chữ)"
        if nghe and rows[0]["turns"] > 0:
            s += f", {rng(rows, 'turns')} lượt thoại"
        elif not nghe and rows[0]["sents"] > 0:
            s += f", {rng(rows, 'sents')} câu"
    if max(r["opt_chars"] for r in rows) > 0:
        s += f"; mỗi phương án trung bình {rng(rows, 'opt_chars')} chữ"
    else:
        s += "; phương án là hình"
    s += f"; từ vựng: cấp 1–2 chiếm {pct(rows, 'share_l12')}, cấp 5–6 tối đa {max(r['share_l56'] for r in rows) * 100:.0f}%, từ ngoài kho tối đa {int(max(r['n_unk'] for r in rows))} từ mỗi câu"
    t = None if img else t1.tiers(rows)
    return s + (f". Khoảng chia độ dài: {t}" if t else "") + "."


def section2(a, b, spec, part):
    nghe = part == "nghe"
    rows = by_g2[(part, f"{a}-{b}")]
    img = bool(spec.get("img"))
    L = [f"### Câu {a}–{b}: {spec['title']}", ""]
    L.append(f"- **Câu lệnh chuẩn (giữ nguyên):** {spec['cmd']}")
    goals = [(q, frame2[(part, q)]["muc_tieu_vi"], frame2[(part, q)]["loai_cau_vi"], frame2[(part, q)]["muc_tieu_danh_gia"],
              frame2[(part, q)]["loai_cau"]) for q in range(a, b + 1)]
    if len({(g[3], g[4]) for g in goals}) == 1:
        L.append(f"- **Đo (cố định):** {goals[0][1]}; dạng câu: {goals[0][2]}.")
    else:
        for g in goals:
            L.append(f"- **Câu {g[0]} (cố định):** {g[1]}; dạng câu: {g[2]}.")
    L.append(f"- **Điểm (cố định):** {pts2(a, b, part)}.")
    L.append("- **Bắt buộc của dạng câu:** " + " ".join(spec["fixed"]))
    L.append("- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**")
    L += [f"  - {x}" for x in spec["flex"]]
    L.append(f"- **Giới hạn:** {limits2(rows, nghe, img)}")
    L.append(f"- **Họ phương án nhiễu áp dụng:** {t1.fam_line(spec['fam'])}. Rút chiến lược theo quy tắc ở `chung.md`, không gắn với số câu.")
    L.append("- **Đòn bẩy độ khó (chọn bậc cho từng câu theo phân bố của đề):** " + " ".join(spec["levers"]))
    L.append("")
    return L


# ---------------- TOPIK II: NGHE ----------------
SRC_NOTE = "Mỗi nhóm câu mở đầu có câu giới thiệu loại nội dung (다음은 교양 프로그램/대담/강연/다큐멘터리입니다. 잘 듣고 물음에 답하십시오.) theo bảng khung; giữ nguyên câu giới thiệu."
N2 = {
 (1, 3): dict(title="Chọn tranh hoặc đồ thị khớp", cmd="다음을 듣고 가장 알맞은 그림 또는 그래프를 고르십시오.", fam="J",
   fixed=["Câu 1–2: hội thoại nhiều lượt về một tình huống, 4 phương án là 4 tranh. Câu 3: bản tin đọc số liệu (khảo sát, thống kê), 4 phương án là 4 đồ thị hoặc bảng. Phương án là hình; bản nháp mô tả hình bằng chữ (với đồ thị: bảng số liệu đầy đủ) để dựng ở bước 6."],
   flex=["Bối cảnh tranh (bệnh viện, nhà, cửa hàng, cơ quan...) và nhân vật; hai câu tranh dùng hai bối cảnh khác nhau.", "Loại đồ thị (cột, tròn, đường, bảng) và chủ đề thống kê; số đối tượng so sánh."],
   levers=["Số chi tiết phân biệt các tranh.", "Với đồ thị: số đối tượng so sánh và có xu hướng biến đổi (tăng, giảm, thứ hạng) hay không."]),
 (4, 8): dict(title="Chọn câu nói tiếp theo", cmd="다음을 듣고 이어질 수 있는 말로 가장 알맞은 것을 고르십시오.", fam="A",
   fixed=["Hội thoại 2–3 lượt, lời của người thứ hai hoặc thứ ba để trống (`____`); 4 phương án là câu nói tiếp theo."],
   flex=["Chức năng giao tiếp (an ủi, từ chối, đề nghị, khuyên, cảm ơn, xin lỗi, hỏi ý kiến, nhắc nhở...); mỗi câu trong nhóm một chức năng khác nhau.", "Mức thân mật hoặc trang trọng, người nói (nam hay nữ), bối cảnh.", "Hình thức câu đáp (câu hỏi, câu trần thuật, đề nghị) tùy chọn."],
   levers=["Độ gián tiếp của ý định cần nối tiếp.", "Độ gần của 4 phương án (cùng chức năng hay khác chức năng).", "Độ dài hội thoại."]),
 (9, 12): dict(title="Chọn hành động tiếp theo của người nữ", cmd="다음을 듣고 여자가 이어서 할 행동으로 가장 알맞은 것을 고르십시오.", fam="N",
   fixed=["Hội thoại nam và nữ nhiều lượt, kết thúc bằng một quyết định hoặc thỏa thuận; câu hỏi luôn về **hành động người nữ sẽ làm tiếp**; 4 phương án là hành động ngắn."],
   flex=["Bối cảnh, vật và việc cần làm; trong hội thoại có thể có đề xuất, từ chối, đổi ý rồi mới thống nhất (không bắt buộc).", "Vị trí của hành động đúng trong chuỗi các hành động được nhắc đến."],
   levers=["Số lần đổi ý trong hội thoại.", "Hành động cuối nói rõ (dễ) hay phải suy từ kết luận (khó)."]),
 (13, 16): dict(title="Chọn nội dung khớp: bốn loại nguồn", cmd="다음을 듣고 들은 내용과 같은 것을 고르십시오.", fam="C",
   fixed=["Bốn câu theo bốn loại nguồn cố định của khung: hội thoại (13), thông báo hoặc lời nhắn (14), bản tin (15), phỏng vấn (16). 4 phương án là mệnh đề; đúng một phương án khớp."],
   flex=["Nội dung, chủ đề, bối cảnh cụ thể của từng nguồn; chi tiết đúng nằm ở đầu, giữa hay cuối; hình thức mệnh đề."],
   levers=["Độ dài nguồn.", "Chi tiết nói trực tiếp (dễ) hay diễn đạt lại, kết hợp (khó).", "Độ gần của nhiễu với đáp án."]),
 (17, 20): dict(title="Chọn ý chính của người nam", cmd="다음을 듣고 남자의 중심 생각으로 가장 알맞은 것을 고르십시오.", fam="D",
   fixed=["Câu 17–19: hội thoại nam và nữ; câu 20: phỏng vấn. Câu hỏi luôn về **ý chính của người nam**; 4 phương án là mệnh đề một câu."],
   flex=["Chủ đề (cuộc sống, xã hội, gia đình, công việc, quan niệm); cách người nam thể hiện quan điểm (đồng ý, phản đối, khuyên, bác bỏ).", "Ai là người mở lời, người còn lại có quan điểm đối lập hay đồng thuận."],
   levers=["Ý chính nói thẳng (dễ) hay phải suy từ lý do (khó).", "Quan điểm đối lập của người nữ làm nhiễu."]),
 (21, 22): dict(title="Hội thoại: ý chính và chi tiết", cmd="다음을 듣고 물음에 답하십시오. (21. 남자의 중심 생각으로 가장 알맞은 것을 고르십시오. / 22. 들은 내용과 같은 것을 고르십시오.)", fam="D+C",
   fixed=["Một hội thoại nhiều lượt (đối thoại công việc, nhà trường, cơ quan). Câu 21 hỏi ý chính của người nam; câu 22 chọn nội dung khớp."],
   flex=["Chủ đề, bối cảnh, quan hệ hai người; kiểu quyết định hoặc bàn bạc."],
   levers=["Độ dài và số lượt thoại.", "Ý chính nằm sau phần bác bỏ một đề xuất (khó)."]),
 (23, 24): dict(title="Hội thoại: tình huống và chi tiết", cmd="다음을 듣고 물음에 답하십시오. (23. 남자가 무엇을 하고 있는지 고르십시오. / 24. 들은 내용과 같은 것을 고르십시오.)", fam="B+C",
   fixed=["Một hội thoại nhiều lượt. Câu 23 hỏi người nam đang làm gì (hành động giao tiếp: hỏi thông tin, đặt chỗ, nhờ giúp, phàn nàn...); câu 24 chọn nội dung khớp."],
   flex=["Hành động giao tiếp và bối cảnh (điện thoại, quầy dịch vụ, cơ quan, cửa hàng...)."],
   levers=["Hành động giao tiếp nói rõ hay phải suy từ cả hội thoại.", "Độ dài hội thoại."]),
 (25, 26): dict(title="Phỏng vấn: ý chính và chi tiết", cmd="다음을 듣고 물음에 답하십시오. (25. 남자의 중심 생각으로 가장 알맞은 것을 고르십시오. / 26. 들은 내용과 같은 것을 고르십시오.)", fam="D+C",
   fixed=["Một **cuộc phỏng vấn** (người nữ hỏi, người nam trả lời). Câu 25 hỏi ý chính của người nam; câu 26 chọn nội dung khớp."],
   flex=["Chủ đề của người được phỏng vấn (doanh nghiệp, hoạt động xã hội, văn hóa, giáo dục, sức khỏe...), số liệu hay ví dụ minh họa."],
   levers=["Độ dài và mật độ thông tin.", "Ý chính ngầm sau các ví dụ (khó)."]),
 (27, 28): dict(title="Hội thoại: ý đồ và chi tiết", cmd="다음을 듣고 물음에 답하십시오. (27. 남자가 말하는 의도로 알맞은 것을 고르십시오. / 28. 들은 내용과 같은 것을 고르십시오.)", fam="E+C",
   fixed=["Một hội thoại nhiều lượt. Câu 27 hỏi ý đồ lời nói của người nam (phàn nàn, đề nghị, giải thích, thuyết phục...); 4 phương án là vế mục đích, kết thúc bằng ~기 위해(서) hoặc ~려고. Câu 28 chọn nội dung khớp."],
   flex=["Ý đồ và bối cảnh (công việc, đời sống, nhà trường)."],
   levers=["Ý đồ nói trực tiếp hay phải suy từ giọng điệu và lập luận.", "Độ dài hội thoại."]),
 (29, 30): dict(title="Phỏng vấn: người nam là ai và chi tiết", cmd="다음을 듣고 물음에 답하십시오. (29. 남자가 누구인지 고르십시오. / 30. 들은 내용과 같은 것을 고르십시오.)", fam="B+C",
   fixed=["Một **cuộc phỏng vấn** với một chuyên gia hoặc người làm một nghề đặc thù. Câu 29 hỏi nghề hoặc vai của người nam (4 phương án là cụm danh từ mô tả nghề); câu 30 chọn nội dung khớp."],
   flex=["Nghề hoặc vai và lĩnh vực (y tế, nông nghiệp, môi trường, nghệ thuật, kỹ thuật, giáo dục...); không nêu tên nghề trực tiếp ở lượt đầu."],
   levers=["Nghề được mô tả qua hoạt động (khó) hay có từ khóa trực tiếp (dễ).", "Độ dài."]),
 (31, 32): dict(title="Tranh luận: ý chính và thái độ", cmd="다음을 듣고 물음에 답하십시오. (31. 남자의 중심 생각으로 가장 알맞은 것을 고르십시오. / 32. 남자의 태도로 가장 알맞은 것을 고르십시오.)", fam="D+K",
   fixed=["Một cuộc **tranh luận** giữa người nam và người nữ có quan điểm khác nhau về một vấn đề xã hội. Câu 31 hỏi ý chính của người nam; câu 32 hỏi thái độ của người nam (cách tham gia tranh luận)."],
   flex=["Vấn đề tranh luận (giá cả, chính sách, quy định, thói quen xã hội); người nào mở lời; mức độ gay gắt của tranh luận."],
   levers=["Độ dài và số vòng đối đáp.", "Thái độ thể hiện rõ (dễ) hay phải suy từ cách nói (khó)."]),
 (33, 34): dict(title="Bài giảng: chủ đề và chi tiết", cmd="다음을 듣고 물음에 답하십시오. (33. 무엇에 대한 내용인지 알맞은 것을 고르십시오. / 34. 들은 내용과 같은 것을 고르십시오.)", fam="B+C",
   fixed=["Một **bài giảng** hoặc bài nói chuyện một người. Câu 33 hỏi nội dung nói về điều gì (4 phương án là cụm danh từ); câu 34 chọn nội dung khớp."],
   flex=["Lĩnh vực (ngôn ngữ, lịch sử, địa lý, khoa học, văn hóa, xã hội); có ví dụ minh họa hay không."],
   levers=["Độ dài.", "Chủ đề nêu thẳng ở đầu (dễ) hay phải tổng hợp (khó)."]),
 (35, 36): dict(title="Lời chào chính thức: việc đang làm và chi tiết", cmd="다음을 듣고 물음에 답하십시오. (35. 남자가 무엇을 하고 있는지 고르십시오. / 36. 들은 내용과 같은 것을 고르십시오.)", fam="E+C",
   fixed=["Một **bài phát biểu chính thức** (khai mạc, chào mừng, trao giải...). Câu 35 hỏi người nam đang làm gì (4 phương án là hành động nói như nhấn mạnh, chúc mừng, giới thiệu...); câu 36 chọn nội dung khớp."],
   flex=["Dịp và đối tượng (sinh viên mới, nhân viên, khách mời); thông điệp chính (nhấn mạnh, đề nghị, tri ân)."],
   levers=["Việc đang làm nêu thẳng hay phải suy từ cả bài.", "Độ dài."]),
 (37, 38): dict(title="Chương trình giáo dưỡng: ý chính và chi tiết", cmd="다음을 듣고 물음에 답하십시오. (37. 여자의 중심 생각으로 가장 알맞은 것을 고르십시오. / 38. 들은 내용과 같은 것을 고르십시오.)", fam="D+C",
   fixed=[SRC_NOTE + " Dạng **chương trình giáo dưỡng** (người dẫn và chuyên gia). Câu 37 hỏi ý chính của người nữ; câu 38 chọn nội dung khớp."],
   flex=["Chủ đề giáo dưỡng (sức khỏe, kinh tế, tâm lý, thói quen, công nghệ đời sống)."],
   levers=["Độ dài.", "Ý chính nằm ở lời khuyên cuối hay phải suy."]),
 (39, 40): dict(title="Đối thoại chuyên đề: nội dung trước hoặc sau và chi tiết", cmd="다음을 듣고 물음에 답하십시오. (39. 이 대화 뒤에 이어질 내용으로 가장 알맞은 것을 고르십시오. 또는 이 대화 전의 내용으로 가장 알맞은 것을 고르십시오. / 40. 들은 내용과 같은 것을 고르십시오.)", fam="N+C",
   fixed=[SRC_NOTE + " Dạng **đối thoại chuyên đề (대담)** giữa người dẫn và khách mời về một chính sách hoặc sự kiện. Câu 39 hỏi nội dung nói **trước** hoặc **sau** đoạn nghe (chọn một trong hai cách hỏi); câu 40 chọn nội dung khớp."],
   flex=["Chính sách hoặc sự kiện; câu 39 hỏi trước hay hỏi sau (ngẫu nhiên)."],
   levers=["Độ dài và mật độ thông tin.", "Nội dung kế tiếp được báo trước bằng cụm dẫn (dễ) hay phải suy (khó)."]),
 (41, 42): dict(title="Bài giảng: nội dung chính và chi tiết", cmd="다음을 듣고 물음에 답하십시오. (41. 이 강연의 중심 내용으로 가장 알맞은 것을 고르십시오. / 42. 들은 내용과 같은 것을 고르십시오.)", fam="D+C",
   fixed=[SRC_NOTE + " Dạng **bài giảng**. Câu 41 hỏi nội dung chính; câu 42 chọn nội dung khớp."],
   flex=["Lĩnh vực (nghệ thuật, khoa học, lịch sử, tâm lý, xã hội); có ví dụ hoặc thuật ngữ chuyên môn."],
   levers=["Độ dài.", "Số thuật ngữ và mức trừu tượng của chủ đề."]),
 (43, 44): dict(title="Phim tài liệu: chủ đề và chi tiết", cmd="다음을 듣고 물음에 답하십시오. (43. 무엇에 대한 내용인지 알맞은 것을 고르십시오. / 44. ~로/으로 맞는 것을 고르십시오.)", fam="B+C",
   fixed=[SRC_NOTE + " Dạng **phim tài liệu** (người dẫn một người, giọng thuyết minh). Câu 43 hỏi nội dung nói về điều gì; câu 44 hỏi một đặc điểm của đối tượng được nói đến (chọn nội dung khớp)."],
   flex=["Đối tượng (động vật, thực vật, hiện tượng tự nhiên, di sản, nghề truyền thống); lối dẫn dắt (đặt câu hỏi, kể chuyện)."],
   levers=["Độ dài.", "Đối tượng được nêu thẳng hay phải gộp từ nhiều chi tiết."]),
 (45, 46): dict(title="Bài giảng: chi tiết và cách nói", cmd="다음을 듣고 물음에 답하십시오. (45. 들은 내용과 같은 것을 고르십시오. / 46. 여자의 태도로 알맞은 것을 고르십시오. 또는 여자가 말하는 방식으로 알맞은 것을 고르십시오.)", fam="C+K",
   fixed=[SRC_NOTE + " Dạng **bài giảng**. Câu 45 chọn nội dung khớp; câu 46 hỏi thái độ hoặc cách nói của người nữ (chọn một trong hai cách hỏi)."],
   flex=["Lĩnh vực và ví dụ; cách nói của người giảng (giải thích bằng ví dụ, so sánh, chỉ trích, phân tích dữ liệu, đề xuất)."],
   levers=["Độ dài và mật độ thông tin.", "Cách nói thể hiện qua cụm dẫn rõ (dễ) hay chỉ qua cấu trúc bài nói (khó)."]),
 (47, 48): dict(title="Đối thoại chuyên đề: chi tiết và thái độ", cmd="다음을 듣고 물음에 답하십시오. (47. 들은 내용과 같은 것을 고르십시오. / 48. 남자의 태도로 알맞은 것을 고르십시오. 또는 남자가 말하는 방식으로 알맞은 것을 고르십시오.)", fam="C+K",
   fixed=[SRC_NOTE + " Dạng **đối thoại chuyên đề**. Câu 47 chọn nội dung khớp; câu 48 hỏi thái độ hoặc cách nói của người nam."],
   flex=["Vấn đề xã hội hoặc kinh tế được thảo luận; người nam bảo lưu, phản biện, đồng ý hay lo ngại (thái độ ngẫu nhiên)."],
   levers=["Độ dài.", "Thái độ thể hiện qua từ chỉ lập trường (dễ) hay qua cấu trúc lập luận (khó)."]),
 (49, 50): dict(title="Bài giảng: chi tiết và thái độ", cmd="다음을 듣고 물음에 답하십시오. (49. 들은 내용과 같은 것을 고르십시오. / 50. 남자의 태도로 알맞은 것을 고르십시오. 또는 남자가 말하는 방식으로 알맞은 것을 고르십시오.)", fam="C+K",
   fixed=[SRC_NOTE + " Dạng **bài giảng** dài nhất của phần Nghe. Câu 49 chọn nội dung khớp; câu 50 hỏi thái độ hoặc cách nói của người nói."],
   flex=["Lĩnh vực (lịch sử, xã hội, chính sách, khoa học); thái độ (đề xuất, cảnh báo, phân tích, kỳ vọng)."],
   levers=["Độ dài (gần cận trên của giới hạn là khó).", "Mức trừu tượng của chủ đề và số thuật ngữ."]),
}

# ---------------- TOPIK II: DOC ----------------
D2 = {
 (1, 2): dict(title="Điền vào chỗ trống: ngữ pháp", cmd="( )에 들어갈 말로 가장 알맞은 것을 고르십시오.", fam="F",
   fixed=["Một câu (hai mệnh đề) có **đúng một chỗ trống ( )**; 4 phương án cùng một gốc từ với các vĩ tố hoặc cấu trúc khác nhau, hoặc các từ cùng loại."],
   flex=["Cấu trúc ngữ pháp được kiểm tra (mục đích, điều kiện, nhượng bộ, nguyên nhân, dự đoán...); chủ đề và bối cảnh câu; hai câu trong nhóm kiểm tra hai cấu trúc khác nhau."],
   levers=["Mức phổ biến của cấu trúc.", "Độ gần nghĩa của các vĩ tố nhiễu."]),
 (3, 4): dict(title="Chọn cấu trúc hoặc từ gần nghĩa", cmd="밑줄 친 부분과 의미가 가장 비슷한 것을 고르십시오.", fam="M",
   fixed=["Một câu có **phần gạch chân** (một cấu trúc ngữ pháp hoặc cụm từ); 4 phương án là cấu trúc hoặc cụm từ thay thế; đúng một phương án giữ nguyên nghĩa."],
   flex=["Cấu trúc gạch chân (suy đoán, mục đích, nhượng bộ, so sánh, thành ngữ...); chủ đề câu; hai câu trong nhóm dùng hai kiểu cấu trúc khác nhau."],
   levers=["Mức phổ biến của cấu trúc gạch chân.", "Độ gần nghĩa của các phương án nhiễu."]),
 (5, 8): dict(title="Quảng cáo và thông báo: chọn chủ đề", cmd="다음은 무엇에 대한 글인지 고르십시오.", fam="B", img=True,
   fixed=["Văn bản **dạng hình** ngắn: quảng cáo (câu 5–7) và thông báo (câu 8); 4 phương án là danh từ chỉ sản phẩm hoặc dịch vụ; đáp án là đối tượng được quảng cáo hoặc thông báo. Bản nháp ghi nội dung hình bằng chữ để dựng ở bước 6."],
   flex=["Sản phẩm, dịch vụ hoặc sự kiện được nói tới; kiểu quảng cáo (khẩu hiệu, mô tả tính năng); hình thức thông báo (sự kiện, nội quy, lịch)."],
   levers=["Sản phẩm gợi bằng tính năng (khó) hay có từ khóa trực tiếp (dễ).", "Số phương án nhiễu cùng nhóm đồ vật."]),
 (9, 12): dict(title="Thông báo, bảng biểu, bài báo: chọn nội dung khớp", cmd="다음 글 또는 그래프의 내용과 같은 것을 고르십시오.", fam="C",
   fixed=["Bốn câu theo bốn loại văn bản cố định của khung: thông báo (9), bảng biểu hoặc đồ thị (10), bài báo (11–12). Thông báo và đồ thị là hình; bản nháp ghi nội dung bằng chữ và bảng số liệu để dựng ở bước 6. 4 phương án là mệnh đề; đúng một phương án khớp."],
   flex=["Nội dung và chủ đề từng văn bản; loại đồ thị và số liệu; lĩnh vực bài báo.", "Kiểu chi tiết cần đối chiếu (số liệu, thứ hạng, thời gian, điều kiện)."],
   levers=["Số đối tượng và số liệu trong đồ thị hoặc thông báo.", "Chi tiết nói trực tiếp hay phải tính toán, so sánh."]),
 (13, 15): dict(title="Sắp xếp các câu theo thứ tự đúng", cmd="다음을 순서에 맞게 배열한 것을 고르십시오.", fam="G",
   fixed=["Bốn câu đánh dấu **(가)(나)(다)(라)** được đảo thứ tự; 4 phương án là 4 hoán vị. Thứ tự đúng xác định bằng liên từ, đại từ chỉ định, mạch thời gian hoặc nguyên nhân."],
   flex=["Chủ đề (khoa học đời sống, xã hội, văn hóa); loại mạch (thời gian, nguyên nhân – kết quả, đối lập, định nghĩa – ví dụ); câu nào làm câu đầu; ba câu trong nhóm dùng ba kiểu mạch khác nhau."],
   levers=["Câu mở đầu rõ (dễ) hay phải suy từ đại từ chỉ định (khó).", "Số hoán vị nhiễu chỉ khác đáp án một cặp."]),
 (16, 18): dict(title="Điền vào chỗ trống: cụm hoặc mệnh đề", cmd="( )에 들어갈 말로 가장 알맞은 것을 고르십시오.", fam="F",
   fixed=["Một đoạn văn có **đúng một chỗ trống ( )**; 4 phương án là cụm hoặc mệnh đề; đúng một phương án hợp với toàn đoạn."],
   flex=["Chủ đề (khoa học, tâm lý, xã hội, văn hóa); vị trí chỗ trống (giữa đoạn, trước kết luận); chức năng của chỗ trống (nêu nguyên nhân, đối lập, ví dụ, kết luận); ba câu trong nhóm dùng ba chức năng khác nhau."],
   levers=["Độ dài đoạn.", "Chỗ trống cần cả đoạn (khó) hay chỉ câu liền kề (dễ).", "Độ gần của các cụm nhiễu."]),
 (19, 20): dict(title="Điền chỗ trống (liên từ) và chọn chủ đề", cmd="19. ( )에 들어갈 말로 가장 알맞은 것을 고르십시오. / 20. 윗글의 주제로 가장 알맞은 것을 고르십시오.", fam="F+D",
   fixed=["Một đoạn văn dài hơn; câu 19 có **một chỗ trống**; câu 20 hỏi chủ đề của đoạn (4 phương án là câu khái quát)."],
   flex=["Chủ đề; loại chỗ trống ở câu 19 (liên từ hoặc cụm); luận điểm chính nằm ở đầu hay cuối đoạn."],
   levers=["Độ dài đoạn.", "Chủ đề nêu thẳng (dễ) hay phải khái quát (khó)."]),
 (21, 22): dict(title="Điền chỗ trống (thành ngữ hoặc cụm) và chi tiết", cmd="21. ( )에 들어갈 말로 가장 알맞은 것을 고르십시오. / 22. 윗글의 내용과 같은 것을 고르십시오.", fam="F+C",
   fixed=["Một đoạn văn; câu 21 có **một chỗ trống** (thường là thành ngữ, quán ngữ hoặc cụm vị ngữ); câu 22 chọn nội dung khớp."],
   flex=["Chủ đề; kiểu chỗ trống (thành ngữ, cụm vị ngữ, mệnh đề)."],
   levers=["Độ phổ biến của thành ngữ hoặc cụm.", "Độ dài đoạn."]),
 (23, 24): dict(title="Tùy bút: tâm trạng và chi tiết", cmd="23. 밑줄 친 부분에 나타난 ‘나’의 심정으로 가장 알맞은 것을 고르십시오. / 24. 윗글의 내용과 같은 것을 고르십시오.", fam="K+C",
   fixed=["Một đoạn **tùy bút** kể một trải nghiệm của người xưng \"나\", có **một phần gạch chân** (hành động hoặc lời nói). Câu 23 hỏi tâm trạng của \"나\" ở phần gạch chân (4 phương án là 4 từ chỉ cảm xúc); câu 24 chọn nội dung khớp."],
   flex=["Sự kiện kể lại (gia đình, bạn bè, công việc); cảm xúc cần suy (hối hận, nhẹ nhõm, xấu hổ, biết ơn...); từ cảm xúc ở phương án."],
   levers=["Cảm xúc được suy từ hành động (khó) hay có từ gợi ý ở câu liền kề (dễ).", "Độ dài đoạn."]),
 (25, 27): dict(title="Tiêu đề bài báo: chọn câu giải thích", cmd="다음 신문 기사의 제목을 가장 잘 설명한 것을 고르십시오.", fam="L",
   fixed=["Một **tiêu đề bài báo** cô đọng; 4 phương án là câu giải thích đầy đủ nội dung tiêu đề; đúng một phương án."],
   flex=["Lĩnh vực (kinh tế, xã hội, văn hóa, thể thao, thời tiết, giáo dục); cách nén tiêu đề (ẩn dụ, lược bỏ, cụm danh từ, dấu câu đặc biệt); ba câu trong nhóm dùng ba lĩnh vực khác nhau."],
   levers=["Mức nén và nghĩa bóng của tiêu đề.", "Độ gần của các câu giải thích nhiễu."]),
 (28, 31): dict(title="Điền vào chỗ trống: đoạn dài", cmd="( )에 들어갈 말로 가장 알맞은 것을 고르십시오.", fam="F",
   fixed=["Một đoạn văn có **đúng một chỗ trống ( )**; 4 phương án là cụm hoặc mệnh đề; đáp án hợp với logic toàn đoạn."],
   flex=["Chủ đề (khoa học, tâm lý, xã hội, văn hóa, kinh tế); chức năng của chỗ trống; bốn câu trong nhóm dùng bốn chủ đề khác nhau."],
   levers=["Độ dài đoạn.", "Mức trừu tượng của chủ đề.", "Độ gần của các cụm nhiễu."]),
 (32, 34): dict(title="Đoạn văn: chọn nội dung khớp", cmd="다음 글의 내용과 같은 것을 고르십시오.", fam="C",
   fixed=["Một đoạn văn thông tin; 4 phương án là mệnh đề; đúng một phương án khớp."],
   flex=["Chủ đề (khoa học, nghệ thuật, lịch sử, đời sống); cách trình bày (định nghĩa, so sánh, quá trình); ba câu trong nhóm dùng ba chủ đề khác nhau."],
   levers=["Độ dài.", "Chi tiết nói trực tiếp (dễ) hay phải diễn đạt lại, so sánh (khó)."]),
 (35, 38): dict(title="Đoạn văn: chọn chủ đề", cmd="다음 글의 주제로 가장 알맞은 것을 고르십시오.", fam="D",
   fixed=["Một đoạn văn lập luận hoặc giải thích; 4 phương án là câu khái quát; đáp án là chủ đề của cả đoạn."],
   flex=["Chủ đề (xã hội, khoa học, kinh tế, giáo dục, văn hóa); vị trí luận điểm (đầu, cuối, ngầm); bốn câu trong nhóm dùng bốn chủ đề khác nhau."],
   levers=["Luận điểm nêu thẳng (dễ) hay ngầm qua ví dụ (khó).", "Độ dài và mức trừu tượng."]),
 (39, 41): dict(title="Chèn câu vào vị trí đúng", cmd="주어진 문장이 들어갈 곳으로 가장 알맞은 것을 고르십시오.", fam="H",
   fixed=["Đoạn có **bốn vị trí ㉠ ㉡ ㉢ ㉣**; câu cần chèn được cho riêng (in trong khung); 4 phương án luôn là ㉠㉡㉢㉣. Câu 41 lấy từ một bài phê bình hoặc cảm nghĩ."],
   flex=["Chủ đề đoạn; vị trí đúng (ngẫu nhiên trong bốn vị trí); câu chèn dựa vào liên từ, đại từ hay nội dung."],
   levers=["Câu chèn có liên từ hoặc đại từ chỉ rõ vị trí (dễ) hay chỉ liên kết qua nội dung (khó).", "Độ dài đoạn."]),
 (42, 43): dict(title="Tiểu thuyết: tâm trạng và điều có thể biết", cmd="42. 밑줄 친 부분에 나타난 ‘그’의 심정으로 가장 알맞은 것을 고르십시오. / 43. 윗글의 내용으로 알 수 있는 것을 고르십시오.", fam="K+C",
   fixed=["Một đoạn **tiểu thuyết** dài về một nhân vật (\"그\" hoặc người xưng \"나\"), có **một phần gạch chân**. Câu 42 hỏi tâm trạng nhân vật (4 phương án là từ cảm xúc); câu 43 hỏi điều có thể biết từ đoạn."],
   flex=["Tình huống của nhân vật (gia đình, nghề nghiệp, bạn bè, lớp học); nhịp kể (miêu tả, hội thoại, độc thoại nội tâm); cảm xúc cần suy."],
   levers=["Cảm xúc suy từ hành động (khó) hay có chỉ báo ở câu liền kề (dễ).", "Độ dài đoạn và mật độ miêu tả."]),
 (44, 45): dict(title="Điền chỗ trống và chọn chủ đề", cmd="44. ( )에 들어갈 말로 가장 알맞은 것을 고르십시오. / 45. 윗글의 주제로 가장 알맞은 것을 고르십시오.", fam="F+D",
   fixed=["Một đoạn văn lập luận có **một chỗ trống** ở câu 44; câu 45 hỏi chủ đề."],
   flex=["Chủ đề (khái niệm xã hội, thiết kế, kinh tế, khoa học, văn hóa); chức năng của chỗ trống."],
   levers=["Độ dài đoạn.", "Chỗ trống cần cả đoạn (khó) hay chỉ câu liền kề (dễ)."]),
 (46, 47): dict(title="Bài nghị luận: thái độ người viết và chi tiết", cmd="46. 윗글에 나타난 필자의 태도로 가장 알맞은 것을 고르십시오. / 47. 윗글의 내용과 같은 것을 고르십시오.", fam="K+C",
   fixed=["Một **bài nghị luận**. Câu 46 hỏi thái độ của người viết; câu 47 chọn nội dung khớp."],
   flex=["Vấn đề (kinh tế, xã hội, giáo dục, khoa học, văn hóa); thái độ người viết (phê phán, ủng hộ, lo ngại, đề xuất, trung lập)."],
   levers=["Thái độ thể hiện qua từ chỉ lập trường (dễ) hay qua cấu trúc lập luận (khó).", "Độ dài và mức trừu tượng."]),
 (48, 50): dict(title="Bài nghị luận: mục đích, điền chỗ trống, chi tiết", cmd="48. 윗글을 쓴 목적으로 가장 알맞은 것을 고르십시오. / 49. ( )에 들어갈 말로 가장 알맞은 것을 고르십시오. / 50. 윗글의 내용과 같은 것을 고르십시오.", fam="E+F+C",
   fixed=["Một **bài nghị luận** dài nhất phần Đọc. Câu 48 hỏi mục đích viết (4 phương án là vế mục đích, kết thúc bằng ~기 위해(서) hoặc ~려고); câu 49 có **một chỗ trống** (cụm hoặc mệnh đề); câu 50 chọn nội dung khớp."],
   flex=["Vấn đề (pháp luật, kinh tế, công nghệ, văn hóa, môi trường...); mục đích của người viết (đề xuất, phê phán, giải thích, cảnh báo)."],
   levers=["Độ dài (gần cận trên của giới hạn là khó).", "Mục đích nêu rõ ở cuối đoạn hay phải suy từ toàn bài."]),
}

# ---------------- TOPIK II: VIET ----------------
VIET = """## Câu 51–52: hoàn thành câu theo văn cảnh

- **Câu lệnh chuẩn (giữ nguyên):** 다음 글의 ㉠과 ㉡에 알맞은 말을 각각 쓰시오.
- **Đo (cố định):** câu 51: hoàn thành câu theo văn cảnh của văn bản thực dụng; câu 52: hoàn thành câu theo văn cảnh của văn giải thích. Dạng câu: viết câu điền chỗ trống.
- **Điểm (cố định):** 10, 10 (mỗi chỗ trống 5 điểm). Barem, mức A–F và lỗi bị trừ điểm xem `standard/pbt/PBT-standard.md`, mục 5.
- **Bắt buộc của dạng câu:** mỗi câu có **hai chỗ trống ㉠ và ㉡**, mỗi chỗ trống điền **một câu** (không chép phần trước hay sau chỗ trống). Câu 51 là văn bản thực dụng (thư mời, thông báo, quảng cáo, thư điện tử, tin nhắn...) dạng hình; câu 52 là đoạn văn giải thích bằng chữ. Có đáp án mẫu kèm các biến thể chấp nhận được.
- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**
  - Loại văn bản thực dụng của câu 51 (thư mời, thông báo, quảng cáo, thư điện tử, nội quy...) và mục đích; chủ đề đoạn giải thích của câu 52 (tâm lý, sức khỏe, khoa học đời sống, xã hội).
  - Chức năng của hai chỗ trống: ㉠ thường điền nội dung đề nghị hoặc nguyên nhân, ㉡ thường điền câu hỏi hoặc kết luận hoặc lời khuyên; chọn ngẫu nhiên và không cố định theo kỳ.
  - Cấu trúc ngữ pháp mà đáp án mẫu cần dùng (-(으)ㄹ까 하다, -(으)ㄹ 생각이다, -(으)시겠습니까?, -(으)면 -(으)ㄹ 것이다, -는 것이 좋다...).
- **Họ phương án nhiễu:** không áp dụng (câu tự luận). Thay bằng **đáp án mẫu** (một đáp án chuẩn và ít nhất hai biến thể chấp nhận được) và danh sách lỗi thường gặp bị trừ điểm (sai ngữ cảnh, thừa nội dung, sai chính tả, sai độ trang trọng, viết quá một câu).
- **Đòn bẩy độ khó:** số quan hệ logic cần xử lý ở chỗ trống (một liên kết hay hai); chỗ trống cần cấu trúc ngữ pháp trung–cao cấp; chỗ trống đòi hỏi lập luận từ đoạn (khó) hay từ câu liền kề (dễ).

## Câu 53: viết bài từ tài liệu cho sẵn

- **Câu lệnh chuẩn (giữ nguyên):** 다음은 ~~에 대한 자료이다. 이 내용을 200~300자의 글로 쓰시오. 단, 글의 제목은 쓰지 마시오.
- **Đo (cố định):** sử dụng tài liệu cho sẵn để viết bài 200–300 ký tự; dạng câu: viết bài mô tả tài liệu.
- **Điểm (cố định):** 30. Barem: nội dung và hoàn thành nhiệm vụ 7, tổ chức triển khai 7, sử dụng ngôn ngữ 16 (8×2).
- **Bắt buộc của dạng câu:** tài liệu dạng hình (bảng khảo sát, đồ thị, sơ đồ), **đủ và nhất quán** để viết trong 200–300 ký tự; câu lệnh nêu chủ đề của tài liệu; không có phần ý kiến cá nhân. Kèm đáp án mẫu 200–300 ký tự, văn viết trang trọng (đuôi -ㄴ/는다), không gạch đầu dòng, có mở bài, thân bài, kết bài.
- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**
  - Chủ đề của tài liệu (dân số, giáo dục, giao thông, môi trường, tiêu dùng, thể thao, văn hóa...) và loại tài liệu (đồ thị cột, đường, tròn, bảng khảo sát, sơ đồ nguyên nhân – kết quả, so sánh hai nhóm).
  - Số nhóm dữ liệu, có xu hướng thay đổi theo thời gian hay chỉ so sánh nhóm; có phần nguyên nhân hoặc dự báo đi kèm hay không.
- **Họ phương án nhiễu:** không áp dụng; thay bằng đáp án mẫu và lỗi thường gặp (bỏ sót nhiệm vụ, thêm ý kiến cá nhân, chép số liệu rời rạc, sai độ trang trọng).
- **Đòn bẩy độ khó:** số nhóm dữ liệu và số quan hệ so sánh cần chọn lọc; có yêu cầu giải thích nguyên nhân từ sơ đồ hay không; mức trừu tượng của chủ đề.

## Câu 54: viết bài nghị luận

- **Câu lệnh chuẩn (giữ nguyên):** 다음을 참고하여 600~700자로 글을 쓰시오. 단, 문제를 그대로 옮겨 쓰지 마시오.
- **Đo (cố định):** viết bài nghị luận 600–700 ký tự theo chủ đề cho sẵn; dạng câu: viết bài theo chủ đề.
- **Điểm (cố định):** 50. Barem: nội dung và hoàn thành nhiệm vụ 12, tổ chức triển khai 12, sử dụng ngôn ngữ 26 (13×2).
- **Bắt buộc của dạng câu:** đề gồm **một đoạn dẫn nêu chủ đề** và **ba câu hỏi gợi ý dạng gạch đầu dòng** (ví dụ ý nghĩa hoặc ưu điểm, nguyên nhân hoặc nhược điểm, phương pháp hoặc ý kiến có căn cứ). Kèm đáp án mẫu 600–700 ký tự, văn viết trang trọng, mở bài, thân bài, kết bài, mỗi gợi ý được trả lời.
- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**
  - Chủ đề xã hội gần gũi (giao tiếp, khen ngợi, giáo dục sớm, môi trường, công nghệ, việc làm, đô thị...).
  - Dạng ba câu hỏi gợi ý: (ý nghĩa, nguyên nhân, phương pháp), (ưu điểm, nhược điểm, ý kiến), (hiện trạng, vấn đề, giải pháp); chọn ngẫu nhiên.
  - Chủ đề có tính hai mặt (ưu và nhược) hay đơn tuyến.
- **Họ phương án nhiễu:** không áp dụng; thay bằng đáp án mẫu và lỗi thường gặp (lạc đề, bỏ sót một gợi ý, chép lại đề, dùng văn nói, gạch đầu dòng).
- **Đòn bẩy độ khó:** mức trừu tượng của chủ đề; số khía cạnh phải cân nhắc; yêu cầu nêu ý kiến có căn cứ (khó hơn mô tả).
"""


# ---------------- ghi file ----------------
def main():
    OUT.mkdir(parents=True, exist_ok=True)
    topics = (ROOT / "vocab" / "topics.md").read_text(encoding="utf-8")
    tp = {}
    for lv in range(1, 7):
        sec = topics.split(f"## Cap {lv} ")[1].split("## Cap ")[0]
        tp[lv] = re.findall(r"- Bai \d+: (.+)", sec)
    n_pt = re.search(r"So nhom co diem khac nhau: (\d+)", (W / "topik1_points_test.txt").read_text(encoding="utf-8")).group(1)
    # trần/phan bo tu vung TOPIK II tong quat
    allr = meas2
    tot = sum(m["n_content"] for m in allr)
    l12 = sum(m["share_l12"] * m["n_content"] for m in allr) / tot
    l34 = sum(m["share_l34"] * m["n_content"] for m in allr) / tot
    l56 = sum(m["share_l56"] * m["n_content"] for m in allr) / tot
    unk = sum(m["share_unk"] * m["n_content"] for m in allr) / tot

    hdr = lambda title, extra="": [f"# Design-guide TOPIK PBT: {title}", "",
        "Cấu trúc đề (số câu, điểm, thời gian) xem `standard/pbt/PBT-standard.md`. Câu lệnh theo hướng dẫn câu lệnh NIIED hiện hành." + (" " + extra if extra else ""), ""]

    # ===================== CHUNG =====================
    C = hdr("quy tắc chung (TOPIK I và TOPIK II)", "Quy tắc riêng từng nhóm câu: TOPIK I ở `topik1-nghe.md`, `topik1-doc.md`; TOPIK II ở `topik2-nghe.md`, `topik2-doc.md`, `topik2-viet.md`.")
    C += ["## 1. Cố định và linh hoạt", "",
          "Mỗi đề soạn ra phải **đúng cấu trúc chuẩn** và mỗi đề phải **khác các đề khác**. Vì vậy chỉ cố định những thứ sau, mọi thứ còn lại linh hoạt:", "",
          "**Cố định (không được đổi):**",
          "- Cấu trúc đề theo `PBT-standard.md`: số câu, thứ tự các nhóm câu, điểm từng câu.",
          "- **Câu lệnh chuẩn** của từng nhóm câu, giữ nguyên văn.",
          "- Mục tiêu đo và dạng câu của từng câu (dòng \"Đo (cố định)\" ở các file Nghe, Đọc, Viết), kể cả loại văn bản hoặc loại nguồn của từng câu.",
          "- Với TOPIK I và TOPIK II Nghe, Đọc: 4 phương án ①②③④, đúng một đáp án. Với TOPIK II Viết: độ dài, điểm, barem (xem `PBT-standard.md`, mục 5).",
          "- Các điều kiện hợp lệ ở mục 7 và danh mục cấm ở mục 8.", "",
          "**Linh hoạt (phải đa dạng hóa, chọn ngẫu nhiên cho mỗi đề):** chủ đề và bối cảnh, từ vựng cụ thể, nhân vật, kiểu phương án nhiễu, loại chỗ trống, hình thức câu trả lời, vị trí đáp án đúng, độ khó trong giới hạn từng dạng câu, độ dài trong giới hạn; ở phần Viết là chủ đề, loại tài liệu và dạng câu hỏi gợi ý. **Không gán các thứ này theo số câu.** Ví dụ không được quy định \"câu 28 luôn đảo chủ thể\" hay \"câu 29 luôn là lý do của nhân vật khác\".", ""]
    C += ["## 2. Chủ đề và bối cảnh", "",
          "- Mỗi nhóm câu rút **ngẫu nhiên** chủ đề riêng từ mục lục giáo trình; hai nhóm trong cùng một đề không dùng cùng chủ đề (trừ hai câu dùng chung một đoạn). TOPIK I rút chủ đề cấp 1–2; TOPIK II rút chủ đề cấp 3–6 và các lĩnh vực xã hội, khoa học, kinh tế, giáo dục, văn hóa, lịch sử, sức khỏe, tâm lý, môi trường.",
          ]
    for lv in range(1, 7):
        C.append(f"- Cấp {lv}: " + ", ".join(tp[lv]) + ".")
    C += ["- Bối cảnh Nghe rút từ các nơi và tình huống đời sống: cửa hàng, nhà, trường, bệnh viện, nhà hàng, điện thoại, đường phố, công ty, ngân hàng, bưu điện, thông báo cộng đồng...",
          "- Chủ đề và bối cảnh được phép lặp lại giữa các đề; không có ràng buộc trùng ở cấp chủ đề. Chống trùng nằm ở cấp câu hỏi và đáp án (mục 5, quy tắc 7).", ""]
    C += ["## 3. Từ vựng", "",
          "- **Trần từ vựng của câu là cấp đích của câu** (kho cộng dồn trong `vocab/vocab_final.tsv`). **TOPIK I: trần cấp 2** (kho cấp 1–2). **TOPIK II: trần cấp 6** (kho cấp 1–6); các nhóm đầu của mỗi phần (Nghe 1–20, Đọc 1–18) chủ yếu dùng từ cấp thấp, các nhóm sau dùng nhiều từ cấp 5–6 (giới hạn từng nhóm ở file Nghe và Đọc).",
          f"- Đo trên đề thật TOPIK II: {l12*100:.0f}% từ nội dung cấp 1–2, {l34*100:.0f}% cấp 3–4, {l56*100:.0f}% cấp 5–6, {unk*100:.0f}% ngoài kho.",
          "- Từ rút theo chủ đề đã chọn (từ của các bài học cùng chủ đề), không dùng một bộ từ cố định cho mọi đề. Từ khóa mang đáp án không lặp lại ở quá 2 câu trong cùng một đề.",
          "- Từ ngoài trần hoặc ngoài kho chỉ được dùng trong giới hạn \"từ ngoài trần/ngoài kho tối đa\" của nhóm; đó phải là từ thông dụng, không nằm ở chỗ trống hay phương án đáp án, và phải ghi vào báo cáo \"từ ngoài giáo trình\".",
          "- Tên riêng hư cấu thông dụng (민수, 수미, 마이클, 김준호), số và tín hiệu âm thanh (딩동댕) không tính vào trần.", ""]
    C += ["## 4. Phương án nhiễu: thư viện chiến lược", "",
          "Mỗi họ dạng câu có một thư viện chiến lược. Với mỗi câu trắc nghiệm, soạn đáp án đúng trước, rồi **rút ngẫu nhiên** chiến lược cho từng phương án nhiễu từ họ tương ứng. Bản nháp ghi chiến lược đã dùng cho từng nhiễu để kiểm tra, nhưng việc gán là ngẫu nhiên, không theo số câu. Câu có hai họ (ví dụ D+C) áp dụng họ tương ứng cho từng câu hỏi trong nhóm.", ""]
    for key, (name, scope, strat) in FAM.items():
        C.append(f"**Họ {key}: {name}** (áp dụng: {scope})")
        C.append("")
        for sid, desc, ex in strat:
            C.append(f"- {sid}: {desc}" + (f" ({ex})." if ex else "."))
        C.append("")
    C += ["## 5. Quy tắc đa dạng (kiểm được bằng script)", "",
          "Các ngưỡng dưới đây là **tham số mặc định**, chỉnh được khi cần:", "",
          "1. Mỗi câu có 3 nhiễu dùng **ít nhất 2 chiến lược khác nhau**.",
          "2. Trong một đề, mỗi chiến lược chiếm tối đa 35% số nhiễu của họ (khi họ có từ 9 nhiễu trở lên). Hai câu liền kề cùng họ không dùng cùng tổ hợp chiến lược.",
          "3. **Vị trí đáp án đúng** ngẫu nhiên, đạt phân bố ở mục 7; không gắn một kiểu nhiễu với một vị trí.",
          "4. Độ dài và khung ngữ pháp của đáp án đúng không khác hệ thống với nhiễu; đáp án đúng không luôn là phương án dài nhất hoặc ngắn nhất.",
          "5. **Loại chỗ trống** (liên từ, vĩ tố, cụm) chọn ngẫu nhiên; trong các nhóm điền chỗ trống của một phần Đọc có ít nhất 2 loại khác nhau và mỗi loại không quá 40% số chỗ trống. **Ngoại lệ TOPIK I từ PBT-T1-0088 (2026-12-23):** 8 chỗ ㉠ của phần Đọc theo cơ cấu đề thật 8 kỳ (cụm 4–7, vĩ tố 0–4, liên từ 0–1), xem `topik1-doc-doan.md`.",
          "6. **Chủ đề và bối cảnh** không trùng giữa các nhóm trong đề (mục 2); được phép lặp với các đề khác. Nghe TOPIK I dùng ít nhất 6 bối cảnh khác nhau; Nghe TOPIK II dùng ít nhất 8 chủ đề khác nhau.",
          "7. **Độ giống giữa hai đề:** tỉ lệ câu cùng ý với một câu của đề khác (cùng tình huống, cùng thông tin cần nghe hoặc đọc và cùng đáp án đúng, dù diễn đạt khác) không quá 20% so với bất kỳ đề nào trong sổ đề. Lặp chủ đề hoặc bối cảnh không tính là giống; nội dung câu hỏi và đáp án phải khác. **Ngoại lệ TOPIK I Nghe câu 1–14 và Đọc câu 31–39 (từ PBT-T1-0088, người dùng duyệt 2026-12-18):** đề thật lặp đáp án qua các kỳ (은행, 서점, 고향, 나라, 아주...), nên được dùng lại đáp án (Nghe 5–14 và Đọc 31–33 lấy từ danh sách `topik1-nghe-dap-an.md`); chỉ tính trùng khi lời thoại hoặc đoạn văn gần như y hệt.",
          '8. **Độ khó (Nghe T1, đính chính 2026-12-24):** không chia đều 1/3 rồi xáo toàn bài. Câu 1–4 giữ cơ bản (nhãn dễ); 5–14 chỉ dễ/vừa; từ 15 nhãn dễ/vừa/khó chỉ so tương đối trong cùng nhóm dạng. Xáo trong nhóm, không ép đủ 10 câu khó toàn phần Nghe. Đây là chính sách soạn để giữ khuôn đề thật, không phải tỷ lệ độ khó thống kê do NIIED công bố. Dạng câu, từ vựng, ngữ pháp và độ dài theo guide luôn ưu tiên hơn nhãn. TOPIK II Nghe/Đọc: câu thật 1–12 dễ/vừa, 13–36 dễ/vừa/khó, 37–50 vừa/khó; chỉ xáo trong nhóm dạng (xem `topik2-phan-bo-do-kho.md`). Đọc T1 giữ quy tắc hiện hành.',
          "9. **TOPIK II Viết:** chủ đề câu 52, tài liệu câu 53 và chủ đề câu 54 chọn ngẫu nhiên; hai đề liên tiếp không dùng cùng loại tài liệu câu 53 và cùng dạng ba câu hỏi gợi ý của câu 54.", ""]
    C += ["## 6. Độ khó", "",
          f"- **TOPIK I:** không dùng điểm của câu làm bậc độ khó (kiểm trên {n_pt} nhóm có điểm khác nhau: câu điểm cao không nhất quán dài hơn hay khó từ hơn câu điểm thấp).",
          "- **TOPIK II:** mọi câu Nghe và Đọc cùng 2 điểm nên điểm không phân biệt độ khó.",
          "- Bậc dễ, vừa, khó của một câu đặt bằng các đòn bẩy; mỗi nhóm câu ghi đòn bẩy riêng ở file Nghe, Đọc, Viết:", "",
          "1. **Độ dài nội dung** trong giới hạn của nhóm (khoảng chia ngắn, vừa, dài). Nhóm có giới hạn quá hẹp (chênh dưới 10 chữ) không dùng đòn bẩy này.",
          "2. **Mức suy luận:** chi tiết nói trực tiếp dễ hơn chi tiết phải diễn đạt lại hoặc suy ra.",
          "3. **Độ gần của phương án nhiễu:** nhiễu khác rõ nội dung là dễ; nhiễu cùng từ khóa với đáp án, chỉ khác chủ thể hoặc điều kiện là khó.",
          "4. **Số lượt thoại và số thông tin phải giữ** (Nghe).",
          "5. **Cấp từ vựng và mức trừu tượng của chủ đề** (TOPIK II): tỉ lệ từ cấp 5–6 và từ chuyên môn càng cao càng khó.", ""]
    C += ["## 7. Điều kiện hợp lệ của mọi câu trắc nghiệm", "",
          "- 4 phương án, **đúng một đáp án**; câu lệnh giữ nguyên văn.",
          "- Đáp án đúng phân bố gần đều ①–④. TOPIK I: Nghe 30 câu mỗi phương án 7–8 lần; Đọc 40 câu mỗi phương án đúng 10 lần. TOPIK II: mỗi phần 50 câu, mỗi phương án 11–14 lần.",
          "- Điểm từng câu theo `PBT-standard.md`, không đổi theo độ khó của câu soạn.",
          "- Đủ căn cứ: giải được từ đoạn văn, hội thoại hoặc hình trong chính bản nháp.",
          "- Phương án sai phải sai **xác định được lý do**; không tạo phương án thứ hai bảo vệ được; đáp án đúng không lộ qua độ dài, lỗi ngữ pháp hay cách diễn đạt khác biệt.", ""]
    C += ["## 8. Danh mục cấm nội dung", "",
          "- Không dùng tên người nổi tiếng, thương hiệu, tổ chức hoặc địa danh có thật; dùng tên hư cấu thông dụng.",
          "- Không dùng chủ đề gây tranh cãi chính trị đảng phái, tôn giáo, bạo lực, y tế nặng, nội dung người lớn. Chủ đề xã hội, kinh tế, lịch sử trung lập được dùng ở TOPIK II.",
          "- Không đòi hỏi kiến thức chuyên môn ngoài đời sống thường ngày (TOPIK I) hoặc ngoài kiến thức phổ thông (TOPIK II).",
          "- Không đòi hỏi kiến thức văn hóa Hàn đặc thù ngoài những gì đã học ở cấp tương ứng.",
          "- Không tạo độ khó bằng yếu tố ngoài mục tiêu đo: từ ngoài trần, câu dài hơn giới hạn, âm thanh khó nghe, hay thiếu dữ kiện để giải.",
          "- Không để hai phương án cùng đúng, và không để đáp án đúng phụ thuộc vào cách hiểu riêng của người giải.", ""]
    (OUT / "chung.md").write_text("\n".join(C), encoding="utf-8")

    # ===================== TOPIK I (nghe, doc) =====================
    N = t1_hdr = [f"# Design-guide TOPIK I PBT: Nghe (câu 1–30)", "",
                  "Cấu trúc đề (số câu, điểm, thời gian) xem `standard/pbt/PBT-standard.md`. Câu lệnh theo hướng dẫn câu lệnh NIIED hiện hành.", "",
                  "Lời thoại viết dạng `여자 :` / `남자 :` (hoặc `가 :` / `나 :` ở <보기>); lượt trả lời cần chọn để trống bằng `____`. Độ dài tính bằng số chữ Hàn của lời thoại. Quy tắc chung ở `chung.md`.", "",
                  "**Khuôn đề thật (áp từ PBT-T1-0088, người dùng duyệt 2026-12-18):** câu 1–14 cố định dạng theo đề thật; đáp án câu 5–14 lấy từ `topik1-nghe-dap-an.md`. Độ dài lời thoại câu 17–29 (từng đoạn và tổng) theo bảng 8 kỳ thật ở `topik1-nghe-loi-thoai.md` (từ 2026-12-24). Script `skill/scripts/b5_check_nghe_t1.py` (mục D10) kiểm và CHẶN khi lệch. Đề trước PBT-T1-0088 giữ quy tắc cũ.", ""]
    for (a, b), sp in t1.NGHE.items():
        N += t1.section(a, b, sp, "nghe")
    (OUT / "topik1-nghe.md").write_text("\n".join(N), encoding="utf-8")
    D = [f"# Design-guide TOPIK I PBT: Đọc (câu 31–70)", "",
         "Cấu trúc đề (số câu, điểm, thời gian) xem `standard/pbt/PBT-standard.md`. Câu lệnh theo hướng dẫn câu lệnh NIIED hiện hành.", "",
         "Độ dài tính bằng số chữ Hàn của đoạn và câu hỏi (không tính phương án); nhóm hai câu dùng chung một đoạn thì đoạn tính cho cả hai câu. Quy tắc chung ở `chung.md`.", "",
         "**Khuôn đề thật câu 31–70 (áp từ PBT-T1-0088; câu 31–48 duyệt 2026-12-18, câu 49–70 duyệt 2026-12-23):** câu 31–33 lấy phạm trù từ bảng C của `topik1-nghe-dap-an.md`; câu 34–39 theo cơ cấu loại chỗ trống cố định và đáp án từ quyển 1; số từ khác nhau từ quyển 2 trở đi (chỉ từ có trong kho, đếm mỗi từ một lần) gộp câu 31–48 tối đa 10% (đề thật 5–8%, đề mình trước đây 12–24%); độ dài đoạn câu 49–70 và cơ cấu chỗ trống ㉠ theo `topik1-doc-doan.md`. Script `skill/scripts/b5_check_doc_t1.py` (mục D11) kiểm và CHẶN khi lệch. Đề trước PBT-T1-0088 giữ quy tắc cũ.", ""]
    for (a, b), sp in t1.DOC.items():
        D += t1.section(a, b, sp, "doc")
    D += t1.doc_long()
    for (a, b), sp in t1.DOC_OTHER.items():
        D += t1.section(a, b, sp, "doc")
    (OUT / "topik1-doc.md").write_text("\n".join(D), encoding="utf-8")

    # ===================== TOPIK II =====================
    N2t = [f"# Design-guide TOPIK II PBT: Nghe (câu 1–50)", "",
           "Cấu trúc đề (số câu, điểm, thời gian) xem `standard/pbt/PBT-standard.md`. Câu lệnh theo hướng dẫn câu lệnh NIIED hiện hành.", "",
           "Lời thoại viết dạng `여자 :` / `남자 :`; lượt cần chọn để trống bằng `____`. Độ dài tính bằng số chữ Hàn của lời thoại. Quy tắc chung (cố định và linh hoạt, thư viện nhiễu, quy tắc đa dạng, từ vựng, độ khó, cấm) ở `chung.md`.", ""]
    N2t += ['**Phân bổ độ khó TOPIK II (2026-12-24):** Nghe và Đọc dùng số câu thật 1–50: câu 1–12 dễ/vừa, 13–36 dễ/vừa/khó, 37–50 vừa/khó. Chỉ xáo trong cùng nhóm dạng, không chia đều 1/3 rồi xáo toàn phần. Nhãn là mục tiêu biên soạn, không phải độ khó thống kê của NIIED; dạng câu, tỷ lệ từ và giới hạn độ dài trong guide luôn ưu tiên. Không bắt từng câu khó hơn câu đứng trước. Viết giữ khuôn 51–54, không gán nhãn ngẫu nhiên. Căn cứ và giới hạn: `topik2-phan-bo-do-kho.md`.', ""]
    for (a, b), sp in N2.items():
        N2t += section2(a, b, sp, "nghe")
    (OUT / "topik2-nghe.md").write_text("\n".join(N2t), encoding="utf-8")
    D2t = [f"# Design-guide TOPIK II PBT: Đọc (câu 1–50)", "",
           "Cấu trúc đề (số câu, điểm, thời gian) xem `standard/pbt/PBT-standard.md`. Câu lệnh theo hướng dẫn câu lệnh NIIED hiện hành.", "",
           "Độ dài tính bằng số chữ Hàn của đoạn và câu hỏi (không tính phương án); nhóm hai câu dùng chung một đoạn thì đoạn tính cho cả hai câu. Quy tắc chung ở `chung.md`.", ""]
    D2t += ['**Phân bổ độ khó TOPIK II (2026-12-24):** Nghe và Đọc dùng số câu thật 1–50: câu 1–12 dễ/vừa, 13–36 dễ/vừa/khó, 37–50 vừa/khó. Chỉ xáo trong cùng nhóm dạng, không chia đều 1/3 rồi xáo toàn phần. Nhãn là mục tiêu biên soạn, không phải độ khó thống kê của NIIED; dạng câu, tỷ lệ từ và giới hạn độ dài trong guide luôn ưu tiên. Không bắt từng câu khó hơn câu đứng trước. Viết giữ khuôn 51–54, không gán nhãn ngẫu nhiên. Căn cứ và giới hạn: `topik2-phan-bo-do-kho.md`.', ""]
    for (a, b), sp in D2.items():
        D2t += section2(a, b, sp, "doc")
    (OUT / "topik2-doc.md").write_text("\n".join(D2t), encoding="utf-8")
    V = [f"# Design-guide TOPIK II PBT: Viết (câu 51–54)", "",
         "Cấu trúc đề (số câu, điểm, thời gian) xem `standard/pbt/PBT-standard.md`. Phần Viết là câu tự luận: thay phương án nhiễu bằng **đáp án mẫu và barem**. Quy tắc chung ở `chung.md`.", "", '**Phân bổ độ khó TOPIK II (2026-12-24):** Nghe và Đọc dùng số câu thật 1–50: câu 1–12 dễ/vừa, 13–36 dễ/vừa/khó, 37–50 vừa/khó. Chỉ xáo trong cùng nhóm dạng, không chia đều 1/3 rồi xáo toàn phần. Nhãn là mục tiêu biên soạn, không phải độ khó thống kê của NIIED; dạng câu, tỷ lệ từ và giới hạn độ dài trong guide luôn ưu tiên. Không bắt từng câu khó hơn câu đứng trước. Viết giữ khuôn 51–54, không gán nhãn ngẫu nhiên. Căn cứ và giới hạn: `topik2-phan-bo-do-kho.md`.', "", VIET]
    (OUT / "topik2-viet.md").write_text("\n".join(V), encoding="utf-8")

    h = []
    for lvl in ("TOPIK_I", "TOPIK_II"):
        for p in sorted((ROOT / "exams" / "pbt" / "_text" / lvl).glob("Ky_*/*.txt")):
            h.append(f"{p.relative_to(ROOT)}\t{hashlib.sha256(p.read_bytes()).hexdigest()[:16]}")
    (ROOT / "design-guide" / ".samples-hash").write_text("\n".join(h), encoding="utf-8")
    for n in ("chung", "topik1-nghe", "topik1-doc", "topik2-nghe", "topik2-doc", "topik2-viet"):
        t = (OUT / f"{n}.md").read_text(encoding="utf-8")
        print(n, len(t.splitlines()), "dong,", len(t), "ky tu")


if __name__ == "__main__":
    main()
