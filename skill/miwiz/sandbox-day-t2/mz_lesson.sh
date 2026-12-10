#!/usr/bin/env bash
# Bài học T2 của một đề. Dùng: bash mz_lesson.sh PBT-T2-0007 <nv|doc|gan|lienket>
#   nv, doc: tạo bài (PDF + đính kèm + Công khai); gan: gắn bộ thẻ vào hai bài + đặt Công khai; lienket: liên kết hai bài + Công khai
set -uo pipefail
MA="$1"; STAGE="$2"; ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
cd "$ROOT/skill/miwiz/automation"; source ../sandbox-env.sh; export DOTENV_CONFIG_PATH="$PWD/.env"
OUT="../../../ouput/Topik2/$MA"; ST=/tmp/mzs/$MA; mkdir -p /tmp/mzs
FIELD="Tiếng Hàn"
PW="npx playwright test --config=playwright.headless.config.ts --project=chromium"
TITLE_NV="$(python3 ../../scripts/b10_lesson_title.py "$MA" --phan nghe-viet)"
TITLE_DOC="$(python3 ../../scripts/b10_lesson_title.py "$MA" --phan doc)"
jname() { python3 -c "import json;print(json.load(open('$OUT/bo-the-$1.json',encoding='utf-8'))['deckName'])"; }
case "$STAGE" in
  nv)
    LESSON_TITLE="$TITLE_NV" LESSON_PDF="$OUT/de-thi-nghe-viet.pdf" LESSON_ATTACH="$OUT/dap-an-nghe-viet.pdf,$OUT/script-nghe.pdf" \
    LESSON_DESC="Đề tham khảo TOPIK II, phần Nghe (50 câu) và Viết (4 câu); đáp án mẫu Viết và script Nghe ở Tài liệu đính kèm." \
    LESSON_FIELD="$FIELD" LESSON_TOPIC="TOPIK 2 - NGHE - VIẾT" LESSON_PUBLIC=1 DECK_JSON="$OUT/bo-the-nghe.json" \
    timeout 900 $PW tests/lesson-pdf-create.spec.ts > $ST-lesson-nv.log 2>&1
    grep -o 'Link bài học: https://miwiz.net/[^ ]*' $ST-lesson-nv.log | tail -1 | sed 's/Link bài học: //' > $ST-nv.url
    echo "[$MA/nv] $(cat $ST-nv.url) $(grep -E 'passed|failed' $ST-lesson-nv.log | tail -1)";;
  doc)
    LESSON_TITLE="$TITLE_DOC" LESSON_PDF="$OUT/de-thi-doc.pdf" LESSON_ATTACH="$OUT/dap-an-doc.pdf" \
    LESSON_DESC="Đề tham khảo TOPIK II, phần Đọc (50 câu); đáp án ở Tài liệu đính kèm." \
    LESSON_FIELD="$FIELD" LESSON_TOPIC="TOPIK 2 - ĐỌC" LESSON_PUBLIC=1 DECK_JSON="$OUT/bo-the-doc.json" \
    timeout 900 $PW tests/lesson-pdf-create.spec.ts > $ST-lesson-doc.log 2>&1
    grep -o 'Link bài học: https://miwiz.net/[^ ]*' $ST-lesson-doc.log | tail -1 | sed 's/Link bài học: //' > $ST-doc.url
    echo "[$MA/doc] $(cat $ST-doc.url) $(grep -E 'passed|failed' $ST-lesson-doc.log | tail -1)";;
  gan)
    URL_NV="$(cat $ST-nv.url)"; URL_DOC="$(cat $ST-doc.url)"
    for pair in "$URL_NV nghe" "$URL_NV viet" "$URL_DOC doc"; do
      set -- $pair
      LESSON_URL="$1" LESSON_DECK_NAME="$(jname "$2")" timeout 600 $PW tests/lesson-create.spec.ts > $ST-gan-$2.log 2>&1
      echo "[$MA/gan $2] $(grep -E 'passed|failed' $ST-gan-$2.log | tail -1)"
      LESSON_URL="$1" VISIBILITY=cong-khai timeout 300 $PW tests/lesson-visibility.spec.ts > $ST-vis-$2.log 2>&1
      echo "[$MA/vis $2] $(grep -E 'passed|failed' $ST-vis-$2.log | tail -1)"
    done;;
  ghep)
    URL_NV="$(cat $ST-nv.url)"; URL_DOC="$(cat $ST-doc.url)"
    mv1() { LESSON_URL="$URL_DOC" LESSON_FIELD="$FIELD" LESSON_TOPIC="$1" VISIBILITY=cong-khai timeout 300 $PW tests/lesson-move.spec.ts > $ST-move-$2.log 2>&1; echo "[$MA/move $1] $(grep -E 'passed|failed' $ST-move-$2.log | tail -1)"; }
    mv1 "TOPIK 2 - NGHE - VIẾT" a
    LESSON_URL="$URL_NV" RELATED_TITLE="$TITLE_DOC" timeout 400 $PW tests/lesson-related.spec.ts > $ST-rel1.log 2>&1
    echo "[$MA/rel1] $(grep -E 'passed|failed' $ST-rel1.log | tail -1)"
    LESSON_URL="$URL_NV" VISIBILITY=cong-khai timeout 300 $PW tests/lesson-visibility.spec.ts > $ST-vis-r1.log 2>&1
    LESSON_URL="$URL_DOC" RELATED_TITLE="$TITLE_NV" timeout 400 $PW tests/lesson-related.spec.ts > $ST-rel2.log 2>&1
    echo "[$MA/rel2] $(grep -E 'passed|failed' $ST-rel2.log | tail -1)"
    LESSON_URL="$URL_DOC" VISIBILITY=cong-khai timeout 300 $PW tests/lesson-visibility.spec.ts > $ST-vis-r2.log 2>&1
    mv1 "TOPIK 2 - ĐỌC" b;;
  lienket)
    URL_NV="$(cat $ST-nv.url)"; URL_DOC="$(cat $ST-doc.url)"
    LESSON_URL="$URL_NV" RELATED_TITLE="$TITLE_DOC" timeout 400 $PW tests/lesson-related.spec.ts > $ST-rel1.log 2>&1
    LESSON_URL="$URL_NV" VISIBILITY=cong-khai timeout 300 $PW tests/lesson-visibility.spec.ts > $ST-vis-r1.log 2>&1
    LESSON_URL="$URL_DOC" RELATED_TITLE="$TITLE_NV" timeout 400 $PW tests/lesson-related.spec.ts > $ST-rel2.log 2>&1
    LESSON_URL="$URL_DOC" VISIBILITY=cong-khai timeout 300 $PW tests/lesson-visibility.spec.ts > $ST-vis-r2.log 2>&1
    echo "[$MA/lienket] $(grep -E 'passed|failed' $ST-rel1.log | tail -1) | $(grep -E 'passed|failed' $ST-rel2.log | tail -1)";;
esac
