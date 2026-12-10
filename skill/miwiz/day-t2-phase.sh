#!/usr/bin/env bash
# Số hóa MỘT đề TOPIK II lên Miwiz theo GIAI ĐOẠN, có chống trùng (miwiz-guard.sh). Thay day-t2-len-miwiz.sh và dot2-bo-the-len-miwiz.sh.
#   PHASE=bo KEY=nghe|doc|viet  bash skill/miwiz/day-t2-phase.sh PBT-T2-0017    tạo bộ thẻ (loại 2/8 cho Nghe, Đọc; loại 1 cho Viết)
#   PHASE=bai KEY=nv|doc        ...                                              tạo bài (hoặc nhận bài đã có ở dot2-bai-hoc.tsv), tệp đính kèm TỪNG TỆP MỘT, gắn bộ thẻ, Công khai
#   PHASE=lien-ket              ...                                              liên kết hai bài ở "Tài liệu liên quan" (tạm chuyển bài Đọc sang chủ đề Nghe + Viết rồi chuyển lại)
#   PHASE=the KEY=nghe|doc      ...                                              kiểm TỪNG thẻ (đoạn VCHUNK, mặc định 20; đoạn đã đạt được ghi nhớ nên chạy lại thì tiếp tục)
#   PHASE=kiem                  ...                                              kiểm U1 hai bài (tệp đính kèm đúng dung lượng, Công khai, bộ thẻ đủ)
# Chạy cả đề: bash skill/miwiz/day-lo-t2-len-miwiz.sh PBT-T2-0017 ...  (bộ thẻ song song, bài song song, kiểm thẻ song song).
# Tài khoản qua DOTENV_CONFIG_PATH hoặc MIWIZ_USER/MIWIZ_PASS (không ghi mật khẩu vào file). SANDBOX=1 khi chạy trong sandbox.
# Quy tắc: bộ thẻ/bài bị ngắt giữa chừng thì XÓA trên Miwiz rồi `bash skill/miwiz/miwiz-guard.sh clear <mã> viet|nghe|doc|bai-nv|bai-doc|lienket|the|all`, không chạy tiếp vào mục dở.
# Chủ đề Miwiz (người dùng chốt 2026-12-05): bài Nghe + Viết ở "TOPIK 2 - NGHE - VIẾT", bài Đọc ở "TOPIK 2 - ĐỌC"; lĩnh vực "Tiếng Hàn".
set -euo pipefail
MA="${1:?cần mã đề, ví dụ PBT-T2-0017}"; PHASE="${PHASE:?bo|bai|lien-ket|the|kiem}"; KEY="${KEY:-}"
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
source "$(cd "$(dirname "$0")" && pwd)/miwiz-guard.sh"
mg_login_env
[ "$PHASE" = "kiem" ] || mg_lock "$MA.$PHASE${KEY:+-$KEY}" || exit 9
FIELD="${FIELD:-Tiếng Hàn}"; FIELD_URL="${FIELD_URL:-https://miwiz.net/study/field/tieng-han-32893}"
TOPIC_NV="${TOPIC_NV:-TOPIK 2 - NGHE - VIẾT}"; TOPIC_DOC="${TOPIC_DOC:-TOPIK 2 - ĐỌC}"
OUT="../../../ouput/Topik2/$MA"; CHUNK="${CHUNK:-20}"; VCHUNK="${VCHUNK:-20}"
cd "$ROOT/skill/miwiz/automation"
PWCFG=""
if [ "${SANDBOX:-0}" = "1" ]; then source "$ROOT/skill/miwiz/sandbox-env.sh"; PWCFG="--config=playwright.headless.config.ts"; fi
export BASE_URL_LOGIN="${BASE_URL_LOGIN:-https://miwiz.net}"
PW="npx playwright test $PWCFG --project=chromium"; mkdir -p outputs
[ -d "$OUT" ] || { echo "Thiếu $OUT (chạy b8, b10_export_output.py, b10_build_deck.py trước)" >&2; exit 5; }
LOWER="$(echo "$MA" | tr 'A-Z' 'a-z')"
jname() { python3 -c "import json;print(json.load(open('$OUT/bo-the-$1.json',encoding='utf-8'))['deckName'])"; }
jcards() { python3 -c "import json;print(' '.join(str(c['cau']) for c in json.load(open('$OUT/bo-the-$1.json',encoding='utf-8'))['cards']))"; }
TITLE_NV="$(python3 ../../scripts/b10_lesson_title.py "$MA" --phan nghe-viet)"
TITLE_DOC="$(python3 ../../scripts/b10_lesson_title.py "$MA" --phan doc)"
da() { [ "$(mg_get "$1")" = 1 ]; }
xong() { mg_set "$1" 1; }
chua_force() { [ "${FORCE:-0}" != 1 ]; }
tsv_url() { awk -F'\t' -v m="$MA" -v c="$1" '$1==m{print $c}' "$ROOT/skill/miwiz/dot2-bai-hoc.tsv" 2>/dev/null || true; }
vis() { LESSON_URL="$1" VISIBILITY=cong-khai $PW tests/lesson-visibility.spec.ts; }

