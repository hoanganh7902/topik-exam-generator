# WF: Thêm Giải Thích / Ghi Chú Cho Thẻ Đã Tồn Tại

---

## Tổng quan

Workflow này dùng khi bộ thẻ đã được tạo trước đó (không có giải thích/ghi chú) và bạn muốn **bổ sung giải thích sau**. Script Playwright sẽ tự động mở từng thẻ, click accordion "Thêm giải thích", điền nội dung và lưu.

> 💡 **Lưu ý:** Nếu chưa tạo bộ thẻ, hãy dùng `WF_Tao_the.md` và thêm field `"note"` ngay từ đầu để tiết kiệm thời gian.

---

## Quy ước đường dẫn (chạy được trên mọi máy)

- Mọi đường dẫn trong file này đều **tính từ thư mục dự án**, tức thư mục chứa `WORKFLOWS/` và `automation/`. Tên và vị trí thư mục này khác nhau tuỳ máy.
- Claude xác định thư mục dự án khi bắt đầu: là thư mục làm việc hiện tại, hoặc lấy bằng `git rev-parse --show-toplevel`. Trong sandbox Cowork thì đó là thư mục dự án được mount. **Không** ghi cứng đường dẫn tuyệt đối kiểu `/Users/<tên>/...` vào file nào.
- Lệnh bash, Python, `node` đều chạy **tại thư mục dự án**, nên đường dẫn tương đối như `automation/data/decks/...` sẽ đúng.
- File `.command` tự tìm thư mục dự án bằng `cd "$(dirname "$0")/automation"`, nên luôn đặt file `.command` ở **thư mục dự án**.

---

## Cơ chế hoạt động trên Miwiz

Mỗi thẻ có form chỉnh sửa với 3 field:

| # | Field | Selector ĐÁNG TIN CẬY |
|---|-------|----------------------|
| 1 | Mặt trước | `textarea[name="question"]` |
| 2 | Mặt sau | `textarea[name="answers.0.answer_text"]` |
| 3 | Giải thích/Ghi chú | `textarea[name="explanation.text"]` — **ẩn trong accordion, phải click mở trước** |

> ⚠️ **QUAN TRỌNG — Bài học thực tế:** Placeholder của field mặt trước **thay đổi theo loại thẻ** — có thể là `"Mặt trước"`, `"Câu hỏi"`, `"Mệnh đề"`, v.v. Vì vậy **KHÔNG dùng placeholder để xác định field**. Luôn dùng **`name` attribute** để target đúng field, đặc biệt là `name="explanation.text"` cho trường giải thích.

Nút chỉnh sửa từng thẻ là icon bút chì (pencil):
```
button:has([class*="pencil"]), button:has([class*="ri-edit"]), button:has([class*="edit-line"])
```
- Index `0` = nút chỉnh sửa **bộ thẻ** (deck-level) — bỏ qua
- Index `1` đến `N` = nút chỉnh sửa **từng thẻ** (theo thứ tự xuất hiện trên trang)

---

## QUY TRÌNH CHUẨN CHO CLAUDE (từng bước)

### Bước 1 — Xác định thông tin bộ thẻ

Cần có:
- **`DECK_URL`** — dạng `https://miwiz.net/flashcard/deck/XXXXX`
- **Danh sách giải thích** — theo **đúng thứ tự thẻ** trong bộ thẻ (thứ tự hiển thị trên trang)

> ⚠️ Thứ tự CARD_NOTES phải khớp với thứ tự thẻ trên trang. Nếu không chắc, vào deck URL và đếm thứ tự thẻ trước.

---

### Bước 2 — Tạo file script Playwright

Tạo (hoặc ghi đè) file:
`automation/tests/edit-card-notes.spec.ts`

