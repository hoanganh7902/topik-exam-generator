#!/usr/bin/env bash
# Bộ thẻ Viết của một đề T2 (thẻ loại 1). Dùng: bash mz_viet.sh PBT-T2-0007
set -uo pipefail
MA="$1"; ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
cd "$ROOT/skill/miwiz/automation"; source ../sandbox-env.sh; export DOTENV_CONFIG_PATH="$PWD/.env"
OUT="../../../ouput/Topik2/$MA"; mkdir -p /tmp/mzs
F="${MA,,}-viet.json"; cp "$OUT/bo-the-viet.json" "data/decks/$F"
DECK_FILE="$F" timeout 900 npx playwright test --config=playwright.headless.config.ts --project=chromium tests/flashcard-create.spec.ts > /tmp/mzs/$MA-viet.log 2>&1
rm -f "data/decks/$F"
grep -o 'https://miwiz.net/flashcard/deck/[0-9]*' /tmp/mzs/$MA-viet.log | tail -1 > /tmp/mzs/$MA-viet.url
echo "[$MA/viet] $(cat /tmp/mzs/$MA-viet.url) $(grep -E 'passed|failed' /tmp/mzs/$MA-viet.log | tail -1)"
