#!/usr/bin/env python3
"""Số hóa đề TOPIK lên Miwiz bằng API (thay Playwright). Thư viện chuẩn, không agent, không token.

  hien-trang [mã ...] [--bai]   CHỈ ĐỌC: đối chiếu Miwiz với ouput/ (thiếu bộ, trùng bộ, số thẻ lệch, bộ chưa gắn bài; --bai: kiểm cả bài)
  nap <mã ...> [--thu]          nạp đề: bài (PDF đề là nội dung, đáp án + script là đính kèm), bộ thẻ, kiểm TỪNG thẻ.
                                --thu: tiền tố "[THỬ API]", riêng tư, kiểm xong thì xóa hết (diễn tập bằng chính tệp thật)
  go-khoa <mã>                  gỡ khóa treo (chỉ khi chắc không còn tiến trình nào)

Tùy chọn chung: --dev (host Dev thay vì Production).
Đăng nhập: MIWIZ_USER/MIWIZ_PASS qua biến môi trường hoặc tệp DOTENV_CONFIG_PATH (chỉ đọc hai khóa đó). Không in mật khẩu/token.

Quy tắc (người dùng chốt 2026-12-07, giữ nguyên):
- Đề đã có bộ thẻ trên Miwiz (tiền tố [mã]) thì DỪNG, không tạo lần hai, không chạy tiếp vào bộ dở.
- Bất kỳ lỗi nào khi nạp (upload, tạo thẻ, kiểm thẻ) thì XÓA mọi thứ lần này đã tạo (thẻ, bộ, bài) rồi dừng; làm lại từ đầu.
- Chỉ xóa mục do chính lần chạy này tạo.
- Công khai: bài đặt "Công khai" (T1 chủ đề "TOPIK 1"; T2 "TOPIK 2 - NGHE - VIẾT" và "TOPIK 2 - ĐỌC"); sau khi tạo đọc lại để chắc chắn.
"""
import concurrent.futures as cf
import glob
import json
import os
import re
import sys
import time
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exam_naming import deck_identity, deck_title, lesson_title, lesson_price, effective_price, PRICING_ENABLED, pdf_title_from_deck
from miwiz_api import ApiError, Client, lesson_thumbnail_src  # noqa: E402

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
OUT = os.path.join(ROOT, "ouput")
STATE = os.path.join(ROOT, "skill", "miwiz", "automation", "outputs", "state-api")
KIND_VI = {"nghe": "Nghe", "doc": "Đọc", "viet": "Viết"}
DESC = {
    "t1": "Đề tham khảo TOPIK I (Nghe 30 câu, Đọc 40 câu); đáp án và script Nghe ở Tài liệu đính kèm.",
    "nv": "Đề tham khảo TOPIK II, phần Nghe (50 câu) và Viết (4 câu); đáp án mẫu Viết và script Nghe ở Tài liệu đính kèm.",
    "doc": "Đề tham khảo TOPIK II, phần Đọc (50 câu); đáp án ở Tài liệu đính kèm.",
}


def log(msg):
    print(time.strftime("%H:%M:%S"), msg, flush=True)


def exam_dir(ma):
    g = sorted(glob.glob(os.path.join(OUT, "Topik*", ma)))
    return g[0] if g else None


def load_deck(d, key):
    return json.load(open(os.path.join(d, f"bo-the-{key}.json"), encoding="utf-8"))


def plan(ma, d):
    """Danh sách bài cần tạo; mỗi bài: tiêu đề, PDF, đính kèm, các bộ thẻ, chủ đề, mô tả."""
    if "-T1-" in ma:
        pdf_title = pdf_title_from_deck(load_deck(d, "nghe"))
        return [dict(id="bai", title=lesson_title(ma, pdf_title), pdf="de-thi.pdf", attach=["dap-an.pdf", "script-nghe.pdf"],
                     decks=[("nghe", 30), ("doc", 40)], topic="TOPIK 1", desc=DESC["t1"])]
    t_nv = pdf_title_from_deck(load_deck(d, "nghe"))
    t_doc = pdf_title_from_deck(load_deck(d, "doc"))
    return [
        dict(id="nv", title=lesson_title(ma, t_nv, 'nv'), pdf="de-thi-nghe-viet.pdf", attach=["dap-an-nghe-viet.pdf", "script-nghe.pdf"],
             decks=[("nghe", 50), ("viet", 4)], topic="TOPIK 2 - NGHE - VIẾT", desc=DESC["nv"]),
        dict(id="doc", title=lesson_title(ma, t_doc, 'doc'), pdf="de-thi-doc.pdf", attach=["dap-an-doc.pdf"],
             decks=[("doc", 50)], topic="TOPIK 2 - ĐỌC", desc=DESC["doc"]),
    ]