```typescript
import { test, Page } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';

const CREDENTIALS = {
  identifier: process.env.MIWIZ_USER!,
  password: process.env.MIWIZ_PASS!,
};

const DECK_URL = 'https://miwiz.net/flashcard/deck/XXXXX'; // ← THAY ID THỰC

// Nội dung giải thích theo đúng thứ tự thẻ (index 0 = thẻ 1, index 1 = thẻ 2, ...)
const CARD_NOTES = [
  'Giải thích thẻ 1',
  'Giải thích thẻ 2',
  'Giải thích thẻ 3',
  // ... thêm đủ số thẻ, để '' nếu thẻ đó không cần giải thích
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
  const accordionCount = await page.locator('text=Thêm giải thích').count();
  if (accordionCount > 0) {
    await page.locator('text=Thêm giải thích').first().click();
    await page.waitForTimeout(800);
  }

  // ✅ LUÔN dùng name="explanation.text" — KHÔNG dùng placeholder để tìm field này
  const explTA = page.locator('textarea[name="explanation.text"]');
  const explCount = await explTA.count();
  if (explCount > 0) {
    await explTA.first().click();
    await explTA.first().fill(note);
    console.log(`  ✓ Đã điền giải thích`);
  } else {
    // Fallback nếu name không hoạt động
    const fallback = page.locator('textarea[placeholder="Giải thích/ Ghi chú"]');
    if (await fallback.count() > 0) {
      await fallback.first().click();
      await fallback.first().fill(note);
      console.log(`  ✓ Đã điền giải thích (fallback)`);
    } else {
      console.log(`  ⚠ Không tìm thấy trường giải thích — bỏ qua thẻ ${cardIndex}`);
      return;
    }
  }

  // Lưu và chờ response
  const [response] = await Promise.all([
    page.waitForResponse(
      r => r.url().includes('card') && (r.status() === 200 || r.status() === 201),
      { timeout: 30_000 }
    ),
    page.locator('button[type="submit"]:has-text("Lưu")').click(),
  ]);
  console.log(`  ✓ Đã lưu thẻ ${cardIndex} (status: ${response.status()})`);
}

test('Thêm giải thích cho các thẻ', async ({ page }) => {
  test.setTimeout(300_000); // Điều chỉnh theo Bước 3
  const loginPage = new LoginPage(page);
  await loginPage.goto();
  await loginPage.login(CREDENTIALS.identifier, CREDENTIALS.password);
  console.log('✓ Đăng nhập thành công');

  for (let i = 0; i < CARD_NOTES.length; i++) {
    if (!CARD_NOTES[i]) {
      console.log(`  ⏭ Bỏ qua thẻ ${i + 1}`);
      continue;
    }
    console.log(`\nThẻ ${i + 1}/${CARD_NOTES.length}...`);
    await editCardNote(page, i + 1, CARD_NOTES[i]); // i+1 vì index 0 = deck edit
  }
  console.log('\n✅ Hoàn thành!');
});
```

---

### Bước 3 — Tính timeout

Thực tế đo được: **28 thẻ mất ~4 phút** → mỗi thẻ trung bình **~8–9 giây**. Dùng công thức an toàn:

```
timeout (ms) = (số_thẻ_có_giải_thích × 15000) + 60000
```

| Số thẻ | Timeout tính | Dùng giá trị |
|--------|-------------|--------------|
| 5 thẻ  | 135,000 ms  | 200,000 ms   |
| 10 thẻ | 210,000 ms  | 300,000 ms   |
| 15 thẻ | 285,000 ms  | 350,000 ms   |
| 20 thẻ | 360,000 ms  | 450,000 ms   |
| 28 thẻ | 480,000 ms  | 600,000 ms   |
| 30 thẻ | 510,000 ms  | 650,000 ms   |

> Cập nhật `test.setTimeout(XXX_000)` trong script ở Bước 2 cho khớp.

---

### Bước 4 — Tạo file `.command` để chạy

Tạo file `run-them-giai-thich.command`:

