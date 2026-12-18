"""Portable role resolution and host-tool payloads. No network, credentials or upload."""
import copy
import hashlib
import json
import re
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ROOT / "skill/agents/vai.json"
PROFILES = ROOT / "skill/agents/profiles.json"
REQUIRED = {"dieu-phoi", "soan", "giai-mu", "duyet-A", "sua-loi"}   # duyet-B, phan-xu, doc-noi-dung đã gỡ 2026-12-15


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def resolve(profile="codex", runtime=None, overrides=None, profiles=None, roles=None):
    """Inventory comes from the host. A static plan never claims models were called."""
    profiles = profiles or read(PROFILES)
    roles = copy.deepcopy(roles if roles is not None else read(ROLES)["vai"])
    if profiles.get("schema_version") != 1 or profile not in profiles.get("profiles", {}):
        raise ValueError("Profile không hợp lệ: " + profile)
    config = profiles["profiles"][profile]
    if {r["id"] for r in roles} != REQUIRED or len(roles) != len(REQUIRED):
        raise ValueError("Danh sách vai thiếu, trùng hoặc không hợp lệ")
    bindings = dict(config["roles"])
    if set(bindings) != REQUIRED:
        raise ValueError("Profile phải ánh xạ đủ từng vai")
    for key, value in (overrides or {}).items():
        if key not in REQUIRED:
            raise ValueError("Vai không hợp lệ: " + key)
        bindings[key] = value
    result = {"schema_version": 1, "profile": profile, "adapter": config["adapter"],
              "status": "configured", "max_parallel": 2, "vai": roles,
              "note": "Cấu hình thử; inventory không chứng minh đã gọi model hoặc đạt evals."}
    for role in roles:
        model = bindings[role["id"]]
        if model is not None and (not isinstance(model, str) or not re.fullmatch(r"[A-Za-z0-9_.:/-]+", model)):
            raise ValueError("Tên model không hợp lệ")
        role["model"] = model
        role["reasoning_effort"] = config.get("reasoning_effort")
    if runtime is None:
        return result
    if runtime.get("schema_version") != 1 or runtime.get("adapter") != config["adapter"]:
        raise ValueError("Inventory không khớp adapter/schema")
    if not isinstance(runtime.get("observed_at"), str) or not runtime["observed_at"].strip():
        raise ValueError("Inventory thiếu thời điểm quan sát")
    capabilities = runtime.get("capabilities", {})
    if any(capabilities.get(k) is not True for k in ("isolated_contexts", "read_files", "write_files", "run_checks", "json_results")):
        raise ValueError("Runtime chưa đủ năng lực cho lượt tự động; chỉ xuất gói chuyển giao")
    models = runtime.get("models", {})
    for role in roles:
        model = role["model"]
        info = models.get(model, {}) if model else {}
        if info.get("available") is not True or not isinstance(info.get("identity"), str) or not info["identity"].strip():
            raise ValueError("Thiếu model/danh tính cho vai " + role["id"])
        effort = role["reasoning_effort"]
        if effort and effort not in info.get("reasoning_efforts", []):
            raise ValueError("Model không hỗ trợ reasoning đã cấu hình: " + model)
        role["model_identity"] = info["identity"]
    by_id = {r["id"]: r for r in roles}
    if by_id["giai-mu"]["model_identity"] == by_id["duyet-A"]["model_identity"]:
        raise ValueError("Giải mù và duyệt bản ngữ phải dùng hai model thực khác nhau")
    if config["adapter"] not in ("codex", "claude-code", "generic"):
        raise ValueError("Chưa có adapter cho runtime")
    result.update(status="handoff_only" if config["adapter"] == "generic" else "inventory_checked",
                  observed_at=runtime["observed_at"], plan_id=uuid.uuid4().hex)
    return result


QUY_TAC_CU = "Ngay sau MỖI nhóm"   # nhịp cũ, đã thay bằng ghi 3–4 nhóm rồi kiểm một lần (2026-12-15)


