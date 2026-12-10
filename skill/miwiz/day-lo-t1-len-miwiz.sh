#!/usr/bin/env bash
# Số hóa NHIỀU đề TOPIK I lên Miwiz trên MÁY NGƯỜI DÙNG (không dùng sandbox), song song N đề.
#   bash skill/miwiz/day-lo-t1-len-miwiz.sh PBT-T1-0017 PBT-T1-0018 ...
# Mỗi đề: nghe VÀ doc chạy cùng lúc (SONG_SONG_BO_THE=0 để lần lượt), rồi bai, rồi kiểm TỪNG thẻ của hai bộ (the-nghe, the-doc), rồi kiem U1 (xem day-t1-len-miwiz.sh); giờ từng phase ghi ở outputs/<mã>-thoi-gian.log; log ở
#   skill/miwiz/automation/outputs/<mã>-run.log ; kết quả kiểm bài ở outputs/<mã>-u1.json.
# Biến: PAR (số đề chạy cùng lúc, mặc định 3), DOTENV_CONFIG_PATH (mặc định automation/.env).
# KHÔNG ghi mật khẩu vào file; tài khoản nằm trong .env (đã .gitignore).
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
AUTO="$ROOT/skill/miwiz/automation"
export DOTENV_CONFIG_PATH="${DOTENV_CONFIG_PATH:-$AUTO/.env}"
source "$ROOT/skill/miwiz/miwiz-guard.sh"; mg_login_env   # bỏ MIWIZ_USER/PASS giả ("..."); đề đã xong/đang chạy sẽ tự bỏ qua hoặc dừng, không tạo trùng
PAR="${PAR:-3}"
[ "$#" -ge 1 ] || { echo "cần ít nhất một mã đề"; exit 1; }
[ -f "$DOTENV_CONFIG_PATH" ] || { echo "thiếu $DOTENV_CONFIG_PATH (tài khoản Miwiz)"; exit 1; }
cd "$AUTO"
[ -d node_modules/@playwright ] || npm install
npx playwright install chromium >/dev/null 2>&1 || true
mkdir -p outputs
run_one() {
  MA="$1"; LOG="$AUTO/outputs/$MA-run.log"; TG="$AUTO/outputs/$MA-thoi-gian.log"; : > "$LOG"; : > "$TG"
  S="$ROOT/skill/miwiz/day-t1-len-miwiz.sh"; t0=$(date +%s)
  tg() { echo "$(date +%H:%M:%S) $MA $1 $2" >> "$TG"; }
  # chạy một phase (tên nhãn, PHASE, KEY) rồi ghi giờ; log riêng theo nhãn
  mot() { local nhan="$1" ph="$2" key="${3:-}" s0; s0=$(date +%s); tg "$nhan" bat-dau
    PHASE="$ph" KEY="$key" bash "$S" "$MA" > "$LOG.$nhan" 2>&1; local rc=$?
    echo "$rc" > "$LOG.$nhan.rc"; tg "$nhan" "xong rc=$rc $(( $(date +%s) - s0 ))s"; }
  gop() { for nhan in "$@"; do { echo "[$(date +%H:%M:%S)] $MA phase=$nhan"; cat "$LOG.$nhan"; } >> "$LOG"
      if [ "$(cat "$LOG.$nhan.rc" 2>/dev/null || echo 1)" != 0 ]; then echo "[$MA] LỖI ở phase $nhan (xem $LOG)"; return 1; fi; done; }
  # Bộ Nghe và bộ Đọc không phụ thuộc nhau: tạo CÙNG LÚC, và kiểm từng thẻ CÙNG LÚC (SONG_SONG_BO_THE=0 để lần lượt)
  if [ "${SONG_SONG_BO_THE:-1}" = 1 ]; then
    mot nghe nghe & mot doc doc & wait; gop nghe doc || return 1
    mot bai bai; gop bai || return 1
    mot the-nghe the nghe & mot the-doc the doc & wait; gop the-nghe the-doc || return 1
  else
    mot nghe nghe; gop nghe || return 1; mot doc doc; gop doc || return 1; mot bai bai; gop bai || return 1
    mot the-nghe the nghe; gop the-nghe || return 1; mot the-doc the doc; gop the-doc || return 1
  fi
  tg kiem bat-dau; s0=$(date +%s)
  if ! PHASE=kiem bash "$S" "$MA" >> "$LOG" 2>&1; then tg kiem "LOI $(( $(date +%s) - s0 ))s"; echo "[$MA] LỖI ở phase kiem (xem $LOG)"; return 1; fi
  tg kiem "xong $(( $(date +%s) - s0 ))s"; tg tong "$(( $(date +%s) - t0 ))s"
  echo "[$MA] XONG sau $(( ($(date +%s) - t0) / 60 )) phút. $(cat "$AUTO/outputs/$MA-lesson.url" 2>/dev/null)  (giờ từng phase: $TG)"
}
export -f run_one; export ROOT AUTO
printf '%s\n' "$@" | xargs -P "$PAR" -I{} bash -c 'run_one {}'
rc=$?
if [ "$rc" -ne 0 ]; then
  echo "== LỖI/DỪNG: có đề chưa hoàn tất; xem log từng đề." >&2
  if [ "${TOPIK_SCHEDULED_RUN:-0}" = 1 ] && [ -f "$ROOT/skill/miwiz/telegram_notify.py" ]; then
    printf 'Đăng Miwiz bị dừng; có đề chưa hoàn tất: %s. Xem log từng đề trong Codex; chưa xác nhận hoàn tất lượt.\n' "$*" |
      python3 "$ROOT/skill/miwiz/telegram_notify.py" send --level 1 --event failed || echo "Không gửi được Telegram; cần kiểm tra kênh thông báo." >&2
  fi
  exit "$rc"
fi
echo "== Hết. Kiểm: grep -l '\"ok\": *false' $AUTO/outputs/*-u1.json  (hoặc đọc từng *-run.log)"
