#!/usr/bin/env python3
"""Fixed commands for authorized TOPIK scheduled jobs; no arbitrary shell or message body."""
import argparse
import fcntl
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
RUNTIME = ROOT / ".runtime/topik-macos-py39"
PYTHON = "/usr/bin/python3"
API = ROOT / "skill/miwiz/api/day-de-len-miwiz.py"
STATE = ROOT / "skill/miwiz/automation/outputs/state-api"
RECEIPTS = ROOT / "skill/miwiz/automation/outputs/scheduled-notifications"
REASONS = {"runtime": "Môi trường chạy chưa sẵn sàng", "permissions": "Quyền thực thi bị chặn",
           "validation": "Nội dung hoặc tài liệu chưa qua kiểm tra", "network": "Không kết nối được dịch vụ",
           "upload": "Đăng hoặc kiểm tra Miwiz chưa hoàn tất", "timeout": "Hết thời gian chờ",
           "unknown": "Lượt chạy chưa hoàn tất; xem chi tiết trong Codex"}


def exam(value):
    if not re.fullmatch(r"PBT-T[12]-\d{4,}", value):
        raise argparse.ArgumentTypeError("Mã đề TOPIK không hợp lệ")
    return value


def run_id(value):
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,90}", value):
        raise argparse.ArgumentTypeError("Mã lượt không hợp lệ")
    return value


def environment():
    if sys.version_info[:2] != (3, 9):
        raise RuntimeError("Chạy bằng /usr/bin/python3 (Python 3.9), không dùng Python bundled 3.12")
    if not (RUNTIME / "lib/PIL").is_dir():
        raise RuntimeError("Thiếu runtime bền vững .runtime/topik-macos-py39")
    env = dict(os.environ)
    env["PYTHONPATH"] = str(RUNTIME / "lib")
    env["PATH"] = str(RUNTIME / "bin") + ":/usr/bin:/bin:/usr/sbin:/sbin"
    env["NOTO_CJK_REGULAR"] = str(RUNTIME / "fonts/NotoSansCJKkr-Regular.otf")
    env["NOTO_CJK_BOLD"] = str(RUNTIME / "fonts/NotoSansCJKkr-Bold.otf")
    env["MPLCONFIGDIR"] = str(RUNTIME / "mpl")
    env["DOTENV_CONFIG_PATH"] = str(ROOT / "skill/miwiz/automation/.env")
    for key in ("MIWIZ_ACCESS_TOKEN", "MIWIZ_USER", "MIWIZ_PASS", "PYTHONHOME"):
        env.pop(key, None)
    return env


def call(script, args, env):
    subprocess.run([PYTHON, str(script), *args], cwd=ROOT, env=env, check=True)


def draft_command(action, code, env, scope="all", phase=None):
    """Fixed local authoring checks; never accepts a script path or shell command."""
    exam(code)
    if action == "check":
        if not re.fullmatch(r"all|[1-9]\d*(?:-[1-9]\d*)?", scope):
            raise ValueError("Phạm vi câu không hợp lệ")
        call(ROOT / "skill/scripts/b5_check_structure.py", [code, "--cau", scope], env)
    elif action == "scripts":
        call(ROOT / "skill/scripts/b4_gen_scripts.py", [code], env)
    elif action == "grammar":
        call(ROOT / "skill/scripts/b5_check_grammar.py", [code], env)
    elif action == "extra":
        call(ROOT / "skill/scripts/b5_check_extra.py", [code], env)
    elif action == "similar":
        call(ROOT / "skill/scripts/b5_check_similar.py", [code], env)
    elif action == "topics":
        call(ROOT / "skill/scripts/b5_check_chu_de.py", [code], env)
    elif action == "review-pack":
        call(ROOT / "skill/scripts/b5_make_review_pack.py", [code, "--bo-cong"], env)
    elif action == "audit":
        call(ROOT / "skill/scripts/b5_run_evals.py", [code, "--lai-tang1"], env)
    elif action == "evals" and phase in ("chuan-bi", "chuan-bi-lai", "gom", "gom-lai", "giai-lai"):
        args = (["chuan-bi", code, "--bo-qua-chua-gom"] if phase == "chuan-bi-lai" else
                ["chuan-bi", code, "--giai-lai-tat-ca"] if phase == "giai-lai" else
                ["gom", code, "--lai-gom"] if phase == "gom-lai" else [phase, code])
        call(ROOT / "skill/scripts/b5_round.py", args, env)
    else:
        raise ValueError("Lệnh kiểm đề không hợp lệ")


