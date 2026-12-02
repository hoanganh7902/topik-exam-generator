import { test, expect, Page } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { LoginPage } from '../pages/LoginPage';

// ─── Types ──────────────────────────────────────────────────────────────────
type CardT1 = { type: 1; front: string; back: string; note?: string };
type CardT2 = { type: 2; question: string; answers: { text: string; correct: boolean }[] };
type CardT3 = { type: 3; question: string; answer: string; note?: string };
type CardT4 = { type: 4; statement: string; isTrue: boolean };
type CardT5 = { type: 5; question: string; answers: { text: string; correct: boolean }[] };
type CardT6 = { type: 6; question: string; steps: string[] };
type CardT7 = { type: 7; question: string; sentence: string };
type Card = CardT1 | CardT2 | CardT3 | CardT4 | CardT5 | CardT6 | CardT7;

type DeckData = {
  deckName: string;
  cards: Card[];
};

// ─── Cấu hình ──────────────────────────────────────────────────────────────
if (!process.env.MIWIZ_USER || !process.env.MIWIZ_PASS) {
  throw new Error('Thiếu MIWIZ_USER hoặc MIWIZ_PASS — copy automation/.env.example sang automation/.env và điền credentials');
}
const CREDENTIALS = {
  identifier: process.env.MIWIZ_USER,
  password: process.env.MIWIZ_PASS,
};

const DECK_FILE = process.env.DECK_FILE;
if (!DECK_FILE) {
  throw new Error('Thiếu biến môi trường DECK_FILE. Ví dụ: DECK_FILE=my-deck.json npm run create-deck');
}

const dataPath = path.resolve(__dirname, '../data/decks', DECK_FILE);
if (!fs.existsSync(dataPath)) {
  throw new Error(`Không tìm thấy file dữ liệu: ${dataPath}`);
}

const parsed: DeckData = JSON.parse(fs.readFileSync(dataPath, 'utf-8'));
// Chạy thử nhỏ: MAX_CARDS=3 chỉ tạo 3 thẻ đầu, DECK_NAME_OVERRIDE đổi tên bộ thẻ (để thử rồi xoá)
const MAX_CARDS = process.env.MAX_CARDS ? Number(process.env.MAX_CARDS) : undefined;
const deckName = process.env.DECK_NAME_OVERRIDE?.trim() || parsed.deckName;
// Thêm vào bộ thẻ đã có: DECK_URL=<địa chỉ bộ thẻ> bỏ qua bước tạo bộ. START_CARD=2 bắt đầu từ thẻ số 2 (đếm từ 1).
const START_CARD = process.env.START_CARD ? Math.max(1, Number(process.env.START_CARD)) : 1;
const EXISTING_DECK_URL = process.env.DECK_URL?.trim();
const sliced = parsed.cards.slice(START_CARD - 1);
const cards: Card[] = MAX_CARDS ? sliced.slice(0, MAX_CARDS) : sliced;
// ───────────────────────────────────────────────────────────────────────────

// Giải thích (giai_thich) cho mọi loại thẻ: mở accordion "Thêm giải thích" rồi điền textarea explanation.text.
// Loại 1 và 3 đã xử lý riêng bằng field note. Không tìm thấy trường thì ghi cảnh báo, không làm hỏng thẻ.
async function fillExplanation(page: Page, text: string) {
  const accordion = page.locator('text=Thêm giải thích');
  if ((await accordion.count()) > 0) {
    await accordion.first().click();
    await page.waitForTimeout(800);
  }
  const byName = page.locator('textarea[name="explanation.text"]');
  if ((await byName.count()) > 0) {
    await byName.first().click();
    await byName.first().fill(text);
    return true;
  }
  const byPlaceholder = page.locator('textarea[placeholder="Giải thích/ Ghi chú"]');
  if ((await byPlaceholder.count()) > 0) {
    await byPlaceholder.first().click();
    await byPlaceholder.first().fill(text);
    return true;
  }
  console.log('  ⚠ Không tìm thấy trường giải thích cho thẻ này — thẻ vẫn được tạo nhưng thiếu giải thích');
  return false;
}

