#!/usr/bin/env python3
"""A2e - THU VIEN du lieu va ham cho design-guide TOPIK I (duoc a2g_build_guides.py import). Chay a2g de sinh file.

Nguyen tac: chi CO DINH cau truc de theo standard + cau lenh chuan + muc tieu do + diem.
Moi thu khac (chu de, tu vung, boi canh, kieu nhieu, kieu cho trong, do kho) la LINH HOAT va phai da dang hoa.
Khong gan kieu nhieu hay cau tao chi tiet theo so cau.

Chay: python3 a2e_build_guide_topik1.py <thu_muc_project>
Doc : standard/pbt/_work/topik1_measures.tsv, topik1_points_test.txt,
      reference-docs/item-design-docs-topik/_text/khung-danh-gia_TOPIK-I.tsv, vocab/topics.md
Ghi : design-guide/pbt/chung.md, topik1-nghe.md, topik1-doc.md, design-guide/.samples-hash
Cac gioi han (do dai, tu ngoai tran) tinh tu so do that khi chay.
"""
import csv
import hashlib
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
W = ROOT / "standard" / "pbt" / "_work"
OUT = ROOT / "design-guide" / "pbt"

frame = {int(r["cau"]): r for r in csv.DictReader(
    (ROOT / "reference-docs" / "item-design-docs-topik" / "_text" / "khung-danh-gia_TOPIK-I.tsv").open(encoding="utf-8"),
    delimiter="\t")}
meas = list(csv.DictReader((W / "topik1_measures.tsv").open(encoding="utf-8"), delimiter="\t"))
for m in meas:
    for k in ("q", "points", "body_chars", "opt_chars", "sents", "turns", "n_content", "n_hi"):
        m[k] = float(m[k])
    for k in ("share_l1", "share_l2", "share_l3p", "share_unk"):
        m[k] = float(m[k])
by_g = defaultdict(list)
for m in meas:
    by_g[(m["part"], m["group"])].append(m)


def rng(rows, key):
    v = [r[key] for r in rows]
    a, b = min(v), max(v)
    return f"{a:g}–{b:g}" if a != b else f"{a:g}"


def tiers(rows):
    v = [r["body_chars"] for r in rows]
    a, b = min(v), max(v)
    if b - a < 10:
        return None
    t1, t2 = a + (b - a) / 3, b - (b - a) / 3
    return f"ngắn ≤ {t1:.0f} chữ; vừa {t1:.0f}–{t2:.0f}; dài ≥ {t2:.0f}"


def pts(a, b):
    return ", ".join(str(int(frame[q]["diem"])) for q in range(a, b + 1))


def hi_max(rows):
    return max(int(r["n_hi"]) for r in rows)


# ====================== THU VIEN CHIEN LUOC NHIEU THEO HO DANG CAU ======================
FAM = {
 "A": ("Phản hồi hội thoại", "Nghe 1–6", [
    ("A1", "Lặp từ khóa của câu hỏi nhưng đổi vị ngữ cho sai nghĩa", "hỏi \"사람이 많아요?\" → \"아니요, 사람이 좋아요\""),
    ("A2", "Sai loại thông tin", "hỏi thời gian, đáp bằng nơi chốn hoặc người"),
    ("A3", "Sai chiều khẳng định/phủ định", "\"네,\" đi với nội dung phủ định"),
    ("A4", "Sai chức năng giao tiếp", "đáp lời chia tay bằng lời chào gặp mặt"),
    ("A5", "Sai thì hoặc ngôi", "hỏi quá khứ, đáp hiện tại"),
    ("A6", "Đúng ngữ pháp nhưng không liên quan tình huống", "")]),
 "B": ("Địa điểm, chủ đề, phạm trù", "Nghe 7–14, 27; Đọc 31–33, 52", [
    ("B1", "Cùng nhóm nghĩa nhưng không khớp từ khóa", "đáp án là bưu điện, nhiễu là hiệu thuốc, hiệu sách, chợ"),
    ("B2", "Lấy một từ phụ trong nội dung làm phương án", ""),
    ("B3", "Phạm trù quá rộng hoặc quá hẹp so với nội dung", ""),
    ("B4", "Phạm trù của chi tiết khác trong nội dung", "nói về tên nhưng chọn \"gia đình\""),
    ("B5", "Gần âm hoặc gần nghĩa dễ nhầm", "chỉ dùng cho Nghe")]),
 "C": ("Nội dung khớp, chi tiết", "Nghe 17–21, 26, 28, 30; Đọc 43–45, 50, 54, 56, 60, 62, 64, 66, 68, 70", [
    ("C1", "Đảo chủ thể", "nam ↔ nữ; người này ↔ người kia"),
    ("C2", "Chi tiết có thật nhưng gán sai nhân vật hoặc sự kiện", ""),
    ("C3", "Trái với nội dung", "phủ định hoặc ngược lại"),
    ("C4", "Thông tin không được nhắc tới", ""),
    ("C5", "Đổi số liệu, thời gian, địa điểm hoặc đối tượng", ""),
    ("C6", "Khái quát quá mức hoặc tuyệt đối hóa", "\"luôn\", \"tất cả\""),
    ("C7", "Suy diễn sai từ một chi tiết", "")]),
 "D": ("Ý chính", "Nghe 22–24; Đọc 46–48", [
    ("D1", "Chi tiết đúng nhưng không phải ý chính", ""),
    ("D2", "Ý của nhân vật khác", ""),
    ("D3", "Trái với quan điểm của người nói hoặc người viết", ""),
    ("D4", "Quá hẹp hoặc quá rộng so với ý chính", ""),
    ("D5", "Dùng từ khóa của nội dung nhưng suy ra ý sai", "")]),
 "E": ("Mục đích, lý do", "Nghe 25, 29; Đọc 63", [
    ("E1", "Mục đích hoặc lý do cùng chủ đề nhưng khác nội dung", ""),
    ("E2", "Mục đích hoặc lý do của nhân vật khác", ""),
    ("E3", "Hệ quả hoặc kết quả thay vì mục đích, lý do", ""),
    ("E4", "Mục đích gần nghĩa nhưng khác loại văn bản", "알려 주려고 / 안내하려고 / 확인하려고"),
    ("E5", "Ý có trong nội dung nhưng chỉ là chi tiết phụ", "")]),
 "F": ("Điền chỗ trống", "Đọc 34–39 và câu đầu của các nhóm 49–56, 61–62, 65–70", [
    ("F1", "Cùng từ loại, đúng ngữ pháp, sai nghĩa theo văn cảnh", "듭니다 / 납니다 / 옵니다 / 잡니다"),
    ("F2", "Đúng nghĩa nhưng sai hình thức", "trợ từ, vĩ tố hoặc dạng chia sai chức năng"),
    ("F3", "Sai quan hệ logic với câu trước và sau", "liên từ hoặc vĩ tố nối ngược nghĩa"),
    ("F4", "Gần nghĩa nhưng khác phạm vi hoặc sắc thái", ""),
    ("F5", "Từ có trong đoạn nhưng không hợp vị trí", ""),
    ("F6", "Đối nghĩa", "")]),
 "G": ("Sắp xếp câu", "Đọc 57–58", [
    ("G1", "Đảo một cặp câu liền kề", ""),
    ("G2", "Đặt câu có liên từ hoặc đại từ chỉ định ở đầu", ""),
    ("G3", "Đảo quan hệ nguyên nhân – kết quả", ""),
    ("G4", "Đảo mạch thời gian", "")]),
 "H": ("Chèn câu", "Đọc 59", [
    ("H1", "Vị trí đứng trước câu có liên từ hoặc đại từ đối chiếu", ""),
    ("H2", "Vị trí cắt giữa cặp nguyên nhân – kết quả", ""),
    ("H3", "Vị trí chấp nhận được về nghĩa chung nhưng đứt tiền ngữ của đại từ", "")]),
 "I": ("Chọn nội dung KHÔNG khớp", "Đọc 40–42 (ba phương án khớp, một phương án sai)", [
    ("I1", "Phương án sai đổi giờ hoặc ngày", ""),
    ("I2", "Phương án sai đổi địa điểm", ""),
    ("I3", "Phương án sai đổi giá hoặc số lượng", ""),
    ("I4", "Phương án sai đổi đối tượng hoặc điều kiện", ""),
    ("I5", "Phương án sai nêu mục không có trong văn bản", "")]),
 "J": ("Chọn tranh", "Nghe 15–16", [
    ("J1", "Tranh sai hành động", ""),
    ("J2", "Tranh sai địa điểm hoặc bối cảnh", ""),
    ("J3", "Tranh sai đối tượng hoặc số người", ""),
    ("J4", "Tranh sai đồ vật", "")]),
}

