#!/usr/bin/env bash
# CHỈ ĐỌC: kiểm hiện trạng đề trên Miwiz, KHÔNG tạo, KHÔNG sửa, KHÔNG xóa gì. Chạy trên máy người dùng:
#   cd ~/MIWIZ/topik-exam-generator
#   export DOTENV_CONFIG_PATH="$PWD/skill/miwiz/automation/.env"
#   bash skill/miwiz/kiem-hien-trang.sh                      # mọi mã đề có thư mục trong ouput/Topik1 và ouput/Topik2
#   bash skill/miwiz/kiem-hien-trang.sh PBT-T1-0017 PBT-T2-0018   # chỉ các mã này
# Làm hai việc:
#  1. THẺ TRÙNG/THIẾU: đếm số thẻ của từng bộ (Nghe, Đọc, Viết) trên Miwiz rồi so với số thẻ trong ouput/<loại>/<mã>/bo-the-*.json.
#     URL bộ thẻ lấy từ các tệp .url do script số hóa để lại (automation/outputs/) và trạng thái miwiz-guard (outputs/state/); bộ chưa biết URL thì ghi "chưa biết URL".
#     Bộ có NHIỀU thẻ hơn kỳ vọng = thẻ trùng. (Đếm bộ Viết chỉ để tham khảo.)
#  2. BÀI TRÙNG/THIẾU: liệt kê bài PBT-... ở các trang chủ đề, T1 phải đúng 1 bài/mã, T2 đúng 2 bài/mã.
# DEM_THE=1: thêm bước đếm thẻ từng bộ theo URL đã lưu trên máy (mặc định bỏ qua; bước 3 đã kiểm bộ thẻ gắn trong từng bài). LIST_URLS: link các trang chủ đề, ngăn bằng dấu phẩy, KHÔNG có dấu < > hay khoảng trắng.
# Kết quả in ra màn hình và ghi ở skill/miwiz/automation/outputs/kiem-hien-trang.txt. Biến: PAR (mặc định 3 bộ thẻ cùng lúc), LIST_URLS (các trang chủ đề, nếu muốn tự chỉ định).
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
AUTO="$ROOT/skill/miwiz/automation"
export DOTENV_CONFIG_PATH="${DOTENV_CONFIG_PATH:-$AUTO/.env}"
source "$ROOT/skill/miwiz/miwiz-guard.sh"; mg_login_env
PAR="${PAR:-3}"
[ -f "$DOTENV_CONFIG_PATH" ] || { echo "thiếu $DOTENV_CONFIG_PATH (tài khoản Miwiz)"; exit 1; }
cd "$AUTO"
[ -d node_modules/@playwright ] || npm install
export BASE_URL_LOGIN="${BASE_URL_LOGIN:-https://miwiz.net}"
PW="npx playwright test --project=chromium"
H="outputs/hien-trang"; rm -rf "$H"; mkdir -p "$H"

if [ "$#" -ge 1 ]; then MAS=("$@"); else
  MAS=(); for d in "$ROOT"/ouput/Topik1/PBT-* "$ROOT"/ouput/Topik2/PBT-*; do [ -d "$d" ] && MAS+=("$(basename "$d")"); done
fi
[ "${#MAS[@]}" -ge 1 ] || { echo "không có mã đề nào (ouput/Topik1, ouput/Topik2 trống)"; exit 1; }

# URL bộ thẻ đã biết cho (mã, khóa): ưu tiên trạng thái guard, rồi các tệp .url của script cũ
url_bo() {   # $1 = mã, $2 = nghe|doc|viet
  local ma="$1" k="$2" f u
  for f in "$MG_DIR/$ma.d/deck_${k}_url" "outputs/$ma-deck-$k.url" "outputs/dot2-$ma-$k.url" "outputs/${ma}-${k}.url"; do
    [ -s "$f" ] && { u="$(head -1 "$f")"; [ -n "$u" ] && { echo "$u"; return; }; }
  done
}
loai_dir() { case "$1" in PBT-T1-*) echo Topik1 ;; *) echo Topik2 ;; esac; }
ky_vong() { python3 -c "import json,sys;print(len(json.load(open(sys.argv[1],encoding='utf-8'))['cards']))" "$1" 2>/dev/null || echo "?"; }