async function addCard(page: Page, card: Card) {
  // Mở dialog. Miwiz hiện để hộp thoại mở sau khi lưu ("Lưu và tiếp tục"), nên nếu hộp thoại đang mở thì dùng lại, không bấm "Thêm thẻ".
  if ((await page.locator('[role="dialog"]').count()) === 0) {
    await page.locator('button:has-text("Thêm thẻ")').click();
    await page.waitForSelector('[role="dialog"]', { timeout: 8_000 });
  }
  await page.waitForTimeout(800);

  const form = page.locator('form#create-flashcard-form');

  // Chọn loại thẻ (index = type - 1). Luôn chọn rõ ràng vì hộp thoại có thể giữ loại của thẻ trước.
  const typeIndex = card.type - 1;
  {
    const select = form.locator('select').first();
    await select.waitFor({ timeout: 5_000 });
    await select.selectOption({ index: typeIndex });
    await page.waitForTimeout(1000);
  }

  // Điền nội dung theo loại thẻ
  switch (card.type) {
    // ── Loại 1: Nhớ / Quên ──────────────────────────────────────────────────
    case 1: {
      await form.locator('textarea[name="question"]').fill(card.front);
      await form.locator('textarea[name="answers.0.answer_text"]').fill(card.back);
      if (card.note?.trim()) {
        await page.locator('text=Thêm giải thích').first().click();
        const noteTA = page.locator('textarea[placeholder="Giải thích/ Ghi chú"]');
        await noteTA.waitFor({ timeout: 5_000 });
        await noteTA.fill(card.note);
      }
      break;
    }

    // ── Loại 2: Trắc Nghiệm ─────────────────────────────────────────────────
    case 2: {
      await form.locator('textarea[name="question"]').fill(card.question);
      // Mặc định có 4 ô đáp án — thêm nếu cần nhiều hơn
      for (let i = 0; i < card.answers.length; i++) {
        if (i >= 4) {
          await form.locator('button:has-text("Thêm đáp án khác")').click();
          await page.waitForTimeout(500);
        }
        await form.locator(`input[name="answers.${i}.answer_text"]`).fill(card.answers[i].text);
      }
      // Chọn đáp án đúng bằng radio button
      const correctIdx = card.answers.findIndex(a => a.correct);
      if (correctIdx >= 0) {
        await form.locator('button[role="radio"]').nth(correctIdx).click();
      }
      break;
    }

    // ── Loại 3: Tự Luận ──────────────────────────────────────────────────────
    case 3: {
      await form.locator('textarea[name="question"]').fill(card.question);
      await form.locator('textarea[name="answers.0.answer_text"]').fill(card.answer);
      if (card.note?.trim()) {
        await page.locator('text=Thêm giải thích').first().click();
        const noteTA = page.locator('textarea[placeholder="Giải thích/ Ghi chú"]');
        await noteTA.waitFor({ timeout: 5_000 });
        await noteTA.fill(card.note);
      }
      break;
    }

    // ── Loại 4: Đúng / Sai ───────────────────────────────────────────────────
    case 4: {
      await form.locator('textarea[name="question"]').fill(card.statement);
      // Radio index 0 = Đúng, index 1 = Sai
      const radioIdx = card.isTrue ? 0 : 1;
      await form.locator('button[role="radio"]').nth(radioIdx).click();
      break;
    }

    // ── Loại 5: Chọn Nhiều Đáp Án ───────────────────────────────────────────
    case 5: {
      await form.locator('textarea[name="question"]').fill(card.question);
      // Mặc định có 2 ô đáp án — thêm nếu cần nhiều hơn
      for (let i = 0; i < card.answers.length; i++) {
        if (i >= 2) {
          await form.locator('button:has-text("Thêm đáp án khác")').click();
          await page.waitForTimeout(500);
        }
        await form.locator(`input[name="answers.${i}.answer_text"]`).fill(card.answers[i].text);
        if (card.answers[i].correct) {
          await form.locator('button[role="checkbox"]').nth(i).click();
        }
      }
      break;
    }

    // ── Loại 6: Sắp Xếp ──────────────────────────────────────────────────────
    case 6: {
      await form.locator('textarea[name="question"]').fill(card.question);
      // Mặc định có 3 ô bước — thêm nếu cần nhiều hơn
      for (let i = 0; i < card.steps.length; i++) {
        if (i >= 3) {
          await form.locator('button:has-text("Thêm bước")').click();
          await page.waitForTimeout(500);
        }
        await form.locator(`input[name="answers.${i}.answer_text"]`).fill(card.steps[i]);
      }
      break;
    }

    // ── Loại 7: Xếp Từ ───────────────────────────────────────────────────────
    case 7: {
      await form.locator('textarea[name="question"]').fill(card.question);
      await form.locator('textarea[name="answers.0.answer_text"]').fill(card.sentence);
      break;
    }
  }

  // Giải thích cho các loại thẻ khác (L2, L4–L7). Lấy từ giai_thich hoặc note.
  const explanation = ((card as any).giai_thich ?? (card as any).note ?? '').toString().trim();
  if (explanation && card.type !== 1 && card.type !== 3) {
    await fillExplanation(page, explanation);
  }

  // Lưu thẻ
  const [response] = await Promise.all([
    page.waitForResponse(
      r => r.url().includes('card') && r.status() === 200,
      { timeout: 15_000 }
    ),
    page.locator('button[type="submit"]:has-text("Lưu")').click(),
  ]);

  expect(response.ok()).toBeTruthy();

  const label =
    card.type === 1 ? `"${card.front}" / "${card.back}"` :
    card.type === 2 ? `"${card.question}"` :
    card.type === 3 ? `"${card.question}"` :
    card.type === 4 ? `"${card.statement}"` :
    card.type === 5 ? `"${card.question}"` :
    card.type === 6 ? `"${card.question}"` :
    `"${card.question}"`;
  console.log(`  ✓ Loại ${card.type}: ${label}`);
}