# ====================== TUNG NHOM CAU: CO DINH / LINH HOAT ======================
NGHE = {
 (1, 4): dict(title="Chọn câu trả lời đúng", cmd="다음을 듣고 <보기>와 같이 물음에 맞는 대답을 고르십시오.", fam="A",
   fixed=["Có <보기> mẫu trước nhóm. Hội thoại **2 lượt**: người thứ nhất hỏi, lượt trả lời để trống; 4 phương án là câu trả lời.",
          "**Câu 1–2: câu hỏi CÓ/KHÔNG** với danh từ và vị ngữ cấp 1 (사람이 많아요? / 영화를 봐요? / 오늘 학교에 가요?); 4 phương án mở bằng \"네,\" (2 câu) và \"아니요,\" (2 câu) và **lặp lại danh từ của câu hỏi**, chỉ khác vị ngữ hoặc trợ từ (네, 사람이 많아요 / 네, 사람이에요 / 아니요, 사람이 좋아요 / 아니요, 사람이 있어요).",
          "**Câu 3–4: câu hỏi bằng MỘT từ nghi vấn cơ bản** (언제, 어디, 몇 시, 어떻게, 어때요, 무슨, 누구, 뭐); câu hỏi có động từ hành động thì đáp án đúng thường lặp lại động từ đó (몇 시에 만나요? → 두 시에 만나요); 3 nhiễu trả lời sai loại thông tin (nơi thay cho giờ, người thay cho cách).",
          "Không dùng ở câu 1–4: so sánh nhất (제일, 가장), định ngữ (-는/-ㄴ + danh từ), -아도 되다, -ㄹ까요, 동안, số + 쯤, câu hỏi hai mệnh đề.",
          "Căn cứ: 4 kỳ thật 41, 47, 52, 60 đều theo đúng khuôn này (người dùng duyệt 2026-12-18; áp từ PBT-T1-0088; script `b5_check_nghe_t1.py`, mục D10)."],
   flex=["Chủ đề, danh từ, người hỏi (nam/nữ); từ nghi vấn của câu 3 và câu 4 khác nhau."],
   levers=["Chỉ dùng độ gần của nhiễu (nhiễu đúng chiều 네/아니요 nhưng sai vị ngữ là khó hơn). Không tăng độ khó bằng ngữ pháp hay kiểu câu hỏi."]),
 (5, 6): dict(title="Chọn câu nói tiếp theo", cmd="다음을 듣고 <보기>와 같이 이어지는 말을 고르십시오.", fam="A",
   fixed=["Có <보기>. Lượt 1 là **MỘT câu xã giao quen thuộc** (được thêm tên gọi \"민수 씨,\" hoặc \"여보세요,\"); lượt 2 để trống.",
          "**Đáp án đúng phải là câu xã giao ở cột \"Đáp án đúng\" của bảng A** (`topik1-nghe-dap-an.md`); 3 nhiễu cũng là câu xã giao cố định, nên lấy từ bảng A (nhiễu ngoài bảng chỉ bị ghi chú). Không dùng câu đáp theo nội dung (네, 들어오셔도 돼요 / 제가 잡고 있을게요 / 모레 만날 수 있어요)."],
   flex=["Hai câu của nhóm dùng hai tình huống khác nhau trong bảng A; kiểu lịch sự (-습니다 / -어요) theo lượt 1. Được dùng lại tình huống và đáp án đã có ở đề khác (đề thật cũng lặp)."],
   levers=["Độ phổ biến của tình huống (chào, cảm ơn dễ hơn gọi điện, chuyển lời)."]),
 (7, 10): dict(title="Chọn địa điểm", cmd="여기는 어디입니까? <보기>와 같이 알맞은 것을 고르십시오.", fam="B",
   fixed=["Có <보기>. Hội thoại **2 lượt** diễn ra tại một địa điểm; 4 phương án là danh từ chỉ địa điểm.",
          "**Đáp án đúng phải thuộc bảng B** của `topik1-nghe-dap-an.md` (nơi có hoạt động đặc trưng, quen thuộc); 3 nhiễu nên lấy từ bảng B (nhiễu ngoài bảng chỉ bị ghi chú, và vẫn phải là địa điểm quen thuộc). Lời thoại nên có **từ khóa hoặc đồ vật gợi ý** của đáp án (cột phải bảng B; đề thật gợi cả bằng đồ vật: 오렌지 → 시장, 구두 → 백화점), máy chỉ ghi chú khi thiếu; nhiễu không có từ khóa trong lời thoại. Không dùng bộ phận nhà/đường hay nơi hiếm (계단, 정문, 지하도, 빨래방, 항구, 광장...)."],
   flex=["Người nói (nam/nữ), vai (khách/nhân viên, bạn bè); bốn câu của nhóm bốn địa điểm khác nhau. Được dùng lại địa điểm đã làm đáp án ở đề khác (đề thật lặp 은행, 서점...); chỉ lời thoại phải khác."],
   levers=["Một từ khóa (dễ) hay hai chi tiết cùng chỉ một nơi (khó); đáp án vẫn là địa điểm quen thuộc của bảng B. **Không** tăng độ khó bằng địa điểm hiếm."]),
 (11, 14): dict(title="Chọn chủ đề", cmd="다음은 무엇에 대해 말하고 있습니까? <보기>와 같이 알맞은 것을 고르십시오.", fam="B",
   fixed=["Có <보기>. Hội thoại **2 lượt**; 4 phương án là danh từ phạm trù lấy từ **bảng C** của `topik1-nghe-dap-an.md`; đáp án bao quát cả hai lượt.",
          "Đáp án là **danh từ khái quát**, không nằm nguyên văn trong lời thoại và không phải vật cụ thể vừa nghe (không dùng 필통, 가위, 열쇠 làm đáp án)."],
   flex=["Bốn câu bốn phạm trù khác nhau; tối đa một nhiễu cùng nhóm nghĩa với đáp án (đề thật: 과일 với 채소 / 과자 / 고기). Được dùng lại phạm trù đã làm đáp án ở đề khác; chỉ lời thoại phải khác."],
   levers=["Phạm trù gần với từ trong lời thoại (몇 살 → 나이, dễ) hay phải khái quát từ ví dụ (수박, 포도 → 과일, khó)."]),
 (15, 16): dict(title="Chọn tranh khớp", cmd="다음을 듣고 가장 알맞은 그림을 고르십시오.", fam="J",
   fixed=["Hội thoại **2 lượt** về một tình huống; 4 phương án là **4 tranh** (không có chữ). Bản nháp mô tả mỗi tranh bằng một câu tiếng Việt để dựng hình ở bước 6; chỉ một tranh khớp."],
   flex=["Tình huống (hành động, địa điểm, vật dụng), nhân vật và bối cảnh tùy chọn; hai câu của nhóm dùng hai tình huống khác nhau.",
         "Tranh khác nhau ở một chi tiết hay hai chi tiết: tùy chọn."],
   levers=["Số chi tiết phân biệt các tranh (một chi tiết dễ hơn hai chi tiết)."]),
 (17, 21): dict(title="Chọn nội dung khớp với hội thoại", cmd="다음을 듣고 <보기>와 같이 대화 내용과 같은 것을 고르십시오.", fam="C",
   fixed=["Có <보기>. Hội thoại nhiều lượt giữa một nam và một nữ; 4 phương án là câu hoàn chỉnh; đúng một phương án khớp một chi tiết.",
          "Chủ đề **đời sống cá nhân hằng ngày** (ăn uống, mua sắm, sức khỏe, học, đi lại, hẹn gặp). Mỗi hội thoại **một chi tiết then chốt**; đáp án đúng nói lại gần như nguyên văn một lượt thoại (đề thật: 요리하는 걸 좋아해서 만들어서 먹어요 → 남자는 보통 집에서 저녁을 먹습니다). Không gài bẫy nhầm tên, đổi điều kiện theo ngày, luật nhiều bước."],
   flex=["Bối cảnh: cửa hàng, nhà, trường, bệnh viện, nhà hàng, điện thoại, đường phố, công ty, ngân hàng, bưu điện... Năm câu của nhóm dùng bối cảnh khác nhau.",
         "Số lượt thoại trong giới hạn; vị trí của chi tiết đúng trong hội thoại (đầu, giữa, cuối); chủ ngữ của phương án (여자는/남자는/cả hai/vật) tùy chọn."],
   levers=["Độ dài và số lượt thoại.", "Chi tiết nói trực tiếp (dễ) hay diễn đạt lại (khó).", "Độ gần của phương án nhiễu với đáp án."]),
 (22, 24): dict(title="Chọn ý chính của người nữ", cmd="다음을 듣고 여자의 중심 생각을 고르십시오.", fam="D",
   fixed=["Hội thoại nam và nữ; câu hỏi luôn về **ý chính của người nữ**; 4 phương án là mệnh đề một câu; đáp án là quan điểm hoặc mong muốn của người nữ, không phải chi tiết đơn lẻ.",
          "Chủ đề là **lựa chọn hoặc sở thích cá nhân** (đi làm bằng gì, ngồi chỗ nào, có lên kế hoạch du lịch không, mua online hay ở cửa hàng); không dùng chủ đề xã hội, chính sách, nuôi dạy con. Ý chính của người nữ **nói thẳng ở một lượt** của người nữ. Không dùng 어떨까요, 관련되다, 스스로."],
   flex=["Bối cảnh, người mở lời (nam hay nữ), cách người nữ thể hiện quan điểm (đồng ý, phản đối, mong muốn, quyết định)."],
   levers=["Ý chính ở lượt cuối (dễ) hay ở lượt giữa (khó).", "Độ dài hội thoại."]),
 (25, 26): dict(title="Thông báo (một người nói): mục đích và chi tiết", cmd="다음을 듣고 물음에 답하십시오. (25. 여자가 왜 이 이야기를 하고 있는지 고르십시오. / 26. 들은 내용과 같은 것을 고르십시오.)", fam="E+C",
   fixed=["Một đoạn **độc thoại** dạng thông báo hoặc phát thanh do **người nữ** đọc, có chuông 딩동댕 ở đầu và cuối. Câu 25 hỏi mục đích, câu 26 chọn nội dung khớp."],
   flex=["Loại thông báo: giao thông, cửa hàng, công ty, trường học, tòa nhà, sự kiện, dịch vụ...", "Mục đích nêu ở đầu hay cuối đoạn; hình thức vế mục đích (~려고, ~고 싶어서...) tùy chọn."],
   levers=["Độ dài đoạn.", "Mục đích nêu rõ (dễ) hay phải suy từ cả đoạn (khó).", "Chi tiết khớp từ (dễ) hay phải đối chiếu số liệu (khó)."]),
 (27, 28): dict(title="Hội thoại dài: chủ đề và chi tiết", cmd="다음을 듣고 물음에 답하십시오. (27. 두 사람이 무엇에 대해 이야기를 하고 있는지 고르십시오. / 28. 들은 내용과 같은 것을 고르십시오.)", fam="B+C",
   fixed=["Hội thoại **nhiều lượt**. Câu 27 hỏi hai người nói về điều gì; câu 28 chọn nội dung khớp."],
   flex=["Chủ đề, bối cảnh, quan hệ hai người; hình thức phương án câu 27 (cụm danh từ, tùy chọn cùng từ trung tâm hoặc không)."],
   levers=["Độ dài và số lượt thoại.", "Chủ đề lặp nhiều lần (dễ) hay chỉ nêu qua chi tiết (khó)."]),
 (29, 30): dict(title="Hội thoại dài: lý do và chi tiết", cmd="다음을 듣고 물음에 답하십시오. (29. 여자가 이곳에 온 이유를 고르십시오. / 30. 들은 내용과 같은 것을 고르십시오.)", fam="E+C",
   fixed=["Hội thoại **nhiều lượt**, là nhóm Nghe dài nhất đề. Câu 29 hỏi lý do người nữ đến nơi đó; câu 30 chọn nội dung khớp.",
          "Cả hội thoại có **tối đa 3 con số** (giờ, tuổi, ngày, giá...)."],
   flex=["Nơi chốn và lý do đến (tư vấn, mua hàng, nhờ giúp, đăng ký, hỏi thông tin...), bối cảnh, nghề nghiệp của người nam tùy chọn."],
   levers=["Độ dài hội thoại.", "Lý do nói ngay lượt đầu (dễ) hay nói rải rác có chi tiết phụ (khó)."]),
}

