#!/usr/bin/env bash
# Kiểm U1 một bài học T2. Dùng: bash mz_u1.sh PBT-T2-0007 nv|doc
set -uo pipefail
MA="$1"; K="$2"; ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
cd "$ROOT/skill/miwiz/automation"; source ../sandbox-env.sh; export DOTENV_CONFIG_PATH="$PWD/.env"
OUT="../../../ouput/Topik2/$MA"; mkdir -p "$ROOT/exams/pbt/$MA/vong2"
if [ "$K" = nv ]; then
  T="$(python3 ../../scripts/b10_lesson_title.py $MA --phan nghe-viet)"; A="dap-an-nghe-viet.pdf,script-nghe.pdf"; J="$OUT/bo-the-nghe.json,$OUT/bo-the-viet.json"
else
  T="$(python3 ../../scripts/b10_lesson_title.py $MA --phan doc)"; A="dap-an-doc.pdf"; J="$OUT/bo-the-doc.json"
fi
U="$(cat /tmp/mzs/$MA-$K.url)"
LESSON_URL="$U" EXPECT_TITLE="$T" EXPECT_ATTACH="$A" EXPECT_VIS=cong-khai LOCAL_DIR="$OUT" DECK_JSONS="$J" RESULT_FILE="$ROOT/exams/pbt/$MA/vong2/u1-bai-$K.json" \
  timeout 280 npx playwright test --config=playwright.headless.config.ts --project=chromium --output=/tmp/pwu-$MA-$K tests/exam-u1-lesson.spec.ts > /tmp/mzs/u1-$MA-$K.log 2>&1
echo "[$MA/$K U1] $(grep -E 'passed|failed' /tmp/mzs/u1-$MA-$K.log | tail -1) | $(grep -E 'CHẶN|CẢNH BÁO|đạt|✓|⚠' /tmp/mzs/u1-$MA-$K.log | grep -v 'Đăng nhập' | tail -4 | tr '\n' ' ')"