// ─── Test ───────────────────────────────────────────────────────────────────
test.describe(`Tạo bộ FlashCard: ${deckName}`, () => {
  test(`Tạo bộ thẻ "${deckName}" với ${cards.length} thẻ (${[...new Set(cards.map(c => c.type))].sort().join(', ')} loại)`, async ({ page }) => {
    // Timeout động: ~12s mỗi thẻ + 60s buffer
    const dynamicTimeout = cards.length * 12_000 + 60_000;
    test.setTimeout(Math.max(dynamicTimeout, 120_000));

    console.log('Bước 1: Đăng nhập...');
    const loginPage = new LoginPage(page);
    await loginPage.goto();
    await loginPage.login(CREDENTIALS.identifier, CREDENTIALS.password);
    console.log('  ✓ Đăng nhập thành công');

    console.log('Bước 2: Vào trang FlashCard...');
    await page.goto('https://miwiz.net/flashcard/my');
    await page.waitForLoadState('networkidle');

    let deckUrl: string;
    if (EXISTING_DECK_URL) {
      console.log(`Bước 3: Thêm vào bộ thẻ đã có: ${EXISTING_DECK_URL}`);
      await page.goto(EXISTING_DECK_URL);
      await page.waitForLoadState('networkidle');
      deckUrl = EXISTING_DECK_URL;
    } else {
      console.log(`Bước 3: Tạo bộ thẻ "${deckName}"...`);
      await page.locator('#header-button-add button').click();

      const nameInput = page.locator('input[name="name"]');
      await nameInput.waitFor({ timeout: 10_000 });
      await nameInput.fill(deckName);

      await page.locator('button[type="submit"]:has-text("Tạo mới")').click();
      await page.waitForURL('**/flashcard/deck/**', { timeout: 20_000 });

      deckUrl = page.url();
      console.log(`  ✓ Bộ thẻ "${deckName}" đã được tạo`);
      console.log(`  URL: ${deckUrl}`);
    }

    for (let i = 0; i < cards.length; i++) {
      console.log(`Bước ${4 + i}: Thêm thẻ ${START_CARD + i}/${parsed.cards.length} (loại ${cards[i].type})...`);
      await addCard(page, cards[i]);
    }

    console.log('\n✅ HOÀN THÀNH!');
    console.log(`   Bộ thẻ: "${deckName}"`);
    console.log(`   URL: ${deckUrl}`);
    console.log(`   Số thẻ: ${cards.length}`);
  });
});