# ---------------------------------------------------------------- hiện trạng (chỉ đọc)
def cmd_hien_trang(c, codes, check_lessons):
    decks = c.my_decks()
    by = defaultdict(list)
    for dk in decks:
        identity = deck_identity(dk["title"])
        if not identity:
            continue
        k = KIND_VI[identity[1]]
        by[identity[0]].append(dict(id=dk["id"], kind=k, n=dk["flashcard_count"], lesson=dk["lesson_id"], pub=dk["is_public"]))
    if not codes:
        codes = sorted({os.path.basename(p) for p in glob.glob(os.path.join(OUT, "Topik*", "PBT-*"))} | set(by))
    lessons = {}
    if check_lessons:
        ids = sorted({x["lesson"] for ds in by.values() for x in ds if x["lesson"]})
        with cf.ThreadPoolExecutor(6) as ex:
            for i, r in zip(ids, ex.map(c.lesson, ids)):
                lessons[i] = r
    issues, okc = {}, []
    for ma in codes:
        t1 = "-T1-" in ma
        want = {"Nghe": 30, "Đọc": 40} if t1 else {"Nghe": 50, "Viết": 4, "Đọc": 50}
        ds = by.get(ma, [])
        ps = []
        if not ds:
            ps.append("chưa có trên Miwiz" + ("" if exam_dir(ma) else " (và không có ouput/)"))
        else:
            for k, n in want.items():
                same = [x for x in ds if x["kind"] == k]
                if not same:
                    ps.append(f"thiếu bộ {k}")
                    continue
                good = [x for x in same if x["n"] == n and x["lesson"]]
                if len(same) > 1:
                    ps.append(f"{len(same)} bộ {k} trùng: " + ", ".join(f"deck {x['id']} ({x['n']} thẻ, bài {x['lesson']})" for x in same))
                elif not good:
                    x = same[0]
                    ps.append(f"bộ {k} deck {x['id']}: {x['n']}/{n} thẻ, bài {x['lesson']}")
            if any(x["kind"] == "?" for x in ds):
                ps.append("có bộ không nhận ra loại")
            if not t1:
                lv = {x["kind"]: x["lesson"] for x in ds}
                if lv.get("Nghe") and lv.get("Viết") and lv["Nghe"] != lv["Viết"]:
                    ps.append("bộ Nghe và Viết ở hai bài khác nhau")
            if check_lessons and not ps:
                for lid in sorted({x["lesson"] for x in ds}):
                    L = lessons.get(lid)
                    if not L:
                        ps.append(f"bài {lid} không đọc được")
                        continue
                    na = len(L.get("attachments") or [])
                    kind_nv = any(x["kind"] == "Nghe" for x in ds if x["lesson"] == lid)
                    need_att = 2 if (t1 or kind_nv) else 1
                    if L["audience"] != "public":
                        ps.append(f"bài {lid} không công khai ({L['audience']})")
                    if L.get("type") != "file" or not str(L.get("content", "")).endswith(".pdf"):
                        ps.append(f"bài {lid} nội dung không phải PDF")
                    if na != need_att:
                        ps.append(f"bài {lid}: {na} tệp đính kèm (cần {need_att})")
                    if not t1 and not L.get("relates"):
                        ps.append(f"bài {lid} chưa liên kết bài còn lại")
        (issues.__setitem__(ma, ps) if ps else okc.append(ma))
    print(f"\nĐẠT ({len(okc)}): " + (", ".join(okc) if okc else "không có"))
    print(f"\nCÓ VẤN ĐỀ ({len(issues)}):")
    for ma, ps in issues.items():
        print(f"- {ma}")
        for p in ps:
            print(f"    · {p}")
    return 0


