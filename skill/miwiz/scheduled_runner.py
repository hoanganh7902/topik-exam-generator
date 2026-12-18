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


def call_info(script, args, env):
    """Kiểm chỉ để thông tin: in kết quả, không dừng kể cả khi script trả mã thoát khác 0."""
    subprocess.run([PYTHON, str(script), *args], cwd=ROOT, env=env, check=False)


def lay_dau_ra(script, args, env):
    """Chạy script, in kết quả ra màn hình và trả (mã thoát, đầu ra) để đọc tiếp."""
    r = subprocess.run([PYTHON, str(script), *args], cwd=ROOT, env=env, capture_output=True, text=True, check=False)
    out = (r.stdout + r.stderr).strip()
    if out:
        print(out)
    return r.returncode, out


def chay_im_lang(script, args, env):
    """Chạy script, KHÔNG in; trả (mã thoát, đầu ra)."""
    r = subprocess.run([PYTHON, str(script), *args], cwd=ROOT, env=env, capture_output=True, text=True, check=False)
    return r.returncode, (r.stdout + r.stderr).strip()


_SO = re.compile(r"\d+")


def loi_dinh_dang_cua_phan(dau_ra, lo, hi):
    """Các lỗi định dạng THẬT trong đầu ra của `b4_gen_scripts.py --chi-kiem` khi chỉ có một phần của đề.
    Bỏ các dòng chỉ do bản nháp mới có MỘT phần: 'bản nháp chưa có câu ...' và 'câu Nghe chưa có khối [VOICE]' cho các câu ngoài khoảng [lo, hi]."""
    ra = []
    for dong in dau_ra.splitlines():
        if not dong.startswith(" - "):
            continue
        noi = dong[3:].strip()
        if noi.startswith("bản nháp chưa có câu"):
            continue
        if noi.startswith("câu Nghe chưa có khối [VOICE]"):
            thieu = {int(n) for n in _SO.findall(noi.split(":", 1)[1])} if ":" in noi else set()
            if not thieu & set(range(lo, hi + 1)):
                continue
        ra.append(noi)
    return ra


def kiem_dinh_dang_phan(code, part, scratch, lo, hi, env):
    """Cùng kiểm định dạng mà b4_gen_scripts.py sẽ làm sau khi gộp (khuôn [HÌNH], 'Phần AI vẽ', <보기> có đáp án mẫu, khối [VOICE]...),
    chạy ngay trên phần đang soạn để tác nhân soạn thấy lỗi lúc soạn, không phải sau khi gộp."""
    _, out = chay_im_lang(ROOT / "skill/scripts/b4_gen_scripts.py", [code, "--so-de", str(scratch), "--chi-kiem"], env)
    loi = loi_dinh_dang_cua_phan(out, lo, hi)
    if loi:
        raise RuntimeError("Lỗi định dạng (b4_gen_scripts sẽ báo sau khi gộp): " + "; ".join(loi[:8])
                           + (f" (và {len(loi) - 8} lỗi nữa)" if len(loi) > 8 else ""))


MAX_NGOAI_LE = 6     # tối đa số ngoại lệ có lý do mỗi loại trong <phần>-report.json
_NGU_PHAP_B5 = re.compile(r"^- câu (\d+): mẫu '([^']+)' xuất hiện đầu ở quyển (\d+) \(> (\d+)\)", re.M)
_DA_DUNG_CB = re.compile(r"^CẢNH BÁO câu (\d+) \(nhóm", re.M)


def doc_ngoai_le(code, part, khoa):
    """Ngoại lệ có lý do trong exams/pbt/<mã>/parts/<phần>-report.json: [{"cau": N, "mau": "...", "ly_do": "≥10 ký tự"}]."""
    tep = ROOT / "exams/pbt" / code / "parts" / (part + "-report.json")
    try:
        ds = json.loads(tep.read_text(encoding="utf-8")).get(khoa, [])
    except (OSError, ValueError, AttributeError):
        return []
    ok = [x for x in ds if isinstance(x, dict) and type(x.get("cau")) is int
          and isinstance(x.get("ly_do"), str) and len(x["ly_do"].strip()) >= 10]
    return ok[:MAX_NGOAI_LE]