: > "$H/viec.txt"
for ma in "${MAS[@]}"; do
  d="$ROOT/ouput/$(loai_dir "$ma")/$ma"
  for k in nghe doc viet; do
    [ -f "$d/bo-the-$k.json" ] || continue
    echo "$ma $k $(url_bo "$ma" "$k" || true)|$(ky_vong "$d/bo-the-$k.json")" >> "$H/viec.txt"
  done
done

dem_mot() {   # "<mã> <khóa> [url]|<kỳ vọng>"
  local line="$1" kv head ma k url n
  kv="${line##*|}"; head="${line%|*}"; ma="${head%% *}"; head="${head#* }"; k="${head%% *}"; url="${head#"$k"}"; url="${url# }"
  if [ -z "$url" ]; then echo "$ma $k - - $kv chưa biết URL" > "$H/$ma-$k.kq"; return; fi
  rf="$H/$ma-$k.n"; rm -f "$rf"
  DECK_URL="$url" RESULT_FILE="$rf" $PW tests/deck-count.spec.ts > "$H/$ma-$k.log" 2>&1
  n="$(cat "$rf" 2>/dev/null || echo "?")"
  if [ "$n" = "?" ]; then v="KHÔNG ĐẾM ĐƯỢC (xem $H/$ma-$k.log)"
  elif [ "$kv" = "?" ]; then v="không có kỳ vọng"
  elif [ "$n" -gt "$kv" ]; then v="THẺ TRÙNG (+$((n - kv)))"
  elif [ "$n" -lt "$kv" ]; then v="THIẾU $((kv - n)) THẺ"
  else v="ĐỦ"; fi
  [ "$k" = viet ] && v="$v (Viết: tham khảo)"
  echo "$ma $k $url $n $kv $v" > "$H/$ma-$k.kq"
}
export -f dem_mot; export H PW
if [ "${DEM_THE:-0}" != 1 ]; then echo "== 1. Bỏ qua đếm thẻ lẻ (đặt DEM_THE=1 để đếm; bước 3 đã kiểm bộ thẻ gắn trong từng bài, gồm cả bộ Viết)"; else
echo "== 1. Đếm thẻ từng bộ ($(wc -l < "$H/viec.txt") bộ, $PAR cùng lúc)"
tr '\n' '\0' < "$H/viec.txt" | xargs -0 -P "$PAR" -I{} bash -c 'dem_mot "$@"' _ {}
fi

echo "== 2. Liệt kê bài học"
MA_LIST="$(IFS=,; echo "${MAS[*]}")" RESULT_FILE="$H/bai.txt" $PW tests/liet-ke-bai.spec.ts > "$H/bai.log" 2>&1 || { echo "(liệt kê bài báo lỗi; vài dòng cuối của $H/bai.log:)"; tail -8 "$H/bai.log"; }
grep '^DIAG\|^CHU_DE' "$H/bai.log" 2>/dev/null

# 3. Kiểm từng bài bằng U1 (chỉ đọc): tiêu đề, Công khai, trang PDF, tệp đính kèm tải về đúng dung lượng, "Bộ thẻ liên quan" đủ tên và đúng số thẻ
lop() { case "$1" in *deudgi*|*nghe-viet*) echo nv ;; *ilggi*|*-doc-*|*-doc) echo doc ;; *) echo t1 ;; esac; }
: > "$H/bai-viec.txt"; : > "$H/bai-tomtat.txt"
for ma in "${MAS[@]}"; do
  case "$ma" in PBT-T1-*) cls="t1" ;; *) cls="nv doc" ;; esac
  for c in $cls; do
    links=""; n=0
    if [ -f "$H/bai.txt" ]; then
      while IFS= read -r ln; do
        href="$(echo "$ln" | awk -F' [|] ' '{print $2}')"
        [ "$(lop "$href")" = "$c" ] && { n=$((n + 1)); links="$links $href"; echo "$ma|$c|$href|$n" >> "$H/bai-viec.txt"; }
      done < <(grep "^BAI $ma |" "$H/bai.txt")
    fi
    if [ "$n" -eq 0 ]; then v="THIẾU BÀI (không thấy ở các chủ đề đã quét)"; elif [ "$n" -gt 1 ]; then v="TRÙNG BÀI ($n bài)"; else v="ĐỦ"; fi
    echo "$ma $c: $n bài -> $v$links" >> "$H/bai-tomtat.txt"
  done