def _chuan_hoa_loi_giao_viec(directory, exam, part, instruction):
    """Lời giao việc soạn còn nhịp cũ hoặc chưa có thì sinh lại ĐÚNG phần này từ mẫu chuẩn
    skill/giao-viec-mau và giao-viec/topic-plan.json (b4_giao_viec.py). Không đụng phần khác
    vì biên nhận lưu mã băm từng tệp. Không có topic-plan.json thì giữ nguyên hành vi cũ:
    tệp thiếu báo lỗi ở nơi gọi, tệp cũ còn nhịp cũ bị từ chối."""
    co_tep = instruction.is_file()
    if co_tep and QUY_TAC_CU not in instruction.read_text(encoding="utf-8"):
        return
    ke_hoach = directory / "giao-viec" / "topic-plan.json"
    if not ke_hoach.is_file():
        if co_tep:
            raise ValueError("Lời giao việc còn nhịp kiểm cũ (sau MỖI nhóm) và thiếu giao-viec/topic-plan.json "
                             "để sinh lại bằng skill/scripts/b4_giao_viec.py: " + str(instruction))
        return
    import sys
    scripts = str(Path(__file__).resolve().parent)
    if scripts not in sys.path:
        sys.path.insert(0, scripts)
    import b4_giao_viec
    try:
        b4_giao_viec.chay(exam, directory, str(ke_hoach), ghi_de=True, chi_phan=part)
    except b4_giao_viec.Loi as e:
        raise ValueError("Không sinh được lời giao việc " + part + ": " + str(e)) from e


def _lam_moi_goi_doc(directory, exam, part, instruction):
    """Lời giao việc soạn trỏ tới gói đọc gộp (doc-het-*.md) thì gói phải còn khớp mã băm các nguồn: lỗi thời (chuẩn,
    khung hoặc gợi ý đổi) thì dựng lại ngay trước khi giao, để tác nhân không đọc bản cũ."""
    if not instruction.is_file() or "doc-het-" not in instruction.read_text(encoding="utf-8"):
        return
    import sys
    scripts = str(Path(__file__).resolve().parent)
    if scripts not in sys.path:
        sys.path.insert(0, scripts)
    import b4_goi_doc
    try:
        b4_goi_doc.lam_moi_neu_can(exam, part, directory)
    except b4_goi_doc.Loi as e:
        raise ValueError("Không dựng được gói đọc gộp " + part + ": " + str(e)) from e


def task(plan, role_id, exam, part=None, root=ROOT):
    """Return exact host arguments; the orchestrator must invoke the named tool."""
    if plan.get("status") not in ("inventory_checked", "handoff_only"):
        raise ValueError("Chạy preflight với inventory trước khi giao việc")
    if not re.fullmatch(r"PBT-T[12]-\d{4,}", exam):
        raise ValueError("Mã đề không hợp lệ")
    role = next((r for r in plan["vai"] if r["id"] == role_id), None)
    if role is None:
        raise ValueError("Vai không hợp lệ")
    if part and role_id != "soan":
        raise ValueError("Chỉ vai soạn được chỉ định phần")
    directory = Path(root) / "exams/pbt" / exam
    if role_id == "soan":
        cho_phep = ("nghe", "doc") if "-T1-" in exam else ("nghe-a", "nghe-b", "viet", "doc-a", "doc-b")
        if part not in cho_phep:
            raise ValueError("Vai soạn cần phần đã phân công")
        instruction = directory / "giao-viec" / (part + ".md")
        _chuan_hoa_loi_giao_viec(directory, exam, part, instruction)
        _lam_moi_goi_doc(directory, exam, part, instruction)
    elif role_id == "dieu-phoi":
        instruction = directory / "giao-viec/dieu-phoi.md"
    else:
        instruction = directory / "vong1/luot" / role["lenh_giao"][0]
    if not instruction.is_file():
        raise ValueError("Thiếu lời giao việc: " + str(instruction))
    # Only the path is passed; never inline another role's context or results.
    message = "Đọc và làm đúng file lời giao việc: " + str(instruction.resolve())
    invocation_id = uuid.uuid4().hex[:12]
    tool, args = host_call(plan["adapter"], role, exam, part, message, invocation_id)
    return {"schema_version": 1, "plan_id": plan["plan_id"], "exam": exam, "role": role_id,
            "part": part, "invocation_id": invocation_id, "adapter": plan["adapter"],
            "model": role["model"], "model_identity": role["model_identity"],
            "instruction": str(instruction.resolve()),
            "instruction_sha256": hashlib.sha256(instruction.read_bytes()).hexdigest(),
            "tool": tool, "arguments": args, "status": "ready_to_dispatch"}