def chan_ngu_phap(code, part, scratch):
    """TOPIK I: cảnh báo ngữ pháp 'mẫu xuất hiện đầu ở quyển > trần' là CHẶN (người duyệt luôn nâng thành CHẶN) trừ khi
    câu đó có ngoại lệ kèm lý do trong report. Không thấy báo cáo ngữ pháp thì báo lỗi, không bỏ qua."""
    tep = Path(scratch) / code / "bao-cao-ngu-phap.md"
    if not tep.is_file():
        raise RuntimeError("Không thấy báo cáo ngữ pháp của phần " + part + "; không thể kiểm cảnh báo mẫu ngoài quyển 1–2")
    canh = [(int(c), m, int(q)) for c, m, q, _ in _NGU_PHAP_B5.findall(tep.read_text(encoding="utf-8"))]
    duoc_phep = {(x["cau"], x.get("mau")) for x in doc_ngoai_le(code, part, "ngoai_le_ngu_phap")}
    thieu = [(c, m, q) for c, m, q in canh if (c, m) not in duoc_phep]
    if thieu:
        raise RuntimeError(
            "Còn cảnh báo ngữ pháp mẫu ngoài quyển 1–2 chưa sửa và chưa có ngoại lệ: "
            + "; ".join(f"câu {c} mẫu '{m}' (quyển {q})" for c, m, q in thieu)
            + f". Sửa câu để bỏ mẫu, hoặc ghi vào {part}-report.json khóa ngoai_le_ngu_phap "
              f"[{{\"cau\": N, \"mau\": \"...\", \"ly_do\": \"≥10 ký tự\"}}] (tối đa {MAX_NGOAI_LE})")
    if canh:
        print(f"Ngữ pháp: {len(canh)} cảnh báo mẫu ngoài quyển 1–2 đều có ngoại lệ kèm lý do.")


def chan_da_dung(code, part, env):
    """TOPIK I: đáp án đúng đã dùng ở ≥ 2 đề cùng nhóm câu là CHẶN trừ khi câu đó có ngoại lệ kèm lý do trong report."""
    rc, out = lay_dau_ra(ROOT / "skill/scripts/b1_da_dung.py", ["kiem", code, part], env)
    canh = [int(c) for c in _DA_DUNG_CB.findall(out)]
    if rc != 0 and not canh:            # lỗi thật của script (không có cảnh báo nào), không được coi là đạt
        raise RuntimeError("b1_da_dung.py kiem báo lỗi: " + out[-300:])
    duoc_phep = {x["cau"] for x in doc_ngoai_le(code, part, "ngoai_le_da_dung")}
    thieu = [c for c in canh if c not in duoc_phep]
    if thieu:
        raise RuntimeError(
            "Còn đáp án đã dùng ở nhiều đề, chưa đổi và chưa có ngoại lệ: câu " + ", ".join(map(str, thieu))
            + f". Đổi đáp án hoặc ngữ cảnh sang chỗ chưa dùng; nếu nhóm đã cạn lựa chọn, ghi vào {part}-report.json khóa "
              f"ngoai_le_da_dung [{{\"cau\": N, \"ly_do\": \"≥10 ký tự\"}}] (tối đa {MAX_NGOAI_LE})")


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
    ranges = ({"nghe": (1, 30, "NGHE"), "doc": (31, 70, "ĐỌC")} if "-T1-" in code else
              {"nghe-a": (1, 30, "NGHE"), "nghe-b": (31, 50, "NGHE"),
               "viet": (51, 54, "VIẾT"), "doc-a": (55, 79, "ĐỌC"), "doc-b": (80, 104, "ĐỌC")})
    if part not in ranges:
        raise ValueError("Phần của đề " + code + " không hợp lệ")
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
    kiem_dinh_dang_phan(code, part, scratch, low, high, env)       # cùng kiểm định dạng của b4_gen_scripts, trên phần này
    if "-T1-" in code and part in ("nghe", "doc"):
        # D10 (Nghe) và D11 (Đọc) (2026-12-18): khuôn đề thật TOPIK I; script tự bỏ qua đề trước PBT-T1-0088
        call(ROOT / "skill/scripts" / ("b5_check_nghe_t1.py" if part == "nghe" else "b5_check_doc_t1.py"),
             [code, "--so-de", str(scratch), "--cau", scope], env)
    if "-T1-" in code and not final:
        # TOPIK I: J1 (trùng ý với đề cũ) kiểm ngay mỗi khoảng vừa ghi, không chờ --final, để khỏi viết lại hàng loạt ở cuối
        call(ROOT / "skill/scripts/b5_check_part.py", [code, part], env)
    if final:
        call(ROOT / "skill/scripts/b5_check_grammar.py", [code, "--so-de", str(scratch)], env)
        if "-T1-" in code:
            chan_ngu_phap(code, part, scratch)
        if "-T2-" in code and part.startswith("doc"):
            call(ROOT / "skill/scripts/b5_check_mo_ho.py", [code, "--phan", part], env)
        call(ROOT / "skill/scripts/b5_check_part.py", [code, part], env)
        if "-T1-" in code:
            # TOPIK I (2026-12-17): đáp án đã dùng ở ≥ 2 đề là CHẶN (có ngoại lệ kèm lý do); chủ đề lặp giữa nhóm chỉ thông tin
            chan_da_dung(code, part, env)
            print("== Thông tin (không chặn): chủ đề lặp giữa nhóm")
            call_info(ROOT / "skill/scripts/b5_check_chu_de.py", [code, "--so-de", str(scratch)], env)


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


