#!/usr/bin/env python3
"""Thử API Miwiz (Dev): 1 bài học + 1 deck gắn bài + 1 thẻ Trắc nghiệm, đọc lại, in kết quả.

Chỉ chạy trên host Dev. Token lấy từ biến môi trường MIWIZ_ACCESS_TOKEN (không ghi file, không in).
Tên bắt đầu bằng "[THỬ" theo quy tắc dọn bản thử. Đặt CLEANUP=1 để xóa thẻ, deck, bài vừa tạo.
"""
import json
import os
import sys
import urllib.error
import urllib.request

BASE = os.environ.get("MIWIZ_API_BASE", "https://dev.miwizapp.com").rstrip("/")
if BASE not in ("https://dev.miwizapp.com", "https://miwizapp.com"):
    sys.exit("Host không được phép: " + BASE)


def _doc_env():
    """Chỉ lấy MIWIZ_USER/MIWIZ_PASS từ biến môi trường hoặc tệp tại DOTENV_CONFIG_PATH; không in."""
    out = {k: os.environ.get(k, "") for k in ("MIWIZ_USER", "MIWIZ_PASS")}
    p = os.environ.get("DOTENV_CONFIG_PATH", "")
    if p and os.path.isfile(p) and not (out["MIWIZ_USER"] and out["MIWIZ_PASS"]):
        for line in open(p, encoding="utf-8"):
            k, _, v = line.strip().partition("=")
            if k in out and not out[k]:
                out[k] = v.strip().strip('"').strip("'")
    return out


def _login():
    t = os.environ.get("MIWIZ_ACCESS_TOKEN", "").strip()
    if t:
        return t
    c = _doc_env()
    if not (c["MIWIZ_USER"] and c["MIWIZ_PASS"]):
        sys.exit("Thiếu MIWIZ_ACCESS_TOKEN hoặc MIWIZ_USER/MIWIZ_PASS (qua DOTENV_CONFIG_PATH)")
    req = urllib.request.Request(
        BASE + "/api/v2/auth/login",
        data=json.dumps({"identifier": c["MIWIZ_USER"], "password": c["MIWIZ_PASS"]}).encode(),
        method="POST",
        headers={"Content-Type": "application/json", "Accept": "application/json", "User-Agent": "miwiz-exam-uploader/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode())["data"]["access_token"]
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")[:300]
        sys.exit(f"Đăng nhập thất bại HTTP {e.code}: {body} (không thử lại để tránh khóa tài khoản)")


TOKEN = _login()


def call(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    headers = {
        "Authorization": "Bearer " + TOKEN,
        "Accept": "application/json",
        "User-Agent": "miwiz-exam-uploader/1.0",  # thiếu User-Agent thì máy chủ trả 403
    }
    if data is not None:  # DELETE/GET rỗng mà có Content-Type JSON thì máy chủ trả 400 SYS_001
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(BASE + path, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        txt = e.read().decode(errors="replace")[:600]
        try:
            return e.code, json.loads(txt)
        except Exception:
            return e.code, {"raw": txt}


def need(status, res, what):
    ok = status in (200, 201) and (not isinstance(res, dict) or res.get("success", True) is not False)
    print(f"[{'OK' if ok else 'LỖI'}] {what}: HTTP {status}")
    if not ok:
        print(json.dumps(res, ensure_ascii=False)[:600])
        sys.exit(1)
    return res


s, r = call("GET", "/api/v2/users/me")
need(s, r, "users/me (token hợp lệ)")

s, r = call("POST", "/api/v2/lessons", {
    "name": "[THỬ API] Bài học thử 1",
    "audience": "only_me",
    "type": "lesson",
    "content": "<p>Bài thử API, sẽ xóa.</p>",
})
r = need(s, r, "tạo lesson")
lesson_id = r["data"]["lesson_id"]
print("  lesson_id =", lesson_id, "| audience_downgraded =", r["data"].get("audience_downgraded"))

s, r = call("POST", "/api/v2/decks", {
    "title": "[THỬ API] Bộ thẻ thử 1",
    "lesson_id": lesson_id,
    "is_public": False,
    "price": 0,
})
r = need(s, r, "tạo deck gắn bài")
deck_id = r["data"]["deck"]["id"]
print("  deck_id =", deck_id)

card = {
    "question": "[THỬ] 한국의 수도는 어디입니까?",
    "type": 2,
    "answers": [
        {"answer_text": "서울", "is_correct": True, "order_index": 0, "answer_files": {"files": []}},
        {"answer_text": "부산", "is_correct": False, "order_index": 1, "answer_files": {"files": []}},
        {"answer_text": "대구", "is_correct": False, "order_index": 2, "answer_files": {"files": []}},
        {"answer_text": "광주", "is_correct": False, "order_index": 3, "answer_files": {"files": []}},
    ],
    "question_files": {"files": []},
    "explanation": {"text": "Thẻ thử.", "files": []},
}
s, r = call("POST", f"/api/v2/decks/{deck_id}/cards", card)
r = need(s, r, "tạo thẻ")
card_id = r["data"]["flashcard"]["id"]
print("  card_id =", card_id)

s, r = call("GET", f"/api/flashcard/{deck_id}/get-by-deck?page=1&limit=100")
r = need(s, r, "đọc thẻ của deck")
cards = r["data"]["flashcards"]
print("  số thẻ đọc lại =", len(cards), "| tổng meta =", r.get("meta", {}).get("pagination", {}).get("total"))
c = cards[0]
print("  type =", c.get("type"), "| đáp án =", [(a.get("answer_text"), a.get("is_correct")) for a in c.get("answers", [])])

s, r = call("GET", f"/api/v2/lessons/{lesson_id}/decks")
r = need(s, r, "deck của lesson")
print("  deck gắn với bài =", [d.get("id") for d in r["data"]["decks"]])

if os.environ.get("CLEANUP") == "1":
    need(*call("DELETE", f"/api/v2/decks/{deck_id}/cards/{card_id}"), "xóa thẻ")
    need(*call("DELETE", f"/api/v2/decks/{deck_id}"), "xóa deck")
    need(*call("DELETE", f"/api/v2/lessons/{lesson_id}"), "xóa lesson")
else:
    print(f"Chưa dọn. Xem trên web rồi xóa tay, hoặc chạy lại với CLEANUP=1 (tạo bộ mới và xóa ngay). IDs: lesson {lesson_id}, deck {deck_id}, thẻ {card_id}")
print("XONG")
