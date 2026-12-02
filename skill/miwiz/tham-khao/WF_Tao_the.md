# WF: Tạo FlashCard tự động trên Miwiz bằng Playwright

---

## Tổng quan

Workflow tự động tạo bộ FlashCard và thêm thẻ trên Miwiz (miwiz.net) bằng Playwright. Mỗi bộ thẻ được mô tả bằng 1 file JSON trong `automation/data/decks/`.

---

## Quy ước đường dẫn (chạy được trên mọi máy)

- Mọi đường dẫn trong file này đều **tính từ thư mục dự án**, tức thư mục chứa `WORKFLOWS/` và `automation/`. Tên và vị trí thư mục này khác nhau tuỳ máy.
- Claude xác định thư mục dự án khi bắt đầu: là thư mục làm việc hiện tại, hoặc lấy bằng `git rev-parse --show-toplevel`. Trong sandbox Cowork thì đó là thư mục dự án được mount. **Không** ghi cứng đường dẫn tuyệt đối kiểu `/Users/<tên>/...` vào file nào.
- Lệnh bash, Python, `node` đều chạy **tại thư mục dự án**, nên đường dẫn tương đối như `automation/data/decks/...` sẽ đúng.
- File `.command` tự tìm thư mục dự án bằng `cd "$(dirname "$0")/automation"`, nên luôn đặt file `.command` ở **thư mục dự án**.

---

## 8 Loại Thẻ trên Miwiz

