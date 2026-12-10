import { test } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';
// CHỈ ĐỌC: in tên và số thẻ của các bộ thẻ theo danh sách DECK_IDS (ngăn bằng dấu phẩy).
test('dò bộ thẻ', async ({ page }) => {
  test.setTimeout(240_000);
  const lp = new LoginPage(page); await lp.goto(); await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  const pencil = 'button:has([class*="pencil"]), button:has([class*="ri-edit"]), button:has([class*="edit-line"])';
  for (const id of (process.env.DECK_IDS ?? '').split(',')) {
    await page.goto(`https://miwiz.net/flashcard/deck/${id}`); await page.waitForLoadState('networkidle'); await page.waitForTimeout(2200);
    const t = (await page.locator('h1').first().textContent().catch(() => ''))?.trim().slice(0, 90);
    console.log(`DECK ${id} | ${t} | thẻ=${Math.max(0, (await page.locator(pencil).count()) - 1)}`);
  }
});