DOC = {
 (31, 33): dict(title="Chọn chủ đề của đoạn ngắn", cmd="무엇에 대한 내용입니까? <보기>와 같이 알맞은 것을 고르십시오.", fam="B",
   fixed=["Có <보기>. Hai câu ngắn cùng một chủ đề; 4 phương án là danh từ phạm trù ngắn, đáp án bao quát cả hai câu.",
          "**Đáp án đúng phải thuộc bảng C** của `topik1-nghe-dap-an.md` (dùng chung với Nghe 11–14); 3 nhiễu nên lấy từ bảng C (ngoài bảng chỉ bị ghi chú). Đáp án là danh từ khái quát, **không nằm nguyên văn** trong hai câu (đề thật: 한국 사람 / 프랑스 사람 → 나라; 눈 / 코 → 얼굴; 아버지, 어머니 → 부모).",
          "Số từ khác nhau từ quyển 2 trở đi (chỉ tính từ có trong kho) tối đa 12% của nhóm (đề thật 0–8%)."],
   flex=["Chủ ngữ (저/형/친구/vật) tùy chọn; ba câu của nhóm ba phạm trù khác nhau. Được dùng lại phạm trù đã làm đáp án ở đề khác (đề thật lặp 나라, 값); chỉ đoạn văn phải khác."],
   levers=["Phạm trù qua từ khóa trực tiếp (dễ) hay khái quát (khó)."]),
 (34, 39): dict(title="Điền từ vào chỗ trống", cmd="<보기>와 같이 ( )에 들어갈 말로 가장 알맞은 것을 고르십시오.", fam="F",
   fixed=["Có <보기>. Một đến hai câu ngắn, **đúng một chỗ trống ( )**; 4 phương án cùng từ loại.",
          "**Cơ cấu cố định của đề (cả 4 kỳ thật):** sáu đáp án đúng là đúng **1 trợ từ, 1 danh từ, 1 phó từ, 1 tính từ, 2 động từ**; vị trí của từng loại rút ngẫu nhiên (đề thật: câu 39 là động từ ở 7/8 kỳ, riêng kỳ 83 là trợ từ nên không có luật riêng cho câu 39); động từ thường là cụm quen (마음에 듭니다, 사진을 찍습니다, 춤을 춥니다).",
          "**Đáp án đúng là từ quyển 1** (bài 1–15); phương án nhiễu dùng từ quyển 1–2. Số từ khác nhau từ quyển 2 trở đi (chỉ tính từ có trong kho) tối đa 8% của nhóm (đề thật 5,0–5,6%). Hai câu của đoạn là câu đơn đuôi -ㅂ니다/-습니다, dấu hiệu nghĩa nằm ngay câu kia."],
   flex=["Chủ đề và bối cảnh câu tùy chọn. Được dùng lại đáp án đã có ở đề khác (đề thật lặp 아주, 우산, 식당...); chỉ đoạn văn phải khác."],
   levers=["Loại chỗ trống (trợ từ, danh từ dễ hơn trạng từ, vị ngữ).", "Dấu hiệu nghĩa nằm ngay câu trước (dễ) hay phải theo cả hai câu (khó)."]),
 (40, 42): dict(title="Văn bản thực dụng: chọn nội dung KHÔNG khớp", cmd="다음을 읽고 맞지 않는 것을 고르십시오.", fam="I",
   fixed=["Văn bản thực dụng **dạng hình hoặc biểu mẫu**; bản nháp ghi nội dung bằng chữ để dựng hình ở bước 6. 4 phương án là mệnh đề ngắn, **ba khớp, một sai**; chữ \"않는\" trong câu lệnh được gạch chân.",
          "Mỗi phương án là **một câu đơn** -ㅂ니다/-습니다 nêu một thông tin (부산으로 갑니다 / 표는 오만 구천 원입니다); không dùng -는 데 ... 듭니다, -ㄹ 수 있습니다, so sánh 보다 더 trong phương án."],
   flex=["Loại văn bản lấy trong: vé (tàu, xe, phim), tờ ghi chú hoặc tin nhắn, áp phích sự kiện, thông báo giờ mở cửa, phiếu giảm giá, thời khóa biểu, thực đơn. Ba câu của nhóm dùng ba loại khác nhau và **ba dịch vụ khác nhau** (không ba văn bản cùng về sửa đồ).",
         "Số mục trong văn bản trong giới hạn; kiểu chi tiết bị đổi ở phương án sai (xem họ I)."],
   levers=["Số mục tương tự cần đối chiếu (ít dễ hơn nhiều)."]),
 (43, 45): dict(title="Đoạn 3 câu: chọn nội dung khớp", cmd="다음을 읽고 내용이 같은 것을 고르십시오.", fam="C",
   fixed=["Đoạn **3 câu** về một việc trong ngày của người viết hoặc người thân; 4 phương án là mệnh đề; đúng một phương án khớp.",
          "Ngữ pháp quyển 1 là chính (-려고, -아서, -고 싶다, -지만); không dùng -다가, -기 때문에, định ngữ quá khứ dài (쓰다 남은, 제가 번 돈). Phương án câu 43–48 dài trung bình tối đa 15,5 chữ Hàn (đề thật 8 kỳ: 12,2–14,5)."],
   flex=["Nhân vật (저, gia đình, bạn bè), thì (quá khứ, hiện tại, dự định) tùy chọn; ba câu của nhóm dùng ba chủ đề khác nhau."],
   levers=["Phương án đúng lặp lại một câu (dễ) hay diễn đạt lại, kết hợp hai câu (khó).", "Độ dài đoạn."]),
 (46, 48): dict(title="Đoạn 3 câu: chọn ý chính của người viết", cmd="다음을 읽고 중심 내용을 고르십시오.", fam="D",
   fixed=["Đoạn **3 câu** của người xưng 저는/나; câu hỏi về ý chính (tình cảm hoặc mong muốn của người viết); 4 phương án là câu xưng 저는.",
          "Đoạn kể **một việc cụ thể** (bạn về nước, sắp đến mùa trượt tuyết, gặp lại bạn cũ, thư viện mới mở) và ý chính là **cảm xúc hoặc mong muốn** của người viết về việc đó (슬펐습니다, 타고 싶습니다, 좋았습니다, 마음에 듭니다). **Không dùng** thói quen, phương pháp học, quan niệm sống (đi bộ cho thoải mái đầu óc, dùng lại vở cũ, sống tối giản, học từ qua bài hát)."],
   flex=["Việc cụ thể và nhân vật tùy chọn; hình thức kết thúc phương án (~싶습니다, ~좋습니다, ~합니다...) tùy chọn."],
   levers=["Ý chính nằm ở câu cuối nêu thẳng (dễ) hay phải rút từ lý do và hành động (khó)."]),
}

