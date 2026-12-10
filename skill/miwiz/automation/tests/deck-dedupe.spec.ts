import { test } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';

/**
 * Xóa các thẻ DƯ ở CUỐI một bộ thẻ đề thi (do lần chạy bị lặp). AN TOÀN: thẻ ở vị trí i (>= EXPECT) chỉ bị xóa nếu
 * câu hỏi của nó GIỐNG HỆT câu hỏi của thẻ ở vị trí i-EXPECT (bản sao); khác thì dừng, không xóa gì thêm.
 * Env: DECK_URL, EXPECT (số thẻ đúng của bộ: 30 hoặc 40). Xóa từ thẻ cuối lên. Chỉ dùng cho bộ thẻ của chính các đề PBT-T1.
 */
const norm = (s: string) => s.replace(/\s+/g, ' ').trim();
test('xóa thẻ dư', async ({ page }) => {
  test.setTimeout(900_000);
  const expect = Number(process.env.EXPECT);
  if (!expect) throw new Error('thiếu EXPECT');
  const lp = new LoginPage(page); await lp.goto(); await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  const pencil = 'button:has([class*="pencil"]), button:has([class*="ri-edit"]), button:has([class*="edit-line"])';
  const open = async () => { await page.goto(process.env.DECK_URL!); await page.waitForLoadState('networkidle'); await page.waitForTimeout(2200); };
  const countCards = async () => { let prev = -1, n = 0; for (let i = 0; i < 8; i++) { n = await page.locator(pencil).count(); if (n === prev) break; prev = n; await page.mouse.wheel(0, 6000); await page.waitForTimeout(1000); } return n - 1; };
  const qOf = async (idx: number) => {
    await page.locator(pencil).nth(idx + 1).scrollIntoViewIfNeeded(); await page.locator(pencil).nth(idx + 1).click();
    const dlg = page.locator('[role="dialog"]'); await dlg.locator('textarea[name="question"]').waitFor({ timeout: 15000 }); await page.waitForTimeout(800);
    const q = norm(await dlg.locator('textarea[name="question"]').inputValue()); await page.keyboard.press('Escape'); await page.waitForTimeout(600); return q;
  };
  await open(); let n = await countCards(); console.log(`Trước: ${n} thẻ, đúng là ${expect}`);
  let deleted = 0;
  const MAX = Number(process.env.MAX ?? 12);   // mỗi lần chạy xóa tối đa MAX thẻ (chạy lặp tới khi hết dư)
  while (n > expect && deleted < MAX) {
    const last = n - 1, orig = last - expect;
    if (orig < 0) throw new Error(`thẻ ${last} không có bản gốc để so (n=${n}, expect=${expect})`);
    const qLast = await qOf(last); await open(); await countCards(); const qOrig = await qOf(orig);
    if (qLast !== qOrig) throw new Error(`DỪNG: thẻ ${last + 1} KHÔNG giống thẻ ${orig + 1} (không xóa)`);
    await open(); await countCards();
    const row = page.locator(pencil).nth(last + 1).locator('xpath=ancestor::*[self::div][2]');
    await row.locator('button:has([class*="trash"])').first().click();
    const dlg = page.locator('[role="dialog"]'); await dlg.getByRole('button', { name: /Xóa|Đồng ý|Xác nhận/ }).last().click();
    await page.waitForTimeout(2500); deleted++; await open(); n = await countCards(); console.log(`  đã xóa ${deleted}, còn ${n} thẻ`);
  }
  console.log(`✅ Xong: xóa ${deleted} thẻ dư, bộ còn ${n} thẻ`);
});