def part_check(code, part, env, scope="all", final=False):
    """Check an author's part without racing on the shared draft or using /tmp."""
    exam(code)
    ranges = {"nghe-a": (1, 30, "NGHE"), "nghe-b": (31, 50, "NGHE"),
              "viet": (51, 54, "VIẾT"), "doc-a": (55, 79, "ĐỌC"), "doc-b": (80, 104, "ĐỌC")}
    if "-T2-" not in code or part not in ranges:
        raise ValueError("Phần TOPIK II không hợp lệ")
    low, high, section = ranges[part]
    if scope == "all":
        scope = str(low) + "-" + str(high)
    if not re.fullmatch(r"[1-9]\d*(?:-[1-9]\d*)?", scope):
        raise ValueError("Phạm vi câu không hợp lệ")
    bounds = [int(n) for n in scope.split("-")]
    if not low <= bounds[0] <= bounds[-1] <= high:
        raise ValueError("Phạm vi ngoài phần được giao")
    import shutil
    source = ROOT / "exams/pbt" / code
    scratch = ROOT / ".runtime/part-checks" / code / part
    destination = scratch / code
    destination.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source / "khung.tsv", destination / "khung.tsv")
    draft = (source / "parts" / (part + ".md")).read_text(encoding="utf-8")
    for kind in ("VOICE", "HÌNH"):
        declared = len(re.findall(r"^\[" + kind + r" \|", draft, re.M))
        fenced = len(re.findall(r"^```\n\[" + kind + r" \|[^\n]*\n.*?\n```", draft, re.M | re.S))
        if declared != fenced:
            raise ValueError("Khối " + kind + " phải có code fence riêng trước khi kiểm cấu trúc")
    if part != "viet":
        groups = len(re.findall(r"^## Nhóm ", draft, re.M))
        commands = len(re.findall(r"^\*\*Câu lệnh:\*\*", draft, re.M))
        if groups != commands:
            raise ValueError("Mỗi nhóm cần nhãn **Câu lệnh:** để bộ sinh kịch bản nhận đúng")
    (destination / "de-nhap.md").write_text("# PHẦN " + section + "\n\n" + draft, encoding="utf-8")
    call(ROOT / "skill/scripts/b5_check_structure.py", [code, "--so-de", str(scratch), "--cau", scope], env)
    if final:
        call(ROOT / "skill/scripts/b5_check_grammar.py", [code, "--so-de", str(scratch)], env)
        if part.startswith("doc"):
            call(ROOT / "skill/scripts/b5_check_mo_ho.py", [code, "--phan", part], env)
        call(ROOT / "skill/scripts/b5_check_part.py", [code, part], env)