# ---------------------------------------------------------------- nạp đề
def media_of(card):
    out = []
    if card.get("audio"):
        out.append(card["audio"])
    if card.get("image"):
        out.append(card["image"])
    for a in card.get("answers", []):
        if a.get("image"):
            out.append(a["image"])
    return out


def payload(card, d, urls):
    """Chuyển một thẻ trong bo-the-*.json thành payload API; urls: {đường dẫn tương đối: URL đã upload}."""
    def f(rel, kind):
        return {"url": urls[rel], "type": kind, "file_name": os.path.basename(rel)}

    if card["type"] == 1:  # Viết: mặt trước/mặt sau
        return {"question": card["front"], "type": 1,
                "answers": [{"answer_text": card["back"], "is_correct": True, "order_index": 0, "answer_files": {"files": []}}],
                "question_files": {"files": []}}
    qf = []
    if card.get("audio"):
        qf.append(f(card["audio"], "audio"))
    if card.get("image"):
        qf.append(f(card["image"], "image"))
    ans = []
    for i, a in enumerate(card["answers"]):
        af = [f(a["image"], "image")] if a.get("image") else []
        ans.append({"answer_text": a.get("text") or "", "is_correct": bool(a["correct"]), "order_index": i, "answer_files": {"files": af}})
    return {"question": card["question"], "type": card["type"], "answers": ans,
            "question_files": {"files": qf}, "explanation": {"text": card.get("giai_thich", ""), "files": []}}


def verify_deck(c, deck_id, cards, pays, d):
    """Kiểm TỪNG thẻ: số thẻ, ID duy nhất, thứ tự, loại, câu hỏi, đáp án đúng/sai, giải thích, tệp (tên và dung lượng)."""
    got = sorted(c.deck_cards(deck_id), key=lambda x: (x.get("order_index") or 0, x["id"]))
    errs = []
    if len(got) != len(pays):
        errs.append(f"số thẻ {len(got)} khác {len(pays)}")
    if len({g["id"] for g in got}) != len(got):
        errs.append("ID thẻ trùng")
    sizes = {}

    def check_file(rel, fobj, label):
        if not fobj or fobj.get("file_name") != os.path.basename(rel):
            errs.append(f"{label}: tên tệp {fobj and fobj.get('file_name')} khác {os.path.basename(rel)}")
            return
        local = os.path.getsize(os.path.join(d, rel))
        url = fobj.get("original_url") or fobj.get("url")
        if url not in sizes:
            sizes[url] = c.head_size(url)
        if sizes[url] is None:
            errs.append(f"{label}: không xác minh được dung lượng tệp trên kho")
        elif sizes[url] != local:
            errs.append(f"{label}: dung lượng {sizes[url]} khác bản gốc {local}")

    for i, (g, p, card) in enumerate(zip(got, pays, cards), 1):
        lab = f"thẻ {i} (câu {card.get('cau')})"
        if g["type"] != p["type"]:
            errs.append(f"{lab}: loại {g['type']} khác {p['type']}")
        if (g["question"] or "").rstrip() != p["question"].rstrip():
            errs.append(f"{lab}: câu hỏi lệch")
        if (g.get("order_index") or i) != i:
            errs.append(f"{lab}: thứ tự {g.get('order_index')}")
        exp = (p.get("explanation") or {}).get("text")
        if exp is not None and ((g.get("explanation") or {}).get("text") or "") != exp:
            errs.append(f"{lab}: giải thích lệch")
        ga = sorted(g["answers"], key=lambda a: a.get("order_index") or 0)
        if len(ga) != len(p["answers"]):
            errs.append(f"{lab}: {len(ga)} đáp án khác {len(p['answers'])}")
            continue
        for j, (a, pa) in enumerate(zip(ga, p["answers"])):
            if bool(a["is_correct"]) != pa["is_correct"]:
                errs.append(f"{lab}: đáp án {j + 1} đúng/sai lệch")
            if (a.get("answer_text") or "") != pa["answer_text"]:
                errs.append(f"{lab}: chữ đáp án {j + 1} lệch")
            relf = [x for x in media_of({"answers": [card["answers"][j]]})] if p["type"] != 1 else []
            gf = (a.get("answer_files") or {}).get("files") or []
            if len(gf) != len(relf):
                errs.append(f"{lab}: đáp án {j + 1} có {len(gf)} tệp, cần {len(relf)}")
            for rel, fo in zip(relf, gf):
                check_file(rel, fo, f"{lab} đáp án {j + 1}")
        q_rel = [x for x in (card.get("audio"), card.get("image")) if x] if p["type"] != 1 else []
        gq = (g.get("question_files") or {}).get("files") or []
        if len(gq) != len(q_rel):
            errs.append(f"{lab}: câu hỏi có {len(gq)} tệp, cần {len(q_rel)}")
        for rel, fo in zip(q_rel, gq):
            check_file(rel, fo, f"{lab} câu hỏi")
    return errs


