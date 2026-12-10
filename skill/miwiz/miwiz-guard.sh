#!/usr/bin/env bash
# Chống trùng khi số hóa lên Miwiz: trạng thái từng đề, khóa từng đề, dọn biến đăng nhập giả.
#
# DÙNG TRONG SCRIPT (source):
#   source "$(cd "$(dirname "$0")" && pwd)/miwiz-guard.sh"
#   mg_login_env            # bỏ MIWIZ_USER/MIWIZ_PASS nếu là "..." hoặc rỗng khi đã có DOTENV_CONFIG_PATH
#   mg_lock "$MA"           # một đề chỉ một tiến trình số hóa; tự nhả khi thoát
#   mg_get key / mg_set key value    # trạng thái của đề ($MA phải được đặt; mỗi khóa một tệp, an toàn khi chạy song song)
#
# DÙNG TỪ DÒNG LỆNH (kiểm tra và dọn):
#   bash skill/miwiz/miwiz-guard.sh show  <mã đề>        # xem trạng thái đã ghi
#   bash skill/miwiz/miwiz-guard.sh adopt-t2 <mã đề>     # nhận lại đề T2 đã số hóa XONG bằng script cũ dot2 (bộ thẻ, bài từ dot2-bai-hoc.tsv, liên kết)
#   bash skill/miwiz/miwiz-guard.sh adopt <mã đề>        # công nhận bài và bộ thẻ đã có từ lần chạy trước (SAU KHI đã kiểm trên Miwiz là đủ thẻ)
#   bash skill/miwiz/miwiz-guard.sh clear <mã đề> nghe|doc|viet|bai|bai-nv|bai-doc|lienket|the|all   # quên trạng thái để làm lại (xóa bộ/bài dở trên Miwiz TRƯỚC; bai = T1, bai-nv/bai-doc = T2)
#   bash skill/miwiz/miwiz-guard.sh unlock <mã đề>       # gỡ khóa treo (chỉ khi chắc chắn không còn tiến trình nào)
#
# Quy tắc (người dùng chốt 2026-12-07): bộ thẻ bị ngắt giữa chừng thì XÓA trên Miwiz rồi làm lại từ đầu,
# KHÔNG chạy tiếp vào bộ đó; bài và bộ thẻ đã xong thì bỏ qua, không tạo lần hai.
# Trạng thái nằm ở skill/miwiz/automation/outputs/state/<mã>.d/<khóa> (cùng thư mục project nên các phiên dùng chung).
# Không ghi mật khẩu hay token vào đây.

MG_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MG_DIR="${MG_DIR:-$MG_ROOT/automation/outputs/state}"

mg_login_env() {
  if [ -n "${DOTENV_CONFIG_PATH:-}" ]; then
    case "${MIWIZ_USER:-}" in ""|"..."|"…") unset MIWIZ_USER MIWIZ_PASS ;; esac
  fi
  case "${MIWIZ_PASS:-}" in "..."|"…") unset MIWIZ_USER MIWIZ_PASS ;; esac
}

# Trạng thái: mỗi khóa một tệp nhỏ trong $MG_DIR/<mã>.d/ (ghi nguyên tử bằng tmp+mv), để hai tiến trình
# của CÙNG một đề (bộ Nghe và bộ Đọc chạy song song) không ghi đè lên nhau.
mg_dir() { echo "$MG_DIR/${MA:?MA chưa đặt}.d"; }

mg_get() {   # in giá trị (rỗng nếu chưa có)
  local f; f="$(mg_dir)/$1"; [ -f "$f" ] && cat "$f" || true
}

mg_set() {   # mg_set key value
  local d tmp; d="$(mg_dir)"; mkdir -p "$d"; tmp="$d/.$1.tmp.$$"
  printf '%s\n' "$2" > "$tmp"; mv "$tmp" "$d/$1"
}

mg_unset() { rm -f "$(mg_dir)/$1"; }

mg_unset_prefix() { local d; d="$(mg_dir)"; [ -d "$d" ] && find "$d" -maxdepth 1 -type f -name "$1*" -delete || true; }

mg_lock() {   # mg_lock <mã đề>
  mkdir -p "$MG_DIR"; local d="$MG_DIR/$1.lock" pid host
  if mkdir "$d" 2>/dev/null; then
    echo "$$" > "$d/pid"; hostname > "$d/host"; date +%FT%T > "$d/time"
    MG_LOCK_DIR="$d"; trap mg_unlock_trap EXIT; return 0
  fi
  pid="$(cat "$d/pid" 2>/dev/null || true)"; host="$(cat "$d/host" 2>/dev/null || true)"
  if [ "$host" = "$(hostname)" ] && [ -n "$pid" ] && ! kill -0 "$pid" 2>/dev/null; then
    echo "Khóa cũ của $1 (tiến trình $pid không còn chạy), gỡ và tiếp tục." >&2
    rm -rf "$d"; mkdir "$d"; echo "$$" > "$d/pid"; hostname > "$d/host"; date +%FT%T > "$d/time"
    MG_LOCK_DIR="$d"; trap mg_unlock_trap EXIT; return 0
  fi
  echo "DỪNG: $1 đang được một tiến trình khác số hóa (pid=$pid máy=$host từ $(cat "$d/time" 2>/dev/null))." >&2
  echo "Nếu chắc chắn không còn tiến trình nào: bash $MG_ROOT/miwiz-guard.sh unlock $1" >&2
  return 9
}

