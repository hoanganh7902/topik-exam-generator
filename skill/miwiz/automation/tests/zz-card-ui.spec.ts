import { test } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';
// CHỈ ĐỌC: in các nút trong hộp thoại sửa thẻ thứ IDX (0 = thẻ đầu) của DECK_URL để tìm nút xóa thẻ. Không bấm gì.
test('xem giao diện thẻ', async ({ page }) => {
  test.setTimeout(120_000);
  const lp = new LoginPage(page); await lp.goto(); await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  await page.goto(process.env.DECK_URL!); await page.waitForLoadState('networkidle'); await page.waitForTimeout(2500);
  const pencil = 'button:has([class*="pencil"]), button:has([class*="ri-edit"]), button:has([class*="edit-line"])';
  const idx = Number(process.env.IDX ?? 31);
  await page.locator(pencil).nth(idx + 1).scrollIntoViewIfNeeded(); await page.locator(pencil).nth(idx + 1).click();
  const dlg = page.locator('[role="dialog"]'); await dlg.waitFor(); await page.waitForTimeout(1500);
  console.log('Q=' + (await dlg.locator('textarea[name="question"]').inputValue()).slice(0, 80));
  console.log('DLG_BUTTONS=' + JSON.stringify(await dlg.locator('button').evaluateAll(bs => bs.map(b => ({ t: b.textContent?.trim().slice(0, 30), c: (b.querySelector('i,svg')?.getAttribute('class') ?? '').slice(0, 40) })))));
  await page.keyboard.press('Escape');
  const row = page.locator(pencil).nth(idx + 1).locator('xpath=ancestor::*[self::div][2]');
  console.log('ROW_BUTTONS=' + JSON.stringify(await row.locator('button').evaluateAll(bs => bs.map(b => ({ t: b.textContent?.trim().slice(0, 30), c: (b.querySelector('i,svg')?.getAttribute('class') ?? '').slice(0, 40) })))));
});