def media_command(code, env, images=None, text_questions=None, rebuild_pdf=False, chart_questions=None):
    """Regenerate rejected scene assets from reviewed prompts, then rebuild derived files."""
    exam(code)
    prerequisites(code)
    if rebuild_pdf:
        if images or text_questions or chart_questions:
            raise ValueError("Dựng lại PDF không kết hợp tạo lại ảnh")
        if (STATE / (code + ".json")).exists():
            raise RuntimeError("Không dựng lại PDF của đề đã đăng Miwiz")
        call(ROOT / "skill/scripts/pipeline.py", [code, "--khong-len-miwiz", "--lam-lai", "--chi",
                                                  "b8_pdf,b9_check,b10_export"], env)
        return
    if sum(bool(value) for value in (images, text_questions, chart_questions)) > 1:
        raise ValueError("Chỉ tạo lại một loại ảnh mỗi lần")
    if not images and not text_questions and not chart_questions:
        call(ROOT / "skill/scripts/pipeline.py", [code, "--khong-len-miwiz"], env)
        return
    if chart_questions:
        source = (ROOT / "exams/pbt" / code / "de-nhap.md").read_text().split("<!-- BẮT ĐẦU TỰ SINH -->")[0]
        available = {int(n) for n in re.findall(r"^\[HÌNH \| câu (\d+) \| loại E \|", source, re.M)}
        if len(chart_questions) > 8 or len(set(chart_questions)) != len(chart_questions) or any(
                type(n) is not int or n not in available for n in chart_questions):
            raise ValueError("Câu tạo lại phải có đồ thị E trong đề")
        if (STATE / (code + ".json")).exists():
            raise RuntimeError("Không tạo lại media của đề đã đăng Miwiz")
        call(ROOT / "skill/scripts/b7_make_chart_images.py", [code, "--cau", ",".join(map(str, chart_questions))], env)
        call(ROOT / "skill/scripts/pipeline.py", [code, "--khong-len-miwiz", "--lam-lai",
                                                  "--chi", "b8_pdf,b9_check,b10_export"], env)
        return
    if text_questions:
        source = (ROOT / "exams/pbt" / code / "de-nhap.md").read_text().split("<!-- BẮT ĐẦU TỰ SINH -->")[0]
        available = {int(n) for n in re.findall(r"^\[HÌNH \| câu (\d+) \| loại [BCD] \|", source, re.M)}
        if len(text_questions) > 8 or len(set(text_questions)) != len(text_questions) or any(
                type(n) is not int or n not in available for n in text_questions):
            raise ValueError("Câu tạo lại phải có ảnh chữ B/C/D trong đề")
        if (STATE / (code + ".json")).exists():
            raise RuntimeError("Không tạo lại media của đề đã đăng Miwiz")
        call(ROOT / "skill/scripts/b7_make_text_images.py", [code, "--cau", ",".join(map(str, text_questions))], env)
        call(ROOT / "skill/scripts/pipeline.py", [code, "--khong-len-miwiz", "--lam-lai",
                                                  "--chi", "b8_pdf,b9_check,b10_export"], env)
        return
    if len(images) > 8 or len(set(images)) != len(images) or any(
            not re.fullmatch(r"[1-9]\d{0,2}(?:_[A-Za-z0-9-]{1,32})?\.png", name) for name in images):
        raise ValueError("Tên tranh cần tạo lại không hợp lệ")
    if (STATE / (code + ".json")).exists():
        raise RuntimeError("Không tạo lại media của đề đã đăng Miwiz")
    source = (ROOT / "exams/pbt" / code / "de-nhap.md").read_text().split("<!-- BẮT ĐẦU TỰ SINH -->")[0]
    available = set(re.findall(r"^\[HÌNH \| câu \d+ \| loại [AB] \| tệp ([^\s|]+) \|", source, re.M))
    if any(name not in available for name in images):
        raise ValueError("Tranh cần tạo lại phải được khai báo loại A/B trong đề")
    call(ROOT / "skill/scripts/b7_make_scene_images.py", [code, "--tep", ",".join(images)], env)
    call(ROOT / "skill/scripts/pipeline.py", [code, "--khong-len-miwiz", "--lam-lai",
                                              "--chi", "b8_pdf,b9_check,b10_export"], env)


def prerequisites(code):
    directory = ROOT / "exams/pbt" / code
    first = (directory / "bao-cao-vong1.md").read_text()
    conclusions = [l for l in first.splitlines() if l.startswith("## Kết luận")]
    if not conclusions or "ĐẠT EVALS VÒNG 1" not in conclusions[0] or "CHƯA ĐẠT" in conclusions[0]:
        raise RuntimeError("Đề chưa ĐẠT EVALS VÒNG 1")


def local_result(code, allow_legacy=False):
    rec = json.loads((STATE / (code + ".json")).read_text())
    expected = {"nghe": 30, "doc": 40} if "-T1-" in code else {"nghe": 50, "viet": 4, "doc": 50}
    if rec.get("so_the") != expected and not (allow_legacy and "so_the" not in rec):
        raise RuntimeError("Receipt chưa xác nhận đủ số thẻ của đề")
    urls = list((rec.get("url") or {}).values())
    if len(urls) != (1 if "-T1-" in code else 2) or any(
            not re.fullmatch(r"https://miwiz\.net/[A-Za-z0-9/_?=&%.-]+", url) for url in urls):
        raise RuntimeError("Receipt thiếu URL Miwiz hợp lệ")
    return rec