case "$PHASE" in
  bo)
    case "$KEY" in
      nghe|doc)
        f="outputs/$MA-deck-$KEY.url"; url=""
        if da "deck_${KEY}_done" && chua_force; then echo "== $MA bộ $KEY: ĐÃ XONG ($(mg_get "deck_${KEY}_url")), bỏ qua (không tạo lần hai)."; exit 0; fi
        if [ -s "$f" ] && [ -z "${START_IDX:-}" ] && chua_force; then
          echo "DỪNG: $MA bộ $KEY đã có bộ thẻ từ lần chạy trước ($(cat "$f")) nhưng chưa xác nhận đủ thẻ." >&2
          echo "  Đủ và đúng: bash skill/miwiz/miwiz-guard.sh adopt $MA   |   Dở hoặc nghi trùng: XÓA bộ trên Miwiz, rồi bash skill/miwiz/miwiz-guard.sh clear $MA $KEY và chạy lại." >&2; exit 3
        fi
        [ -s "$f" ] && url="$(cat "$f")"
        read -r -a cards <<< "$(jcards "$KEY")"
        for ((i = ${START_IDX:-0}; i < ${#cards[@]}; i += CHUNK)); do
          list="$(IFS=,; echo "${cards[*]:i:CHUNK}")"; echo "== $MA bộ $KEY: thẻ $list"
          DECK_URL="$url" DECK_JSON="$OUT/bo-the-$KEY.json" ONLY_CARDS="$list" $PW tests/deck-exam-create.spec.ts | tee "outputs/$MA-deck-$KEY.log" \
            || { echo "Đoạn thẻ $list bị lỗi: KHÔNG chạy tiếp vào bộ này; xóa bộ trên Miwiz rồi miwiz-guard.sh clear $MA $KEY." >&2; exit 1; }
          u2="$(grep -o 'https://miwiz.net/flashcard/deck/[0-9]*' "outputs/$MA-deck-$KEY.log" | tail -1 || true)"
          [ -n "$u2" ] && { url="$u2"; echo "$url" > "$f"; }
        done
        [ -n "$url" ] || { echo "Không lấy được URL bộ $KEY" >&2; exit 1; }
        mg_set "deck_${KEY}_url" "$url"; mg_set "deck_${KEY}_cards" "${#cards[@]}"; xong "deck_${KEY}_done"; echo "URL $KEY: $url" ;;
      viet)
        if da deck_viet_done && chua_force; then echo "== $MA bộ viet: ĐÃ XONG, bỏ qua (không tạo lần hai)."; exit 0; fi
        if [ -f "outputs/$MA-deck-viet.start" ] && chua_force; then
          echo "DỪNG: bộ Viết của $MA đã bắt đầu tạo từ lần chạy trước nhưng chưa xác nhận xong." >&2
          echo "  Đủ 4 thẻ: miwiz-guard.sh adopt $MA   |   Dở: xóa bộ trên Miwiz, rồi miwiz-guard.sh clear $MA viet và chạy lại." >&2; exit 3
        fi
        date +%FT%T > "outputs/$MA-deck-viet.start"
        cp "$OUT/bo-the-viet.json" "data/decks/$LOWER-viet.json"
        DECK_FILE="$LOWER-viet.json" $PW tests/flashcard-create.spec.ts | tee "outputs/$MA-deck-viet.log" || { rm -f "data/decks/$LOWER-viet.json"; echo "Bộ Viết lỗi: xóa bộ dở trên Miwiz rồi clear $MA viet." >&2; exit 1; }
        rm -f "data/decks/$LOWER-viet.json"; xong deck_viet_done ;;
      *) echo "KEY=nghe|doc|viet" >&2; exit 2 ;;
    esac ;;
  bai)
    case "$KEY" in
      nv)  K=nv;  TOPIC="$TOPIC_NV";  TITLE="$TITLE_NV";  PDF=de-thi-nghe-viet.pdf; ATTS="dap-an-nghe-viet.pdf script-nghe.pdf"; DECKS="nghe viet"; COL=2
           DESC="Đề tham khảo TOPIK II, phần Nghe (50 câu) và Viết (4 câu); đáp án mẫu Viết và script Nghe ở Tài liệu đính kèm." ;;
      doc) K=doc; TOPIC="$TOPIC_DOC"; TITLE="$TITLE_DOC"; PDF=de-thi-doc.pdf;       ATTS="dap-an-doc.pdf";                  DECKS="doc";       COL=3
           DESC="Đề tham khảo TOPIK II, phần Đọc (50 câu); đáp án ở Tài liệu đính kèm." ;;
      *) echo "KEY=nv|doc" >&2; exit 2 ;;
    esac
    if da "lesson_${K}_done" && chua_force; then echo "== $MA bài $K: ĐÃ XONG ($(mg_get "lesson_${K}_url")), bỏ qua (không tạo bài thứ hai)."; exit 0; fi
    for d in $DECKS; do da "deck_${d}_done" || { echo "DỪNG: bộ $d của $MA chưa xong (chạy PHASE=bo KEY=$d trước)." >&2; exit 4; }; done
    FIELD_URL="$FIELD_URL" TOPIC_NAME="$TOPIC" $PW tests/topic-create.spec.ts
    url="$(mg_get "lesson_${K}_url")"; set -- $ATTS
    if [ -z "$url" ]; then
      adopt="$(tsv_url "$COL")"
      if [ -n "$adopt" ]; then      # bài đã tạo từ trước (dot2-bai-hoc.tsv): nhận lại, không tạo mới; tệp đính kèm do kiểm U1 xác nhận
        url="$adopt"; mg_set "lesson_${K}_url" "$url"; xong "lesson_${K}_created"; for ((n = 1; n <= $#; n++)); do xong "lesson_${K}_att_$n"; done
        echo "== $MA bài $K: nhận bài đã có $url (không tạo mới)"
      elif [ -n "$(mg_get "lesson_${K}_start")" ] && chua_force; then
        echo "DỪNG: bài $K của $MA đã bắt đầu tạo từ lần chạy trước mà chưa ghi nhận link (có thể đã có bài dở trên Miwiz)." >&2
        echo "  Kiểm trên Miwiz: bài dở thì xóa, rồi miwiz-guard.sh clear $MA bai-$K và chạy lại." >&2; exit 3
      else
        mg_set "lesson_${K}_start" "$(date +%FT%T)"
        LESSON_TITLE="$TITLE" LESSON_PDF="$OUT/$PDF" LESSON_ATTACH="$OUT/$1" LESSON_DESC="$DESC" \
          LESSON_FIELD="$FIELD" LESSON_TOPIC="$TOPIC" LESSON_PUBLIC=1 DECK_JSON="$OUT/bo-the-${DECKS%% *}.json" \
          $PW tests/lesson-pdf-create.spec.ts | tee "outputs/$MA-lesson-$K.log"
        url="$(grep -o 'Link bài học: https://miwiz.net/[^ ]*' "outputs/$MA-lesson-$K.log" | tail -1 | sed 's/Link bài học: //' || true)"
        [ -n "$url" ] || { echo "Không lấy được link bài $K" >&2; exit 1; }
        mg_set "lesson_${K}_url" "$url"; xong "lesson_${K}_created"; xong "lesson_${K}_att_1"
      fi
    fi
    # tệp đính kèm còn lại: TỪNG TỆP MỘT (tải hai tệp cùng lúc từng làm Miwiz lưu nhầm nội dung), đặt lại Công khai sau mỗi lần lưu
    for ((n = 2; n <= $#; n++)); do
      da "lesson_${K}_att_$n" && continue
      eval "att=\${$n}"
      LESSON_URL="$url" LESSON_ATTACH="$OUT/$att" $PW tests/lesson-pdf-create.spec.ts | tee "outputs/$MA-lesson-$K-att$n.log"
      vis "$url"; xong "lesson_${K}_att_$n"
    done
    for d in $DECKS; do
      da "lesson_${K}_gan_$d" && continue
      LESSON_URL="$url" LESSON_DECK_NAME="$(jname "$d")" $PW tests/lesson-create.spec.ts
      vis "$url"; xong "lesson_${K}_gan_$d"
    done
    vis "$url"; xong "lesson_${K}_done"; echo "Bài $K: $url" ;;
  lien-ket)
    if da lienket_done && chua_force; then echo "== $MA: hai bài ĐÃ liên kết, bỏ qua."; exit 0; fi
    for k in nv doc; do da "lesson_${k}_done" || { echo "DỪNG: bài $k của $MA chưa xong (chạy PHASE=bai KEY=$k trước)." >&2; exit 4; }; done
    URL_NV="$(mg_get lesson_nv_url)"; URL_DOC="$(mg_get lesson_doc_url)"
    # Thư viện "Tài liệu liên quan" chỉ liệt kê bài CÙNG chủ đề: tạm chuyển bài Đọc sang chủ đề Nghe + Viết, liên kết hai chiều, rồi chuyển về. Mỗi bước có dấu để chạy lại thì tiếp tục.
    da lk_moved || { LESSON_URL="$URL_DOC" LESSON_FIELD="$FIELD" LESSON_TOPIC="$TOPIC_NV" VISIBILITY=cong-khai $PW tests/lesson-move.spec.ts; xong lk_moved; }
    da lk_rel1 || { LESSON_URL="$URL_NV" RELATED_TITLE="$TITLE_DOC" $PW tests/lesson-related.spec.ts; vis "$URL_NV"; xong lk_rel1; }
    da lk_rel2 || { LESSON_URL="$URL_DOC" RELATED_TITLE="$TITLE_NV" $PW tests/lesson-related.spec.ts; vis "$URL_DOC"; xong lk_rel2; }
    da lk_back || { LESSON_URL="$URL_DOC" LESSON_FIELD="$FIELD" LESSON_TOPIC="$TOPIC_DOC" VISIBILITY=cong-khai $PW tests/lesson-move.spec.ts; xong lk_back; }
    xong lienket_done; echo "== $MA: đã liên kết hai bài" ;;
  the)
    key="${KEY:?cần KEY=nghe|doc}"
    url="$(mg_get "deck_${key}_url")"; [ -n "$url" ] || { echo "DỪNG: bộ $key của $MA chưa có URL trong trạng thái." >&2; exit 4; }
    if da "verify_${key}_done" && chua_force; then echo "== $MA $key: ĐÃ KIỂM TỪNG THẺ, bỏ qua (FORCE=1 để kiểm lại)"; exit 0; fi
    read -r -a cards <<< "$(jcards "$key")"; n=${#cards[@]}
    last="$(mg_get "verify_${key}_den")"; start=0
    if [ -n "$last" ]; then for ((j = 0; j < n; j++)); do [ "${cards[j]}" = "$last" ] && start=$((j + 1)); done; fi
    fail=0; V="../../../exams/pbt/$MA/vong2"; mkdir -p "$V"
    for ((i = start; i < n; i += VCHUNK)); do
      e=$((i + VCHUNK - 1)); [ "$e" -lt "$n" ] || e=$((n - 1)); a="${cards[i]}"; z="${cards[e]}"
      rf="$V/u1-the-$key-$a.json"; rm -f "$rf"
      echo "== $MA kiểm bộ $key: thẻ $a-$z"
      DECK_URL="$url" DECK_JSON="$OUT/bo-the-$key.json" FROM="$a" TO="$z" RESULT_FILE="$rf" MEDIA_DUMP="$V/miwiz-anh/$key" $PW tests/deck-exam-verify.spec.ts | tee "outputs/$MA-verify-$key.log" \
        || { echo "Đoạn $a-$z bị ngắt: chạy lại đúng lệnh này sẽ tiếp tục từ đoạn này." >&2; exit 1; }
      [ -s "$rf" ] || { echo "Đoạn $a-$z không ghi kết quả ($rf)." >&2; exit 1; }
      if grep -q '"muc": "CHẶN"' "$rf"; then echo "LỖI THẺ ở đoạn $a-$z: xem $rf" >&2; fail=1; fi
      [ "$fail" = 0 ] && mg_set "verify_${key}_den" "$z"
    done
    [ "$fail" = 0 ] || exit 1
    xong "verify_${key}_done"; echo "== $MA bộ $key: ĐÃ KIỂM TỪNG THẺ, đạt" ;;
  kiem)
    V="../../../exams/pbt/$MA/vong2"; mkdir -p "$V"
    EXPECT_ATTACH=dap-an-nghe-viet.pdf,script-nghe.pdf EXPECT_VIS=cong-khai LESSON_URL="$(mg_get lesson_nv_url)" EXPECT_TITLE="$TITLE_NV" LOCAL_DIR="$OUT" \
      DECK_JSONS="$OUT/bo-the-nghe.json,$OUT/bo-the-viet.json" RESULT_FILE="$V/u1-bai-nv.json" $PW tests/exam-u1-lesson.spec.ts
    EXPECT_ATTACH=dap-an-doc.pdf EXPECT_VIS=cong-khai LESSON_URL="$(mg_get lesson_doc_url)" EXPECT_TITLE="$TITLE_DOC" LOCAL_DIR="$OUT" \
      DECK_JSONS="$OUT/bo-the-doc.json" RESULT_FILE="$V/u1-bai-doc.json" $PW tests/exam-u1-lesson.spec.ts
    echo "== $MA kiểm U1 xong. Bộ Viết (4 thẻ loại 1) chưa có spec kiểm từng thẻ: mở bộ thẻ xem tay. Gộp vòng 2: python3 skill/scripts/b9_check_media.py $MA" ;;
  *) echo "PHASE=bo|bai|lien-ket|the|kiem" >&2; exit 2 ;;
esac