done
u1_mot() {   # "mã|lớp|link|số thứ tự"
  IFS='|' read -r ma c href idx <<< "$1"
  d="../../../ouput/Topik$([ "${ma#PBT-T}" != "${ma}" ] && echo "${ma:5:1}")/$ma"
  case "$c" in
    t1)  tt="$(python3 ../../scripts/b10_lesson_title.py "$ma")"; att="dap-an.pdf,script-nghe.pdf"; dk="$d/bo-the-nghe.json,$d/bo-the-doc.json" ;;
    nv)  tt="$(python3 ../../scripts/b10_lesson_title.py "$ma" --phan nghe-viet)"; att="dap-an-nghe-viet.pdf,script-nghe.pdf"; dk="$d/bo-the-nghe.json,$d/bo-the-viet.json" ;;
    doc) tt="$(python3 ../../scripts/b10_lesson_title.py "$ma" --phan doc)"; att="dap-an-doc.pdf"; dk="$d/bo-the-doc.json" ;;
  esac
  LESSON_URL="$href" EXPECT_TITLE="$tt" EXPECT_ATTACH="$att" EXPECT_VIS=cong-khai LOCAL_DIR="$d" DECK_JSONS="$dk" RESULT_FILE="$H/u1-$ma-$c-$idx.json" \
    $PW tests/exam-u1-lesson.spec.ts > "$H/u1-$ma-$c-$idx.log" 2>&1 || true
}
export -f u1_mot
echo "== 3. Kiểm từng bài (U1): $(wc -l < "$H/bai-viec.txt") bài, $PAR cùng lúc"
tr '\n' '\0' < "$H/bai-viec.txt" | xargs -0 -P "$PAR" -I{} bash -c 'u1_mot "$@"' _ {}

OUT="outputs/kiem-hien-trang.txt"
{
  echo "KIỂM HIỆN TRẠNG MIWIZ $(date '+%F %T') (chỉ đọc)"; echo
  if [ "${DEM_THE:-0}" = 1 ]; then
    echo "--- BỘ THẺ LẺ: mã | bộ | số thẻ đếm | kỳ vọng | kết luận"
    for ma in "${MAS[@]}"; do for k in nghe doc viet; do [ -f "$H/$ma-$k.kq" ] && { read -r a b u n kv rest < "$H/$ma-$k.kq"; echo "$a | $b | ${n:--} | $kv | $rest   $u"; }; done; done; echo
  fi
  echo "--- BÀI HỌC: số bài từng mã/lớp (T1: 1 bài; T2: 1 bài Nghe + Viết và 1 bài Đọc)"
  cat "$H/bai-tomtat.txt"
  echo; echo "--- KIỂM TỪNG BÀI (U1): CHẶN = phải sửa"
  python3 - "$H" <<'PY'
import glob, json, os, sys
H = sys.argv[1]; tot = ok = 0
for f in sorted(glob.glob(os.path.join(H, "u1-*.json"))):
    tot += 1
    try: d = json.load(open(f, encoding="utf-8"))
    except Exception: print(os.path.basename(f), "-> không đọc được kết quả"); continue
    chan = [r["mo_ta"] for r in d["rows"] if r["muc"] == "CHẶN"]; canh = [r["mo_ta"] for r in d["rows"] if r["muc"] == "CẢNH BÁO"]
    ten = os.path.basename(f)[3:-5]
    if not chan and not canh: ok += 1; continue
    print(f"{ten}: {len(chan)} CHẶN, {len(canh)} CẢNH BÁO  {d.get('url','')}")
    for m in chan: print("   CHẶN:", m)
    for m in canh: print("   cảnh báo:", m)
nolog = [os.path.basename(f) for f in sorted(glob.glob(os.path.join(H, "u1-*.log"))) if not os.path.exists(f[:-4] + ".json")]
for n in nolog: print(n, "-> không ghi được kết quả (trang lỗi hoặc không đăng nhập được), xem log")
print(f"Tổng {tot} bài đã kiểm, {ok} bài đạt hoàn toàn, {tot - ok} bài có CHẶN hoặc cảnh báo.")
PY
  echo; echo "Chi tiết từng bài (link): $H/bai.txt"
} | tee "$OUT"
echo; echo "Đã ghi $AUTO/$OUT. Script này KHÔNG xóa gì; mục nào TRÙNG hoặc CHẶN thì xóa/sửa tay trên Miwiz hoặc báo lại để xử lý."