KPI_PER_DAY = 5          # số đề mỗi loại (TOPIK I, TOPIK II) mỗi ngày
MAX_PER_SESSION = 2      # mỗi phiên tạo tối đa 2 đề (giữ ngữ cảnh ngắn); 5 đề = 2 + 2 + 1
RUN_ACTIVE_HOURS = 6     # phiên chưa complete/failed mà bắt đầu quá số giờ này coi như đã chết


def quota(level, day=None, now=None, skip_run=None):
    """Quyết định phiên Scheduled này có làm không và làm mấy đề (chỉ đọc biên nhận cục bộ).

    Đã xong = có biên nhận đăng `<mã>.json` ghi `xong` đúng ngày VÀ `<mã>-verified.json` đạt.
    Đang chạy = có thư mục thông báo đã gửi `start.json` nhưng chưa có complete/failed, bắt đầu chưa
    quá RUN_ACTIVE_HOURS giờ; tính cả hai loại vì chỉ một phiên tạo đề chạy tại một thời điểm.
    Còn thiếu thì phiên sau tự bù, nên phiên lỗi không làm hụt KPI cuối ngày."""
    now = time.time() if now is None else now
    day = day or time.strftime("%Y-%m-%d", time.localtime(now))
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day) or level not in ("1", "2"):
        raise ValueError("Cấp hoặc ngày không hợp lệ")
    done = []
    for path in sorted(STATE.glob("PBT-T" + level + "-*.json")):
        if path.name.endswith("-verified.json"):
            continue
        code = path.stem
        try:
            record = json.loads(path.read_text())
            proof = json.loads((STATE / (code + "-verified.json")).read_text())
        except (OSError, ValueError):
            continue
        if str(record.get("xong", ""))[:10] == day and proof.get("result") == "PASS":
            done.append(code)
    active = []
    if RECEIPTS.is_dir():
        for folder in sorted(RECEIPTS.iterdir()):
            start = folder / "start.json"
            if folder.name == skip_run or not start.is_file():
                continue
            if (folder / "complete.json").exists() or (folder / "failed.json").exists():
                continue
            try:
                from datetime import datetime
                started = datetime.strptime(json.loads(start.read_text())["sent_at"], "%Y-%m-%dT%H:%M:%S%z").timestamp()
            except (OSError, ValueError, KeyError):
                started = start.stat().st_mtime
            if 0 <= now - started < RUN_ACTIVE_HOURS * 3600:
                active.append(folder.name)
    missing = max(0, KPI_PER_DAY - len(done))
    if active:
        decision, count = "dung-dang-chay", 0
    elif missing == 0:
        decision, count = "dung-da-du", 0
    else:
        decision, count = "chay", min(MAX_PER_SESSION, missing)
    return {"level": "TOPIK " + ("I" if level == "1" else "II"), "day": day, "target": KPI_PER_DAY,
            "done": len(done), "done_codes": done, "missing": missing, "active_runs": active,
            "decision": decision, "exams_this_session": count}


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


PHAN_SOAN = {"T1": ("nghe", "doc"), "T2": ("nghe-a", "nghe-b", "viet", "doc-a", "doc-b")}


def vong_args(args):
    """Đối số cố định cho b5_vong.py: không nhận đường dẫn hay lệnh tùy ý (thư mục dự án cho agent lấy từ ROOT)."""
    if args.phase == "truoc":
        ra = ["truoc", args.exam, "--thu-muc", str(ROOT)]
        if args.gop:
            ra.append("--gop")
        if args.bo_qua_gen:
            ra.append("--bo-qua-gen")
        return ra
    if args.gop or args.bo_qua_gen:
        raise ValueError("--gop và --bo-qua-gen chỉ dùng với truoc")
    return ["sau", args.exam] + (["--che-do-va"] if args.che_do_va else [])


