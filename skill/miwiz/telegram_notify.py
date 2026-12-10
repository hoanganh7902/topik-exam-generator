#!/usr/bin/env python3
"""Pair a private Telegram chat; keep the bot token in macOS Keychain."""
import argparse
import getpass
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import sys
import time
import urllib.error
import urllib.request

CONFIG = Path(__file__).resolve().parent / "automation/outputs/telegram/config.json"
SERVICE = "net.miwiz.topik.telegram"


def api(token, method, **payload):
    request = urllib.request.Request(
        "https://api.telegram.org/bot" + token + "/" + method,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=40) as response:
            result = json.load(response)
    except urllib.error.HTTPError as exc:
        raise RuntimeError("Telegram từ chối yêu cầu (HTTP %s)." % exc.code) from None
    except (urllib.error.URLError, TimeoutError, ValueError, OSError):
        # Never expose an exception containing the URL: it contains the token.
        raise RuntimeError("Không kết nối được Telegram; kiểm tra mạng/token và thử lại.") from None
    if not result.get("ok"):
        raise RuntimeError("Telegram chưa chấp nhận yêu cầu.")
    return result["result"]


def read_token(account):
    result = subprocess.run(
        ["/usr/bin/security", "find-generic-password", "-a", account, "-s", SERVICE, "-w"],
        capture_output=True, text=True,
    )
    if result.returncode or not result.stdout.strip():
        raise RuntimeError("Chưa đọc được token trong Keychain. Chạy setup trên máy Mac trước.")
    return result.stdout.strip()


def store_token(account, token):
    # security's interactive mode receives the token via stdin, never argv/history.
    # Both values are restricted to characters safe inside double quotes.
    if not re.fullmatch(r"[A-Za-z0-9_]+", account) or not re.fullmatch(r"\d+:[A-Za-z0-9_-]+", token):
        raise RuntimeError("Định dạng bot/token không hợp lệ.")
    command = 'add-generic-password -U -a "%s" -s "%s" -w "%s"\n' % (account, SERVICE, token)
    subprocess.run(["/usr/bin/security", "-i"], input=command, capture_output=True, text=True)
    if read_token(account) != token:
        raise RuntimeError("Chưa lưu được token vào Keychain.")


def paired_chat(updates, phrase):
    for update in updates:
        message = update.get("message", {})
        chat = message.get("chat", {})
        if chat.get("type") == "private" and message.get("text", "").strip() == phrase:
            if isinstance(chat.get("id"), int) and chat["id"] > 0:
                return chat["id"]
    return None


def config():
    if not CONFIG.exists():
        raise RuntimeError("Chưa kết nối Telegram. Chạy lệnh setup trước.")
    value = json.loads(CONFIG.read_text())
    if not isinstance(value.get("chat_id"), int) or value["chat_id"] <= 0:
        raise RuntimeError("Cấu hình phòng chat không hợp lệ; chạy setup lại.")
    return value


def setup(username):
    if sys.platform != "darwin" or not sys.stdin.isatty():
        raise RuntimeError("Mở Terminal trên máy Mac và chạy setup để nhập token kín.")
    username = username.lstrip("@")
    token = getpass.getpass("Dán token BotFather rồi Enter (ký tự sẽ không hiện): ").strip()
    if not re.fullmatch(r"\d+:[A-Za-z0-9_-]+", token):
        raise RuntimeError("Token không đúng định dạng.")
    me = api(token, "getMe")
    if me.get("username", "").lower() != username.lower():
        raise RuntimeError("Token thuộc bot khác với username đã chọn.")
    if api(token, "getWebhookInfo").get("url"):
        raise RuntimeError("Bot đang có webhook; dùng bot riêng cho thông báo TOPIK.")
    phrase = "MIWIZ-" + secrets.token_hex(4).upper()
    print("Mở https://t.me/%s, bấm Start và gửi đúng mã sau:" % username, flush=True)
    print(phrase, flush=True)
    deadline = time.monotonic() + 300
    offset = 0
    chat_id = None
    while time.monotonic() < deadline:
        updates = api(token, "getUpdates", offset=offset, timeout=20, allowed_updates=["message"])
        chat_id = paired_chat(updates, phrase)
        if chat_id:
            break
        if updates:
            offset = max(u["update_id"] for u in updates) + 1
    if not chat_id:
        raise RuntimeError("Chưa nhận được mã trong 5 phút. Chạy setup lại để lấy mã mới.")
    store_token(me["username"], token)
    CONFIG.parent.mkdir(parents=True, exist_ok=True)
    temporary = CONFIG.with_suffix(".tmp")
    fd = os.open(str(temporary), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as stream:
        json.dump({"bot_username": me["username"], "chat_id": chat_id}, stream)
    temporary.replace(CONFIG)
    api(token, "sendMessage", chat_id=chat_id,
        text="✅ Miwiz đã kết nối Telegram. Đây là tin nhắn thử xác nhận đúng phòng chat nhận thông báo TOPIK.")
    print("Đã lưu token trong Keychain và gửi tin nhắn thử. Không có token trong file cấu hình.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    start = sub.add_parser("setup")
    start.add_argument("--bot", default="miwiz_topik_notify_bot")
    sub.add_parser("status")
    send = sub.add_parser("send")
    send.add_argument("--level", choices=["1", "2"], required=True)
    send.add_argument("--event", choices=["start", "progress", "complete", "failed"], required=True)
    args = parser.parse_args()
    if args.command == "setup":
        setup(args.bot)
    elif args.command == "status":
        value = config()
        read_token(value["bot_username"])
        print("Đã có cấu hình và token Keychain cho @" + value["bot_username"] + "; chưa kiểm tra mạng.")
    else:
        value = config()
        body = sys.stdin.read().strip()
        if not body:
            raise RuntimeError("Thiếu nội dung thông báo từ stdin.")
        labels = {"start": "BẮT ĐẦU", "progress": "TIẾN ĐỘ", "complete": "HOÀN TẤT", "failed": "CẦN XỬ LÝ"}
        text = "TOPIK %s — %s\n%s" % (args.level, labels[args.event], body)
        if len(text.encode("utf-16-le")) // 2 > 4096:
            raise RuntimeError("Thông báo vượt giới hạn Telegram; rút ngắn nội dung.")
        result = api(read_token(value["bot_username"]), "sendMessage", chat_id=value["chat_id"], text=text)
        print("Đã gửi thông báo Telegram, message_id=%s" % result["message_id"])


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, OSError, ValueError) as exc:
        print("Lỗi: " + str(exc), file=sys.stderr)
        sys.exit(1)
    except (KeyboardInterrupt, EOFError):
        print("Đã dừng; không hiển thị token.", file=sys.stderr)
        sys.exit(1)