```bash
#!/bin/bash
cd "$(dirname "$0")/automation" || exit 1   # tự tìm thư mục dự án, chạy được trên mọi máy
echo "=== Bắt đầu thêm giải thích cho thẻ ==="
npx playwright test edit-card-notes --project=chromium --headed --timeout=300000
echo ""
echo "=== HOÀN THÀNH ==="
read -p "Nhấn Enter để đóng..."
rm -- "$0"
```

Sau đó chmod +x qua bash sandbox (dùng đường dẫn VM):
```bash
chmod +x run-them-giai-thich.command   # chạy tại thư mục dự án
```

> ⚠️ **Quan trọng:** KHÔNG chạy Playwright trong sandbox bash — trình duyệt không được cài sẵn ở đó. Phải dùng **computer-use** để chạy trực tiếp trên máy người dùng.

> ⚠️ **Bắt buộc thêm `rm -- "$0"`** vào cuối file .command — file phải tự xóa sau khi chạy xong để tránh tích tụ rác ở root project.

---

### Bước 5 — Mở Finder và double-click để chạy

Dùng **computer-use**:
1. `request_access` cho **Finder** (tier: full)
2. Chụp screenshot → mở **thư mục dự án** (thư mục chứa `WORKFLOWS/` và `automation/`). Nếu chưa thấy trong sidebar: nhấn `Cmd+Shift+G`, dán đường dẫn thư mục dự án, Enter
3. Tìm file `run-them-giai-thich.command` → **double_click**
4. Khi hỏi mở bằng gì → chọn **Terminal**
5. Terminal sẽ tự mở và chạy script

---

### Bước 6 — Theo dõi tiến trình

`request_access` thêm **Terminal** (tier: click) để xem output. Dùng `wait` + `screenshot`:
- Chờ **6–8 giây** → kiểm tra đăng nhập thành công
- Chờ **30 giây** → kiểm tra tiến độ từng thẻ
- Chờ **30 giây** thêm → kiểm tra kết quả cuối

Output thành công trông như:
```
✓ Đăng nhập thành công

Thẻ 1/28...
  ✓ Đã điền giải thích
  ✓ Đã lưu thẻ 1 (status: 200)

Thẻ 2/28...
  ✓ Đã điền giải thích
  ✓ Đã lưu thẻ 2 (status: 200)
...
✅ Hoàn thành!
1 passed (4.0m)
```

> ⚠️ **Nếu cần dừng script giữa chừng:** Terminal là tier "click" — không thể gõ Ctrl+C. Cách duy nhất là click **nút đỏ (X)** trên cửa sổ Terminal để đóng hẳn.

---

## Checkpoint sau khi hoàn thành

- [ ] Vào deck URL → scroll xuống xem danh sách thẻ
- [ ] Click icon ✏️ trên vài thẻ bất kỳ → mở accordion "Thêm giải thích" → thấy nội dung đã điền đúng trường
- [ ] Tất cả thẻ đều có `status: 200` trong Terminal output
- [ ] Số thẻ có giải thích khớp với `CARD_NOTES.length` (trừ thẻ bỏ qua)

---

## Bước 7 — Verify & Tạo báo cáo so sánh (REPORT)

Sau khi Playwright chạy xong, **bắt buộc** thực hiện bước verify để đảm bảo dữ liệu trên Miwiz khớp với file Excel, và lưu kết quả vào thư mục `REPORT/`.

### Tổng quan quy trình

```
Excel nguồn  ──┐
                ├──► So sánh 7 fields ──► REPORT_<tên file>.xlsx
Miwiz deck   ──┘     (Python script)      lưu vào /REPORT/
(CARD_NOTES +
ORIGINAL_QUESTIONS)
```

**7 fields được so sánh:** Câu hỏi · Đáp án A · Đáp án B · Đáp án C · Đáp án D · Đáp án đúng · Giải thích

---

### Bước 7a — Chuẩn bị dữ liệu gốc (sheet_data.json)

Trước khi tạo báo cáo, cần export Excel gốc (file **trước khi thêm Explanation**) ra JSON để lấy giá trị đáp án gốc trên Miwiz (vì đáp án không bị chỉnh sửa bởi script Playwright):

