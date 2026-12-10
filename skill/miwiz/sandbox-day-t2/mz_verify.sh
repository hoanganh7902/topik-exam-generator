#!/usr/bin/env bash
# Kiểm từng thẻ một bộ thẻ. Dùng: bash mz_verify.sh PBT-T2-0007 nghe 29570 FROM TO
set -uo pipefail
MA="$1"; KEY="$2"; ID="$3"; FROM="$4"; TO="$5"
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"; cd "$ROOT/skill/miwiz/automation"
source ../sandbox-env.sh; export DOTENV_CONFIG_PATH="$PWD/.env"
OUT="../../../ouput/Topik2/$MA"; mkdir -p /tmp/mzs
LOG=/tmp/mzs/verify-$MA-$KEY-$FROM.log
DECK_URL="https://miwiz.net/flashcard/deck/$ID" DECK_JSON="$OUT/bo-the-$KEY.json" FROM=$FROM TO=$TO timeout 560 npx playwright test --config=playwright.headless.config.ts --project=chromium --output=/tmp/pwv-$MA-$KEY-$FROM tests/deck-exam-verify.spec.ts > $LOG 2>&1
echo "[$MA/$KEY $FROM-$TO] $(grep -E 'passed|failed' $LOG | tail -1) | $(grep -E 'Kết quả|đạt|lỗi|✓|⚠' $LOG | tail -3 | tr '\n' ' ')"