def rollback(c, made):
    log("DỌN những gì lần này đã tạo (thẻ, bộ thẻ, bài)")
    fail = []

    def dele(path):
        try:
            s, result = c.call("DELETE", path, retries=2)
        except ApiError:
            s, result = 0, {}
        if s != 200 or result.get("success") is False or (result.get("data") or {}).get("deleted") is False:
            fail.append(f"{path} (HTTP {s})")

    # xóa bộ thẻ và bài là xóa logic và đủ để ẩn thẻ; vẫn xóa từng thẻ trước cho sạch
    for deck, cid in reversed(made["cards"]):
        dele(f"/api/v2/decks/{deck}/cards/{cid}")
    for deck in reversed(made["decks"]):
        dele(f"/api/v2/decks/{deck}")
    for lid in reversed(made["lessons"]):
        dele(f"/api/v2/lessons/{lid}")
    if fail:
        log(f"CHƯA XÓA ĐƯỢC {len(fail)} mục, cần dọn tay: " + "; ".join(fail[:10]))
    else:
        log("đã dọn sạch")
    return fail


def cmd_nap_mot(c, ma, thu):
    d = exam_dir(ma)
    if not d:
        raise ApiError(f"không có thư mục ouput/Topik*/{ma}")
    pre = "[THỬ API] " if thu else ""
    for k in (("nghe", "doc") if "-T1-" in ma else ("nghe", "doc", "viet")):
        if not os.path.isfile(os.path.join(d, f"bo-the-{k}.json")):
            raise ApiError(f"thiếu bo-the-{k}.json: chạy python3 skill/scripts/b10_build_deck.py {ma} trước")
    pl = plan(ma, d)
    for ls in pl:
        for f in [ls["pdf"]] + ls["attach"]:
            if not os.path.isfile(os.path.join(d, f)):
                raise ApiError(f"thiếu tệp {f}")
        for key, n in ls["decks"]:
            dj = load_deck(d, key)
            if len(dj["cards"]) != n:
                raise ApiError(f"bo-the-{key}.json có {len(dj['cards'])} thẻ, cần {n}")
            for card in dj["cards"]:
                for rel in media_of(card):
                    if not os.path.isfile(os.path.join(d, rel)):
                        raise ApiError(f"thiếu tệp {rel} (câu {card.get('cau')})")
    existing = [x["title"] for x in c.my_decks() if ((identity := deck_identity(x["title"][len(pre):] if pre and x["title"].startswith(pre) else x["title"])) and identity[0] == ma)]
    if existing:
        raise ApiError(f"{ma} ĐÃ có {len(existing)} bộ thẻ trên Miwiz (không tạo lần hai): {existing[:3]}. Xóa bộ/bài dở rồi chạy lại, hoặc dùng hien-trang để xem.")

    os.makedirs(STATE, exist_ok=True)
    lock = os.path.join(STATE, f"{pre and 'thu-'}{ma}.lock")
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        raise ApiError(f"{ma} đang có khóa ({lock}); nếu chắc không còn tiến trình nào: go-khoa {ma}")
    os.write(fd, f"{os.getpid()} {time.strftime('%F %T')}\n".encode())
    os.close(fd)
    made = {"cards": [], "decks": [], "lessons": []}
    t0 = time.time()
    tm = {}
    try:
        # Bước 10a: mẫu cố định, sinh một ảnh cho mỗi bài trước khi tạo bài.
        from render_exam_thumbnails import render
        from render_deck_thumbnails import render_deck, verify_deck_thumbnail
        thumbnails = {}
        deck_thumbnails = {}
        for ls in pl:
            kind = 't1' if ls['id'] == 'bai' else ls['id']
            path = render({'code': ma, 'level': 1 if '-T1-' in ma else 2, 'kind': kind}, d)
            thumbnails[ls['id']] = os.path.basename(path)
            for key, _ in ls['decks']:
                deck_thumbnails[key] = os.path.basename(render_deck(ma, key, d))
        topics = {} if thu else c.topics()
        # 1) upload mọi tệp (song song 4), kiểm dung lượng trên kho
        t = time.time()
        jobs = {}
        for filename in deck_thumbnails.values():
            jobs[filename] = os.path.join(d, filename)
        for ls in pl:
            thumb = thumbnails[ls['id']]
            jobs[thumb] = os.path.join(d, thumb)
            for f in [ls["pdf"]] + ls["attach"]:
                jobs[f] = os.path.join(d, f)
            for key, _ in ls["decks"]:
                for card in load_deck(d, key)["cards"]:
                    for rel in media_of(card):
                        jobs[rel] = os.path.join(d, rel)
        urls = {}

        def up(item):
            rel, path = item
            for attempt in (1, 2):
                u = c.upload(path)
                sz = c.head_size(u)
                if sz == os.path.getsize(path):
                    return rel, u
                c._up_cache.pop((os.path.abspath(path), os.path.getsize(path)), None)
            raise ApiError(f"upload {rel}: dung lượng trên kho {sz} khác bản gốc {os.path.getsize(path)}")

        with cf.ThreadPoolExecutor(4) as ex:
            for rel, u in ex.map(up, jobs.items()):
                urls[rel] = u
        tm["upload"] = round(time.time() - t, 1)
        log(f"{ma}: upload {len(urls)} tệp ({tm['upload']}s)")

        # 2) tạo bài
        lesson_ids = {}
        for ls in pl:
            body = {"name": pre + ls["title"], "audience": "only_me" if thu else "public", "type": "file",
                    "price": 0 if thu else effective_price(ma),
                    "thumbnail": urls[thumbnails[ls['id']]],
                    "thumbnail2": urls[thumbnails[ls['id']]],
                    "content": urls[ls["pdf"]], "file_name": ls["pdf"], "visualization": ls["desc"],
                    "attachments": [{"file_name": f, "file_type": "pdf", "file_path": urls[f], "size": os.path.getsize(os.path.join(d, f))} for f in ls["attach"]]}
            if not thu:
                if ls["topic"] not in topics:
                    raise ApiError(f"không thấy chủ đề '{ls['topic']}' (có: {list(topics)})")
                body["topic_id"] = topics[ls["topic"]]
            r = c.ok("POST", "/api/v2/lessons", body, f"tạo bài {ls['id']}")
            lid = r["data"]["lesson_id"]
            made["lessons"].append(lid)
            lesson_ids[ls["id"]] = lid
            if r["data"].get("audience_downgraded"):
                raise ApiError(f"bài {lid} bị hạ về riêng tư (audience_downgraded)")
            log(f"{ma}: bài {ls['id']} = {lid}")

        # 3) bộ thẻ + thẻ + kiểm từng thẻ
        deck_ids = {}
        for ls in pl:
            for key, n in ls["decks"]:
                dj = load_deck(d, key)
                t = time.time()
                r = c.ok("POST", "/api/v2/decks", {"title": pre + deck_title(ma, key), "lesson_id": lesson_ids[ls["id"]], "is_public": not thu, "price": 0,
                         "thumbnail": urls[deck_thumbnails[key]]}, f"tạo bộ {key}")
                deck = r["data"]["deck"]["id"]
                made["decks"].append(deck)
                deck_ids[key] = deck
                pays = [payload(card, d, urls) for card in dj["cards"]]
                for card, p in zip(dj["cards"], pays):
                    rr = c.ok("POST", f"/api/v2/decks/{deck}/cards", p, f"tạo thẻ câu {card.get('cau')} bộ {key}")
                    made["cards"].append((deck, rr["data"]["flashcard"]["id"]))
                tm[f"tạo {key}"] = round(time.time() - t, 1)
                t = time.time()
                errs = verify_deck(c, deck, dj["cards"], pays, d)
                tm[f"kiểm {key}"] = round(time.time() - t, 1)
                if errs:
                    raise ApiError(f"kiểm bộ {key} (deck {deck}) có {len(errs)} lỗi: " + "; ".join(errs[:8]))
                verify_deck_thumbnail(c, deck, urls[deck_thumbnails[key]], os.path.join(d, deck_thumbnails[key]))
                log(f"{ma}: bộ {key} deck {deck}: {len(pays)} thẻ, kiểm từng thẻ ĐẠT (tạo {tm[f'tạo {key}']}s, kiểm {tm[f'kiểm {key}']}s)")

        # 4) T2: liên kết hai bài hai chiều
        if len(pl) == 2:
            a, b = lesson_ids["nv"], lesson_ids["doc"]
            c.ok("PATCH", f"/api/v2/lessons/{a}", {"relates": [b]}, "liên kết nv→doc")
            c.ok("PATCH", f"/api/v2/lessons/{b}", {"relates": [a]}, "liên kết doc→nv")

        # 5) đọc lại bài: công khai, chủ đề, nội dung PDF, đính kèm, liên kết, bộ thẻ gắn
        share = {}
        for ls in pl:
            lid = lesson_ids[ls["id"]]
            L = c.lesson(lid)
            want_att = [{"file_name": f, "file_type": "pdf", "file_path": urls[f], "size": os.path.getsize(os.path.join(d, f))} for f in ls["attach"]]
            if L and [x["file_name"] for x in L.get("attachments") or []] != ls["attach"]:
                # Đã thấy Miwiz đọc lại bài thiếu tệp đính kèm (2 lần trong 5 lần nạp, không tái hiện khi thử riêng): có thể độ trễ ghi.
                # Chờ và đọc lại tới 4 lần (mỗi lần 8 giây); lần thứ 2 ghi lại danh sách bằng PATCH; còn sai thì báo lỗi bên dưới.
                for k in range(4):
                    log(f"{ma}: bài {lid} đang có {[x['file_name'] for x in (L or {}).get('attachments') or []]}, cần {ls['attach']}; chờ 8 giây (lần {k + 1}/4)")
                    time.sleep(8)
                    if k == 1:
                        c.ok("PATCH", f"/api/v2/lessons/{lid}", {"attachments": want_att}, "ghi lại tệp đính kèm")
                    L = c.lesson(lid)
                    if L and [x["file_name"] for x in L.get("attachments") or []] == ls["attach"]:
                        log(f"{ma}: bài {lid} đã đủ tệp đính kèm sau {k + 1} lần chờ")
                        break
            errs = []
            if not L:
                errs.append("không đọc lại được")
            else:
                if L["audience"] != ("only_me" if thu else "public"):
                    errs.append(f"audience {L['audience']}")
                if (thu or PRICING_ENABLED) and float(L.get('price') or 0) != (0 if thu else lesson_price(ma)):
                    errs.append('giá bài khác quy tắc 1–20 miễn phí, 21+ 5 MiCoin')
                if not thu and L.get("topic_id") != topics[ls["topic"]]:
                    errs.append("chủ đề sai")
                if L.get("content") != urls[ls["pdf"]]:
                    errs.append("nội dung PDF khác")
                if L.get('thumbnail') != urls[thumbnails[ls['id']]]:
                    errs.append('thumbnail khác mẫu đã tải')
                if lesson_thumbnail_src(L.get('thumbnail2')) != urls[thumbnails[ls['id']]]:
                    errs.append('thumbnail2 hiển thị khác mẫu đã tải')
                elif c.head_size(urls[thumbnails[ls['id']]]) != os.path.getsize(os.path.join(d, thumbnails[ls['id']])):
                    errs.append('dung lượng thumbnail khác bản xuất')
                if [x["file_name"] for x in L.get("attachments") or []] != ls["attach"]:
                    errs.append(f"đính kèm {[(x['file_name'], x['file_path'][-18:]) for x in L.get('attachments') or []]}, cần {[(f, urls[f][-18:]) for f in ls['attach']]}")
                for x in L.get("attachments") or []:
                    if x["file_name"] not in ls["attach"]:
                        errs.append(f"đính kèm không đúng kế hoạch: {x['file_name']}")
                        continue
                    if x["file_path"] != urls[x["file_name"]]:
                        errs.append(f"đính kèm {x['file_name']}: URL khác tệp đã tải")
                    sz = c.head_size(x["file_path"])
                    if sz is None or sz != os.path.getsize(os.path.join(d, x["file_name"])):
                        errs.append(f"đính kèm {x['file_name']}: dung lượng {sz}")
                if len(pl) == 2 and [x for x in (L.get("relates") or []) if x != (lesson_ids["doc"] if ls["id"] == "nv" else lesson_ids["nv"])]:
                    errs.append(f"liên kết {L.get('relates')}")
                if len(pl) == 2 and not L.get("relates"):
                    errs.append("chưa có liên kết")
            r = c.ok("GET", f"/api/v2/lessons/{lid}/decks", what="deck của bài")
            have = sorted(x["id"] for x in r["data"]["decks"])
            want = sorted(deck_ids[k] for k, _ in ls["decks"])
            if have != want:
                errs.append(f"bộ thẻ gắn {have} khác {want}")
            if errs:
                raise ApiError(f"kiểm bài {ls['id']} ({lid}): " + "; ".join(errs))
            share[ls["id"]] = (L or {}).get("share_url") or f"https://miwiz.net/lesson/{lid}"
            log(f"{ma}: bài {ls['id']} ({lid}) kiểm ĐẠT")
    except BaseException as original:
        remaining = rollback(c, made)
        if remaining:
            raise ApiError(f"{original}; CHƯA dọn sạch phần lần này tạo: {remaining}") from original
        raise
    finally:
        os.path.exists(lock) and os.remove(lock)

    tm["tổng"] = round(time.time() - t0, 1)
    if thu:
        remaining = rollback(c, made)
        if remaining:
            raise ApiError(f"DIỄN TẬP chưa hoàn tất: CHƯA xóa được bản thử: {remaining}")
        log(f"{ma}: DIỄN TẬP ĐẠT, đã xóa hết bản thử. Thời gian: {tm}")
        rec = {"ma": ma, "thu": True, "tm": tm, "cleanup_verified": True,
               "so_the": {k: len(load_deck(d, k)["cards"]) for k in deck_ids}}
        with open(os.path.join(STATE, f"{ma}-thu.json"), "w", encoding="utf-8") as stream:
            json.dump(rec, stream, ensure_ascii=False, indent=2)
        return rec
    rec = {"ma": ma, "xong": time.strftime("%F %T"), "bai": lesson_ids, "bo_the": deck_ids, "thoi_gian": tm,
           "thumbnails": {k: urls[v] for k, v in thumbnails.items()}, "thumbnail_verified": True, "thumbnail2_verified": True,
           "deck_thumbnails": {k: urls[v] for k, v in deck_thumbnails.items()}, "deck_thumbnails_verified": True,
           "url": share, "so_the": {k: len(load_deck(d, k)["cards"]) for k in deck_ids}}
    json.dump(rec, open(os.path.join(STATE, f"{ma}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    log(f"{ma}: XONG. Thời gian: {tm}")
    return rec


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ("hien-trang", "nap", "go-khoa"):
        print(__doc__)
        return 2
    cmd, rest = a[0], a[1:]
    env = "dev" if "--dev" in rest else "prod"
    thu = "--thu" in rest
    codes = [x for x in rest if re.match(r"^PBT-T\d-\d+$", x)]
    if cmd == "go-khoa":
        for ma in codes:
            for p in glob.glob(os.path.join(STATE, f"*{ma}.lock")):
                os.remove(p)
                print("đã gỡ", p)
        return 0
    c = Client(env)
    c.login()
    log(f"Đã đăng nhập ({env})")
    if cmd == "hien-trang":
        return cmd_hien_trang(c, codes, "--bai" in rest)
    if not codes:
        print("Thiếu mã đề")
        return 2
    rc = 0
    for ma in codes:
        try:
            cmd_nap_mot(c, ma, thu)
        except ApiError as e:
            log(f"{ma}: LỖI {e}")
            rc = 1
            break  # dừng cả lô: không tiếp tục đề kế khi đề trước lỗi
    return rc


if __name__ == "__main__":
    sys.exit(main())