def verify_full(code):
    """Read back every card and exact lesson metadata through the existing API verifier."""
    rec = local_result(code, allow_legacy=True)
    sys.path.insert(0, str(API.parent))
    spec = importlib.util.spec_from_file_location("topik_upload", API)
    upload = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(upload)
    from miwiz_api import lesson_thumbnail_src
    from exam_naming import lesson_price, PRICING_ENABLED
    from render_deck_thumbnails import verify_deck_thumbnail
    # Client reads the fixed credential file internally; credentials never enter logs.
    previous = os.environ.get("DOTENV_CONFIG_PATH")
    os.environ["DOTENV_CONFIG_PATH"] = str(ROOT / "skill/miwiz/automation/.env")
    try:
        client = upload.Client()
        client.login()
    finally:
        if previous is None:
            os.environ.pop("DOTENV_CONFIG_PATH", None)
        else:
            os.environ["DOTENV_CONFIG_PATH"] = previous
    directory = upload.exam_dir(code)
    if not directory:
        raise RuntimeError("Thiếu bản xuất để đối chiếu từng thẻ")
    topics = client.topics()
    errors, counts = [], {}
    for lesson in upload.plan(code, directory):
        lid = rec["bai"][lesson["id"]]
        remote = client.lesson(lid)
        if not remote:
            raise RuntimeError("Không đọc được bài " + str(lid))
        if remote.get("audience") != "public" or remote.get("topic_id") != topics.get(lesson["topic"]):
            errors.append("Bài sai chế độ công khai hoặc chủ đề")
        if PRICING_ENABLED and float(remote.get('price') or 0) != lesson_price(code):
            errors.append('Giá bài không đúng quy tắc 1–20 miễn phí, 21+ 5 MiCoin')
        if remote.get("type") != "file" or remote.get("file_name") != lesson["pdf"]:
            errors.append("Bài không dùng đúng PDF đề")
        kind = 't1' if lesson['id'] == 'bai' else lesson['id']
        thumbnail = Path(directory) / f'{code}-{kind}.png'
        expected_thumbnail = (rec.get('thumbnails') or {}).get(lesson['id'])
        if not expected_thumbnail or lesson_thumbnail_src(remote.get('thumbnail2')) != expected_thumbnail:
            errors.append('Thumbnail chưa được đối chiếu đúng ảnh của bài')
        elif not thumbnail.is_file() or client.head_size(expected_thumbnail) != thumbnail.stat().st_size:
            errors.append('Thiếu thumbnail hoặc dung lượng khác bản xuất')
        if client.head_size(remote.get("content")) != (Path(directory) / lesson["pdf"]).stat().st_size:
            errors.append("Dung lượng PDF đề khác bản xuất")
        attachments = remote.get("attachments") or []
        if [item.get("file_name") for item in attachments] != lesson["attach"]:
            errors.append("Danh sách PDF đính kèm khác bản xuất")
        for item in attachments:
            if item.get("file_name") in lesson["attach"] and client.head_size(item.get("file_path")) != (Path(directory) / item["file_name"]).stat().st_size:
                errors.append("Dung lượng PDF đính kèm khác bản xuất")
        if len(rec["bai"]) == 2:
            partner = rec["bai"]["doc" if lesson["id"] == "nv" else "nv"]
            if remote.get("relates") != [partner]:
                errors.append("Liên kết giữa hai bài chưa đúng")
        decks = client.ok("GET", f"/api/v2/lessons/{lid}/decks", retries=2)["data"]["decks"]
        if sorted(item["id"] for item in decks) != sorted(rec["bo_the"][key] for key, _ in lesson["decks"]):
            errors.append("Bộ thẻ gắn bài chưa đúng")
        for key, expected in lesson["decks"]:
            cards = upload.load_deck(directory, key)["cards"]
            deck = rec["bo_the"][key]
            expected_deck_thumb = (rec.get('deck_thumbnails') or {}).get(key)
            if not expected_deck_thumb:
                errors.append(key + ': thiếu biên nhận thumbnail bộ thẻ')
            else:
                try:
                    verify_deck_thumbnail(client, deck, expected_deck_thumb, Path(directory) / f'{code}-deck-{key}.png')
                except (RuntimeError, OSError) as exc:
                    errors.append(str(exc))
            got = sorted(client.deck_cards(deck), key=lambda item: (item.get("order_index") or 0, item["id"]))
            urls = {}
            for original, actual in zip(cards, got):
                rels = [original.get("audio"), original.get("image")]
                files = (actual.get("question_files") or {}).get("files") or []
                for rel, file in zip([rel for rel in rels if rel], files):
                    urls[rel] = file.get("original_url") or file.get("url")
                answers = sorted(actual.get("answers") or [], key=lambda item: item.get("order_index") or 0)
                for original_answer, actual_answer in zip(original.get("answers") or [], answers):
                    files = (actual_answer.get("answer_files") or {}).get("files") or []
                    if original_answer.get("image") and files:
                        urls[original_answer["image"]] = files[0].get("original_url") or files[0].get("url")
            try:
                payloads = [upload.payload(card, directory, urls) for card in cards]
            except KeyError:
                raise RuntimeError("Bộ thẻ thiếu media cần đối chiếu") from None
            problems = upload.verify_deck(client, deck, cards, payloads, directory)
            if len(cards) != expected:
                problems.append("Bản xuất không đủ số thẻ")
            errors.extend(key + ": " + problem for problem in problems)
            counts[key] = len(got)
    if errors:
        raise RuntimeError("Kiểm API đầy đủ không đạt: " + "; ".join(errors[:10]))
    proof = {"result": "PASS", "exam": code, "cards": counts, "lesson_ids": rec["bai"],
             "checks": ["every card", "answers", "media", "topic", "public", "PDF names and sizes", "deck links", "T2 related links", "thumbnails", "visible thumbnail2", "deck thumbnails"],
             "verified_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    (STATE / (code + "-verified.json")).write_text(json.dumps(proof, ensure_ascii=False, indent=2))
    if "so_the" not in rec:
        # Upgrade older API receipts only after a successful live check of all cards.
        rec["so_the"] = counts
        temporary = STATE / (code + ".json.tmp")
        temporary.write_text(json.dumps(rec, ensure_ascii=False, indent=2))
        temporary.replace(STATE / (code + ".json"))
    print(json.dumps(proof, ensure_ascii=False))
    return proof


def notify(level, event, identity, codes, reason="unknown"):
    if not 1 <= len(codes) <= 5 or len(set(codes)) != len(codes):
        raise RuntimeError("Mỗi lượt có từ 1 đến 5 mã đề khác nhau")
    if any(("-T2-" in code) != (level == "2") for code in codes):
        raise RuntimeError("Mã đề không khớp cấp TOPIK")
    destination = RECEIPTS / identity
    destination.mkdir(parents=True, exist_ok=True)
    with (destination / ".lock").open("a") as guard:
        fcntl.flock(guard, fcntl.LOCK_EX)
        receipt = destination / (event + ".json")
        if receipt.exists():
            value = json.loads(receipt.read_text())
            if value.get("status") == "sent":
                print(json.dumps(value, ensure_ascii=False))
                return
        body = f"Lượt {identity}: "
        if event == "start":
            body += f"bắt đầu xử lý {len(codes)} đề TOPIK."
        elif event == "complete":
            results = [local_result(code) for code in codes]
            for code, rec in zip(codes, results):
                proof = json.loads((STATE / (code + "-verified.json")).read_text())
                if proof.get("result") != "PASS" or proof.get("cards") != rec["so_the"] or proof.get("lesson_ids") != rec["bai"] or not {'visible thumbnail2', 'deck thumbnails'}.issubset(proof.get('checks', [])):
                    raise RuntimeError("Cần chạy verify đầy đủ trước khi báo hoàn tất")
            body += f"hoàn tất {len(codes)} đề; đã kiểm từng thẻ trên Miwiz.\n"
            body += "\n".join(code + ": " + ", ".join(rec["url"].values()) for code, rec in zip(codes, results))
        else:
            body += REASONS[reason] + "."
        spec = importlib.util.spec_from_file_location("topik_telegram", ROOT / "skill/miwiz/telegram_notify.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        config = module.config()
        if config["bot_username"].lower() != "miwiz_topik_notify_bot":
            raise RuntimeError("Bot không đúng bot TOPIK đã được cho phép")
        token = module.read_token(config["bot_username"])
        result = module.api(token, "sendMessage", chat_id=config["chat_id"],
                            text=f"TOPIK {level} — {module.LABELS[event]}\n{body}")
        value = {"status": "sent", "event": event, "run_id": identity, "codes": codes,
                 "message_id": result["message_id"], "sent_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
        temporary = receipt.with_suffix(".tmp")
        temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2))
        temporary.replace(receipt)
        print(json.dumps(value, ensure_ascii=False))


def telegram_status():
    """Inspect only the configured bot and private recipient; never sends a message."""
    spec = importlib.util.spec_from_file_location("topik_telegram", ROOT / "skill/miwiz/telegram_notify.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    config = module.config()
    if config["bot_username"].lower() != "miwiz_topik_notify_bot":
        raise RuntimeError("Bot không đúng bot TOPIK đã được cho phép")
    token = module.read_token(config["bot_username"])
    bot = module.api(token, "getMe")
    chat = module.api(token, "getChat", chat_id=config["chat_id"])
    result = {"bot_username": bot.get("username"),
              "recipient": {key: chat[key] for key in ("id", "type", "username", "first_name", "last_name") if key in chat},
              "configured_chat_matches": chat.get("id") == config["chat_id"]}
    print(json.dumps(result, ensure_ascii=False))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("doctor")
    sub.add_parser("telegram-status")
    part = sub.add_parser("part-check", help="Kiểm nhóm đang soạn trong phần riêng, native runtime")
    part.add_argument("exam", type=exam)
    part.add_argument("part", choices=("nghe-a", "nghe-b", "viet", "doc-a", "doc-b"))
    part.add_argument("--cau", default="all")
    part.add_argument("--final", action="store_true")
    agents = sub.add_parser("agents", help="Kiểm inventory tác nhân của lượt; không gọi mạng")
    agents.add_argument("profile", choices=("codex", "claude-code", "generic"))
    agents.add_argument("run_id", type=run_id)
    for action in ("agent-task", "agent-dispatch"):
        agent_task = sub.add_parser(action, help="Payload tác nhân và kiểm lại ngay trước khi gọi host")
        agent_task.add_argument("run_id", type=run_id)
        agent_task.add_argument("exam", type=exam)
        agent_task.add_argument("role", choices=("dieu-phoi", "soan", "giai-mu", "duyet-A", "sua-loi"))
        agent_task.add_argument("--part", choices=("nghe-a", "nghe-b", "viet", "doc-a", "doc-b"))
    command = sub.add_parser("test")
    command.add_argument("suite", choices=("pdf", "agents", "all"))
    for action in ("check", "scripts", "grammar", "extra", "similar", "topics", "review-pack", "audit"):
        command = sub.add_parser(action)
        command.add_argument("exam", type=exam)
        if action == "check":
            command.add_argument("--cau", default="all")
    command = sub.add_parser("evals")
    command.add_argument("phase", choices=("chuan-bi", "chuan-bi-lai", "gom", "gom-lai", "giai-lai"))
    command.add_argument("exam", type=exam)
    for action in ("deck-thumbnails", "lesson-prices"):
        command = sub.add_parser(action, help="Hoàn tất metadata cố định của đề đã có trong đúng lượt")
        command.add_argument("run_id", type=run_id)
        command.add_argument("exam", type=exam)
    for action in ("media", "publish", "verify"):
        command = sub.add_parser(action)
        command.add_argument("exam", type=exam)
        if action == "media":
            command.add_argument("--tao-lai-tranh", nargs="+", metavar="FILE")
            command.add_argument("--tao-lai-chu", nargs="+", type=int, metavar="CAU")
            command.add_argument("--tao-lai-do-thi", nargs="+", type=int, metavar="CAU")
            command.add_argument("--dung-lai-pdf", action="store_true")
    command = sub.add_parser("notify")
    command.add_argument("level", choices=("1", "2"))
    command.add_argument("event", choices=("start", "complete", "failed"))
    command.add_argument("run_id", type=run_id)
    command.add_argument("exams", nargs="+", type=exam)
    command.add_argument("--reason", choices=tuple(REASONS), default="unknown")
    args = parser.parse_args()
    if args.action in ("agents", "agent-task", "agent-dispatch"):
        sys.path.insert(0, str(ROOT / "skill/scripts"))
        from agent_runtime import read, resolve, task, dispatch, write
        directory = ROOT / "skill/miwiz/automation/outputs/agent-runs" / args.run_id
        if args.action == "agents":
            output = directory / "plan.json"
            write(output, {"status": "blocked", "note": "Preflight chưa hoàn tất"})
            bindings = read(directory / "bindings.json") if (directory / "bindings.json").exists() else {}
            result = resolve(args.profile, read(directory / "runtime.json"), bindings)
        else:
            suffix = "-" + args.part if args.part else ""
            output = directory / "tasks" / (args.exam + "-" + args.role + suffix + ".json")
            if args.action == "agent-dispatch":
                result = dispatch(read(directory / "plan.json"), read(output))
                print(json.dumps(result, ensure_ascii=False))
                return
            result = task(read(directory / "plan.json"), args.role, args.exam, args.part)
        write(output, result)
        print(result["status"] + ": " + str(output))
        return
    if args.action == "telegram-status":
        telegram_status()
        return
    if args.action == "notify":
        notify(args.level, args.event, args.run_id, args.exams, args.reason)
        return
    env = environment()
    if args.action == "part-check":
        part_check(args.exam, args.part, env, args.cau, args.final)
        return
    if args.action == "test":
        if args.suite == "all":
            subprocess.run([PYTHON, "-W", "ignore::ResourceWarning", "tests/run_tests.py"],
                           cwd=ROOT, env=env, check=True)
            return
        if args.suite == "agents":
            subprocess.run([PYTHON, "-W", "ignore::ResourceWarning", "-m", "unittest", "discover", "-s", "tests",
                            "-p", "test_agent_runtime.py"], cwd=ROOT, env=env, check=True)
            return
        subprocess.run([PYTHON, "-W", "ignore::ResourceWarning", "-m", "unittest", "discover", "-s", "tests",
                        "-p", "test_scripts.py", "-k", "TestBuildPdf"], cwd=ROOT, env=env, check=True)
        return
    if args.action in ("check", "scripts", "grammar", "extra", "similar", "topics", "review-pack", "audit", "evals"):
        draft_command(args.action, args.exam, env, getattr(args, "cau", "all"), getattr(args, "phase", None))
        return
    if args.action == "doctor":
        subprocess.run([PYTHON, "-c", "from PIL import Image; from kiwipiepy import Kiwi; from reportlab.pdfgen import canvas; from fontTools.ttLib import TTFont; import matplotlib,edge_tts; print('Native Python 3.9 runtime OK')"], env=env, check=True)
        for name in ("ffmpeg", "ffprobe", "pdftotext", "pdftoppm"):
            import shutil
            if not shutil.which(name, path=env["PATH"]):
                raise RuntimeError("Thiếu công cụ " + name)
        print("Runtime và công cụ bền vững sẵn sàng")
        return
    if args.action == "verify":
        verify_full(args.exam)
        return
    if args.action == "deck-thumbnails":
        call(ROOT / "skill/miwiz/api/complete_run_deck_thumbnails.py", [args.run_id, args.exam], env)
        return
    if args.action == "lesson-prices":
        call(ROOT / "skill/miwiz/api/complete_run_lesson_prices.py", [args.run_id, args.exam], env)
        return
    prerequisites(args.exam)
    if args.action == "media":
        media_command(args.exam, env, args.tao_lai_tranh, args.tao_lai_chu, args.dung_lai_pdf, args.tao_lai_do_thi)
        return
    STATE.mkdir(parents=True, exist_ok=True)
    if (STATE / (args.exam + ".json")).exists():
        verify_full(args.exam)
        print("Đã có bản thật được kiểm đủ; không tạo trùng: " + args.exam)
        return
    with (STATE / ".scheduled-upload.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        active = [path.name for path in STATE.glob("*.lock") if path.name != ".scheduled-upload.lock"]
        if active:
            raise RuntimeError("Còn khóa upload API khác; chờ phiên đó xong: " + ", ".join(active))
        call(API, ["hien-trang", args.exam, "--bai"], env)
        call(ROOT / "skill/scripts/b9_check_media.py", [args.exam], env)
        call(ROOT / "skill/scripts/b10_export_output.py", [args.exam], env)
        call(ROOT / "skill/scripts/b10_build_deck.py", [args.exam], env)
        call(API, ["nap", args.exam], env)
        local_result(args.exam)
        verify_full(args.exam)


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, OSError, ValueError, subprocess.CalledProcessError) as error:
        print("Lỗi Scheduled runner: " + str(error), file=sys.stderr)
        sys.exit(1)