LONG = [(49, 50, "Tùy bút ngắn"), (51, 52, "Văn giải thích"), (53, 54, "Tùy bút ngắn"), (55, 56, "Văn giải thích"),
        (61, 62, "Tùy bút ngắn"), (65, 66, "Văn giải thích"), (67, 68, "Văn giải thích"), (69, 70, "Tùy bút ngắn")]

DOC_OTHER = {
 (57, 58): dict(title="Sắp xếp các câu theo thứ tự đúng", cmd="다음을 순서에 맞게 배열한 것을 고르십시오.", fam="G",
   fixed=["Bốn câu đánh dấu **(가)(나)(다)(라)** được đảo thứ tự; 4 phương án là 4 hoán vị. Thứ tự đúng được xác định bằng liên từ, đại từ chỉ định và mạch thời gian hoặc nguyên nhân."],
   flex=["Chủ đề, loại mạch (thời gian, nguyên nhân – kết quả, so sánh), câu nào làm câu đầu tùy chọn; hai câu của nhóm dùng hai kiểu mạch khác nhau."],
   levers=["Câu mở đầu rõ (dễ) hay phải suy từ đại từ chỉ định (khó).", "Số hoán vị nhiễu chỉ khác đáp án một cặp."]),
 (59, 60): dict(title="Chèn câu vào vị trí đúng và chọn nội dung khớp", cmd="59. 다음 문장이 들어갈 곳으로 가장 알맞은 것을 고르십시오. / 60. 윗글의 내용과 같은 것을 고르십시오.", fam="H+C",
   fixed=["Đoạn có **bốn vị trí ㉠ ㉡ ㉢ ㉣**; câu cần chèn in ngay trong câu hỏi 59; 4 phương án luôn là ㉠㉡㉢㉣ theo thứ tự. Câu 60 chọn nội dung khớp."],
   flex=["Chủ đề đoạn; vị trí đúng (ngẫu nhiên trong bốn vị trí); câu chèn dựa vào liên từ, đại từ hay nội dung."],
   levers=["Câu chèn có đại từ hoặc liên từ chỉ rõ vị trí (dễ) hay chỉ liên kết qua nội dung (khó)."]),
 (63, 64): dict(title="Văn bản thông báo/tin nhắn: mục đích và chi tiết", cmd="63. 왜 윗글을 썼는지 맞는 것을 고르십시오. / 64. 윗글의 내용과 같은 것을 고르십시오.", fam="E+C",
   fixed=["Văn bản **dạng hình** (thông báo, tin nhắn, thư mời, quảng cáo); bản nháp ghi nội dung bằng chữ để dựng hình ở bước 6. Câu 63 hỏi mục đích viết, câu 64 chọn nội dung khớp."],
   flex=["Loại văn bản và bối cảnh (lớp học, câu lạc bộ, cửa hàng, thư mời, tin nhắn bạn bè, thông báo chung cư...); hình thức vế mục đích tùy chọn."],
   levers=["Mục đích nêu trong tiêu đề (dễ) hay phải suy từ cấu trúc văn bản (khó).", "Chi tiết là một số liệu hay là giờ kèm nơi chốn."]),
}