> 📋 **Nguồn:** Khám phá tự động bằng Playwright ngày 29/04/2026 · Deck: [miwiz.net/flashcard/deck/22915](https://miwiz.net/flashcard/deck/22915)
> ✅ **Cập nhật 05/05/2026:** Script hỗ trợ đầy đủ loại 1–7. Kết quả kiểm thử: [miwiz.net/flashcard/deck/22958](https://miwiz.net/flashcard/deck/22958)

Dropdown **"Loại câu hỏi"** trong form "Tạo thẻ mới" là một native `<select>` với 8 lựa chọn:

| # | Tên loại | Mô tả | Yêu cầu khi tạo | Script hỗ trợ |
|---|----------|-------|-----------------|:-------------:|
| 1 | **Nhớ – Quên** | Flashcard cổ điển lật mặt trước / mặt sau. Người học tự đánh giá nhớ hay quên. | Mặt trước + Mặt sau | ✅ |
| 2 | **Trắc Nghiệm** | Chọn **1 đáp án đúng** trong nhiều lựa chọn (radio button). | Câu hỏi + ≥2 đáp án + đánh dấu 1 đáp án đúng | ✅ |
| 3 | **Tự Luận** | Người học tự nhập câu trả lời dạng văn bản tự do. Phù hợp luyện viết / dịch câu. | Câu hỏi + Đáp án mẫu | ✅ |
| 4 | **Đúng / Sai** | Đưa ra một mệnh đề, người học chọn Đúng hoặc Sai. | Câu hỏi + chọn Đúng/Sai | ✅ |
| 5 | **Chọn Nhiều Đáp Án** | Chọn **≥2 đáp án đúng** (checkbox). Phức tạp hơn trắc nghiệm thường. | Câu hỏi + ≥2 đáp án + đánh dấu ≥1 đáp án đúng | ✅ |
| 6 | **Sắp Xếp** | Sắp xếp các bước / mệnh đề vào đúng thứ tự. Luyện trình tự ngữ pháp. | Câu hỏi + ≥2 bước theo thứ tự | ✅ |
| 7 | **Xếp Từ** | Sắp xếp các từ rời thành câu hoàn chỉnh. Luyện cấu trúc câu tiếng Hàn. | Câu hỏi + câu đầy đủ (hệ thống tự tách từ) | ✅ |
| 8 | **Trắc Nghiệm Hình Ảnh** | Chọn hình ảnh đúng cho câu hỏi. Trực quan, sinh động. | Câu hỏi + ≥2 hình ảnh đáp án | ❌ cần upload ảnh |

**Loại 8 (Hình Ảnh):** Cần upload file ảnh — chưa hỗ trợ tự động. Bỏ qua trong JSON.

### Selector dropdown Loại câu hỏi

```
// Dropdown là native <select>, nằm trong form "Tạo thẻ mới"
// Tìm theo label:
page.locator('text=Loại câu hỏi').locator('../..').locator('select').first()

// Chọn theo tên:
await selectEl.selectOption({ label: '1. Nhớ - quên' });

// Hoặc theo index (0-based):
await selectEl.selectOption({ index: 0 }); // Nhớ - quên
await selectEl.selectOption({ index: 1 }); // Trắc nghiệm
await selectEl.selectOption({ index: 2 }); // Tự luận
await selectEl.selectOption({ index: 3 }); // Đúng sai
await selectEl.selectOption({ index: 4 }); // Chọn nhiều đáp án
await selectEl.selectOption({ index: 5 }); // Sắp xếp
await selectEl.selectOption({ index: 6 }); // Xếp từ
<!-- await selectEl.selectOption({ index: 7 }); // Trắc nghiệm hình ảnh -->
```

> ⚠️ **Quan trọng cho Claude:** KHÔNG chạy Playwright trong sandbox bash — trình duyệt không được cài sẵn ở đó. Phải dùng **computer-use** để chạy trực tiếp trên máy người dùng theo quy trình bên dưới.

---

## Cấu trúc

```
automation/
├── data/
│   └── decks/
│       ├── ten-bo-the.json        ← 1 file = 1 bộ thẻ
│       └── ...
├── tests/
│   ├── flashcard-create.spec.ts   ← Tạo bộ thẻ MỚI
│   ├── add-missing-cards.spec.ts  ← Thêm thẻ vào bộ thẻ ĐÃ TỒN TẠI (dùng khi lần đầu bị timeout)
│   └── edit-card-notes.spec.ts    ← Thêm/sửa phần "Giải thích/Ghi chú" cho thẻ đã tồn tại
├── pages/
│   ├── BasePage.ts
│   └── LoginPage.ts
└── playwright.config.ts
```

---

## QUY TRÌNH TẠO NỘI DUNG TỪ ẢNH (OCR → Bộ thẻ)

> Dùng khi người dùng gửi ảnh chụp trang sách / tài liệu tiếng Hàn và muốn tạo bộ thẻ từ đó.

### Bước 0a — OCR và phân tích nội dung

1. Đọc nội dung từ ảnh (OCR trực tiếp — Claude multimodal, không cần tool).
2. Xác định các yếu tố sau từ nội dung OCR:
   - **Ngữ pháp trọng tâm** (ví dụ: -(으)면서, -(으)면 안 됩니다)
   - **Từ vựng xuất hiện** (ví dụ: 도서관, 박물관, 음악회...)
   - **Trình độ học viên** — suy ra từ cấu trúc và từ vựng trong ảnh (TOPIK I / II / nâng cao)
   - **Mẫu câu / ví dụ** có trong ảnh để dùng làm nội dung thẻ

### Bước 0b — Tạo file bài tập (.md)

Tạo file markdown bài tập đa dạng dựa trên nội dung OCR, bao gồm đủ các loại câu hỏi phù hợp để số hoá:

| Loại bài tập | Mô tả |
|---|---|
| Trắc nghiệm (MCQ) | Chọn 1 đáp án đúng |
| Điền vào chỗ trống | Chia động từ / điền từ phù hợp |
| Sắp xếp câu | Reorder từ thành câu đúng |
| Đúng / Sai | Đánh giá mệnh đề + sửa nếu sai |
| Nối cột | Ghép địa điểm ↔ quy định / từ ↔ nghĩa |
| Dịch câu | Việt → Hàn hoặc Hàn → Việt |

**Quy tắc file:**
- Lưu vào: `automation/data/decks/`
- Phần đầu: bảng **GHI NHỚ NGỮ PHÁP NHANH** + **GIẢI THÍCH NGỮ PHÁP** chi tiết (ý nghĩa, cách chia, ví dụ, lỗi thường gặp)
- Phần cuối: **ĐÁP ÁN** đầy đủ, tách biệt rõ ràng

### Bước 0c — Tạo file JSON bộ thẻ

Từ nội dung bài tập đã soạn, chuyển đổi sang JSON theo schema chuẩn (xem phần dưới).

**Lưu ý bắt buộc:**
- ❌ JSON **không hỗ trợ comments** (`//` hoặc `/* */`) — sẽ gây lỗi `SyntaxError` khi Playwright đọc file
- ✅ Chỉ dùng JSON thuần, không có dòng chú thích
- Tên file: chỉ dùng chữ thường + gạch ngang, không dấu, không khoảng trắng (ví dụ: `ngu-phap-myunse-cam-doan.json`)
- Lưu vào: `automation/data/decks/`

**Tỉ lệ phân bổ loại thẻ khuyến nghị (cho bộ ~20 thẻ):**

| Loại | % | Số thẻ (~20) |
|---|---|---|
| 1 — Nhớ / Quên | 25% | 5 thẻ |
| 2 — Trắc Nghiệm | 20% | 4 thẻ |
| 3 — Tự Luận | 10% | 2 thẻ |
| 4 — Đúng / Sai | 15% | 3 thẻ |
| 5 — Chọn Nhiều | 15% | 3 thẻ |
| 6 — Sắp Xếp | 5% | 1 thẻ |
| 7 — Xếp Từ | 10% | 2 thẻ |

**Ví dụ thực tế (06/05/2026):**
- Ảnh: bài tập ngữ pháp -(으)면서 & -(으)면 안 됩니다 từ sách giáo khoa
- File bài tập: `Bai_tap_면서_면안됩니다.md` → đã chuyển vào `automation/data/decks/`
- File JSON: `ngu-phap-myunse-cam-doan.json` (20 thẻ, 7 loại)
- Kết quả: [miwiz.net/flashcard/deck/22964](https://miwiz.net/flashcard/deck/22964)

---

## QUY TRÌNH CHUẨN CHO CLAUDE (từng bước)

### Bước 1 — Tạo file JSON dữ liệu

Tạo file trong `automation/data/decks/`.

**Tên file:** chỉ dùng chữ thường, gạch ngang, không dấu, không khoảng trắng.

#### Schema đầy đủ (hỗ trợ 7 loại thẻ)

```json
{
  "deckName": "Tên bộ thẻ hiển thị trên Miwiz",
  "cards": [
    // --- Loại 1: Nhớ / Quên ---
    { "type": 1, "front": "안녕하세요", "back": "Xin chào", "note": "Ghi chú tuỳ chọn" },

    // --- Loại 2: Trắc Nghiệm (1 đáp án đúng) ---
    {
      "type": 2,
      "question": "먹다 + -(으)면서 = ?",
      "answers": [
        { "text": "먹으면서", "correct": true },
        { "text": "먹면서",   "correct": false },
        { "text": "먹으면",   "correct": false },
        { "text": "먹이면서", "correct": false }
      ]
    },

    // --- Loại 3: Tự Luận ---
    { "type": 3, "question": "읽다 + -(으)면서 = ?", "answer": "읽으면서", "note": "Ghi chú tuỳ chọn" },

    // --- Loại 4: Đúng / Sai ---
    { "type": 4, "statement": "마시다 + -(으)면서 = 마시면서", "isTrue": true },

    // --- Loại 5: Chọn Nhiều Đáp Án (≥1 đáp án đúng) ---
    {
      "type": 5,
      "question": "Chọn tất cả câu đúng với -(으)면서:",
      "answers": [
        { "text": "음악을 들으면서 운동해요",   "correct": true  },
        { "text": "나는 일하면서 친구는 쉬어요", "correct": false },
        { "text": "밥을 먹으면서 TV를 봐요",    "correct": true  },
        { "text": "어제 공부하면서 졸았어요",    "correct": true  }
      ]
    },

    // --- Loại 6: Sắp Xếp (các bước theo thứ tự đúng) ---
    {
      "type": 6,
      "question": "Sắp xếp các bước chia động từ + -(으)면서:",
      "steps": [
        "Bước 1: Bỏ 다 lấy thân từ",
        "Bước 2: Kiểm tra phụ âm cuối",
        "Bước 3: Thêm -으면서 hoặc -면서"
      ]
    },

    // --- Loại 7: Xếp Từ (nhập câu đầy đủ, hệ thống tự tách) ---
    { "type": 7, "question": "Xếp từ: Vừa uống cà phê vừa đọc sách", "sentence": "커피를 마시면서 책을 읽어요" }
  ]
}
```

#### Bảng field theo từng loại

| Loại | Field bắt buộc | Field tuỳ chọn | Ghi chú |
|------|---------------|----------------|---------|
| 1 | `type`, `front`, `back` | `note` | `note` → mở accordion "Thêm giải thích" |
| 2 | `type`, `question`, `answers[]` (có đúng 1 `correct: true`) | — | Mặc định 4 ô đáp án; nếu `answers` > 4 sẽ tự thêm |
| 3 | `type`, `question`, `answer` | `note` | `answer` = đáp án mẫu |
| 4 | `type`, `statement`, `isTrue` | — | `isTrue: true` → chọn Đúng; `false` → chọn Sai |
| 5 | `type`, `question`, `answers[]` (có ≥1 `correct: true`) | — | Mặc định 2 ô đáp án; nếu `answers` > 2 sẽ tự thêm |
| 6 | `type`, `question`, `steps[]` | — | Mặc định 3 ô bước; nếu `steps` > 3 sẽ tự thêm |
| 7 | `type`, `question`, `sentence` | — | Nhập câu đầy đủ — hệ thống tự tách thành từng từ/chữ |

> **Giải thích cho mọi loại thẻ (L2, L4–L7):** nếu thẻ có field `giai_thich` (hoặc `note`), script `flashcard-create.spec.ts` mở accordion "Thêm giải thích" rồi điền `textarea[name="explanation.text"]` trước khi lưu. Loại 1 và 3 vẫn dùng `note`. Không tìm thấy trường thì in cảnh báo, thẻ vẫn được tạo. **Mới viết, chưa thử trên Miwiz thật**, nên luôn chạy thử 3 thẻ trước (xem bên dưới).
>
> **Biến môi trường để chạy thử:** `MAX_CARDS=3` chỉ tạo 3 thẻ đầu. `DECK_NAME_OVERRIDE="[THỬ] ..."` đổi tên bộ thẻ trên Miwiz mà không sửa file JSON.
>
> **Biến môi trường để thêm thẻ vào bộ đã có** (dùng khi một lần chạy bị ngắt giữa chừng): `DECK_URL=https://miwiz.net/flashcard/deck/<id>` bỏ qua bước tạo bộ, `START_CARD=<số thẻ>` bắt đầu từ thẻ số đó (đếm từ 1), kết hợp `MAX_CARDS` để chia lô. Trước khi chạy lại, mở bộ thẻ trên Miwiz xem đã có mấy thẻ để khỏi trùng.
>
> **Đã kiểm chứng trên Miwiz thật (17/11/2026):** giải thích điền được cho L2, L4, L5, L6, L7 qua `textarea[name="explanation.text"]`. Hộp thoại "Tạo thẻ mới" **giữ mở sau khi lưu** (nút "Lưu và tiếp tục") và che nút "Thêm thẻ", nên script dùng lại hộp thoại đang mở và luôn chọn lại loại thẻ. Khi mở thẻ đã có giải thích để xem, accordion đã tự mở sẵn, không click lại (click sẽ đóng nó).

> 💡 **Mẹo thiết kế nội dung:** Mỗi bộ thẻ nên có đủ loại để học sinh được luyện đa dạng kỹ năng. Gợi ý tỉ lệ: 20–30% loại 1, 20% loại 2, 10% loại 3, 15% loại 4, 15% loại 5, 10% loại 6, 10% loại 7.

---

### Bước 2 — Tính timeout phù hợp

Script tính timeout động tự động (`cards.length × 12000 + 60000`). Không cần chỉ định thủ công trong `.command`.

Ước lượng thời gian thực tế:
- Loại 1, 3, 7: ~6–8 giây/thẻ
- Loại 2, 4, 5, 6: ~8–12 giây/thẻ (có thêm bước chọn đáp án / thêm ô)

Ví dụ: 17 thẻ hỗn hợp → hoàn thành trong ~52 giây.

---

### Bước 3 — Tạo file `.command` để chạy

Tạo file `run-tao-the.command` bằng Write tool:

```bash
#!/bin/bash
cd "$(dirname "$0")/automation" || exit 1   # tự tìm thư mục dự án, chạy được trên mọi máy
echo "=== Bắt đầu tạo bộ thẻ ==="
DECK_FILE=ten-file.json npx playwright test flashcard-create --project=chromium
echo ""
echo "=== HOÀN THÀNH ==="
read -p "Nhấn Enter để đóng..."
rm -- "$0"   # tự xoá file .command này sau khi chạy xong
```

Sau đó dùng bash để chmod +x:
```bash
chmod +x run-tao-the.command   # chạy tại thư mục dự án
```

> ⚠️ **Bắt buộc thêm `rm -- "$0"`** vào cuối file .command — file phải tự xóa sau khi chạy xong để tránh tích tụ rác ở root project.
> ✅ **Không cần `--timeout`** — script đã tính động dựa trên số thẻ (`cards.length × 12000 + 60000`).

---

### Bước 4 — Mở Finder và double-click để chạy

Dùng **computer-use**:
1. `request_access` cho **Finder** (tier: full)
2. Chụp screenshot → click vào cửa sổ Finder
3. Mở **thư mục dự án** (thư mục chứa `WORKFLOWS/` và `automation/`). Nếu chưa thấy trong sidebar: nhấn `Cmd+Shift+G`, dán đường dẫn thư mục dự án, Enter
4. Chuyển sang **List view** (icon thứ 2 trên toolbar)
5. Tìm file `run-tao-the.command` → **double_click**
6. Terminal sẽ tự mở và chạy script

---

### Bước 5 — Theo dõi tiến trình

Dùng `wait` + `screenshot` để theo dõi Terminal:
- Chờ **8 giây** → kiểm tra đăng nhập thành công
- Chờ **30 giây** → kiểm tra tiến độ thẻ
- Chờ thêm **30 giây** → kiểm tra kết quả cuối

Kết quả thành công trông như:
```
✓ Đăng nhập thành công
✓ Bộ thẻ "..." đã được tạo
  URL: https://miwiz.net/flashcard/deck/XXXXX
  ✓ Loại 1: "안녕하세요" / "Xin chào"
  ✓ Loại 2: "먹다 + -(으)면서 = ?"
  ✓ Loại 3: "읽다+ -(으)면서 = ?"
  ✓ Loại 4: "마시다 + -(으)면서 = 마시면서"
  ✓ Loại 5: "Chọn tất cả câu đúng..."
  ✓ Loại 6: "Sắp xếp các bước..."
  ✓ Loại 7: "Xếp từ: Vừa uống cà phê vừa đọc sách"
...
✅ HOÀN THÀNH!
   Bộ thẻ: "..."
   URL: https://miwiz.net/flashcard/deck/XXXXX
   Số thẻ: 17
1 passed (52.5s)
```

---

## THÊM GIẢI THÍCH / GHI CHÚ CHO THẺ ĐÃ TỒN TẠI

> 💡 **Cách ưu tiên:** thêm field `note` (L1, L3) hoặc `giai_thich` (các loại khác) vào JSON ngay từ đầu (xem Bước 1). Section này chỉ dùng khi bộ thẻ đã được tạo trước đó (không có note) và bạn muốn bổ sung sau.

### Cơ chế hoạt động

Mỗi thẻ trên Miwiz có form chỉnh sửa với 3 field:
1. **Mặt trước** — `textarea[placeholder="Mặt trước"]` / `name="question"`
2. **Mặt sau** — `textarea[placeholder="Mặt sau"]` / `name="answers.0.answer_text"`
3. **Giải thích/Ghi chú** — nằm trong accordion **"Thêm giải thích/ghi chú ∨"** ở dưới cùng, cần click để mở trước khi điền. Sau khi mở: `textarea[placeholder="Giải thích/ Ghi chú"]` / `name="explanation.text"`

Nút chỉnh sửa từng thẻ là icon bút chì (pencil). Selector:
```
button:has([class*="pencil"]), button:has([class*="ri-edit"]), button:has([class*="edit-line"])
```
- Index `0` = nút chỉnh sửa **bộ thẻ** (deck-level)
- Index `1` đến `N` = nút chỉnh sửa **từng thẻ** (theo thứ tự xuất hiện trên trang)

### Bước 1 — Chuẩn bị danh sách ghi chú

Xác định `DECK_URL` (dạng `https://miwiz.net/flashcard/deck/XXXXX`) và soạn nội dung ghi chú theo đúng thứ tự thẻ trong bộ thẻ.

### Bước 2 — Tạo file `edit-card-notes.spec.ts`

```typescript
import { test, Page } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';

const CREDENTIALS = {
  identifier: process.env.MIWIZ_USER!,
  password: process.env.MIWIZ_PASS!,
};

const DECK_URL = 'https://miwiz.net/flashcard/deck/XXXXX'; // ← thay ID thực

// Nội dung ghi chú theo đúng thứ tự thẻ (index 0 = thẻ 1, ...)
const CARD_NOTES = [
  'Ví dụ: ... / Ghi chú: ...',
  'Ví dụ: ...',
  // ... thêm cho đủ số thẻ
];

async function editCardNote(page: Page, cardIndex: number, note: string) {
  await page.goto(DECK_URL);
  await page.waitForLoadState('networkidle');
  await page.waitForTimeout(1500);

  const pencilSel = 'button:has([class*="pencil"]), button:has([class*="ri-edit"]), button:has([class*="edit-line"])';
  const pencilBtns = page.locator(pencilSel);
  await pencilBtns.nth(cardIndex).waitFor({ timeout: 10_000 });
  await pencilBtns.nth(cardIndex).click();
  await page.waitForTimeout(1500);

  // Mở accordion "Thêm giải thích/ghi chú"
  await page.locator('text=Thêm giải thích').first().click();
  await page.waitForTimeout(1000);

  // Điền vào textarea ghi chú (textarea thứ 3, sau Mặt trước + Mặt sau)
  const noteTextarea = page.locator('textarea[placeholder="Giải thích/ Ghi chú"]');
  await noteTextarea.click();
  await noteTextarea.fill(note);

  // Lưu
  const [response] = await Promise.all([
    page.waitForResponse(
      r => r.url().includes('card') && (r.status() === 200 || r.status() === 201),
      { timeout: 15_000 }
    ),
    page.locator('button[type="submit"]:has-text("Lưu")').click(),
  ]);
  console.log(`  ✓ Đã lưu thẻ ${cardIndex} (status: ${response.status()})`);
}

test('Thêm ghi chú cho các thẻ', async ({ page }) => {
  test.setTimeout(300_000);
  const loginPage = new LoginPage(page);
  await loginPage.goto();
  await loginPage.login(CREDENTIALS.identifier, CREDENTIALS.password);

  for (let i = 0; i < CARD_NOTES.length; i++) {
    console.log(`\nThẻ ${i + 1}/${CARD_NOTES.length}...`);
    await editCardNote(page, i + 1, CARD_NOTES[i]); // i+1 vì index 0 = deck edit
  }
  console.log('\n✅ Hoàn thành!');
});
```

### Bước 3 — Tính timeout

Mỗi thẻ mất khoảng **20 giây**. Công thức:

```
timeout (ms) = (số_thẻ × 20000) + 60000
```

Ví dụ: 8 thẻ → `(8 × 20000) + 60000 = 220000 ms` → dùng `300000` cho an toàn.

### Bước 4 — Tạo file `.command` và chạy

```bash
#!/bin/bash
cd "$(dirname "$0")/automation" || exit 1   # tự tìm thư mục dự án, chạy được trên mọi máy
echo "=== Thêm ghi chú cho thẻ ==="
npx playwright test edit-card-notes --project=chromium --timeout=300000
echo ""
echo "=== HOÀN THÀNH ==="
read -p "Nhấn Enter để đóng..."
```

chmod +x → double-click qua Finder như Bước 4 trong quy trình tạo thẻ.

### Kết quả thành công

```
✓ Đăng nhập thành công
Thẻ 1/8...
  ✓ Đã mở accordion
  Textarea ghi chú: placeholder="Giải thích/ Ghi chú" name="explanation.text"
  ✓ Đã điền ví dụ
  ✓ Đã lưu thẻ 1 (status: 200)
...
✅ Hoàn thành! Đã bổ sung ví dụ cho cả 8 thẻ.
1 passed (2.2m)
```

---

## XỬ LÝ KHI TEST BỊ TIMEOUT GIỮA CHỪNG

**Triệu chứng:** Terminal hiện `1 failed`, có dòng `Test timeout of XXXXXms exceeded`.

**Cách xác định thẻ nào bị thiếu:**
Đọc file `automation/outputs/test-results/.../error-context.md` — trong phần **Page snapshot** sẽ thấy `X thẻ` (số thẻ hiện có trên trang). Deck URL cũng thấy trong snapshot (`/flashcard/deck/XXXXX`).

**Cách khắc phục — tạo script thêm thẻ còn thiếu:**

1. Tạo file `automation/tests/add-missing-cards.spec.ts`:

```typescript
import { test, Page } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';

const CREDENTIALS = {
  identifier: process.env.MIWIZ_USER!,
  password: process.env.MIWIZ_PASS!,
};

const DECK_URL = 'https://miwiz.net/flashcard/deck/XXXXX'; // ← thay ID thực

const MISSING_CARDS = [
  { front: '집', back: 'Nhà' },      // ← chỉ liệt kê thẻ còn thiếu
  { front: '오다', back: 'Đến / Về' },
];

async function addCard(page: Page, front: string, back: string) {
  await page.locator('button:has-text("Thêm thẻ")').click();
  const frontTextarea = page.locator('textarea[placeholder="Mặt trước"]');
  await frontTextarea.waitFor({ timeout: 10_000 });
  await frontTextarea.fill(front);
  await page.locator('textarea[placeholder="Mặt sau"]').fill(back);
  await Promise.all([
    page.waitForResponse(
      r => r.url().includes('card') && r.status() === 200,
      { timeout: 30_000 }
    ),
    page.locator('button[type="submit"]:has-text("Lưu")').click(),
  ]);
  console.log(`  ✓ Đã lưu thẻ: "${front}" / "${back}"`);
}

test('Thêm thẻ còn thiếu', async ({ page }) => {
  test.setTimeout(120_000);
  const loginPage = new LoginPage(page);
  await loginPage.goto();
  await loginPage.login(CREDENTIALS.identifier, CREDENTIALS.password);
  await page.goto(DECK_URL);
  await page.waitForLoadState('networkidle');
  for (const { front, back } of MISSING_CARDS) {
    await addCard(page, front, back);
  }
  console.log('✅ HOÀN THÀNH!');
});
```

2. Tạo file `run-them-the-con-thieu.command`:
```bash
#!/bin/bash
cd "$(dirname "$0")/automation" || exit 1   # tự tìm thư mục dự án, chạy được trên mọi máy
npx playwright test add-missing-cards --project=chromium --timeout=120000
echo "=== HOÀN THÀNH ===" && read -p "Nhấn Enter để đóng..."
rm -- "$0"   # tự xoá file .command này sau khi chạy xong
```

3. chmod +x → double-click qua Finder như Bước 4 ở trên.

---

## Biến môi trường

| Biến | Bắt buộc | Mặc định | Mô tả |
|---|---|---|---|
| `DECK_FILE` | ✅ | — | Tên file JSON trong `data/decks/` |
| `MIWIZ_USER` | ✅ | — | Email đăng nhập (đặt trong `automation/.env`) |
| `MIWIZ_PASS` | ✅ | — | Mật khẩu (đặt trong `automation/.env`) |

---

## Selector đã xác nhận (KHÔNG thay đổi tuỳ tiện)

> 📋 Được xác nhận bằng script khám phá UI (`explore-card-types.spec.ts`) ngày 05/05/2026.

### Selector chung (mọi loại thẻ)

| Element | Selector |
|---|---|
| Input tài khoản | `input[name="identifier"]` |
| Input mật khẩu | `input[name="password"]` |
| Nút Đăng nhập | `button[type="submit"]:has-text("Đăng nhập")` |
| Nút + tạo bộ thẻ | `#header-button-add button` |
| Input tên bộ thẻ | `input[name="name"]` |
| Nút xác nhận tạo | `button[type="submit"]:has-text("Tạo mới")` |
| Nút thêm thẻ | `button:has-text("Thêm thẻ")` |
| Dialog tạo thẻ | `[role="dialog"]` |
| Form tạo thẻ | `form#create-flashcard-form` |
| Dropdown loại thẻ | `form#create-flashcard-form select` (native `<select>`, chọn bằng `selectOption({ index: 0..6 })`) |
| Nút lưu thẻ | `button[type="submit"]:has-text("Lưu")` |
| Nút chỉnh sửa thẻ (pencil) | `button:has([class*="pencil"]), button:has([class*="ri-edit"]), button:has([class*="edit-line"])` — index 0 = deck, 1..N = từng thẻ |
| Accordion ghi chú | `text=Thêm giải thích` (click để mở/đóng) |
| Textarea giải thích/ghi chú | `textarea[placeholder="Giải thích/ Ghi chú"]` / `name="explanation.text"` |

### Selector theo từng loại thẻ

**Loại 1 – Nhớ / Quên**
```
textarea[name="question"]           → Mặt trước
textarea[name="answers.0.answer_text"] → Mặt sau
```

**Loại 2 – Trắc Nghiệm** (mặc định 4 ô đáp án)
```
textarea[name="question"]                    → Câu hỏi
input[name="answers.0.answer_text"]          → Đáp án 1
input[name="answers.1.answer_text"]          → Đáp án 2
input[name="answers.2.answer_text"]          → Đáp án 3
input[name="answers.3.answer_text"]          → Đáp án 4
button[role="radio"]  nth(N)                 → Chọn đáp án đúng (N = index 0-based)
button:has-text("Thêm đáp án khác")          → Thêm ô đáp án nếu cần > 4
```

**Loại 3 – Tự Luận**
```
textarea[name="question"]              → Câu hỏi
textarea[name="answers.0.answer_text"] → Đáp án mẫu
```

**Loại 4 – Đúng / Sai**
```
textarea[name="question"]    → Mệnh đề (placeholder="Mệnh đề")
button[role="radio"] nth(0)  → Đúng
button[role="radio"] nth(1)  → Sai
```

**Loại 5 – Chọn Nhiều Đáp Án** (mặc định 2 ô đáp án)
```
textarea[name="question"]                    → Câu hỏi
input[name="answers.0.answer_text"]          → Đáp án 1
input[name="answers.1.answer_text"]          → Đáp án 2
button[role="checkbox"] nth(N)               → Tick đáp án đúng (N = index 0-based)
button:has-text("Thêm đáp án khác")          → Thêm ô đáp án nếu cần > 2
```

**Loại 6 – Sắp Xếp** (mặc định 3 ô bước)
```
textarea[name="question"]           → Câu hỏi
input[name="answers.0.answer_text"] → Bước 1 (placeholder="Bước")
input[name="answers.1.answer_text"] → Bước 2
input[name="answers.2.answer_text"] → Bước 3
button:has-text("Thêm bước")        → Thêm bước nếu cần > 3
```

**Loại 7 – Xếp Từ**
```
textarea[name="question"]              → Câu hỏi / gợi ý dịch
textarea[name="answers.0.answer_text"] → Câu đầy đủ (hệ thống tự tách thành từ rời)
  placeholder: "Nếu đáp án là 1 từ thì hệ thống sẽ tách thành các kí tự
               Nếu đáp án gồm nhiều từ thì hệ thống sẽ tách thành các từ riêng biệt"
```

> ⚠️ **Radix UI:** Các nút radio / checkbox trên Miwiz là Radix UI component — render thành `<button role="radio">` và `<button role="checkbox">`. KHÔNG dùng selector `input[type="radio"]` hay `input[type="checkbox"]` để click (chúng bị ẩn). Phải click vào `button[role="radio/checkbox"]`.

---

## Xử lý lỗi thường gặp

### Lỗi: Tên bộ thẻ trùng
**Nguyên nhân:** Bộ thẻ với `deckName` đó đã tồn tại.
**Cách xử lý:** Đổi `deckName` trong JSON, hoặc xóa bộ thẻ cũ trên Miwiz.

### Lỗi: Selector không tìm thấy (Miwiz đổi UI)
**Cách xử lý:** Chạy `--debug` để xem DOM, cập nhật bảng selector bên trên.

### Lỗi: Race condition — thẻ không lưu
**Cách xử lý:** `waitForResponse` timeout đã để ở `30_000` ms. Nếu vẫn lỗi, tăng lên `45_000`.

---

## Checkpoint sau khi hoàn thành

**Tạo bộ thẻ:**
- [ ] Vào `https://miwiz.net/flashcard/my` → thấy bộ thẻ mới
- [ ] Số thẻ hiển thị khớp với `cards.length` trong JSON
- [ ] Click vào bộ thẻ → mặt trước/sau của từng thẻ đúng

**Thêm giải thích/ghi chú:**
- [ ] Vào deck URL → click icon ✏️ trên từng thẻ → mở accordion "Thêm giải thích" → thấy nội dung đã điền
- [ ] Tất cả thẻ đều có status: 200 trong Terminal output
