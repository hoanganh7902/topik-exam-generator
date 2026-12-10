import { test, expect, Page } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { LoginPage } from '../pages/LoginPage';

/**
 * Tạo bộ thẻ cho MỘT ĐỀ THI từ ouput/<mã đề>/bo-the.json (sinh bằng skill/scripts/b10_build_deck.py).
 * Khác flashcard-create.spec.ts: thẻ có thể đính kèm ảnh hoặc audio vào câu hỏi, và có loại 8 "Trắc nghiệm hình ảnh".
 * Kiểm chứng form trên Miwiz thật 2026-12-02: nút "Thêm ảnh/audio" (1 tệp ảnh hoặc audio cho câu hỏi);
 * loại 8: mỗi đáp án một ô "Tải ảnh" (ảnh) và có thể thêm audio.
 *
 * Env bắt buộc: DECK_JSON (đường dẫn bo-the.json). Tệp ảnh/audio trong JSON tính từ thư mục chứa bo-the.json.
 * Env tuỳ chọn: DECK_NAME_OVERRIDE (đổi tên bộ, dùng khi thử), ONLY_CARDS="1,15,40" (chỉ tạo các câu này),
 *               DECK_URL (thêm vào bộ đã có, bỏ bước tạo bộ), START_CAU=<số câu> (bắt đầu từ câu này, dùng khi lần chạy bị ngắt),
 *               SHOT_DIR (thư mục ảnh chụp, mặc định outputs/).
 */
if (!process.env.MIWIZ_USER || !process.env.MIWIZ_PASS) throw new Error('Thiếu MIWIZ_USER hoặc MIWIZ_PASS (automation/.env)');
const JSON_PATH = process.env.DECK_JSON;
if (!JSON_PATH || !fs.existsSync(JSON_PATH)) throw new Error('Thiếu DECK_JSON hoặc không thấy file: ' + JSON_PATH);
const BASE = path.dirname(path.resolve(JSON_PATH));
const deck = JSON.parse(fs.readFileSync(JSON_PATH, 'utf-8')) as {
  deckName: string;
  cards: { cau: number; type: 2 | 8; question: string; answers: { text?: string; image?: string; correct: boolean }[]; audio?: string; image?: string; giai_thich?: string }[];
};
const only = process.env.ONLY_CARDS ? new Set(process.env.ONLY_CARDS.split(',').map(Number)) : null;
const startCau = process.env.START_CAU ? Number(process.env.START_CAU) : 0;
const cards = deck.cards.filter((c) => (!only || only.has(c.cau)) && c.cau >= startCau);
const deckName = process.env.DECK_NAME_OVERRIDE?.trim() || deck.deckName;
const SHOT = process.env.SHOT_DIR ?? 'outputs';
const IMG_ACCEPT = '[accept=".jpg,.jpeg,.png,.gif,.bmp,.webp,.tiff,.svg,.ico,.heic,.heif"]';
const abs = (p: string) => {
  const f = path.join(BASE, p);
  if (!fs.existsSync(f)) throw new Error('Không thấy tệp: ' + f);
  return f;
};

async function attachToQuestion(page: Page, rel: string) {
  const form = page.locator('form#create-flashcard-form');
  await form.getByRole('button', { name: 'Thêm ảnh/audio' }).click();
  await page.waitForTimeout(800);
  const input = form.locator('input[type="file"]').first();
  await input.setInputFiles(abs(rel));
  await page.waitForTimeout(1500);
  // chờ tải xong: nút "Lưu" có thể bị khóa trong lúc tải; chờ mạng yên
  await page.waitForLoadState('networkidle', { timeout: 60_000 }).catch(() => {});
  await page.waitForTimeout(3000);
}