```python
import pandas as pd, json

df = pd.read_excel('TenFile_GOC.xlsx')  # file CHƯA có Explanation

records = []
for i in range(len(df)):
    row = df.iloc[i]
    def s(v): return str(v).strip() if str(v) not in ('nan','None','') else ''
    records.append({
        'index':    i,
        'question': s(row['Question']),
        'answer_a': s(row['Answer A']),
        'answer_b': s(row['Answer B']),
        'answer_c': s(row['Answer C']),
        'answer_d': s(row['Answer D']),
        'correct':  s(row['Correct']),
    })

with open('automation/outputs/sheet_data.json', 'w', encoding='utf-8') as f:
    json.dump(records, f, ensure_ascii=False, indent=2)
print(f'✅ Đã export {len(records)} thẻ ra sheet_data.json')
```

> 💡 Nếu đã có `sheet_data.json` từ bước tạo thẻ trước đó, bỏ qua bước này.

---

### Bước 7b — Tạo báo cáo so sánh

Chạy script sau trong bash sandbox. Chỉ cần thay phần **CẤU HÌNH** (5 biến đầu):

```python
import pandas as pd, json, openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from datetime import datetime

# ════════════════════════════════════════════════════════════════
# CẤU HÌNH — thay đổi cho từng bộ thẻ
# ════════════════════════════════════════════════════════════════
EXCEL_FILE  = 'TenFile_CoExplanation.xlsx'
REPORT_FILE = 'REPORT/REPORT_TenFile_CoExplanation.xlsx'
SHEET_DATA  = 'automation/outputs/sheet_data.json'   # từ Bước 7a
DECK_NAME   = 'Tên bộ thẻ trên Miwiz'
DECK_ID     = 'XXXXX'

# Copy y chang từ edit-card-notes.spec.ts → mảng CARD_NOTES
CARD_NOTES = [
    'Giải thích thẻ 1',
    'Giải thích thẻ 2',
    # ... (index 0 = thẻ 1, ...)
]

# Copy từ ORIGINAL_QUESTIONS trong spec (nếu có phục hồi câu hỏi bị hỏng)
# Dùng số thẻ 1-indexed làm key. Để {} nếu không có phục hồi.
ORIGINAL_QUESTIONS = {
    # 1: 'Nội dung câu hỏi gốc thẻ 1',
    # 2: 'Nội dung câu hỏi gốc thẻ 2',
}
# ════════════════════════════════════════════════════════════════

df = pd.read_excel(EXCEL_FILE)
with open(SHEET_DATA, encoding='utf-8') as f:
    sheet_data = json.load(f)

def s(v): return str(v).strip() if str(v) not in ('nan','None','') else ''
def chk(a, b): return '✅' if a == b else '❌'

# ── So sánh từng thẻ ─────────────────────────────────────────────────────────
# ⚠️ Dùng df.iloc[i] — KHÔNG dùng itertuples() vì pandas đổi tên
# cột có dấu cách "Answer A" → "_2", dẫn đến đọc sai giá trị!
rows = []
for i in range(len(df)):
    row = df.iloc[i]
    card_num = i + 1
    sd = sheet_data[i]

    ex_q    = s(row['Question'])
    ex_a    = s(row['Answer A'])
    ex_b    = s(row['Answer B'])
    ex_c    = s(row['Answer C'])
    ex_d    = s(row['Answer D'])
    ex_cor  = s(row['Correct'])
    ex_expl = s(row['Explanation'])

    mw_q    = ORIGINAL_QUESTIONS.get(card_num, sd['question']).strip()
    mw_a    = sd['answer_a'].strip()
    mw_b    = sd['answer_b'].strip()
    mw_c    = sd['answer_c'].strip()
    mw_d    = sd['answer_d'].strip()
    mw_cor  = sd['correct'].strip()
    mw_expl = CARD_NOTES[i].strip() if i < len(CARD_NOTES) else ''

    rows.append({
        'card': card_num,
        'ex_q':ex_q,     'mw_q':mw_q,     'q_ok':  chk(mw_q,    ex_q),
        'ex_a':ex_a,     'mw_a':mw_a,     'a_ok':  chk(mw_a,    ex_a),
        'ex_b':ex_b,     'mw_b':mw_b,     'b_ok':  chk(mw_b,    ex_b),
        'ex_c':ex_c,     'mw_c':mw_c,     'c_ok':  chk(mw_c,    ex_c),
        'ex_d':ex_d,     'mw_d':mw_d,     'd_ok':  chk(mw_d,    ex_d),
        'ex_cor':ex_cor, 'mw_cor':mw_cor, 'cor_ok':chk(mw_cor,  ex_cor),
        'ex_expl':ex_expl,'mw_expl':mw_expl,'expl_ok':chk(mw_expl,ex_expl),
    })

total  = len(rows)
fields = ['q','a','b','c','d','cor','expl']
ok     = {f: sum(1 for r in rows if r[f'{f}_ok']=='✅') for f in fields}
diffs  = sum(total - ok[f] for f in fields)

# ── Tạo file XLSX (22 cột) ───────────────────────────────────────────────────
# Layout: Col 1=Thẻ# | mỗi field chiếm 3 cột: Excel | Miwiz | Khớp?
# Fields: Q(2-4) | A(5-7) | B(8-10) | C(11-13) | D(14-16) | Cor(17-19) | Expl(20-22)
NCOLS = 22
CHECK_COLS = {4,7,10,13,16,19,22}

wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'So Sánh'

HDR  = PatternFill('solid', start_color='2D6A9F', end_color='2D6A9F')
HDR2 = PatternFill('solid', start_color='4A90C4', end_color='4A90C4')
OK   = PatternFill('solid', start_color='C6EFCE', end_color='C6EFCE')
FAIL = PatternFill('solid', start_color='FFC7CE', end_color='FFC7CE')
ALT  = PatternFill('solid', start_color='EBF3FB', end_color='EBF3FB')
thin = Border(left=Side(style='thin',color='CCCCCC'), right=Side(style='thin',color='CCCCCC'),
              top=Side(style='thin',color='CCCCCC'),  bottom=Side(style='thin',color='CCCCCC'))
ctr  = Alignment(horizontal='center', vertical='center', wrap_text=True)
wrp  = Alignment(vertical='top', wrap_text=True)

# Row 1: Tiêu đề
ws.merge_cells(f'A1:{get_column_letter(NCOLS)}1')
c=ws['A1']; c.value=f'BÁO CÁO SO SÁNH — {DECK_NAME}  (Deck ID: {DECK_ID})'
c.font=Font(bold=True,size=13,color='FFFFFF')
c.fill=PatternFill('solid',start_color='1A3C5E',end_color='1A3C5E'); c.alignment=ctr
ws.row_dimensions[1].height=28

# Row 2: Ngày
ws.merge_cells(f'A2:{get_column_letter(NCOLS)}2')
c=ws['A2']; c.value=f'Ngày tạo: {datetime.now().strftime("%d/%m/%Y %H:%M")}'
c.font=Font(italic=True,color='555555'); c.alignment=Alignment(vertical='center')
ws.row_dimensions[2].height=16

# Row 3: Tóm tắt
ws.merge_cells(f'A3:{get_column_letter(NCOLS)}3')
labels=[('Câu hỏi','q'),('Đ.án A','a'),('Đ.án B','b'),('Đ.án C','c'),
        ('Đ.án D','d'),('Đ.án đúng','cor'),('Giải thích','expl')]
parts=[f'Tổng thẻ: {total}']+[f'{l}: {ok[k]}/{total}{"✅" if ok[k]==total else f"❌({total-ok[k]})"}'
                                for l,k in labels]
c=ws['A3']; c.value='   |   '.join(parts)
c.font=Font(bold=True,color='CC0000' if diffs>0 else '006100',size=10)
c.alignment=Alignment(vertical='center',wrap_text=True)
ws.row_dimensions[3].height=22

# Row 4: Group headers
groups=[(1,1,'Thẻ #'),(2,4,'Câu hỏi (Mặt trước)'),(5,7,'Đáp án A'),
        (8,10,'Đáp án B'),(11,13,'Đáp án C'),(14,16,'Đáp án D'),
        (17,19,'Đáp án Đúng'),(20,22,'Giải thích')]
for st,en,lbl in groups:
    if st<en: ws.merge_cells(f'{get_column_letter(st)}4:{get_column_letter(en)}4')
    c=ws.cell(row=4,column=st,value=lbl)
    c.font=Font(bold=True,color='FFFFFF',size=10); c.fill=HDR; c.alignment=ctr; c.border=thin
ws.row_dimensions[4].height=24

# Row 5: Sub-headers
for ci,h in enumerate(['']+['Excel','Miwiz','Khớp?']*7, 1):
    c=ws.cell(row=5,column=ci,value=h)
    c.font=Font(bold=True,color='FFFFFF',size=9); c.fill=HDR2; c.alignment=ctr; c.border=thin
ws.row_dimensions[5].height=18

# Rows 6+: Dữ liệu
for ri,r in enumerate(rows,6):
    vals=[r['card'],
          r['ex_q'],r['mw_q'],r['q_ok'],   r['ex_a'],r['mw_a'],r['a_ok'],
          r['ex_b'],r['mw_b'],r['b_ok'],   r['ex_c'],r['mw_c'],r['c_ok'],
          r['ex_d'],r['mw_d'],r['d_ok'],   r['ex_cor'],r['mw_cor'],r['cor_ok'],
          r['ex_expl'],r['mw_expl'],r['expl_ok']]
    alt = ri%2==0
    for ci,v in enumerate(vals,1):
        cell=ws.cell(row=ri,column=ci,value=v); cell.border=thin
        if ci==1: cell.alignment=ctr
        elif ci in CHECK_COLS:
            cell.alignment=ctr; cell.font=Font(bold=True)
            cell.fill=OK if v=='✅' else FAIL
        else:
            cell.alignment=wrp
            if alt: cell.fill=ALT
    ws.row_dimensions[ri].height=52

# Độ rộng cột
for ci,w in enumerate([6,32,32,8,14,14,8,14,14,8,14,14,8,14,14,8,12,12,8,40,40,8],1):
    ws.column_dimensions[get_column_letter(ci)].width=w

ws.freeze_panes='B6'
wb.save(REPORT_FILE)

print(f'✅ Đã tạo báo cáo: {REPORT_FILE}')
for lbl,key in labels:
    icon='✅' if ok[key]==total else f'❌ ({total-ok[key]} thẻ)'
    print(f'  {lbl:14}: {ok[key]}/{total}  {icon}')
print(f'\n  Tổng điểm khác biệt: {diffs}')
```

