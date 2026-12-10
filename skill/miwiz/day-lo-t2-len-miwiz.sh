#!/usr/bin/env bash
# Số hóa NHIỀU đề TOPIK II lên Miwiz trên MÁY NGƯỜI DÙNG (không dùng sandbox), có chống trùng (miwiz-guard.sh). Thay day-t2-len-miwiz.sh và dot2-bo-the-len-miwiz.sh.
#   bash skill/miwiz/day-lo-t2-len-miwiz.sh PBT-T2-0017 PBT-T2-0018 ...
# Mỗi đề lần lượt: ba bộ thẻ (Nghe, Đọc, Viết) CÙNG LÚC -> hai bài (Nghe + Viết, Đọc) CÙNG LÚC -> liên kết hai bài -> kiểm TỪNG thẻ Nghe và Đọc CÙNG LÚC -> kiểm U1.
# Bài đã có ở skill/miwiz/dot2-bai-hoc.tsv (PBT-T2-0017..0021) được NHẬN LẠI, không tạo bài mới; chỉ tạo bộ thẻ và gắn vào.
# Chạy lại an toàn: mục đã xong thì bỏ qua; mục dở thì DỪNG và nói cách xử lý (xóa trên Miwiz rồi miwiz-guard.sh clear). KHÔNG chạy tiếp vào bộ thẻ dở.
# Biến: PAR (số đề cùng lúc, mặc định 1: mỗi đề đã dùng tới 3 trình duyệt), SONG_SONG_BO_THE=0 (làm lần lượt trong từng đề), DOTENV_CONFIG_PATH (mặc định automation/.env).
# Giờ từng phase: skill/miwiz/automation/outputs/<mã>-thoi-gian.log ; log: outputs/<mã>-run.log. KHÔNG ghi mật khẩu vào file.
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
AUTO="$ROOT/skill/miwiz/automation"
export DOTENV_CONFIG_PATH="${DOTENV_CONFIG_PATH:-$AUTO/.env}"
source "$ROOT/skill/miwiz/miwiz-guard.sh"; mg_login_env
PAR="${PAR:-1}"
[ "$#" -ge 1 ] || { echo "cần ít nhất một mã đề"; exit 1; }
[ -f "$DOTENV_CONFIG_PATH" ] || { echo "thiếu $DOTENV_CONFIG_PATH (tài khoản Miwiz)"; exit 1; }
cd "$AUTO"
[ -d node_modules/@playwright ] || npm install
npx playwright install chromium >/dev/null 2>&1 || true
mkdir -p outputs
run_one() {
  MA="$1"; LOG="$AUTO/outputs/$MA-run.log"; TG="$AUTO/outputs/$MA-thoi-gian.log"; : > "$LOG"; : > "$TG"
  S="$ROOT/skill/miwiz/day-t2-phase.sh"; t0=$(date +%s)
  tg() { echo "$(date +%H:%M:%S) $MA $1 $2" >> "$TG"; }
  mot() { local nhan="$1" ph="$2" key="${3:-}" s0; s0=$(date +%s); tg "$nhan" bat-dau
    PHASE="$ph" KEY="$key" bash "$S" "$MA" > "$LOG.$nhan" 2>&1; local rc=$?
    echo "$rc" > "$LOG.$nhan.rc"; tg "$nhan" "xong rc=$rc $(( $(date +%s) - s0 ))s"; }
  gop() { for nhan in "$@"; do { echo "[$(date +%H:%M:%S)] $MA phase=$nhan"; cat "$LOG.$nhan"; } >> "$LOG"
      if [ "$(cat "$LOG.$nhan.rc" 2>/dev/null || echo 1)" != 0 ]; then echo "[$MA] LỖI/DỪNG ở phase $nhan (xem $LOG)"; return 1; fi; done; }
  if [ "${SONG_SONG_BO_THE:-1}" = 1 ]; then
    mot bo-nghe bo nghe & mot bo-doc bo doc & mot bo-viet bo viet & wait; gop bo-nghe bo-doc bo-viet || return 1
    mot bai-nv bai nv & mot bai-doc bai doc & wait; gop bai-nv bai-doc || return 1
    mot lien-ket lien-ket; gop lien-ket || return 1
    mot the-nghe the nghe & mot the-doc the doc & wait; gop the-nghe the-doc || return 1
  else
    for x in "bo-nghe bo nghe" "bo-doc bo doc" "bo-viet bo viet" "bai-nv bai nv" "bai-doc bai doc" "lien-ket lien-ket" "the-nghe the nghe" "the-doc the doc"; do
      set -- $x; mot "$@"; gop "$1" || return 1
    done
  fi
  tg kiem bat-dau; s0=$(date +%s)
  if ! PHASE=kiem bash "$S" "$MA" >> "$LOG" 2>&1; then tg kiem "LOI $(( $(date +%s) - s0 ))s"; echo "[$MA] LỖI ở phase kiem (xem $LOG)"; return 1; fi
  tg kiem "xong $(( $(date +%s) - s0 ))s"; tg tong "$(( $(date +%s) - t0 ))s"
  echo "[$MA] XONG sau $(( ($(date +%s) - t0) / 60 )) phút (giờ từng phase: $TG)"
}
export -f run_one; export ROOT AUTO
printf '%s\n' "$@" | xargs -P "$PAR" -I{} bash -c 'run_one {}'
rc=$?
if [ "$rc" -ne 0 ]; then
  echo "== LỖI/DỪNG: có đề chưa hoàn tất; xem log từng đề." >&2
  if [ "${TOPIK_SCHEDULED_RUN:-0}" = 1 ] && [ -f "$ROOT/skill/miwiz/telegram_notify.py" ]; then
    printf 'Đăng Miwiz bị dừng; có đề chưa hoàn tất: %s. Xem log từng đề trong Codex; chưa xác nhận hoàn tất lượt.\n' "$*" |
      python3 "$ROOT/skill/miwiz/telegram_notify.py" send --level 2 --event failed || echo "Không gửi được Telegram; cần kiểm tra kênh thông báo." >&2
  fi
  exit "$rc"
fi
echo "== Hết. Kết quả U1: $ROOT/exams/pbt/<mã>/vong2/u1-*.json ; gộp vòng 2: python3 skill/scripts/b9_check_media.py <mã>"
