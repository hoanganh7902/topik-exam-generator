#!/usr/bin/env python3
"""Phần B, bước 4 (chuẩn bị): kho ứng viên chủ đề + gợi ý từ vựng cho từng nhóm câu của một đề.

Cách chạy:
  python3 -I skill/scripts/b4_vocab_hint.py <khung.tsv> <ra.md> [--seed N]

Khung KHÔNG gán chủ đề cụ thể (chỉ có cột huong_dan_chu_de). Với mỗi nhóm, script:
  - ghi lại hướng dẫn chủ đề của nhóm;
  - xáo ngẫu nhiên (theo --seed, mặc định lấy từ nội dung khung) một KHO ỨNG VIÊN chủ đề từ vocab/topics.md
    (TOPIK I cấp 1-2; TOPIK II cấp 3-6 và các lĩnh vực xã hội); mô hình CHỌN trong kho theo hướng dẫn, được bỏ
    qua mục nào không hợp, không bắt buộc dùng mục nào; chủ đề không trùng giữa các nhóm trong đề;
  - với mỗi ứng viên, liệt kê từ của bài giáo trình cùng tên (cấp không vượt trần), chỉ NNG, VV, VA, MAG, NNB, MM.
Cuối file có "Từ nền cấp 1" dùng chung và một kho bối cảnh đời sống (xáo) cho các nhóm cần bối cảnh.
Mô hình chỉ nhận danh sách ngắn này khi soạn nháp, không nhận cả kho từ. Từ ngoài danh sách vẫn được dùng nếu
tra ra cấp hợp lệ (ghi vào báo cáo "từ ngoài giáo trình").
"""
import csv
import hashlib
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KEEP_TAGS = {"NNG", "VV", "VA", "MAG", "NNB", "MM"}
LIMIT_LESSON = 15
LIMIT_BASE = 60
MIN_CAND = 6
BOI_CANH = ["cửa hàng", "nhà", "trường học", "bệnh viện", "nhà hàng", "điện thoại", "đường phố", "công ty",
            "ngân hàng", "bưu điện", "thông báo cộng đồng"]
LINH_VUC_T2 = ["xã hội", "khoa học", "kinh tế", "giáo dục", "văn hóa", "lịch sử", "sức khỏe", "tâm lý", "môi trường"]


def read_tsv(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def load_topics(level):
    want = {1, 2} if level == 1 else {3, 4, 5, 6}
    topics, cap = [], None
    for line in (ROOT / "vocab" / "topics.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"## Cap (\d+)", line)
        if m:
            cap = int(m.group(1))
            continue
        m = re.match(r"- Bai \d+: (.+)", line)
        if m and cap in want and m.group(1).strip() not in topics:
            topics.append(m.group(1).strip())
    if level == 2:
        topics += LINH_VUC_T2
    return topics


def main(argv):
    args = argv[1:]
    seed = None
    if "--seed" in args:
        i = args.index("--seed")
        seed = int(args[i + 1])
        del args[i:i + 2]
    if len(args) != 2:
        print(__doc__)
        return 2
    khung = read_tsv(args[0])
    if "huong_dan_chu_de" not in khung[0]:
        print("KHÔNG ĐẠT: khung thiếu cột huong_dan_chu_de (khung cũ, dựng lại bằng b2_build_frame.py)")
        return 1
    if seed is None:
        seed = int(hashlib.sha256(Path(args[0]).read_bytes()).hexdigest()[:8], 16)
    rng = random.Random(seed)
    level = 1 if int(khung[0]["tran_tu_vung"]) <= 2 else 2
    topics = load_topics(level)
    vocab = read_tsv(ROOT / "vocab" / "vocab_final.tsv")
    lessons = read_tsv(ROOT / "vocab" / "lessons.tsv")
    title2 = {}
    for r in lessons:
        title2.setdefault(r["title"].strip(), []).append((r["book"], int(r["level"]), r["lesson"]))
    base = [w for w in vocab if w["level"] == "1" and w["tag"] in KEEP_TAGS]
    base.sort(key=lambda w: -int(w["count"]))
    base = base[:LIMIT_BASE]

    groups, seen = [], {}
    for r in khung:
        key = (r["ky_nang"], r["nhom_dang"])
        if key not in seen:
            seen[key] = [r["huong_dan_chu_de"], int(r["tran_tu_vung"]), 0]
            groups.append(key)
        seen[key][2] += 1

    out = ["# Kho ứng viên chủ đề và gợi ý từ vựng theo nhóm câu", "",
           f"Nguồn: `vocab/vocab_final.tsv`, `vocab/topics.md`; khung: `{args[0]}`; seed {seed}.", "",
           "Các chủ đề dưới đây chỉ là ứng viên xáo ngẫu nhiên: chọn theo hướng dẫn của nhóm, được bỏ qua mục nào "
           "không hợp, chủ đề không trùng giữa các nhóm trong đề. Không bắt buộc dùng.", ""]
    pool = list(topics)
    rng.shuffle(pool)
    for sk, nd in groups:
        hd, tran, n = seen[(sk, nd)]
        if sk == "Viết":
            out += [f"## {sk} {nd} (trần cấp {tran})", "", f"Hướng dẫn: {hd}", ""]
            continue
        k = max(MIN_CAND, n * 2)
        # kho không đủ thì nạp lại phần đã dùng (xáo); ứng viên có thể lặp giữa nhóm, việc chọn không trùng do bước 4
        if len(pool) < k:
            extra = [t for t in topics if t not in pool]
            rng.shuffle(extra)
            pool += extra
        cands = pool[:k]
        pool = pool[k:]
        out += [f"## {sk} {nd} (trần cấp {tran})", "", f"Hướng dẫn: {hd}", "", f"Ứng viên chủ đề ({len(cands)}):", ""]
        for t in cands:
            hits = title2.get(t, [])
            words = []
            for book, lv, ls in hits:
                first = f"{book}L{ls}"
                for w in vocab:
                    if w["first_lesson"] == first and w["tag"] in KEEP_TAGS and int(w["level"]) <= tran:
                        words.append(w)
            words.sort(key=lambda w: -int(w["count"]))
            words = words[:LIMIT_LESSON]
            wl = "; ".join(f"{w['word']} ({w['nghia_viet']})" for w in words) if words else "(không có bài cùng tên)"
            out.append(f"- {t}: {wl}")
        out.append("")
    ctx = list(BOI_CANH)
    rng.shuffle(ctx)
    out += ["## Kho bối cảnh đời sống (xáo)", "", "; ".join(ctx), "",
            "## Từ nền cấp 1 (dùng chung)", "", "; ".join(f"{w['word']} ({w['nghia_viet']})" for w in base), ""]
    Path(args[1]).write_text("\n".join(out), encoding="utf-8")
    print(f"ĐẠT: {len(groups)} nhóm, seed {seed}, ghi {args[1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
