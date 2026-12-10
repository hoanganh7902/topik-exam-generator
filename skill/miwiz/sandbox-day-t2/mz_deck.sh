#!/usr/bin/env bash
# Tạo một bộ thẻ (nghe|doc) của một đề T2 theo từng đoạn CHUNK thẻ; làm tiếp được (trạng thái ở /tmp/mzs/).
# Dùng: bash mz_deck.sh PBT-T2-0007 nghe [giới hạn giây]
set -uo pipefail
MA="$1"; KEY="$2"; LIMIT="${3:-480}"
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
cd "$ROOT/skill/miwiz/automation"
source ../sandbox-env.sh
export DOTENV_CONFIG_PATH="$PWD/.env"
OUT="../../../ouput/Topik2/$MA"
CHUNK="${CHUNK:-20}"
mkdir -p /tmp/mzs
ST="/tmp/mzs/$MA-$KEY"           # $ST.url (url bộ thẻ), $ST.done (số thẻ đã tạo)
URL="$( [ -f $ST.url ] && cat $ST.url || true )"
DONE="$( [ -f $ST.done ] && cat $ST.done || echo 0 )"
read -r -a CARDS <<< "$(python3 -c "import json;print(' '.join(str(c['cau']) for c in json.load(open('$OUT/bo-the-$KEY.json',encoding='utf-8'))['cards']))")"
T0=$(date +%s)
for ((i = DONE; i < ${#CARDS[@]}; i += CHUNK)); do
  [ $(( $(date +%s) - T0 )) -gt "$LIMIT" ] && { echo "[$MA/$KEY] tạm dừng ở thẻ $i/${#CARDS[@]}"; exit 0; }
  LIST="$(IFS=,; echo "${CARDS[*]:i:CHUNK}")"
  LOG="/tmp/mzs/$MA-$KEY.log"
  DECK_URL="$URL" DECK_JSON="$OUT/bo-the-$KEY.json" ONLY_CARDS="$LIST" timeout 900 npx playwright test --config=playwright.headless.config.ts --project=chromium tests/deck-exam-create.spec.ts > "$LOG" 2>&1
  NEW="$(grep -o 'https://miwiz.net/flashcard/deck/[0-9]*' "$LOG" | tail -1)"
  if [ -z "$NEW" ] || ! grep -q "passed" "$LOG"; then echo "[$MA/$KEY] LỖI ở thẻ $LIST"; tail -8 "$LOG"; exit 1; fi
  URL="$NEW"; echo "$URL" > $ST.url; echo $((i + CHUNK)) > $ST.done
  echo "[$MA/$KEY] xong thẻ $LIST -> $URL"
done
echo "[$MA/$KEY] HOÀN TẤT: $URL"
