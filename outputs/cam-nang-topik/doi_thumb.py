#!/usr/bin/env python3
"""Đổi thumbnail cho các bài Sổ tay đã đăng (chỉ ghi hai trường thumbnail, thumbnail2).

  DOTENV_CONFIG_PATH=$PWD/skill/miwiz/automation/.env /usr/bin/python3 outputs/cam-nang-topik/doi_thumb.py topik2 [--lam] [--gioi-han N] [--hoan-tac]

Không có --lam: chỉ đọc (kiểm biên nhận, ảnh, bài trên Miwiz), không ghi gì.
--lam: với từng bài trong <thư mục>/da-dang.json
   1. đọc bài, lưu giá trị cũ (thumbnail, thumbnail2) vào thumb/<thư mục>/da-doi.json
   2. upload thumb/<thư mục>/<tên>.png, PATCH {thumbnail, thumbnail2}
   3. đọc lại: thumbnail2 hiển thị = URL mới, dung lượng trên kho = dung lượng tệp; tên, chế độ, chủ đề, nội dung KHÔNG đổi
   Dừng ở lỗi đầu tiên. Bài đã đổi đúng ảnh (cùng sha256, đọc lại khớp) thì bỏ qua.
--hoan-tac: đặt lại thumbnail cũ đã lưu.
Khóa: cùng cơ chế với update_exam_thumbnails.py (không chạy khi có phiên đăng khác).
"""
import fcntl, hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "skill", "miwiz", "api"))
from miwiz_api import Client, lesson_thumbnail_src  # noqa: E402

BAT_BIEN = ("name", "audience", "topic_id", "content")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    lam, hoan_tac = "--lam" in sys.argv, "--hoan-tac" in sys.argv
    gh = None
    if "--gioi-han" in sys.argv:
        gh = int(sys.argv[sys.argv.index("--gioi-han") + 1])
        args = [a for a in args if a != str(gh)]
    if len(args) != 1:
        raise SystemExit(__doc__)
    loai = args[0]
    bn = json.load(open(os.path.join(HERE, loai, "da-dang.json"), encoding="utf-8"))
    tdir = os.path.join(HERE, "thumb", loai)
    rec_p = os.path.join(tdir, "da-doi.json")
    rec = json.load(open(rec_p, encoding="utf-8")) if os.path.exists(rec_p) else {}
    items = list(bn.items())[:gh] if gh else list(bn.items())

    for k, _ in items:
        f = os.path.join(tdir, k[:-5] + ".png")
        if not os.path.isfile(f) or os.path.getsize(f) < 100_000:
            raise SystemExit(f"Thiếu hoặc hỏng ảnh: {f}")

    state = os.path.join(ROOT, "skill/miwiz/automation/outputs/state-api")
    guard = open(os.path.join(state, ".scheduled-upload.lock"), "a")
    try:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        raise SystemExit("Có phiên khác đang giữ khóa upload: dừng")
    active = [n for n in os.listdir(state) if n.endswith(".lock") and n != ".scheduled-upload.lock"]
    if active:
        raise SystemExit(f"Có khóa của phiên khác: {active}: dừng")

    c = Client("prod")
    c.login()
    loi = 0
    for k, v in items:
        lid = v["lesson_id"]
        f = os.path.join(tdir, k[:-5] + ".png")
        sha = hashlib.sha256(open(f, "rb").read()).hexdigest()
        L = c.lesson(lid)
        if not L:
            print(f"{k}: LỖI không đọc được bài {lid}")
            loi += 1
            break
        if L.get("name") != v["ten"] or L.get("audience") != "public":
            print(f"{k}: LỖI bài {lid} không còn đúng tên/chế độ so với biên nhận: dừng")
            loi += 1
            break
        r = rec.get(k)
        if hoan_tac:
            if not r:
                print(f"{k}: chưa đổi, bỏ qua")
                continue
            body = {"thumbnail": r["truoc"]["thumbnail"] or "", "thumbnail2": r["truoc"]["thumbnail2_src"] or ""}
            if lam:
                c.ok("PATCH", f"/api/v2/lessons/{lid}", body, f"hoàn tác {lid}")
                del rec[k]
                json.dump(rec, open(rec_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            print(f"{k}: {'đã hoàn tác' if lam else 'sẽ hoàn tác'}")
            continue
        if r and r["sha256"] == sha and lesson_thumbnail_src(L.get("thumbnail2")) == r["url"] and L.get("thumbnail") == r["url"]:
            print(f"{k}: đã đổi đúng ảnh, bỏ qua")
            continue
        if not lam:
            print(f"{k}: sẽ đổi (bài {lid}, ảnh {os.path.getsize(f)//1024} KB, thumbnail hiện có: {bool(lesson_thumbnail_src(L.get('thumbnail2')))})")
            continue
        # giữ nguyên giá trị gốc từ lần đổi đầu tiên (để hoàn tác về trước khi có thumbnail Sổ tay)
        truoc = r["truoc"] if r else {"thumbnail": L.get("thumbnail"), "thumbnail2_src": lesson_thumbnail_src(L.get("thumbnail2"))}
        before = {x: L.get(x) for x in BAT_BIEN}
        url = c.upload(f)
        c.ok("PATCH", f"/api/v2/lessons/{lid}", {"thumbnail": url, "thumbnail2": url}, f"đổi thumbnail {lid}")
        A = c.lesson(lid)
        errs = []
        if not A:
            errs.append("không đọc lại được")
        else:
            if A.get("thumbnail") != url:
                errs.append(f"thumbnail {A.get('thumbnail')!r}")
            if lesson_thumbnail_src(A.get("thumbnail2")) != url:
                errs.append("thumbnail2 hiển thị khác ảnh mới")
            if c.head_size(url) != os.path.getsize(f):
                errs.append("dung lượng trên kho khác tệp")
            for x in BAT_BIEN:
                if A.get(x) != before[x]:
                    errs.append(f"{x} bị đổi ngoài ý muốn")
        if errs:
            print(f"{k}: LỖI bài {lid}: {'; '.join(errs)}")
            loi += 1
            break
        rec[k] = {"lesson_id": lid, "url": url, "sha256": sha, "truoc": truoc}
        json.dump(rec, open(rec_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"{k}: ĐẠT bài {lid}")
    sys.exit(1 if loi else 0)


if __name__ == "__main__":
    main()