def fam_line(fam):
    return ", ".join(f"{f} ({FAM[f][0]})" for f in fam.split("+"))


def limits(rows, nghe, img, bo_bac=False):
    if img:
        s = "nội dung là hình hoặc biểu mẫu (không tính chữ)"
    else:
        s = f"nội dung {rng(rows, 'body_chars')} chữ Hàn"
        if nghe and rows[0]["turns"] > 0:
            s += f", {rng(rows, 'turns')} lượt thoại"
        elif not nghe and rows[0]["sents"] > 0:
            s += f", {rng(rows, 'sents')} câu"
    s += f"; mỗi phương án trung bình {rng(rows, 'opt_chars')} chữ"
    hi = hi_max(rows)
    s += "; không có từ ngoài trần cấp 2" if hi == 0 else f"; tối đa {hi} từ ngoài trần cấp 2 mỗi câu"
    t = None if (img or bo_bac) else tiers(rows)
    return s + (f". Khoảng chia độ dài: {t}" if t else "") + "."


def gioi_han_loi_thoai(a, b):
    """(sàn thấp nhất, trần cao nhất) chữ Hàn của lời thoại nhóm Nghe T1 17–30 theo bảng 8 kỳ thật `design-guide/pbt/topik1-nghe-loi-thoai.md`
    (2026-12-24; áp từ PBT-T1-0088); None nếu không phải nhóm đó hoặc chưa có bảng. Khoảng cũ dựng từ body_chars (gồm cả câu hỏi) lệch với cách máy
    kiểm đếm (chỉ lời thoại): cận dưới 117 ở câu 25 trong khi đề thật chỉ 106–119, nên chặn nhầm 38/112 câu của đề thật."""
    if not 17 <= a <= 30:
        return None
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import b5_check_nghe_t1 as N1
    bang = N1.doc_bang_loi_thoai(str(ROOT / "design-guide" / "pbt" / "topik1-nghe-loi-thoai.md"))
    ts = [N1.tran_san(bang, q) for q in range(a, b + 1) if q in bang]
    return (min(x[0] for x in ts), max(x[1] for x in ts)) if ts else None