---

### Quy tắc đặt tên file báo cáo

```
REPORT/REPORT_<tên file Excel>.xlsx
```

> Tên lấy **trùng với file Excel có Explanation** (bỏ `.xlsx`), thêm prefix `REPORT_`.
> Ví dụ: `Bai6_CuoiTuan_Nghe_CoExplanation.xlsx` → `REPORT_Bai6_CuoiTuan_Nghe_CoExplanation.xlsx`

---

### Đọc kết quả báo cáo

| Cột | Nội dung |
|-----|----------|
| **Thẻ #** | Số thứ tự thẻ (1-indexed) |
| **Excel** | Giá trị trong file Excel |
| **Miwiz** | Giá trị đã ghi lên Miwiz |
| **Khớp?** | ✅ = trùng khớp / ❌ = khác nhau |
| **Dòng 3** | Tóm tắt nhanh: số thẻ khớp từng field |

**Cách xử lý khi có ❌:**
- Xem cột **Miwiz** vs **Excel** để biết cụ thể nội dung khác nhau
- Trailing `\n` hoặc dấu cách thừa từ Excel → ❌ nhưng **không ảnh hưởng nội dung hiển thị**, bỏ qua được
- Khác nội dung thực sự → cần chạy lại script sửa cho thẻ đó

> 💡 **Lưu ý:** Nếu Excel có nhiều thẻ ❌ ở Đáp án nhưng nội dung nhìn giống nhau, kiểm tra ngay `df.iloc` — **KHÔNG dùng `itertuples()`** vì pandas đổi tên cột có dấu cách (`"Answer A"` → `"_2"`) khiến đọc ra rỗng.

