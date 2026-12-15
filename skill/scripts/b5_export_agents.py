#!/usr/bin/env python3
"""Export portable roles and per-role models; exports do not prove runtime availability.

--profile selects the host; --role-model overrides one role. --model-map remains
compatible with tier-based callers and now applies to every output format.
"""
import argparse
import json
import sys
from pathlib import Path
from agent_runtime import ROOT, read, resolve
from b0_agents import overrides

TOOL_MAP = {"doc": ["Read"], "ghi": ["Write"], "tim": ["Grep", "Glob"],
            "chay": ["Bash"], "sua": ["Edit"]}


def body(role):
    return ("Bạn là agent «" + role["ten"] + "». Chỉ đọc lời giao việc của vai được giao, "
            "không thừa kế lịch sử điều phối.\n\nVai đầy đủ: `" + role["file_vai"] + "`.\n\n" +
            "\n".join("- " + h for h in role["huong_dan"]) +
            "\n- Không có công cụ ghi: trả JSON theo lược đồ của lời giao việc để chuyển giao; "
            "không tự nhận đã lưu file hoặc hoàn tất tác vụ tự động.\n")


def export(plan, format_name, out):
    out = Path(out)
    if format_name == "json":
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return
    out.mkdir(parents=True, exist_ok=True)
    for role in plan["vai"]:
        model = role["model"]
        heading = "# " + role["ten"] + "\n\n"
        if format_name == "claude-code":
            tools = [tool for key in role["cong_cu"] for tool in TOOL_MAP[key]]
            if model is None:
                heading = "# CHƯA CẤU HÌNH MODEL — " + role["ten"] + "\n\nKhông gọi vai này trước khi resolve model.\n\n"
            else:
                heading = ("---\nname: " + role["ten"] + "\ndescription: " + role["mo_ta"] +
                           "\nmodel: " + model + "\ntools: " + ", ".join(tools) + "\n---\n\n")
        content = (heading + "Profile: " + plan["profile"] + "; model: " + (model or "CHƯA CẤU HÌNH") +
                   "; reasoning: " + (role.get("reasoning_effort") or "mặc định nền tảng") +
                   "\nCô lập: " + role["co_lap"] + "\n\n" + body(role))
        # Unresolved Claude definitions stay outside agent discovery, never inherit parent model.
        suffix = ".unconfigured" if format_name == "claude-code" and model is None else ".md"
        if format_name == "claude-code":
            old_suffix = ".md" if model is None else ".unconfigured"
            previous = out / (role["ten"] + old_suffix)
            if previous.exists():
                previous.unlink()
        (out / (role["ten"] + suffix)).write_text(content, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("format", choices=("claude-code", "markdown", "json"))
    parser.add_argument("--out")
    parser.add_argument("--profile", choices=("claude-code", "codex", "generic"))
    parser.add_argument("--role-model", action="append", default=[])
    parser.add_argument("--model-map")
    args = parser.parse_args()
    profile = args.profile or ("claude-code" if args.format == "claude-code" else "generic")
    bindings = overrides(args.role_model)
    if args.model_map:
        tiers = overrides(args.model_map.split(","))
        if set(tiers) - {"nhe", "manh", "khac"}:
            raise ValueError("--model-map chỉ nhận nhe, manh, khac")
        for role in read(ROOT / "skill/agents/vai.json")["vai"]:
            if role["bac"] in tiers:
                bindings.setdefault(role["id"], tiers[role["bac"]])
    plan = resolve(profile, overrides=bindings)
    default = ROOT / (".claude/agents" if args.format == "claude-code" else
                      "skill/agents/markdown" if args.format == "markdown" else "skill/agents/vai-xuat.json")
    export(plan, args.format, args.out or default)
    print("Đã xuất " + str(len(plan["vai"])) + " vai; cấu hình chưa phải bằng chứng gọi model.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        sys.exit(str(error))
