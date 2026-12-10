#!/usr/bin/env python3
"""Đo thời gian nạp một đề thật qua API Miwiz vào bài/bộ thẻ tên "[THỬ API]" rồi xóa hết.

Dùng: MIWIZ_API_BASE=https://miwizapp.com DOTENV_CONFIG_PATH=<.env> python3 do-thoi-gian-nap-de.py <thư mục ouput/TopikN/mã>
Không đụng bài/bộ thẻ thật. Tên bắt đầu "[THỬ API]". Luôn dọn trong finally.
"""
import json
import mimetypes
import os
import sys
import time
import urllib.error
import urllib.request
import uuid

sys.path.insert(0, os.path.dirname(__file__))
_src = open(os.path.join(os.path.dirname(__file__), "thu-api-1-bai-1-deck-1-the.py"), encoding="utf-8").read()
_head = _src.split('s, r = call("GET", "/api/v2/users/me")')[0]
exec(compile(_head, "thu-api", "exec"))  # lấy BASE, TOKEN, call()

CT = {"mp3": "audio/mpeg", "png": "image/png", "jpg": "image/jpeg", "webp": "image/webp", "pdf": "application/pdf"}
T0 = time.time()
LOG = []


def lap(name, t):
    LOG.append((name, round(time.time() - t, 2)))
    print(f"  [{LOG[-1][1]:>7}s] {name}", flush=True)


def upload(path):
    ext = path.rsplit(".", 1)[-1].lower()
    s, pol = call("POST", "/api/upload/signed-url", {"file_extension": ext, "content_type": CT[ext]})
    if s not in (200, 201):
        raise RuntimeError(f"signed-url HTTP {s}: {str(pol)[:200]}")
    b = uuid.uuid4().hex
    parts = []
    for k, v in pol["fields"].items():
        parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    parts.append(f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="{os.path.basename(path)}"\r\nContent-Type: {CT[ext]}\r\n\r\n'.encode())
    parts.append(open(path, "rb").read())
    parts.append(f"\r\n--{b}--\r\n".encode())
    req = urllib.request.Request(pol["url"], data=b"".join(parts), method="POST",
                                 headers={"Content-Type": f"multipart/form-data; boundary={b}", "User-Agent": "miwiz-exam-uploader/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            assert 200 <= r.status < 300
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"upload GCS HTTP {e.code}: {e.read().decode(errors='replace')[:200]}")
    return pol["get_url"]


def card_payload(c, base, up):
    qf = []
    if c.get("audio"):
        qf.append({"url": up(os.path.join(base, c["audio"]), "audio"), "type": "audio", "file_name": os.path.basename(c["audio"])})
    if c.get("image"):
        qf.append({"url": up(os.path.join(base, c["image"]), "image"), "type": "image", "file_name": os.path.basename(c["image"])})
    answers = []
    for i, a in enumerate(c["answers"]):
        af = []
        if a.get("image"):
            af.append({"url": up(os.path.join(base, a["image"]), "image"), "type": "image", "file_name": os.path.basename(a["image"])})
        answers.append({"answer_text": a.get("text") or "", "is_correct": bool(a["correct"]), "order_index": i, "answer_files": {"files": af}})
    return {"question": c["question"], "type": c["type"], "answers": answers,
            "question_files": {"files": qf}, "explanation": {"text": c.get("giai_thich", ""), "files": []}}


def main():
    base = sys.argv[1]
    cache, nup = {}, [0]

    def up(p, kind):
        if p not in cache:
            cache[p] = upload(p)
            nup[0] += 1
        return cache[p]

    made = {"cards": [], "decks": [], "lesson": None}
    try:
        t = time.time()
        s, r = call("POST", "/api/v2/lessons", {"name": "[THỬ API] Đo thời gian nạp đề", "audience": "only_me", "type": "lesson", "content": "<p>Thử đo, sẽ xóa.</p>"})
        assert s == 200, r
        made["lesson"] = r["data"]["lesson_id"]
        lap("tạo bài", t)

        t = time.time()
        pdfs = []
        for n in ("de-thi.pdf", "dap-an.pdf", "script-nghe.pdf"):
            p = os.path.join(base, n)
            if os.path.exists(p):
                pdfs.append({"file_name": n, "file_type": "pdf", "file_path": up(p, "pdf"), "size": os.path.getsize(p)})
        lap(f"upload {len(pdfs)} PDF", t)
        t = time.time()
        s, r = call("PATCH", f"/api/v2/lessons/{made['lesson']}", {"attachments": pdfs})
        assert s == 200, r
        lap("gắn tệp đính kèm", t)

        total_cards = 0
        for key in ("nghe", "doc"):
            f = os.path.join(base, f"bo-the-{key}.json")
            if not os.path.exists(f):
                continue
            d = json.load(open(f, encoding="utf-8"))
            t = time.time()
            s, r = call("POST", "/api/v2/decks", {"title": "[THỬ API] " + d["deckName"][:200], "lesson_id": made["lesson"], "is_public": False, "price": 0})
            assert s == 200, r
            deck = r["data"]["deck"]["id"]
            made["decks"].append(deck)
            lap(f"{key}: tạo deck", t)

            t = time.time()
            payloads = [card_payload(c, base, up) for c in d["cards"]]
            lap(f"{key}: upload media ({nup[0]} tệp tính tới giờ) + dựng {len(payloads)} payload", t)

            t = time.time()
            ids = []
            for p in payloads:
                s, r = call("POST", f"/api/v2/decks/{deck}/cards", p)
                if s != 200 or not r.get("success"):
                    raise RuntimeError(f"tạo thẻ lỗi HTTP {s}: {str(r)[:300]}")
                ids.append(r["data"]["flashcard"]["id"])
            made["cards"] += [(deck, i) for i in ids]
            total_cards += len(ids)
            lap(f"{key}: POST {len(ids)} thẻ", t)

            t = time.time()
            got = []
            page = 1
            while True:
                s, r = call("GET", f"/api/flashcard/{deck}/get-by-deck?page={page}&limit=100")
                assert s == 200, r
                got += r["data"]["flashcards"]
                if page >= r["meta"]["pagination"]["last_page"]:
                    break
                page += 1
            ok = len(got) == len(payloads) and len({g["id"] for g in got}) == len(payloads)
            bad = 0
            for g, p in zip(sorted(got, key=lambda x: x.get("order_index", x["id"])), payloads):
                ca = [bool(a["is_correct"]) for a in sorted(g["answers"], key=lambda a: a.get("order_index", 0))]
                if g["type"] != p["type"] or g["question"] != p["question"] or ca != [a["is_correct"] for a in p["answers"]]:
                    bad += 1
            lap(f"{key}: đọc lại + so {len(got)} thẻ (đủ số/ID duy nhất: {ok}, thẻ lệch: {bad})", t)
    finally:
        t = time.time()
        for deck, cid in made["cards"]:
            call("DELETE", f"/api/v2/decks/{deck}/cards/{cid}")
        for deck in made["decks"]:
            call("DELETE", f"/api/v2/decks/{deck}")
        if made["lesson"]:
            call("DELETE", f"/api/v2/lessons/{made['lesson']}")
        lap("dọn (xóa thẻ, deck, bài)", t)
        print(f"TỔNG {round(time.time() - T0, 1)} giây; {nup[0]} tệp đã upload; {len(made['cards'])} thẻ")


main()