def section(a, b, spec, part):
    nghe = part == "nghe"
    rows = by_g[(part, f"{a}-{b}")]
    img = (a, b) in ((40, 42), (63, 64))
    L = [f"### Câu {a}–{b}: {spec['title']}", ""]
    L.append(f"- **Câu lệnh chuẩn (giữ nguyên):** {spec['cmd']}")
    goals = [(q, frame[q]["muc_tieu_vi"] or frame[q]["muc_tieu_danh_gia"], frame[q]["loai_cau_vi"] or frame[q]["loai_cau"],
              frame[q]["muc_tieu_danh_gia"], frame[q]["loai_cau"]) for q in range(a, b + 1)]
    if len({(g[3], g[4]) for g in goals}) == 1:
        L.append(f"- **Đo (cố định):** {goals[0][1]}; dạng câu: {goals[0][2]}.")
    else:
        for g in goals:
            L.append(f"- **Câu {g[0]} (cố định):** {g[1]}; dạng câu: {g[2]}.")
    L.append(f"- **Điểm (cố định):** {pts(a, b)}.")
    L.append("- **Bắt buộc của dạng câu:** " + " ".join(spec["fixed"]))
    L.append("- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**")
    L += [f"  - {x}" for x in spec["flex"]]
    lt = gioi_han_loi_thoai(a, b) if nghe else None
    gh = limits(rows, nghe, img, bo_bac=bool(lt))      # nhóm Nghe 17–30: bỏ bậc dài/ngắn (độ dài bám bảng đề thật, không tăng theo mức khó)
    if lt:
        gh = re.sub(r"nội dung \d+[–-]\d+ chữ Hàn", f"nội dung {lt[0]}–{lt[1]} chữ Hàn (lời thoại, không tính nhãn và chú thích; từng câu và tổng ở `topik1-nghe-loi-thoai.md`)", gh, count=1)
    L.append(f"- **Giới hạn:** {gh}")
    L.append(f"- **Họ phương án nhiễu áp dụng:** {fam_line(spec['fam'])}. Rút chiến lược theo quy tắc ở `chung.md`, không gắn với số câu.")
    L.append("- **Đòn bẩy độ khó (chọn bậc cho từng câu theo phân bố của đề):** " + " ".join(spec["levers"]))
    L.append("")
    return L