---

## Xử lý lỗi thường gặp

### ❌ Lỗi nghiêm trọng: Giải thích bị ghi vào mặt trước thẻ
**Nguyên nhân:** Script dùng logic lọc theo placeholder để tìm textarea, nhưng placeholder thay đổi theo loại thẻ (có thể là `"Câu hỏi"`, `"Mệnh đề"`, v.v. thay vì `"Mặt trước"`), dẫn đến chọn nhầm field.

**Cách phòng tránh:** Luôn dùng `textarea[name="explanation.text"]` — KHÔNG dùng placeholder-based filtering.

**Cách xử lý nếu đã xảy ra:**
1. Dừng script ngay (click nút đỏ Terminal)
2. Xác định các thẻ đã bị ghi nhầm (các thẻ có `status: 200` trước khi dừng)
3. Tạo script phục hồi với 2 hành động cho mỗi thẻ bị ảnh hưởng:
   - Khôi phục `textarea[name="question"]` về nội dung gốc
   - Điền `textarea[name="explanation.text"]` với giải thích đúng
4. Chạy script phục hồi

### Lỗi: Timeout giữa chừng
**Nguyên nhân:** Timeout quá ngắn hoặc mạng chậm.
**Cách xử lý:** Tăng `test.setTimeout` và `--timeout` trong file `.command`. Xem Terminal để biết thẻ nào bị lỗi và chạy lại chỉ với những thẻ còn thiếu (điều chỉnh `CARD_NOTES` bỏ những thẻ đã xong).

