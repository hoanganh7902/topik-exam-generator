"""Client nhỏ cho API Miwiz (chỉ thư viện chuẩn). Dùng chung cho day-de-len-miwiz.py.

Bài học đã đo/thử 2026-12-09:
- Phải gửi User-Agent, thiếu thì đăng nhập bị 403.
- GET/DELETE không có body thì KHÔNG đặt Content-Type, đặt vào thì máy chủ trả 400 SYS_001.
- Đăng nhập giới hạn 10 lần/10 phút: chỉ đăng nhập một lần mỗi tiến trình, lỗi thì dừng, không thử lại.
- Khóa/mật khẩu chỉ đọc từ biến môi trường hoặc tệp tại DOTENV_CONFIG_PATH (hai khóa MIWIZ_USER, MIWIZ_PASS), không in.
"""
import json
import os
import sys
import threading
import time
import urllib.error
import urllib.request
import uuid

BASES = {"prod": "https://miwizapp.com", "dev": "https://dev.miwizapp.com"}
UA = "miwiz-exam-uploader/1.0"
CT = {"mp3": "audio/mpeg", "png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg", "webp": "image/webp", "pdf": "application/pdf"}


def lesson_thumbnail_src(value):
    """Match the web thumbnail2 contract: string, array, or file object."""
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, list):
        return next((src for item in value if (src := lesson_thumbnail_src(item))), '')
    if isinstance(value, dict):
        return next((src for key in ('file_path', 'url', 'path', 'src')
                     if (src := lesson_thumbnail_src(value.get(key)))), '')
    return ''


class ApiError(RuntimeError):
    pass