def ap_dung_sua_args(args):
    """Đối số cố định cho b4_ap_dung_sua.py: tệp vá luôn là exams/pbt/<mã>/vong1/luot/va.json."""
    ra = [args.exam, "--va", "exams/pbt/" + args.exam + "/vong1/luot/va.json"]
    if args.cho_phep:
        if not re.fullmatch(r"\d+(,\d+)*", args.cho_phep):
            raise ValueError("--cho-phep phải dạng 7,8,9")
        ra += ["--cho-phep", args.cho_phep]
    if args.bo_qua_gen:
        ra.append("--bo-qua-gen")
    if args.thu:
        ra.append("--thu")
    return ra


def agent_theo_lo(action, run_id_, exam_code, role, parts=None, tat_ca=False):
    """Giao (agent-task) hoặc kiểm lại ngay trước khi gọi host (agent-dispatch) cho MỘT hoặc NHIỀU phần trong một lệnh,
    để phiên điều phối khỏi tốn mỗi phần một lượt gọi. Trả về các dòng kết quả (mỗi phần một dòng, đúng định dạng cũ).
    Tất cả các phần được kiểm trước; có phần lỗi thì không ghi tệp nào (không để một nửa lô)."""
    scripts = str(Path(__file__).resolve().parents[2] / "skill/scripts")
    if scripts not in sys.path:
        sys.path.insert(0, scripts)
    from agent_runtime import read, task, dispatch, write
    from session_context import init_session, update_session
    if tat_ca and parts:
        raise ValueError("Chỉ dùng --part hoặc --tat-ca-phan, không dùng cả hai")
    if tat_ca:
        if role != "soan":
            raise ValueError("--tat-ca-phan chỉ dành cho vai soạn")
        parts = list(PHAN_SOAN["T1" if "-T1-" in exam_code else "T2"])
    parts = list(parts) if parts else [None]
    if len(set(parts)) != len(parts):
        raise ValueError("Phần bị lặp trong --part")
    directory = ROOT / "skill/miwiz/automation/outputs/agent-runs" / run_id_
    init_session(run_id_, [exam_code])
    plan = read(directory / "plan.json")
    ra, ghi = [], []
    phase = action + ("-" + role)
    expected = []
    for part in parts:
        suffix = "-" + part if part else ""
        expected.append("tasks/" + exam_code + "-" + role + suffix + ".json")
    update_session(run_id_, phase, exams=[exam_code], current_files=["plan.json"] + expected)
    try:
        for part in parts:
            suffix = "-" + part if part else ""
            output = directory / "tasks" / (exam_code + "-" + role + suffix + ".json")
            if action == "agent-dispatch":
                ra.append(json.dumps(dispatch(plan, read(output)), ensure_ascii=False))
            else:
                result = task(plan, role, exam_code, part)
                ghi.append((output, result))
                ra.append(result["status"] + ": " + str(output))
            update_session(run_id_, phase, exams=[exam_code], current_files=["plan.json"] + expected,
                           event={"id": action + ":" + exam_code + ":" + role + ":" + str(part),
                                  "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                                  "action": action, "exam": exam_code, "role": role, "part": part,
                                  "status": "prepared" if action == "agent-task" else "validated"})
    except Exception as exc:
        update_session(run_id_, phase, exams=[exam_code], current_files=["plan.json"] + expected,
                       last_error=f"{type(exc).__name__}: {str(exc)[:240]}")
        raise
    for output, result in ghi:           # chỉ ghi khi cả lô đã qua kiểm
        write(output, result)
    update_session(run_id_, phase, exams=[exam_code], current_files=["plan.json"] + expected)
    return ra


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("doctor")
    sub.add_parser("telegram-status")
    kpi = sub.add_parser("quota", help="Đếm KPI trong ngày và kiểm phiên đang chạy; chỉ đọc biên nhận cục bộ")
    kpi.add_argument("level", choices=("1", "2"))
    kpi.add_argument("--ngay", help="YYYY-MM-DD; mặc định hôm nay")
    kpi.add_argument("--bo-qua", type=run_id, help="mã lượt của chính phiên này, không tính là phiên đang chạy")
    part = sub.add_parser("part-check", help="Kiểm nhóm đang soạn trong phần riêng, native runtime")
    part.add_argument("exam", type=exam)
    part.add_argument("part", choices=("nghe-a", "nghe-b", "viet", "doc-a", "doc-b", "nghe", "doc"))
    part.add_argument("--cau", default="all")
    part.add_argument("--final", action="store_true")
    agents = sub.add_parser("agents", help="Kiểm inventory tác nhân của lượt; không gọi mạng")
    agents.add_argument("profile", choices=("codex", "claude-code", "generic"))
    agents.add_argument("run_id", type=run_id)
    session = sub.add_parser("session-init", help="Tạo checkpoint nhỏ và cache hướng dẫn cho lượt mới")
    session.add_argument("run_id", type=run_id)
    session.add_argument("exams", nargs="+", type=exam)
    state = sub.add_parser("session-state", help="Đọc checkpoint nhỏ của một lượt")
    state.add_argument("run_id", type=run_id)
    report = sub.add_parser("token-report", help="Đọc hoặc làm mới báo cáo usage của một lượt")
    report.add_argument("run_id", type=run_id)
    for action in ("agent-task", "agent-dispatch"):
        agent_task = sub.add_parser(action, help="Payload tác nhân và kiểm lại ngay trước khi gọi host")
        agent_task.add_argument("run_id", type=run_id)
        agent_task.add_argument("exam", type=exam)
        agent_task.add_argument("role", choices=("dieu-phoi", "soan", "giai-mu", "duyet-A", "sua-loi"))
        agent_task.add_argument("--part", nargs="+", choices=("nghe-a", "nghe-b", "viet", "doc-a", "doc-b", "nghe", "doc"),
                                help="một hoặc nhiều phần: giao hoặc kiểm cả lô trong MỘT lệnh")
        agent_task.add_argument("--tat-ca-phan", action="store_true",
                                help="vai soạn: mọi phần của đề (T1: nghe doc; T2: nghe-a nghe-b viet doc-a doc-b)")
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
    command = sub.add_parser("vong", help="Gộp lệnh điều phối một vòng evals (b5_vong.py): truoc = [gộp parts] + sinh kịch bản + chuẩn bị lượt; sau = gom kết quả")
    command.add_argument("phase", choices=("truoc", "sau"))
    command.add_argument("exam", type=exam)
    command.add_argument("--gop", action="store_true", help="truoc: gộp parts/ thành de-nhap.md")
    command.add_argument("--che-do-va", action="store_true", help="sau: thêm chế độ vá JSON vào lời giao việc sửa lỗi")
    command.add_argument("--bo-qua-gen", action="store_true", help="truoc: bỏ bước sinh kịch bản (chỉ khi thử trên đề thiếu câu)")
    command = sub.add_parser("ap-dung-sua", help="Áp bản vá vong1/luot/va.json (b4_ap_dung_sua.py): thay đúng khối câu/nhóm, kiểm và khôi phục khi lỗi")
    command.add_argument("exam", type=exam)
    command.add_argument("--cho-phep", help="danh sách câu được sửa, ví dụ 7,8,9 (mặc định: phiếu sửa)")
    command.add_argument("--bo-qua-gen", action="store_true", help="không sinh lại phần tự sinh (chỉ khi thử trên đề thiếu câu)")
    command.add_argument("--thu", action="store_true", help="chỉ kiểm, không ghi")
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
    if args.action == "session-init":
        sys.path.insert(0, str(ROOT / "skill/scripts"))
        from session_context import init_session
        result = init_session(args.run_id, args.exams)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    if args.action == "session-state":
        path = ROOT / "skill/miwiz/automation/outputs/agent-runs" / args.run_id / "session-state.json"
        if not path.is_file():
            raise RuntimeError("Chưa có checkpoint: chạy session-init trước")
        print(path.read_text(encoding="utf-8"), end="")
        return
    if args.action == "token-report":
        sys.path.insert(0, str(ROOT / "skill/scripts"))
        from session_context import refresh_token_report
        print(json.dumps(refresh_token_report(args.run_id), ensure_ascii=False, indent=2))
        return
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
            for dong in agent_theo_lo(args.action, args.run_id, args.exam, args.role, args.part, args.tat_ca_phan):
                print(dong)
            return
        write(output, result)
        print(result["status"] + ": " + str(output))
        return
    if args.action == "telegram-status":
        telegram_status()
        return
    if args.action == "quota":
        print(json.dumps(quota(args.level, args.ngay, skip_run=args.bo_qua), ensure_ascii=False))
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
    if args.action == "vong":
        call(ROOT / "skill/scripts/b5_vong.py", vong_args(args), env)
        return
    if args.action == "ap-dung-sua":
        call(ROOT / "skill/scripts/b4_ap_dung_sua.py", ap_dung_sua_args(args), env)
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
