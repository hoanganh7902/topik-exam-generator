#!/usr/bin/env bash
# Số hóa MỘT đề TOPIK II lên Miwiz: chủ đề, 3 bộ thẻ (Nghe, Đọc, Viết), 2 bài học (Nghe + Viết; Đọc), gắn bộ thẻ, đặt Công khai, kiểm.
#   bash skill/miwiz/day-t2-len-miwiz.sh PBT-T2-0001
# Tài khoản: đặt MIWIZ_USER, MIWIZ_PASS (và BASE_URL_LOGIN=https://miwiz.net) bằng biến môi trường trong lệnh chạy hoặc DOTENV_CONFIG_PATH;
# KHÔNG ghi mật khẩu vào file. Chạy trên máy người dùng (có sẵn trình duyệt) hoặc trong sandbox: SANDBOX=1 (tự source sandbox-env.sh và
# dùng playwright.headless.config.ts). Điều kiện: đã chạy b8_build_pdf.py, b10_export_output.py, b10_build_deck.py; đã `npm install` trong automation.
# Mặc định: tài khoản khodethi@miwiz.net, lĩnh vực "Tiếng Hàn", chủ đề "TOPIK 2" (đổi bằng FIELD, TOPIC, FIELD_URL). Đã chạy thật 2026-12-04 từng bước.
set -euo pipefail
MA="${1:?cần mã đề, ví dụ PBT-T2-0001}"
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
FIELD="${FIELD:-Tiếng Hàn}"
TOPIC="${TOPIC:-TOPIK 2}"
FIELD_URL="${FIELD_URL:-https://miwiz.net/study/field/tieng-han-32893}"
OUT="../../../ouput/Topik2/$MA"            # tính từ skill/miwiz/automation
CHUNK="${CHUNK:-20}"                       # số thẻ mỗi lần chạy (chạy cả bộ một lần từng bị treo trong sandbox)
cd "$ROOT/skill/miwiz/automation"
PWCFG=""
if [ "${SANDBOX:-0}" = "1" ]; then
  source "$ROOT/skill/miwiz/sandbox-env.sh"
  PWCFG="--config=playwright.headless.config.ts"
fi
export BASE_URL_LOGIN="${BASE_URL_LOGIN:-https://miwiz.net}"
PW="npx playwright test $PWCFG --project=chromium"
mkdir -p outputs

TITLE_NV="$(python3 ../../scripts/b10_lesson_title.py "$MA" --phan nghe-viet)"
TITLE_DOC="$(python3 ../../scripts/b10_lesson_title.py "$MA" --phan doc)"
echo "== Bài 1: $TITLE_NV"; echo "== Bài 2: $TITLE_DOC"

jname() { python3 -c "import json;print(json.load(open('$OUT/bo-the-$1.json',encoding='utf-8'))['deckName'])"; }
jcards() { python3 -c "import json;print(' '.join(str(c['cau']) for c in json.load(open('$OUT/bo-the-$1.json',encoding='utf-8'))['cards']))"; }