class Client:
    def __init__(self, env="prod"):
        self.base = BASES[env]
        self.token = None
        self._up_cache = {}
        self._upload_targets = set()
        self._lock = threading.Lock()

    # ---- đăng nhập
    @staticmethod
    def _creds():
        out = {k: os.environ.get(k, "") for k in ("MIWIZ_USER", "MIWIZ_PASS")}
        p = os.environ.get("DOTENV_CONFIG_PATH", "")
        if p and os.path.isfile(p) and not (out["MIWIZ_USER"] and out["MIWIZ_PASS"]):
            for line in open(p, encoding="utf-8"):
                k, _, v = line.strip().partition("=")
                if k in out and not out[k]:
                    out[k] = v.strip().strip('"').strip("'")
        return out

    def login(self):
        t = os.environ.get("MIWIZ_ACCESS_TOKEN", "").strip()
        if t:
            self.token = t
            return
        c = self._creds()
        if not (c["MIWIZ_USER"] and c["MIWIZ_PASS"]):
            raise ApiError("Thiếu MIWIZ_ACCESS_TOKEN hoặc MIWIZ_USER/MIWIZ_PASS (qua DOTENV_CONFIG_PATH)")
        req = urllib.request.Request(
            self.base + "/api/v2/auth/login",
            data=json.dumps({"identifier": c["MIWIZ_USER"], "password": c["MIWIZ_PASS"]}).encode(),
            method="POST",
            headers={"Content-Type": "application/json", "Accept": "application/json", "User-Agent": UA},
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                self.token = json.loads(r.read().decode())["data"]["access_token"]
        except urllib.error.HTTPError as e:
            raise ApiError(f"Đăng nhập thất bại HTTP {e.code}: {e.read().decode(errors='replace')[:200]} (không thử lại)")

    # ---- gọi API
    def call(self, method, path, body=None, retries=0):
        data = json.dumps(body).encode() if body is not None else None
        headers = {"Authorization": "Bearer " + self.token, "Accept": "application/json", "User-Agent": UA}
        if data is not None:
            headers["Content-Type"] = "application/json"
        n429 = 0
        attempt = -1
        while True:
            attempt += 1
            req = urllib.request.Request(self.base + path, data=data, method=method, headers=headers)
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    return r.status, json.loads(r.read().decode() or "{}")
            except urllib.error.HTTPError as e:
                txt = e.read().decode(errors="replace")[:600]
                try:
                    js = json.loads(txt)
                except Exception:
                    js = {"raw": txt}
                if e.code == 429 and n429 < 5:
                    # RATE_001: máy chủ từ chối trước khi xử lý nên gửi lại là an toàn (kể cả POST); chờ rồi thử lại tối đa 5 lần
                    n429 += 1
                    print(f"  (429 giới hạn tần suất, chờ 30 giây, lần {n429}/5)", flush=True)
                    time.sleep(30)
                    continue
                return e.code, js
            except (urllib.error.URLError, TimeoutError) as e:
                if attempt < retries:
                    time.sleep(3)
                    continue
                raise ApiError(f"{method} {path}: lỗi mạng {e}")

    def ok(self, method, path, body=None, what="", retries=0):
        s, r = self.call(method, path, body, retries)
        if s not in (200, 201) or (isinstance(r, dict) and r.get("success") is False):
            raise ApiError(f"{what or method + ' ' + path}: HTTP {s} {json.dumps(r, ensure_ascii=False)[:400]}")
        return r

    # ---- upload (v1 signed-url rồi POST multipart tới GCS, không gửi Bearer sang GCS)
    def upload(self, path):
        key = (os.path.abspath(path), os.path.getsize(path))
        with self._lock:
            if key in self._up_cache:
                return self._up_cache[key]
        ext = path.rsplit(".", 1)[-1].lower()
        for attempt in range(8):
            pol = self.ok("POST", "/api/upload/signed-url", {"file_extension": ext, "content_type": CT[ext]}, f"signed-url {os.path.basename(path)}", retries=2)
            with self._lock:
                if pol["get_url"] not in self._upload_targets:
                    self._upload_targets.add(pol["get_url"])
                    break
            time.sleep(0.1)
        else:
            raise ApiError("Dịch vụ cấp trùng URL upload; dừng để tránh ghi đè tệp")
        b = uuid.uuid4().hex
        parts = [f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k, v in pol["fields"].items()]
        parts.append(f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="{os.path.basename(path)}"\r\nContent-Type: {CT[ext]}\r\n\r\n'.encode())
        parts.append(open(path, "rb").read())
        parts.append(f"\r\n--{b}--\r\n".encode())
        req = urllib.request.Request(pol["url"], data=b"".join(parts), method="POST",
                                     headers={"Content-Type": f"multipart/form-data; boundary={b}", "User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                if not 200 <= r.status < 300:
                    raise ApiError(f"upload GCS HTTP {r.status}")
        except urllib.error.HTTPError as e:
            raise ApiError(f"upload GCS {os.path.basename(path)} HTTP {e.code}: {e.read().decode(errors='replace')[:200]}")
        except (urllib.error.URLError, TimeoutError, OSError):
            raise ApiError(f"upload GCS {os.path.basename(path)}: lỗi mạng hoặc hết thời gian chờ") from None
        with self._lock:
            self._up_cache[key] = pol["get_url"]
        return pol["get_url"]

    @staticmethod
    def head_size(url):
        """Dung lượng tệp trên kho lưu trữ (None nếu không đọc được)."""
        try:
            req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                n = r.headers.get("Content-Length")
                return int(n) if n else None
        except Exception:
            return None

    # ---- liệt kê
    def my_decks(self):
        out, p = [], 1
        while True:
            r = self.ok("GET", f"/api/deck/my?page={p}&limit=100", what="deck/my", retries=2)
            out += r["data"]["decks"]
            if p >= r["meta"]["pagination"]["total_pages"]:
                return out
            p += 1

    def deck_cards(self, deck_id):
        out, p = [], 1
        while True:
            r = self.ok("GET", f"/api/flashcard/{deck_id}/get-by-deck?page={p}&limit=100", what=f"thẻ của deck {deck_id}", retries=2)
            out += r["data"]["flashcards"]
            if p >= r["meta"]["pagination"]["last_page"]:
                return out
            p += 1

    def lesson(self, lesson_id):
        s, r = self.call("GET", f"/api/lession/{lesson_id}", retries=2)
        return r if s == 200 else None

    def topics(self, field_id=32893):
        """Chủ đề của lĩnh vực Tiếng Hàn: {tên đã strip: id}."""
        r = self.ok("GET", f"/api/topic?field_id={field_id}&page=1&limit=100", what="danh sách chủ đề", retries=2)
        return {t["name"].strip(): t["id"] for t in r["topics"]}