mg_unlock_trap() { [ -n "${MG_LOCK_DIR:-}" ] && rm -rf "$MG_LOCK_DIR"; }

mg_cli() {
  local cmd="${1:-}" ma="${2:-}" what="${3:-}" key out
  [ -n "$ma" ] || { echo "dùng: miwiz-guard.sh show|adopt|clear|unlock <mã đề> [nghe|doc|bai|all]"; return 1; }
  MA="$ma"; out="${MG_OUT:-$MG_ROOT/automation/outputs}"
  case "$cmd" in
    show) if [ -d "$(mg_dir)" ] && [ -n "$(ls -A "$(mg_dir)" 2>/dev/null)" ]; then for f in "$(mg_dir)"/*; do echo "$(basename "$f")=$(cat "$f")"; done; else echo "(chưa có trạng thái cho $MA)"; fi
          ls "$out/$MA"-deck-*.url "$out/$MA-lesson.url" 2>/dev/null | while read -r f; do echo "$f: $(cat "$f")"; done ;;
    adopt) for key in nghe doc; do
             if [ -s "$out/$MA-deck-$key.url" ]; then mg_set "deck_${key}_url" "$(cat "$out/$MA-deck-$key.url")"; mg_set "deck_${key}_done" 1; echo "công nhận bộ $key"; fi
           done
           if [ -s "$out/$MA-lesson.url" ]; then mg_set lesson_url "$(cat "$out/$MA-lesson.url")"; mg_set lesson_done 1; echo "công nhận bài"; fi
           if [ -f "$out/$MA-deck-viet.start" ]; then mg_set deck_viet_done 1; echo "công nhận bộ Viết (T2)"; fi ;;
    adopt-t2)   # nhận lại một đề T2 đã được số hóa bằng script cũ (dot2-bo-the-len-miwiz.sh): bộ thẻ, bài (từ dot2-bai-hoc.tsv), liên kết
           for key in nghe doc; do
             if [ -s "$out/dot2-$MA-$key.url" ]; then mg_set "deck_${key}_url" "$(cat "$out/dot2-$MA-$key.url")"; mg_set "deck_${key}_done" 1; echo "công nhận bộ $key"; fi
           done
           if [ -s "$out/dot2-$MA-viet.log" ]; then mg_set deck_viet_done 1; echo "công nhận bộ viet"; fi
           tsv="${MG_TSV:-$MG_ROOT/dot2-bai-hoc.tsv}"
           for k in nv doc; do
             col=2; [ "$k" = doc ] && col=3
             u="$(awk -F'\t' -v m="$MA" -v c="$col" '$1==m{print $c}' "$tsv" 2>/dev/null || true)"
             if [ -n "$u" ]; then
               mg_set "lesson_${k}_url" "$u"; for x in created att_1 att_2 gan_nghe gan_viet gan_doc done; do mg_set "lesson_${k}_$x" 1; done; echo "công nhận bài $k"
             fi
           done
           mg_set lienket_done 1; echo "công nhận liên kết hai bài (nếu chưa liên kết: miwiz-guard.sh clear $MA lienket)"
           echo "Chỉ dùng cho đề đã số hóa XONG bằng script cũ; đề lỗi dở thì xóa trên Miwiz và làm lại." ;;
    clear) case "$what" in
             nghe|doc) mg_unset "deck_${what}_done"; mg_unset "deck_${what}_url"; rm -f "$out/$MA-deck-$what.url" ;;
             bai) mg_unset lesson_done; mg_unset lesson_url; rm -f "$out/$MA-lesson.url" ;;
             viet) mg_unset_prefix deck_viet_; rm -f "$out/$MA-deck-viet.start" ;;
             bai-nv) mg_unset_prefix lesson_nv_ ;;
             bai-doc) mg_unset_prefix lesson_doc_ ;;
             lienket) mg_unset_prefix lk_; mg_unset lienket_done ;;
             the) mg_unset_prefix verify_ ;;
             all) rm -rf "$(mg_dir)"; rm -f "$out/$MA-deck-viet.start"; rm -f "$out/$MA-deck-nghe.url" "$out/$MA-deck-doc.url" "$out/$MA-lesson.url" ;;
             *) echo "clear cần nghe|doc|viet|bai|bai-nv|bai-doc|lienket|the|all"; return 1 ;;
           esac; echo "đã quên trạng thái $what của $MA (nhớ xóa mục tương ứng trên Miwiz)" ;;
    unlock) rm -rf "$MG_DIR/$ma.lock" "$MG_DIR/$ma".*.lock; echo "đã gỡ khóa $ma" ;;
    *) echo "lệnh không rõ: $cmd (show|adopt|adopt-t2|clear|unlock)"; return 1 ;;
  esac
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then set -uo pipefail; mg_cli "$@"; fi