async function addCard(page: Page, c: (typeof cards)[number]) {
  if ((await page.locator('[role="dialog"]').count()) === 0) {
    await page.locator('button:has-text("Thêm thẻ")').click();
    await page.waitForSelector('[role="dialog"]', { timeout: 8_000 });
  }
  await page.waitForTimeout(800);
  const form = page.locator('form#create-flashcard-form');
  await form.locator('select').first().selectOption({ index: c.type === 8 ? 7 : 1 });
  await page.waitForTimeout(1000);
  await form.locator('textarea[name="question"]').fill(c.question);

  if (c.type === 2) {
    for (let i = 0; i < c.answers.length; i++) {
      if (i >= 4) { await form.locator('button:has-text("Thêm đáp án khác")').click(); await page.waitForTimeout(400); }
      await form.locator(`input[name="answers.${i}.answer_text"]`).fill(c.answers[i].text!);
    }
    const ci = c.answers.findIndex((a) => a.correct);
    await form.locator('button[role="radio"]').nth(ci).click();
  } else {
    // loại 8: mặc định 2 đáp án, thêm cho đủ; mỗi đáp án một ảnh
    for (let i = 2; i < c.answers.length; i++) { await form.getByRole('button', { name: 'Thêm đáp án', exact: true }).click(); await page.waitForTimeout(500); }
    for (let i = 0; i < c.answers.length; i++) {
      await form.locator(`input[type="file"]${IMG_ACCEPT}`).nth(i).setInputFiles(abs(c.answers[i].image!));
      await page.waitForTimeout(2500);
    }
    const ci = c.answers.findIndex((a) => a.correct);
    await form.locator('button[role="radio"]').nth(ci).click();
  }
  if (c.audio) await attachToQuestion(page, c.audio);
  else if (c.image) await attachToQuestion(page, c.image);

  if (c.giai_thich) {
    const acc = page.locator('text=Thêm giải thích');
    if ((await acc.count()) > 0) { await acc.first().click(); await page.waitForTimeout(600); }
    const ta = page.locator('textarea[name="explanation.text"]');
    if ((await ta.count()) > 0) await ta.first().fill(c.giai_thich);
    else console.log('  ⚠ Không thấy ô giải thích');
  }
  if (process.env.SHOT_EACH === '1') await page.screenshot({ path: path.join(SHOT, `the-${c.cau}-truoc-luu.png`) });
  const [resp] = await Promise.all([
    page.waitForResponse((r) => r.url().includes('card') && (r.status() === 200 || r.status() === 201), { timeout: 180_000 }),
    page.locator('button[type="submit"]:has-text("Lưu")').click(),
  ]);
  expect(resp.ok()).toBeTruthy();
  console.log(`  ✓ Câu ${c.cau} (loại ${c.type}${c.audio ? ', audio' : ''}${c.image ? ', ảnh' : ''})`);
}

test(`Tạo bộ thẻ đề thi: ${deckName}`, async ({ page }) => {
  test.setTimeout(Math.max(cards.length * 40_000 + 120_000, 240_000));
  fs.mkdirSync(SHOT, { recursive: true });
  const lp = new LoginPage(page);
  await lp.goto();
  await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  let deckUrl = process.env.DECK_URL?.trim();
  if (deckUrl) {
    await page.goto(deckUrl);
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(2500);
    if ((await page.getByText('Bộ thẻ không tồn tại').count()) > 0) throw new Error('Link bộ thẻ sai hoặc đã bị xóa: ' + deckUrl + ' (copy lại link thật từ Miwiz)');
  } else {
    await page.goto('https://miwiz.net/flashcard/my');
    await page.waitForLoadState('networkidle');
    await page.locator('#header-button-add button').click();
    await page.locator('input[name="name"]').fill(deckName);
    await page.locator('button[type="submit"]:has-text("Tạo mới")').click();
    await page.waitForURL('**/flashcard/deck/**', { timeout: 90_000 });
    deckUrl = page.url();
    console.log(`✓ Bộ thẻ "${deckName}" | URL: ${deckUrl}`);
  }
  for (const c of cards) await addCard(page, c);
  await page.screenshot({ path: path.join(SHOT, 'bo-the-sau-khi-tao.png'), fullPage: true });
  console.log(`✅ HOÀN THÀNH: ${cards.length} thẻ | ${deckUrl}`);
});
