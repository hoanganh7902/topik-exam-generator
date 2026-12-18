#!/usr/bin/env python3
"""Đăng bài cẩm nang (HTML) lên Miwiz bằng API, đọc lại để kiểm, ghi biên nhận.

  DOTENV_CONFIG_PATH=$PWD/skill/miwiz/automation/.env /usr/bin/python3 outputs/cam-nang-topik/dang_miwiz.py <bai.json>... [--thu] [--cap-nhat]

- Trước khi đăng: chạy kiem_bai.py (phải ĐẠT) và dựng lại HTML từ JSON (phải khớp tệp .html).
- Bài mới: POST /api/v2/lessons (type lesson, nội dung HTML, chủ đề "Cẩm nang ôn thi TOPIK I", công khai).
  Đọc lại GET /api/lession/<id>: tên, chế độ, chủ đề, nội dung phải khớp; sai thì XÓA bài vừa tạo rồi dừng.
- Biên nhận: <thư mục bài>/da-dang.json {tệp: {lesson_id, ten, sha256, luc}}.
  Đã có biên nhận và nội dung không đổi: bỏ qua. Nội dung đổi: dừng, trừ khi có --cap-nhat (PATCH nội dung bài cũ rồi đọc lại).
- --thu: bài riêng tư "[THỬ API] ...", không gắn chủ đề, kiểm xong tự xóa, không ghi biên nhận.
Không đọc/in tệp .env; đăng nhập qua miwiz_api.Client như script đăng đề.
"""
import datetime, hashlib, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "skill", "miwiz", "api"))
sys.path.insert(0, HERE)
from miwiz_api import Client, ApiError  # noqa: E402
import dung_html  # noqa: E402

CHU_DE = {"TOPIK I": (36535, "Cẩm nang ôn thi TOPIK I"), "TOPIK II": (36537, "Cẩm nang ôn thi TOPIK II")}


def kiem_may(paths):
    env = dict(os.environ, PYTHONPATH=os.path.join(ROOT, ".runtime/topik-macos-py39/lib"))
    r = subprocess.run(["/usr/bin/python3", os.path.join(HERE, "kiem_bai.py"), *paths], env=env, capture_output=True, text=True)
    print(r.stdout.strip())
    if r.returncode != 0:
        raise SystemExit("Kiểm máy chưa ĐẠT: không đăng.")


def doc_bai(p):
    spec = json.load(open(p, encoding="utf-8"))
    html_p = p.rsplit(".", 1)[0] + ".html"
    html = open(html_p, encoding="utf-8").read()
    if dung_html.dung(spec) != html:
        raise SystemExit(f"{html_p} không khớp JSON: chạy lại dung_html.py")
    ten = spec["hero"]["ten_miwiz"]
    loai = "TOPIK II" if "TOPIK II " in ten + " " else ("TOPIK I" if "TOPIK I " in ten + " " else None)
    if loai not in CHU_DE:
        raise SystemExit(f"Chưa cấu hình chủ đề cho bài: {ten}")
    return spec, html, ten, loai


def doc_lai(c, lid, ten, html, audience, topic_id):
    L = c.lesson(lid)
    errs = []
    if not L:
        return ["không đọc lại được"]
    if L.get("name") != ten:
        errs.append(f"tên: {L.get('name')!r}")
    if L.get("audience") != audience:
        errs.append(f"chế độ: {L.get('audience')}")
    if topic_id is not None and L.get("topic_id") != topic_id:
        errs.append(f"chủ đề: {L.get('topic_id')}")
    if L.get("content") != html:
        errs.append(f"nội dung khác (đọc lại {len(L.get('content') or '')} ký tự, gửi {len(html)})")
    return errs


def xoa(c, lid):
    s, r = c.call("DELETE", f"/api/v2/lessons/{lid}", retries=2)
    ok = s == 200 and r.get("success") is not False
    print(f"  xóa bài {lid}: {'xong' if ok else f'LỖI HTTP {s}, cần dọn tay'}")
    return ok


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    thu, cap_nhat = "--thu" in sys.argv, "--cap-nhat" in sys.argv
    if not args:
        raise SystemExit(__doc__)
    paths = [os.path.abspath(a) for a in args]
    kiem_may(paths)
    c = Client("prod")
    c.login()
    for tid, tname in CHU_DE.values():
        s, t = c.call("GET", f"/api/topic/{tid}", retries=2)
        if s != 200 or t.get("name") != tname:
            raise SystemExit(f"Chủ đề {tid} không phải '{tname}' (HTTP {s}): dừng")
    loi = 0
    for p in paths:
        spec, html, ten, loai = doc_bai(p)
        topic_id = CHU_DE[loai][0]
        sha = hashlib.sha256(html.encode()).hexdigest()
        bn_p = os.path.join(os.path.dirname(p), "da-dang.json")
        bn = json.load(open(bn_p, encoding="utf-8")) if os.path.exists(bn_p) else {}
        key = os.path.basename(p)
        print(f"== {key}: {ten}")
        if thu:
            body = {"name": "[THỬ API] " + ten, "audience": "only_me", "type": "lesson", "content": html}
            r = c.ok("POST", "/api/v2/lessons", body, "tạo bài thử")
            lid = r["data"]["lesson_id"]
            errs = doc_lai(c, lid, body["name"], html, "only_me", None)
            print(f"  bài thử {lid}: {'ĐẠT' if not errs else 'LỖI ' + '; '.join(errs)}")
            loi += bool(errs)
            xoa(c, lid)
            continue
        if key in bn:
            lid = bn[key]["lesson_id"]
            if bn[key]["sha256"] == sha:
                print(f"  đã đăng (bài {lid}), nội dung không đổi: bỏ qua")
                continue
            if not cap_nhat:
                print(f"  ĐÃ ĐĂNG bài {lid} nhưng nội dung đổi: chạy lại với --cap-nhat để sửa bài cũ (không tạo bài mới)")
                loi += 1
                continue
            c.ok("PATCH", f"/api/v2/lessons/{lid}", {"name": ten, "content": html}, f"cập nhật bài {lid}")
            errs = doc_lai(c, lid, ten, html, "public", topic_id)
            if errs:
                print(f"  LỖI sau cập nhật bài {lid}: {'; '.join(errs)}")
                loi += 1
                continue
        else:
            body = {"name": ten, "audience": "public", "type": "lesson", "topic_id": topic_id, "content": html,
                    "keywords": [loai, "cẩm nang", "ôn thi TOPIK"]}
            r = c.ok("POST", "/api/v2/lessons", body, f"tạo bài {key}")
            lid = r["data"]["lesson_id"]
            errs = ["bị hạ về riêng tư (audience_downgraded)"] if r["data"].get("audience_downgraded") else []
            errs += doc_lai(c, lid, ten, html, "public", topic_id)
            if errs:
                print(f"  LỖI bài {lid}: {'; '.join(errs)}")
                xoa(c, lid)
                loi += 1
                continue
        link = (c.lesson(lid) or {}).get("share_url")
        if not link:
            print(f"  CẢNH BÁO: không đọc được share_url của bài {lid}")
        bn[key] = {"lesson_id": lid, "ten": ten, "sha256": sha,
                   "luc": datetime.datetime.now().isoformat(timespec="seconds"), "link": link}
        json.dump(bn, open(bn_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"  ĐẠT: bài {lid}, công khai, chủ đề {topic_id}, nội dung khớp · {link}")
    sys.exit(1 if loi else 0)


if __name__ == "__main__":
    main()
