#!/usr/bin/env bash
# Số hóa MỘT đề TOPIK I lên Miwiz theo GIAI ĐOẠN (mỗi lệnh sandbox tối đa 10 phút):
#   PHASE=nghe|doc|bai|kiem bash skill/miwiz/day-t1-len-miwiz.sh PBT-T1-0001   (SANDBOX=1 khi chạy trong sandbox)
# nghe/doc: tạo bộ thẻ theo đoạn CHUNK thẻ, ghi URL vào automation/outputs/<mã>-deck-<nghe|doc>.url
# bai: tạo bài (de-thi.pdf; đính kèm dap-an.pdf, script-nghe.pdf), gắn 2 bộ thẻ, đặt Công khai
# the (KEY=nghe|doc): kiểm TỪNG thẻ của bộ thẻ trên Miwiz so với bo-the-<key>.json (deck-exam-verify.spec.ts), chia đoạn VCHUNK thẻ (mặc định 20);
#   đoạn nào đạt được ghi nhớ nên bị ngắt thì chạy lại sẽ tiếp tục từ đoạn chưa kiểm; thẻ lỗi CHẶN thì thoát mã 1 và KHÔNG ghi "đã kiểm xong"
# Tài khoản qua DOTENV_CONFIG_PATH hoặc biến môi trường MIWIZ_USER/MIWIZ_PASS; KHÔNG ghi mật khẩu vào file.
set -euo pipefail
MA="${1:?cần mã đề}"; PHASE="${PHASE:?nghe|doc|bai|the|kiem}"
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
# Chống trùng (2026-12-07): trạng thái từng đề + khóa từng đề + dọn biến đăng nhập giả. Xem miwiz-guard.sh.
source "$(cd "$(dirname "$0")" && pwd)/miwiz-guard.sh"
mg_login_env
[ "$PHASE" = "kiem" ] || mg_lock "$MA.$PHASE${KEY:+-$KEY}" || exit 9   # khóa theo (đề, phase): bộ Nghe và bộ Đọc của cùng đề chạy song song được
FIELD="${FIELD:-Tiếng Hàn}"; TOPIC="${TOPIC:-TOPIK 1}"
FIELD_URL="${FIELD_URL:-https://miwiz.net/study/field/tieng-han-32893}"
OUT="../../../ouput/Topik1/$MA"; CHUNK="${CHUNK:-20}"
cd "$ROOT/skill/miwiz/automation"
PWCFG=""
if [ "${SANDBOX:-0}" = "1" ]; then source "$ROOT/skill/miwiz/sandbox-env.sh"; PWCFG="--config=playwright.headless.config.ts"; fi
export BASE_URL_LOGIN="${BASE_URL_LOGIN:-https://miwiz.net}"
PW="npx playwright test $PWCFG --project=chromium"; mkdir -p outputs
jname() { python3 -c "import json;print(json.load(open('$OUT/bo-the-$1.json',encoding='utf-8'))['deckName'])"; }
jcards() { python3 -c "import json;print(' '.join(str(c['cau']) for c in json.load(open('$OUT/bo-the-$1.json',encoding='utf-8'))['cards']))"; }
TITLE="$(python3 ../../scripts/b10_lesson_title.py "$MA")"
case "$PHASE" in
  nghe|doc)
    key="$PHASE"; url=""; f="outputs/$MA-deck-$key.url"
    if [ "$(mg_get "deck_${key}_done")" = 1 ] && [ "${FORCE:-0}" != 1 ]; then
      echo "== $MA $key: ĐÃ XONG ($(mg_get "deck_${key}_url")), bỏ qua (không tạo lần hai). Làm lại: xóa bộ trên Miwiz rồi bash skill/miwiz/miwiz-guard.sh clear $MA $key"; exit 0
    fi
    if [ -s "$f" ] && [ -z "${START_IDX:-}" ] && [ "${FORCE:-0}" != 1 ]; then
      echo "DỪNG: $MA $key đã có bộ thẻ từ lần chạy trước ($(cat "$f")) nhưng chưa xác nhận đủ thẻ." >&2
      echo "  Nếu bộ đủ và đúng: bash skill/miwiz/miwiz-guard.sh adopt $MA" >&2
      echo "  Nếu dở hoặc nghi trùng: XÓA bộ đó trên Miwiz, rồi bash skill/miwiz/miwiz-guard.sh clear $MA $key và chạy lại (không chạy tiếp vào bộ dở)." >&2
      exit 3
    fi
    [ -s "$f" ] && url="$(cat "$f")"
    read -r -a cards <<< "$(jcards "$key")"
    START="${START_IDX:-0}"
    for ((i = START; i < ${#cards[@]}; i += CHUNK)); do
      list="$(IFS=,; echo "${cards[*]:i:CHUNK}")"; echo "== $MA $key: thẻ $list"
      sc="${START_CAU:-0}"
      for try in 1 2 3 4; do   # tự chạy tiếp từ thẻ sau thẻ ✓ cuối khi một lần bị hết giờ chờ (hay gặp ở thẻ có ảnh)
        DECK_URL="$url" START_CAU="$sc" DECK_JSON="$OUT/bo-the-$key.json" ONLY_CARDS="$list" $PW tests/deck-exam-create.spec.ts | tee "outputs/$MA-deck-$key.log" && ok=1 || ok=0
        u2="$(grep -o 'https://miwiz.net/flashcard/deck/[0-9]*' "outputs/$MA-deck-$key.log" | tail -1)"; [ -n "$u2" ] && url="$u2" && echo "$url" > "$f"
        [ "$ok" = 1 ] && break
        last="$(grep -o '✓ Câu [0-9]*' "outputs/$MA-deck-$key.log" | tail -1 | grep -o '[0-9]*$')"; [ -n "$last" ] && sc=$((last + 1)); echo "== thử lại lần $try từ câu $sc"
      done; [ "$ok" = 1 ] || exit 1; unset START_CAU
    done
    mg_set "deck_${key}_url" "$url"; mg_set "deck_${key}_cards" "${#cards[@]}"; mg_set "deck_${key}_done" 1
    echo "URL $key: $url" ;;
  bai)
    if [ "$(mg_get lesson_done)" = 1 ] && [ "${FORCE:-0}" != 1 ]; then
      echo "== $MA bài: ĐÃ XONG ($(mg_get lesson_url)), bỏ qua (không tạo bài thứ hai). Làm lại: xóa bài trên Miwiz rồi bash skill/miwiz/miwiz-guard.sh clear $MA bai"; exit 0
    fi
    if [ -s "outputs/$MA-lesson.url" ] && [ "${FORCE:-0}" != 1 ]; then
      echo "DỪNG: $MA đã có bài từ lần chạy trước ($(cat "outputs/$MA-lesson.url")) nhưng chưa xác nhận hoàn tất." >&2
      echo "  Bài đủ (đề PDF, tệp đính kèm, 2 bộ thẻ, Công khai): bash skill/miwiz/miwiz-guard.sh adopt $MA" >&2
      echo "  Bài dở: XÓA bài trên Miwiz, rồi bash skill/miwiz/miwiz-guard.sh clear $MA bai và chạy lại." >&2
      exit 3
    fi
    for k in nghe doc; do
      [ "$(mg_get "deck_${k}_done")" = 1 ] || { echo "DỪNG: bộ $k của $MA chưa xong (chạy PHASE=$k trước)." >&2; exit 4; }
    done
    LESSON_TITLE="$TITLE" LESSON_PDF="$OUT/de-thi.pdf" LESSON_ATTACH="$OUT/dap-an.pdf,$OUT/script-nghe.pdf" \
    LESSON_DESC="Đề tham khảo TOPIK I (Nghe 30 câu, Đọc 40 câu); đáp án và script Nghe ở Tài liệu đính kèm." \
    LESSON_FIELD="$FIELD" LESSON_TOPIC="$TOPIC" LESSON_PUBLIC=1 DECK_JSON="$OUT/bo-the-nghe.json" \
    $PW tests/lesson-pdf-create.spec.ts | tee "outputs/$MA-lesson.log"
    URL="$(grep -o 'Link bài học: https://miwiz.net/[^ ]*' "outputs/$MA-lesson.log" | tail -1 | sed 's/Link bài học: //')"; echo "$URL" > "outputs/$MA-lesson.url"
    for k in nghe doc; do
      LESSON_URL="$URL" LESSON_DECK_NAME="$(jname $k)" $PW tests/lesson-create.spec.ts
      LESSON_URL="$URL" VISIBILITY=cong-khai $PW tests/lesson-visibility.spec.ts
    done
    mg_set lesson_url "$URL"; mg_set lesson_done 1
    echo "Bài: $URL" ;;
  the)
    key="${KEY:?cần KEY=nghe|doc}"; VCHUNK="${VCHUNK:-20}"
    url="$(mg_get "deck_${key}_url")"; [ -n "$url" ] || { echo "DỪNG: bộ $key của $MA chưa có URL trong trạng thái (chưa tạo xong hoặc chưa adopt)." >&2; exit 4; }
    if [ "$(mg_get "verify_${key}_done")" = 1 ] && [ "${FORCE:-0}" != 1 ]; then echo "== $MA $key: ĐÃ KIỂM TỪNG THẺ, bỏ qua (FORCE=1 để kiểm lại)"; exit 0; fi
    read -r -a cards <<< "$(jcards "$key")"; n=${#cards[@]}
    last="$(mg_get "verify_${key}_den")"; start=0
    if [ -n "$last" ]; then for ((j = 0; j < n; j++)); do [ "${cards[j]}" = "$last" ] && start=$((j + 1)); done; fi
    fail=0
    for ((i = start; i < n; i += VCHUNK)); do
      e=$((i + VCHUNK - 1)); [ "$e" -lt "$n" ] || e=$((n - 1)); a="${cards[i]}"; z="${cards[e]}"
      rf="outputs/$MA-verify-$key-$a-$z.json"; rm -f "$rf"
      echo "== $MA kiểm bộ $key: thẻ $a-$z"
      DECK_URL="$url" DECK_JSON="$OUT/bo-the-$key.json" FROM="$a" TO="$z" RESULT_FILE="$rf" $PW tests/deck-exam-verify.spec.ts | tee "outputs/$MA-verify-$key.log" \
        || { echo "Đoạn $a-$z bị ngắt: chạy lại đúng lệnh này sẽ tiếp tục từ đoạn này." >&2; exit 1; }
      [ -s "$rf" ] || { echo "Đoạn $a-$z không ghi kết quả ($rf)." >&2; exit 1; }
      if grep -q '"muc": "CHẶN"' "$rf"; then echo "LỖI THẺ ở đoạn $a-$z: xem $rf" >&2; fail=1; fi
      [ "$fail" = 0 ] && mg_set "verify_${key}_den" "$z"
    done
    [ "$fail" = 0 ] || exit 1
    mg_set "verify_${key}_done" 1; echo "== $MA bộ $key: ĐÃ KIỂM TỪNG THẺ, đạt" ;;
  doitieu)   # đổi tiêu đề bài đã tạo theo b10_lesson_title.py hiện hành (T1 không hậu tố), rồi đặt lại Công khai
    URL="$(cat outputs/$MA-lesson.url)"
    LESSON_URL="$URL" NEW_TITLE="$TITLE" OLD_PREFIX="[$MA]" $PW tests/lesson-rename.spec.ts
    LESSON_URL="$URL" VISIBILITY=cong-khai $PW tests/lesson-visibility.spec.ts ;;
  kiem)
    URL="$(cat outputs/$MA-lesson.url)"
    EXPECT_ATTACH=dap-an.pdf,script-nghe.pdf EXPECT_VIS=cong-khai LESSON_URL="$URL" EXPECT_TITLE="$TITLE" LOCAL_DIR="$OUT" \
      DECK_JSONS="$OUT/bo-the-nghe.json,$OUT/bo-the-doc.json" RESULT_FILE="outputs/$MA-u1.json" $PW tests/exam-u1-lesson.spec.ts ;;
esac