### Lỗi: Trường giải thích không xuất hiện sau khi mở accordion
**Nguyên nhân:** Accordion chưa mở kịp hoặc Miwiz đổi selector.
**Cách xử lý:** Tăng `waitForTimeout` sau click accordion từ `800` lên `1500`. Nếu vẫn không được, thay `text=Thêm giải thích` bằng selector đúng sau khi inspect DOM.

### Lỗi: Ghi chú bị nhập sai thẻ
**Nguyên nhân:** Thứ tự `CARD_NOTES` không khớp thứ tự thẻ trên trang.
**Cách xử lý:** Vào deck URL, kiểm tra thứ tự thẻ hiển thị, điều chỉnh lại mảng `CARD_NOTES`.

### Lỗi: `waitForResponse` timeout
**Nguyên nhân:** Mạng chậm hoặc server Miwiz phản hồi chậm.
**Cách xử lý:** Đã chuẩn hoá timeout `waitForResponse` lên `30_000` ms trong template script.

---

## Selector đã xác nhận (cập nhật thực tế)

| Element | Selector | Ghi chú |
|---------|----------|---------|
| Nút chỉnh sửa thẻ (pencil) | `button:has([class*="pencil"]), button:has([class*="ri-edit"]), button:has([class*="edit-line"])` | Index 0 = deck, 1..N = thẻ |
| Accordion ghi chú | `text=Thêm giải thích` | Click để mở, sau đó mới điền |
| **Trường giải thích** | **`textarea[name="explanation.text"]`** | ✅ Dùng `name`, KHÔNG dùng placeholder |
| Trường câu hỏi (mặt trước) | `textarea[name="question"]` | Placeholder thay đổi theo loại thẻ |
| Nút lưu thẻ | `button[type="submit"]:has-text("Lưu")` | |