def host_call(adapter, role, exam, part, message, invocation_id=None):
    name = role["id"].lower() + "_" + exam.lower().replace("-", "_")
    if part:
        name += "_" + part.replace("-", "_")
    if invocation_id:
        name += "_" + invocation_id
    args = {"task_name": name.replace("-", "_"), "message": message,
            "model": role["model"], "fork_turns": "none"}
    if role.get("reasoning_effort"):
        args["reasoning_effort"] = role["reasoning_effort"]
    if adapter == "codex":
        tool = "collaboration.spawn_agent"
    elif adapter == "claude-code":
        tool = "Agent"
        args = {"subagent_type": role["ten"], "model": role["model"], "prompt": message}
    else:
        tool = "host_adapter_required"
        args = {"role": role["id"], "model": role["model"], "message": message, "new_context": True}
    return tool, args


def dispatch(plan, payload):
    """Recheck saved payload against the current plan immediately before the host call."""
    if plan.get("status") != "inventory_checked" or payload.get("plan_id") != plan.get("plan_id"):
        raise ValueError("Payload đã cũ hoặc preflight không còn đạt")
    if payload.get("adapter") != plan.get("adapter") or payload.get("tool") == "host_adapter_required":
        raise ValueError("Chưa có host adapter phù hợp")
    instruction = Path(payload["instruction"])
    if hashlib.sha256(instruction.read_bytes()).hexdigest() != payload["instruction_sha256"]:
        raise ValueError("Lời giao việc đã đổi; sinh payload lại")
    role = next((r for r in plan["vai"] if r["id"] == payload.get("role")), None)
    if not role or (role["model"], role["model_identity"]) != (payload.get("model"), payload.get("model_identity")):
        raise ValueError("Payload model không khớp kế hoạch hiện tại")
    message = "Đọc và làm đúng file lời giao việc: " + str(instruction.resolve())
    tool, args = host_call(plan["adapter"], role, payload["exam"], payload.get("part"), message, payload.get("invocation_id"))
    if payload.get("tool") != tool or payload.get("arguments") != args:
        raise ValueError("Payload làm đổi model/ngữ cảnh/nội dung giao việc")
    return {"tool": tool, "arguments": args, "status": "validated_for_dispatch"}


def validate_receipts(tasks, receipts):
    """Validate host evidence, not answer correctness. No session may perform two roles."""
    if len(tasks) != len(receipts) or not tasks:
        raise ValueError("Thiếu biên nhận tác nhân")
    expected = {(t["exam"], t["role"], t["instruction_sha256"]): t for t in tasks}
    if len(expected) != len(tasks):
        raise ValueError("Trùng tác vụ")
    seen, sessions = set(), set()
    for rec in receipts:
        key = (rec.get("exam"), rec.get("role"), rec.get("instruction_sha256"))
        t = expected.get(key)
        if t is None or key in seen:
            raise ValueError("Biên nhận sai tác vụ hoặc bị trùng")
        if rec.get("model") != t["model"] or rec.get("model_identity") != t["model_identity"]:
            raise ValueError("Model thực dùng không khớp kế hoạch")
        session = rec.get("session_id")
        if not isinstance(session, str) or not session.strip() or session in sessions:
            raise ValueError("Vai phải có phiên riêng")
        if rec.get("fresh_context") is not True or rec.get("status") != "completed":
            raise ValueError("Tác nhân chưa hoàn tất trong ngữ cảnh riêng")
        if not isinstance(rec.get("output"), str) or not rec["output"]:
            raise ValueError("Thiếu đường dẫn kết quả")
        seen.add(key)
        sessions.add(session)
    return {"status": "receipts_checked", "count": len(receipts),
            "note": "Không thay thế kiểm JSON kết quả, đọc mù hai vòng hoặc EVALS."}
