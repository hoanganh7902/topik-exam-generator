#!/usr/bin/env bash
# Dựng môi trường chạy Playwright (Chromium không giao diện) trong sandbox Linux. Dùng:  source skill/miwiz/sandbox-env.sh
# Môi trường lệnh không giữ trạng thái giữa các lần gọi: gọi lại `source` ở đầu MỖI lệnh chạy (đã có thì bỏ qua, mất vài giây).
# Không chứa tài khoản: MIWIZ_USER, MIWIZ_PASS đặt bằng biến môi trường ngay trong lệnh chạy (không ghi vào file); BASE_URL_LOGIN=https://miwiz.net.
# Cần: ở thư mục skill/miwiz/automation đã `npm install`. Chạy test với `--config=playwright.headless.config.ts --project=chromium`.
export PLAYWRIGHT_BROWSERS_PATH=/tmp/pw
export LD_LIBRARY_PATH=/tmp/libs/usr/lib/aarch64-linux-gnu:/tmp/libs/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}
export BASE_URL_LOGIN="${BASE_URL_LOGIN:-https://miwiz.net}"
_AUTO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/automation"
if [ ! -d /tmp/pw/chromium-1255 ] && [ -z "$(ls /tmp/pw 2>/dev/null)" ]; then
  (cd "$_AUTO" && npx playwright install chromium >/dev/null 2>&1)
fi
if [ ! -d /tmp/libs/usr/lib ]; then
  mkdir -p /tmp/libs /tmp/d2
  ARCH="$(dpkg --print-architecture)"
  for u in \
    "a/atk1.0/libatk1.0-0_2.36.0-3build1_${ARCH}.deb" \
    "a/at-spi2-core/libatspi2.0-0_2.44.0-3_${ARCH}.deb" \
    "a/at-spi2-atk/libatk-bridge2.0-0_2.38.0-3_${ARCH}.deb" \
    "libx/libxdamage/libxdamage1_1.1.7-1_${ARCH}.deb"; do
    f="/tmp/d2/$(basename "$u")"
    base="http://ports.ubuntu.com/ubuntu-ports/pool/main"; [ "$ARCH" = "amd64" ] && base="http://archive.ubuntu.com/ubuntu/pool/main"
    # đường dẫn pool của libx11 (libxdamage) là libx/libxdamage; at-spi2-core nằm ở a/at-spi2-core
    curl -sSfL -o "$f" "$base/$u" && dpkg -x "$f" /tmp/libs || echo "Không tải được $u (thử apt-get download)" >&2
  done
fi
