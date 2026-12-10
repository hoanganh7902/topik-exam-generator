#!/usr/bin/env python3
"""Phần B, bước 1: nhận yêu cầu tạo đề, kiểm điều kiện, cấp mã đề.

Cách chạy:
  python3 -I skill/scripts/b1_init_exam.py <thư mục project> <pbt|ibt> <1|2> [--reserve]

- Chỉ kiểm file có tồn tại và không rỗng (không đọc nội dung).
- Thiếu file thì in danh sách thiếu và thoát mã 1, không cấp mã.
- Đủ thì in mã đề tiếp theo (quét exams/<hình thức>/ tìm mã lớn nhất của loại đó, cộng 1).
- Mặc định chỉ in mã (không tạo gì). Thêm --reserve để tạo thư mục exams/<hình thức>/<mã>/ giữ chỗ.
"""
import re
import sys
from pathlib import Path

PREFIX = {"1": "T1", "2": "T2"}

# File bắt buộc theo hình thức + loại đề (đường dẫn tương đối với thư mục project).
def required_files(form, level):
    common = [
        f"standard/{form}/PBT-standard.md",
        "vocab/vocab_final.tsv",
        "vocab/topics.md",
        f"design-guide/{form}/chung.md",
    ]
    # PBT-standard.md là nguồn cấu trúc duy nhất.
    if level == "1":
        extra = [
            f"design-guide/{form}/topik1-nghe.md",
            f"design-guide/{form}/topik1-doc.md",
        ]
    else:
        extra = [
            f"design-guide/{form}/topik2-nghe.md",
            f"design-guide/{form}/topik2-doc.md",
            f"design-guide/{form}/topik2-viet.md",
        ]
    return common + extra


def next_code(exams_dir, form, level):
    prefix = f"{form.upper()}-{PREFIX[level]}-"
    pat = re.compile(rf"^{re.escape(prefix)}(\d{{4}})")
    biggest = 0
    if exams_dir.is_dir():
        for p in exams_dir.iterdir():
            m = pat.match(p.name)
            if m:
                biggest = max(biggest, int(m.group(1)))
    return f"{prefix}{biggest + 1:04d}"


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    reserve = "--reserve" in argv
    if len(args) != 3:
        print(__doc__)
        return 2
    root, form, level = Path(args[0]), args[1].lower(), args[2]
    if form == "ibt":
        print("LỖI: IBT chưa hỗ trợ (làm sau PBT).")
        return 1
    if form != "pbt" or level not in PREFIX:
        print("LỖI: hình thức phải là pbt, loại đề phải là 1 hoặc 2.")
        return 2

    missing = []
    for rel in required_files(form, level):
        f = root / rel
        if not f.is_file() or f.stat().st_size == 0:
            missing.append(rel)
    if missing:
        print(f"KHÔNG ĐẠT: thiếu {len(missing)} file cho {form.upper()} TOPIK {'I' * int(level)}:")
        for rel in missing:
            print(f"  - {rel}")
        return 1

    exams_dir = root / "exams" / form
    code = next_code(exams_dir, form, level)
    if reserve:
        (exams_dir / code).mkdir(parents=True, exist_ok=False)
    print(f"ĐẠT: đủ điều kiện cho {form.upper()} TOPIK {'I' * int(level)}.")
    print(f"Mã đề tiếp theo: {code}" + (" (đã tạo thư mục giữ chỗ)" if reserve else " (chưa giữ chỗ)"))
    if reserve and form == "pbt":
        # Bảng "đáp án ĐÃ DÙNG" cho đề mới (chống trùng từ lúc soạn): ghi vào thư mục đề để đưa vào lời giao việc soạn. Lỗi ở đây không chặn việc cấp mã.
        import subprocess
        try:
            r = subprocess.run([sys.executable, str(Path(__file__).resolve().parent / "b1_da_dung.py"), "tao", PREFIX[level],
                                "--ma", code, "--so-de", str(exams_dir), "--ghi", str(exams_dir / code / "da-dung.md")],
                               capture_output=True, text=True, timeout=120)
            print(r.stdout.strip() if r.returncode == 0 else "Chưa tạo được da-dung.md: " + (r.stderr.strip().splitlines() or ["không rõ"])[-1])
        except (OSError, subprocess.TimeoutExpired) as e:
            print(f"Chưa tạo được da-dung.md ({type(e).__name__})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
