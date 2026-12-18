"""Compact session state and instruction cache for TOPIK runs.

The cache is deliberately a summary and a hash index. It never replaces the
authoritative project instructions when those instructions change.
"""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RULE_FILES = (
    ROOT / "CLAUDE.md",
    ROOT / "skill/SKILL.md",
    ROOT / "skill/agents/dieu-phoi.md",
    ROOT / "skill/agents/nen-tang.md",
    ROOT / "skill/agents/vai.json",
    ROOT / "skill/agents/profiles.json",
)


def _now():
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def _sha256(path):
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError:
        return None


def rule_hashes():
    return {str(path.relative_to(ROOT)): _sha256(path) for path in RULE_FILES}


def _write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


SUMMARY = """# Context cache

Đây là bản tóm tắt điều phối, không thay thế file quy định gốc.

- Đọc `session-state.json` trước để biết phase, đề đang xử lý và file cần mở.
- Chỉ đọc file thuộc phase hiện tại; dùng checkpoint thay cho log của phase cũ.
- Agent soạn/eval dùng context riêng, `fork_turns="none"`, đúng model trong plan.
- Không tự điền kết quả reviewer, không đổi quyền/rules, không đoán mã đề.
- Khi hash hướng dẫn thay đổi, đọc lại file gốc và cập nhật cache trước khi giao việc.
- Khi có lỗi, ghi lỗi ngắn vào state và trỏ tới log chi tiết; không chép toàn bộ log vào context.
"""

TOKEN_KEYS = (
    "input_tokens", "cached_input_tokens", "cache_write_input_tokens",
    "output_tokens", "reasoning_output_tokens", "total_tokens", "cost",
)


def _blank_usage():
    return {key: None for key in TOKEN_KEYS}


def _usage_from(value):
    if not isinstance(value, dict):
        return None
    usage = value.get("usage") if isinstance(value.get("usage"), dict) else value
    if not any(isinstance(usage.get(key), (int, float)) for key in TOKEN_KEYS):
        return None
    return {key: usage.get(key) for key in TOKEN_KEYS}


def _sum_usage(items):
    total = _blank_usage()
    for item in items:
        for key in TOKEN_KEYS:
            value = item.get(key)
            if isinstance(value, (int, float)):
                total[key] = (total[key] or 0) + value
    return total


def refresh_token_report(run_id, base_dir=None, event=None):
    """Write a per-run usage report without guessing unavailable token counts."""
    base = Path(base_dir) if base_dir else ROOT / "skill/miwiz/automation/outputs/agent-runs"
    run_dir = base / run_id
    report_path = run_dir / "token-report.json"
    sources, usage_items = [], []
    scanned_bytes = 0
    json_files = 0
    for path in sorted(run_dir.rglob("*.json")):
        if path == report_path:
            continue
        try:
            raw = path.read_bytes()
            data = json.loads(raw.decode("utf-8"))
        except (OSError, UnicodeDecodeError, ValueError):
            continue
        json_files += 1
        scanned_bytes += len(raw)
        usage = _usage_from(data)
        if usage is not None:
            usage_items.append(usage)
            sources.append(str(path.relative_to(run_dir)))

    existing = {}
    if report_path.is_file():
        try:
            existing = json.loads(report_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            existing = {}
    events = {item.get("id"): item for item in existing.get("events", [])
              if isinstance(item, dict) and item.get("id")}
    if event and event.get("id"):
        events[event["id"]] = event
    usage = _sum_usage(usage_items)
    known = any(value is not None for value in usage.values())
    state = {}
    state_path = run_dir / "session-state.json"
    if state_path.is_file():
        try:
            state = json.loads(state_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            state = {}
    report = {
        "schema_version": 1,
        "report_type": "token_usage",
        "run_id": run_id,
        "generated_at": _now(),
        "usage_access": "reported" if known else "unavailable",
        "usage": usage,
        "events": list(events.values()),
        "non_token_metrics": {
            "agent_requests": len(events),
            "json_files_scanned": json_files,
            "bytes_scanned": scanned_bytes,
            "current_files": state.get("current_files", []),
            "rules_changed": state.get("context_cache", {}).get("rules_changed"),
        },
        "usage_sources": sources,
        "missing": None if known else "Host chưa cung cấp usage token; không suy đoán.",
    }
    _write_json(report_path, report)
    return report


def ensure_cache(run_dir):
    """Create or refresh the compact instruction cache for one run."""
    run_dir = Path(run_dir)
    cache = run_dir / "context-cache"
    hashes_path = cache / "rules-hashes.json"
    summary_path = cache / "rules-summary.md"
    current = rule_hashes()
    previous = {}
    if hashes_path.is_file():
        try:
            previous = json.loads(hashes_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            previous = {}
    changed = previous != current or not summary_path.is_file()
    if changed:
        summary_path.parent.mkdir(parents=True, exist_ok=True)
        summary_path.write_text(SUMMARY, encoding="utf-8")
        _write_json(hashes_path, current)
    return {
        "summary": str(summary_path),
        "hashes": str(hashes_path),
        "rules_changed": changed,
        "rules_hashes": current,
    }


def init_session(run_id, exams, base_dir=None, profile="codex"):
    """Create a small checkpoint without touching existing task receipts."""
    base = Path(base_dir) if base_dir else ROOT / "skill/miwiz/automation/outputs/agent-runs"
    run_dir = base / run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    context = ensure_cache(run_dir)
    state_path = run_dir / "session-state.json"
    if state_path.is_file():
        try:
            state = json.loads(state_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            state = {}
    else:
        state = {}
    state.setdefault("schema_version", 1)
    state.setdefault("run_id", run_id)
    state.setdefault("created_at", _now())
    state["updated_at"] = _now()
    state["profile"] = profile
    state.setdefault("phase", "bootstrap")
    state.setdefault("exams", {})
    for exam in exams:
        state["exams"].setdefault(exam, {"status": "pending", "phase": "bootstrap"})
    state["context_cache"] = {
        "summary": context["summary"],
        "hashes": context["hashes"],
        "rules_changed": context["rules_changed"],
    }
    state.setdefault("current_files", [])
    state.setdefault("last_error", None)
    state.setdefault("history", [])
    _write_json(state_path, state)
    refresh_token_report(run_id, base_dir=base_dir)
    return state


def update_session(run_id, phase, exams=None, current_files=None, last_error=None,
                   base_dir=None, event=None):
    base = Path(base_dir) if base_dir else ROOT / "skill/miwiz/automation/outputs/agent-runs"
    run_dir = base / run_id
    state = init_session(run_id, exams or [], base_dir=base_dir)
    old_phase = state.get("phase")
    state["phase"] = phase
    state["updated_at"] = _now()
    if current_files is not None:
        state["current_files"] = list(current_files)
    state["last_error"] = last_error
    if old_phase != phase:
        state.setdefault("history", []).append({"at": state["updated_at"], "from": old_phase, "to": phase})
    _write_json(run_dir / "session-state.json", state)
    refresh_token_report(run_id, base_dir=base_dir, event=event)
    return state

