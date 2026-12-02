#!/usr/bin/env python3
"""Xuất định nghĩa agent từ bản mô tả trung lập skill/agents/vai.json sang định dạng của từng ứng dụng.

  python3 skill/scripts/b5_export_agents.py claude-code [--out <thư mục>] [--model-map nhe=sonnet,manh=opus,khac=fable]
  python3 skill/scripts/b5_export_agents.py markdown    [--out <thư mục>]
  python3 skill/scripts/b5_export_agents.py json        [--out <tệp>]

  claude-code : mỗi vai một file .md có khối đầu (name, description, model, tools) cho .claude/agents/ (mặc định ghi vào .claude/agents/)
  markdown    : mỗi vai một file .md thuần, không khối đầu, không tên công cụ riêng: dán làm hướng dẫn hệ thống ở ứng dụng bất kỳ
  json        : một tệp JSON liệt kê vai với bậc mô hình, công cụ trừu tượng và hướng dẫn, để viết bộ chuyển đổi cho ứng dụng khác
Thêm định dạng mới: thêm một hàm vào BO_XUAT và ánh xạ công cụ vào CONG_CU_MAP.
Bản gốc nội dung vai vẫn là skill/evals/vai/*.md; file xuất chỉ là lớp cấu hình mỏng và KHÔNG sửa tay.
"""
import argparse, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
VAI_JSON = os.path.join(ROOT, "skill", "agents", "vai.json")

MODEL_MAC_DINH = {"nhe": "sonnet", "manh": "opus", "khac": "fable"}
CONG_CU_MAP = {"claude-code": {"doc": ["Read"], "ghi": ["Write"], "tim": ["Grep", "Glob"], "chay": ["Bash"], "sua": ["Edit"]}}
NHAN = {"doc": "đọc file", "ghi": "ghi file", "tim": "tìm kiếm trong file", "chay": "chạy lệnh", "sua": "sửa file"}


def load():
    return json.load(open(VAI_JSON, encoding="utf-8"))["vai"]


def than(v):
    ls = [f"Bạn là agent «{v['ten']}» của evals vòng 1. Đọc file lời giao việc mà người gọi chỉ ra "
          f"(một trong: {', '.join('`vong1/luot/' + x + '`' for x in v['lenh_giao'])}, trong thư mục `exams/pbt/<mã đề>/`) "
          f"và làm đúng nội dung trong đó. Vai trò đầy đủ: `{v['file_vai']}`; quy tắc chung: `skill/evals/vai/quy-tac-chung.md`.", ""]
    ls += ["- " + h for h in v["huong_dan"]]
    ls += ["- Nếu không có công cụ ghi file, in JSON kết quả đầy đủ trong MỘT khối ```json để người dùng lưu vào đường dẫn kết quả ghi trong lời giao việc."]
    return "\n".join(ls) + "\n"


def xuat_claude_code(vai, out, model_map):
    os.makedirs(out, exist_ok=True)
    for v in vai:
        tools = []
        for c in v["cong_cu"]:
            tools += CONG_CU_MAP["claude-code"][c]
        fm = (f"---\nname: {v['ten']}\ndescription: {v['mo_ta']}\nmodel: {model_map[v['bac']]}\ntools: {', '.join(tools)}\n---\n\n")
        open(os.path.join(out, v["ten"] + ".md"), "w", encoding="utf-8").write(fm + than(v))
    return len(vai)


def xuat_markdown(vai, out, model_map):
    os.makedirs(out, exist_ok=True)
    for v in vai:
        t = (f"# {v['ten']}\n\n{v['mo_ta']}\n\n"
             f"Bậc mô hình gợi ý: {v['bac']} (nhe = nhanh, rẻ; manh = mạnh; khac = mô hình khác hẳn các vai còn lại).\n"
             f"Năng lực cần có: {', '.join(NHAN[c] for c in v['cong_cu'])}.\n"
             f"Cô lập: {v['co_lap']}.\n\n" + than(v))
        open(os.path.join(out, v["ten"] + ".md"), "w", encoding="utf-8").write(t)
    return len(vai)


def xuat_json(vai, out, model_map):
    d = os.path.dirname(out)
    if d:
        os.makedirs(d, exist_ok=True)
    json.dump({"vai": vai}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return len(vai)


BO_XUAT = {"claude-code": xuat_claude_code, "markdown": xuat_markdown, "json": xuat_json}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dinh_dang", choices=sorted(BO_XUAT))
    ap.add_argument("--out", default=None)
    ap.add_argument("--model-map", default=None, help="vd nhe=haiku,manh=sonnet,khac=opus")
    a = ap.parse_args()
    mm = dict(MODEL_MAC_DINH)
    if a.model_map:
        for kv in a.model_map.split(","):
            k, _, v = kv.partition("=")
            if k not in mm or not v:
                sys.exit(f"--model-map sai: {kv!r} (khóa hợp lệ: nhe, manh, khac)")
            mm[k] = v
    out = a.out or {"claude-code": os.path.join(ROOT, ".claude", "agents"),
                    "markdown": os.path.join(ROOT, "skill", "agents", "markdown"),
                    "json": os.path.join(ROOT, "skill", "agents", "vai-xuat.json")}[a.dinh_dang]
    n = BO_XUAT[a.dinh_dang](load(), out, mm)
    print(f"Đã xuất {n} vai ({a.dinh_dang}) vào {out}")


if __name__ == "__main__":
    main()