def doc_long():
    L = ["## Câu 49–56, 61–62, 65–70: đoạn dài có chỗ trống ㉠", ""]
    L.append("Tám nhóm hai câu có chung hình thức: một đoạn văn dài, **câu đầu điền chỗ trống ㉠**, **câu sau hỏi nội dung** (chủ đề ở 52, điều có thể biết ở 70).")
    L.append("")
    L.append("- **Câu lệnh chuẩn (giữ nguyên):** 다음을 읽고 물음에 답하십시오. Câu đầu: ㉠에 들어갈 말로 가장 알맞은 것을 고르십시오. Câu sau: 윗글의 내용과 같은 것을 고르십시오. (Riêng 51–52: câu sau là 무엇에 대한 내용인지 맞는 것을 고르십시오; 69–70: 윗글의 내용으로 알 수 있는 것을 고르십시오.)")
    L.append("- **Bắt buộc:** đúng **một** chỗ trống ㉠ trong đoạn; câu sau có 4 phương án là mệnh đề; loại văn bản (tùy bút hay văn giải thích) và điểm theo bảng dưới (cố định).")
    L.append("- **Linh hoạt, chọn ngẫu nhiên và đa dạng hóa:**")
    L.append("  - **Loại chỗ trống ㉠:** ba loại: (a) liên từ (그래서/그러나/그리고/그러면), (b) cùng một gốc từ với 4 vĩ tố nối khác nhau (먹지만/먹거나/먹는 데/먹으면), (c) cụm vị ngữ hoặc cụm từ có nội dung khác nhau. Vị trí từng loại rút ngẫu nhiên, nhưng **cơ cấu 8 chỗ phải đúng đề thật (8 kỳ): cụm 4–7, vĩ tố 0–4, liên từ 0–1** (đề thật có đúng 1 liên từ ở 7/8 kỳ; chi tiết `topik1-doc-doan.md`, máy kiểm D11 CHẶN khi lệch).")
    L.append("  - **Độ dài đoạn:** bám trung bình theo từng câu của bảng trong `topik1-doc-doan.md` (đề thật 8 kỳ; lệch không quá khoảng ±10% mỗi câu); máy kiểm CHẶN khi một câu dài hơn 1,30 × trung bình hoặc khi trung bình tỉ lệ gộp vượt 1,12. Đề mình trước đây dài hơn đề thật ở mọi vị trí (+13% đến +42%).")
    L.append("  - Chủ đề, nhân vật, thì, mạch triển khai (nguyên nhân, so sánh, kể chuyện, giải thích); vị trí chỗ trống trong đoạn; kiểu câu chi tiết (xem họ C). Mỗi nhóm trong 8 nhóm dùng một chủ đề khác nhau.")
    L.append("- **Họ phương án nhiễu áp dụng:** F (chỗ trống), C (câu chi tiết), B (câu chủ đề của 52), D hoặc C (câu 70 hỏi điều có thể biết).")
    L.append("")
    L.append("| Câu | Loại văn bản (cố định) | Điểm (cố định) | Nội dung (chữ) | Số câu trong đoạn | Từ ngoài trần tối đa |")
    L.append("|---|---|---|---|---|---|")
    for a, b, kind in LONG:
        rows = by_g[("doc", f"{a}-{b}")]
        L.append(f"| {a}–{b} | {kind} | {pts(a, b)} | {rng(rows, 'body_chars')} | {rng(rows, 'sents')} | {hi_max(rows)} |")
    L.append("")
    L.append("Không còn \"khoảng chia độ dài\" (ngắn/vừa/dài) cho các nhóm này từ PBT-T1-0088: độ khó không tăng bằng độ dài đoạn, vì đề thật rất ổn định về độ dài (xem `topik1-doc-doan.md`).")
    L.append("")
    L.append("- **Đòn bẩy độ khó:** độ dài đoạn; loại chỗ trống (liên từ nối hai câu rõ quan hệ là dễ, cụm vị ngữ phải hợp với hai câu liền kề là khó); câu chi tiết lặp lại một câu (dễ) hay diễn đạt lại (khó); câu 70 yêu cầu suy luận.")
    L.append("")
    return L


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    topics = (ROOT / "vocab" / "topics.md").read_text(encoding="utf-8")
    t1 = re.findall(r"- Bai \d+: (.+)", topics.split("## Cap 2")[0])
    t2 = re.findall(r"- Bai \d+: (.+)", topics.split("## Cap 2")[1].split("## Cap 3")[0])
    txt_pt = (W / "topik1_points_test.txt").read_text(encoding="utf-8")
    n_pt = re.search(r"So nhom co diem khac nhau: (\d+)", txt_pt).group(1)

    hdr = lambda title: [f"# Design-guide TOPIK I PBT: {title}", "",
        "Cấu trúc đề (số câu, điểm, thời gian) xem `standard/pbt/PBT-standard.md`. Câu lệnh theo hướng dẫn câu lệnh NIIED hiện hành.", ""]

    # ===================== CHUNG =====================
    C = hdr("quy tắc chung")
    C += ["## 1. Cố định và linh hoạt", "",
          "Mỗi đề soạn ra phải **đúng cấu trúc chuẩn** và mỗi đề phải **khác các đề khác**. Vì vậy chỉ cố định những thứ sau, mọi thứ còn lại linh hoạt:", "",
          "**Cố định (không được đổi):**",
          "- Cấu trúc đề theo `PBT-standard.md`: số câu, thứ tự các nhóm câu, điểm từng câu.",
          "- **Câu lệnh chuẩn** của từng nhóm câu, giữ nguyên văn.",
          "- Mục tiêu đo và dạng câu của từng câu (xem dòng \"Đo (cố định)\" ở file Nghe và Đọc), kể cả loại văn bản của câu Đọc.",
          "- 4 phương án ①②③④, đúng một đáp án; các điều kiện hợp lệ ở mục 6 và danh mục cấm ở mục 8.", "",
          "**Linh hoạt (phải đa dạng hóa, chọn ngẫu nhiên cho mỗi đề):** chủ đề và bối cảnh, từ vựng cụ thể, nhân vật, kiểu phương án nhiễu, loại chỗ trống, hình thức câu trả lời, vị trí đáp án đúng, độ khó từng câu, độ dài trong giới hạn. **Không gán các thứ này theo số câu.** Ví dụ không được quy định \"câu 28 luôn đảo chủ thể\" hay \"câu 29 luôn là lý do của nhân vật khác\".", ""]
    C += ["## 2. Chủ đề và bối cảnh", "",
          "- Mỗi nhóm câu rút **ngẫu nhiên** chủ đề riêng từ mục lục giáo trình; hai nhóm trong cùng một đề không dùng cùng chủ đề (trừ hai câu dùng chung một đoạn).",
          "- Cấp 1: " + ", ".join(t1) + ".",
          "- Cấp 2: " + ", ".join(t2) + ".",
          "- Bối cảnh Nghe rút từ các nơi và tình huống đời sống: cửa hàng, nhà, trường, bệnh viện, nhà hàng, điện thoại, đường phố, công ty, ngân hàng, bưu điện, thông báo cộng đồng...",
          "- Chủ đề và bối cảnh được phép lặp lại giữa các đề; không có ràng buộc trùng ở cấp chủ đề. Chống trùng nằm ở cấp câu hỏi và đáp án (mục 5, quy tắc 7).", ""]
    C += ["## 3. Từ vựng", "",
          "- **Trần từ vựng TOPIK I là cấp 2** (kho cộng dồn cấp 1–2 trong `vocab/vocab_final.tsv`). Từ rút theo chủ đề đã chọn (từ của các bài học cùng chủ đề), không dùng một bộ từ cố định cho mọi đề.",
          "- Từ khóa mang đáp án (danh từ, động từ) không lặp lại ở quá 2 câu trong cùng một đề.",
          "- Câu ngắn (Nghe 1–16, Đọc 31–39) không dùng từ ngoài trần. Đoạn dài được dùng ít từ ngoài trần, không vượt mức \"từ ngoài trần tối đa\" của nhóm; đó phải là từ thông dụng, không nằm ở chỗ trống hay phương án đáp án, và phải ghi vào báo cáo \"từ ngoài giáo trình\".",
          "- Tên riêng hư cấu thông dụng (민수, 수미, 마이클, 김준호), số và tín hiệu âm thanh (딩동댕) không tính vào trần.", ""]
    C += ["## 4. Phương án nhiễu: thư viện chiến lược", "",
          "Mỗi họ dạng câu có một thư viện chiến lược. Với mỗi câu trắc nghiệm, soạn đáp án đúng trước, rồi **rút ngẫu nhiên** chiến lược cho từng phương án nhiễu từ họ tương ứng. Bản nháp ghi chiến lược đã dùng cho từng nhiễu để kiểm tra, nhưng việc gán là ngẫu nhiên, không theo số câu.", ""]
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
          "3. **Vị trí đáp án đúng** ngẫu nhiên, đạt phân bố ở mục 6; không gắn một kiểu nhiễu với một vị trí.",
          "4. Độ dài và khung ngữ pháp của đáp án đúng không khác hệ thống với nhiễu; đáp án đúng không luôn là phương án dài nhất hoặc ngắn nhất.",
          "5. **Loại chỗ trống** (liên từ, vĩ tố, cụm) chọn ngẫu nhiên; trong 8 nhóm đoạn dài của phần Đọc có ít nhất 2 loại khác nhau và mỗi loại không quá 4 chỗ. **Ngoại lệ TOPIK I từ PBT-T1-0088 (2026-12-23):** cơ cấu theo đề thật 8 kỳ (cụm 4–7, vĩ tố 0–4, liên từ 0–1), xem `topik1-doc-doan.md`.",
          "6. **Chủ đề và bối cảnh** không trùng giữa các nhóm trong đề (mục 2); được phép lặp với các đề khác. Nghe 30 câu dùng ít nhất 6 bối cảnh khác nhau.",
          "7. **Độ giống giữa hai đề:** tỉ lệ câu cùng ý với một câu của đề khác (cùng tình huống, cùng thông tin cần nghe hoặc đọc và cùng đáp án đúng, dù diễn đạt khác) không quá 20% so với bất kỳ đề nào trong sổ đề. Lặp chủ đề hoặc bối cảnh không tính là giống; nội dung câu hỏi và đáp án phải khác. **Ngoại lệ TOPIK I Nghe câu 1–14 và Đọc câu 31–39 (từ PBT-T1-0088, người dùng duyệt 2026-12-18):** đề thật lặp đáp án qua các kỳ (은행, 서점, 고향, 나라, 아주...), nên được dùng lại đáp án (Nghe 5–14 và Đọc 31–33 lấy từ danh sách `topik1-nghe-dap-an.md`); chỉ tính trùng khi lời thoại hoặc đoạn văn gần như y hệt.",
          "8. **Độ khó:** bậc từng câu rút ngẫu nhiên theo phân bố cố định của đề (bảng khung câu ở bước 3), không gắn một bậc với một số câu cố định giữa các đề.", ""]
    C += ["## 6. Điều kiện hợp lệ của mọi câu trắc nghiệm", "",
          "- 4 phương án, **đúng một đáp án**; câu lệnh giữ nguyên văn.",
          "- Đáp án đúng phân bố gần đều ①–④: Nghe 30 câu mỗi phương án 7–8 lần; Đọc 40 câu mỗi phương án đúng 10 lần.",
          "- Điểm từng câu theo `PBT-standard.md`, không đổi theo độ khó của câu soạn.",
          "- Đủ căn cứ: giải được từ đoạn văn, hội thoại hoặc hình trong chính bản nháp.",
          "- Phương án sai phải sai **xác định được lý do**; không tạo phương án thứ hai bảo vệ được; đáp án đúng không lộ qua độ dài, lỗi ngữ pháp hay cách diễn đạt khác biệt.", ""]
    C += ["## 7. Độ khó", "",
          f"**Không dùng điểm của câu làm bậc độ khó** (kiểm trên {n_pt} nhóm có điểm khác nhau: câu điểm cao không nhất quán dài hơn hay khó từ hơn câu điểm thấp). Bậc dễ, vừa, khó của một câu đặt bằng các đòn bẩy; mỗi nhóm câu ghi đòn bẩy riêng ở file Nghe và Đọc:", "",
          "1. **Độ dài nội dung** trong giới hạn của nhóm (khoảng chia ngắn, vừa, dài). Nhóm có giới hạn quá hẹp (chênh dưới 10 chữ) không dùng đòn bẩy này.",
          "2. **Mức suy luận:** chi tiết nói trực tiếp dễ hơn chi tiết phải diễn đạt lại hoặc suy ra.",
          "3. **Độ gần của phương án nhiễu:** nhiễu khác rõ nội dung là dễ; nhiễu cùng từ khóa với đáp án, chỉ khác chủ thể hoặc điều kiện là khó.",
          "4. **Số lượt thoại và số thông tin phải giữ** (Nghe).", ""]
    C += ["## 8. Danh mục cấm nội dung", "",
          "- Không dùng tên người nổi tiếng, thương hiệu, tổ chức hoặc địa danh có thật; dùng tên hư cấu thông dụng.",
          "- Không dùng chủ đề chính trị, tôn giáo, bạo lực, y tế nặng, nội dung người lớn, hay kiến thức chuyên môn ngoài đời sống thường ngày.",
          "- Không đòi hỏi kiến thức văn hóa Hàn đặc thù ngoài những gì đã học ở cấp 1–2.",
          "- Không tạo độ khó bằng yếu tố ngoài mục tiêu đo: từ ngoài trần, câu dài hơn giới hạn, âm thanh khó nghe, hay thiếu dữ kiện để giải.",
          "- Không để hai phương án cùng đúng, và không để đáp án đúng phụ thuộc vào cách hiểu riêng của người giải.", ""]
    (OUT / "chung.md").write_text("\n".join(C), encoding="utf-8")

    # ===================== NGHE =====================
    N = hdr("Nghe (câu 1–30)")
    N += ["Lời thoại viết dạng `여자 :` / `남자 :` (hoặc `가 :` / `나 :` ở <보기>); lượt trả lời cần chọn để trống bằng `____`. Độ dài tính bằng số chữ Hàn của lời thoại. Quy tắc chung (cố định và linh hoạt, thư viện nhiễu, quy tắc đa dạng, từ vựng, độ khó, cấm) ở `chung.md`.", ""]
    for (a, b), sp in NGHE.items():
        N += section(a, b, sp, "nghe")
    (OUT / "topik1-nghe.md").write_text("\n".join(N), encoding="utf-8")

    # ===================== DOC =====================
    D = hdr("Đọc (câu 31–70)")
    D += ["Độ dài tính bằng số chữ Hàn của đoạn và câu hỏi (không tính phương án); nhóm hai câu dùng chung một đoạn thì đoạn tính cho cả hai câu. Quy tắc chung ở `chung.md`.", ""]
    for (a, b), sp in DOC.items():
        D += section(a, b, sp, "doc")
    D += doc_long()
    for (a, b), sp in DOC_OTHER.items():
        D += section(a, b, sp, "doc")
    (OUT / "topik1-doc.md").write_text("\n".join(D), encoding="utf-8")

    h = []
    for p in sorted((ROOT / "exams" / "pbt" / "_text" / "TOPIK_I").glob("Ky_*/*.txt")):
        h.append(f"{p.relative_to(ROOT)}\t{hashlib.sha256(p.read_bytes()).hexdigest()[:16]}")
    (ROOT / "design-guide" / ".samples-hash").write_text("\n".join(h), encoding="utf-8")
    for n in ("topik1-chung", "topik1-nghe", "topik1-doc"):
        t = (OUT / f"{n}.md").read_text(encoding="utf-8")
        print(n, len(t.splitlines()), "dong,", len(t), "ky tu")


if __name__ == "__main__":
    print("Dung a2g_build_guides.py de sinh toan bo design-guide (file nay la thu vien du lieu TOPIK I).")