tao_bo_the() {   # $1 = nghe|doc : tạo bộ thẻ theo từng đoạn CHUNK thẻ, in URL bộ thẻ
  local key="$1" url="" cards list
  read -r -a cards <<< "$(jcards "$key")"
  for ((i = 0; i < ${#cards[@]}; i += CHUNK)); do
    list="$(IFS=,; echo "${cards[*]:i:CHUNK}")"
    echo "== bộ $key: thẻ $list" >&2
    DECK_URL="$url" DECK_JSON="$OUT/bo-the-$key.json" ONLY_CARDS="$list" $PW tests/deck-exam-create.spec.ts | tee "outputs/t2-deck-$key.log" >&2
    url="$(grep -o 'https://miwiz.net/flashcard/deck/[0-9]*' "outputs/t2-deck-$key.log" | tail -1)"
  done
  echo "$url"
}

echo "== 1. Chủ đề '$TOPIC' (bỏ qua nếu đã có)"
FIELD_URL="$FIELD_URL" TOPIC_NAME="$TOPIC" $PW tests/topic-create.spec.ts

echo "== 2. Bộ thẻ Nghe, Đọc (loại 2 và 8)"
URL_DECK_NGHE="$(tao_bo_the nghe)"; URL_DECK_DOC="$(tao_bo_the doc)"

echo "== 3. Bộ thẻ Viết (thẻ loại 1, flashcard-create)"
cp "$OUT/bo-the-viet.json" "data/decks/${MA,,}-viet.json"
DECK_FILE="${MA,,}-viet.json" $PW tests/flashcard-create.spec.ts | tee outputs/t2-deck-viet.log
rm -f "data/decks/${MA,,}-viet.json"

echo "== 4. Bài 1 (Nghe + Viết): de-thi-nghe-viet.pdf; đính kèm dap-an-nghe-viet.pdf, script-nghe.pdf; Công khai"
LESSON_TITLE="$TITLE_NV" LESSON_PDF="$OUT/de-thi-nghe-viet.pdf" LESSON_ATTACH="$OUT/dap-an-nghe-viet.pdf,$OUT/script-nghe.pdf" \
LESSON_DESC="Đề tham khảo TOPIK II, phần Nghe (50 câu) và Viết (4 câu); đáp án mẫu Viết và script Nghe ở Tài liệu đính kèm." \
LESSON_FIELD="$FIELD" LESSON_TOPIC="$TOPIC" LESSON_PUBLIC=1 DECK_JSON="$OUT/bo-the-nghe.json" \
$PW tests/lesson-pdf-create.spec.ts | tee outputs/t2-lesson-nv.log
URL_NV="$(grep -o 'Link bài học: https://miwiz.net/[^ ]*' outputs/t2-lesson-nv.log | tail -1 | sed 's/Link bài học: //')"

echo "== 5. Bài 2 (Đọc): de-thi-doc.pdf; đính kèm dap-an-doc.pdf; Công khai"
LESSON_TITLE="$TITLE_DOC" LESSON_PDF="$OUT/de-thi-doc.pdf" LESSON_ATTACH="$OUT/dap-an-doc.pdf" \
LESSON_DESC="Đề tham khảo TOPIK II, phần Đọc (50 câu); đáp án ở Tài liệu đính kèm." \
LESSON_FIELD="$FIELD" LESSON_TOPIC="$TOPIC" LESSON_PUBLIC=1 DECK_JSON="$OUT/bo-the-doc.json" \
$PW tests/lesson-pdf-create.spec.ts | tee outputs/t2-lesson-doc.log
URL_DOC="$(grep -o 'Link bài học: https://miwiz.net/[^ ]*' outputs/t2-lesson-doc.log | tail -1 | sed 's/Link bài học: //')"
echo "Bài 1: $URL_NV"; echo "Bài 2: $URL_DOC"

echo "== 6. Gắn bộ thẻ vào bài (bài 1: Nghe, Viết; bài 2: Đọc) rồi đặt lại Công khai sau MỖI lần lưu"
for pair in "$URL_NV nghe" "$URL_NV viet" "$URL_DOC doc"; do
  set -- $pair
  LESSON_URL="$1" LESSON_DECK_NAME="$(jname "$2")" $PW tests/lesson-create.spec.ts
  LESSON_URL="$1" VISIBILITY=cong-khai $PW tests/lesson-visibility.spec.ts
done

echo "== 6b. Hai bài liên kết với nhau ở 'Tài liệu liên quan' (bài học liên quan), rồi đặt lại Công khai"
LESSON_URL="$URL_NV" RELATED_TITLE="$TITLE_DOC" $PW tests/lesson-related.spec.ts
LESSON_URL="$URL_NV" VISIBILITY=cong-khai $PW tests/lesson-visibility.spec.ts
LESSON_URL="$URL_DOC" RELATED_TITLE="$TITLE_NV" $PW tests/lesson-related.spec.ts
LESSON_URL="$URL_DOC" VISIBILITY=cong-khai $PW tests/lesson-visibility.spec.ts

echo "== 7. Kiểm bài học (U1) và từng thẻ Nghe, Đọc (đoạn ≤ 25 thẻ); ghi kết quả vào exams/pbt/$MA/vong2/"
V="../../../exams/pbt/$MA/vong2"; mkdir -p "$V"
EXPECT_ATTACH=dap-an-nghe-viet.pdf,script-nghe.pdf EXPECT_VIS=cong-khai LESSON_URL="$URL_NV" EXPECT_TITLE="$TITLE_NV" LOCAL_DIR="$OUT" \
  DECK_JSONS="$OUT/bo-the-nghe.json,$OUT/bo-the-viet.json" RESULT_FILE="$V/u1-bai-nv.json" $PW tests/exam-u1-lesson.spec.ts
EXPECT_ATTACH=dap-an-doc.pdf EXPECT_VIS=cong-khai LESSON_URL="$URL_DOC" EXPECT_TITLE="$TITLE_DOC" LOCAL_DIR="$OUT" \
  DECK_JSONS="$OUT/bo-the-doc.json" RESULT_FILE="$V/u1-bai-doc.json" $PW tests/exam-u1-lesson.spec.ts
for key in nghe doc; do
  url="$([ $key = nghe ] && echo "$URL_DECK_NGHE" || echo "$URL_DECK_DOC")"
  for r in "1 25" "26 50"; do
    set -- $r
    DECK_URL="$url" DECK_JSON="$OUT/bo-the-$key.json" FROM="$1" TO="$2" RESULT_FILE="$V/u1-the-$key-$1.json" MEDIA_DUMP="$V/miwiz-anh/$key" $PW tests/deck-exam-verify.spec.ts
  done
done
echo "== Xong. Chạy lại: python3 skill/scripts/b9_check_media.py $MA   (gộp U1 vào bao-cao-vong2.md). Bộ Viết (4 thẻ loại 1) chưa có spec kiểm từng thẻ: mở deck để xem tay."
