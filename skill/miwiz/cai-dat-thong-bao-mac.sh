#!/bin/bash
# Cài một lần trên Mac: tự gửi Telegram cho mọi tin trong hộp thư (outbox) khi có tin mới.
# Gỡ: launchctl bootout gui/$(id -u)/net.miwiz.topik.telegram-flush && rm ~/Library/LaunchAgents/net.miwiz.topik.telegram-flush.plist
set -e
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
OUTBOX="$ROOT/skill/miwiz/automation/outputs/telegram/outbox"
PLIST="$HOME/Library/LaunchAgents/net.miwiz.topik.telegram-flush.plist"
LABEL="net.miwiz.topik.telegram-flush"
mkdir -p "$OUTBOX" "$HOME/Library/LaunchAgents"
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>$ROOT/skill/miwiz/telegram_notify.py</string>
    <string>flush</string>
  </array>
  <key>WatchPaths</key><array><string>$OUTBOX</string></array>
  <key>StartInterval</key><integer>300</integer>
  <key>RunAtLoad</key><true/>
  <key>StandardOutPath</key><string>/tmp/topik-telegram-flush.log</string>
  <key>StandardErrorPath</key><string>/tmp/topik-telegram-flush.log</string>
</dict>
</plist>
EOF
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
echo "Đã cài. Tin trong hộp thư sẽ tự gửi (kiểm lại mỗi 5 phút). Log: /tmp/topik-telegram-flush.log"
