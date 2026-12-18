#!/usr/bin/env python3
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[6]
run_dir = Path(__file__).resolve().parent
plan = json.loads((run_dir / "topic-plan.json").read_text(encoding="utf-8"))
template_root = root / "exams" / "pbt" / "PBT-T2-0078" / "giao-viec"

for code, parts in plan.items():
    out_dir = root / "exams" / "pbt" / code / "giao-viec"
    out_dir.mkdir(parents=True, exist_ok=True)
    (root / "exams" / "pbt" / code / "parts").mkdir(parents=True, exist_ok=True)
    for part, topics in parts.items():
        text = (template_root / f"{part}.md").read_text(encoding="utf-8")
        text = text.replace("PBT-T2-0078", code)
        other = [f"{name}: {value}" for name, value in parts.items() if name != part]
        replacement = f"Chủ đề: {topics}. Tránh chủ đề phần khác: " + "; ".join(other) + ".\nĐịnh dạng:"
        text, count = re.subn(r"Chủ đề: .*?\nĐịnh dạng:", replacement, text, count=1, flags=re.S)
        if count != 1:
            raise SystemExit(f"Không thay được khối chủ đề: {code}/{part}")
        (out_dir / f"{part}.md").write_text(text, encoding="utf-8")
    (out_dir / "topic-plan.json").write_text(json.dumps(parts, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("generated", len(plan) * 5, "prompt files")
