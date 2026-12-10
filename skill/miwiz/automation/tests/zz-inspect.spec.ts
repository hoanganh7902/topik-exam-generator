import { test } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';
// Xóa tệp đính kèm theo tên (REMOVE_NAME) ở trang sửa rồi Hoàn tất. Dùng để sửa tệp lưu sai.
test('remove attachment', async ({ page }) => {
  test.setTimeout(120_000);
  const lp = new LoginPage(page); await lp.goto(); await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  await page.goto(process.env.LESSON_URL!.replace(/\/update$/, '') + '/update'); await page.waitForLoadState('networkidle'); await page.waitForTimeout(3000);
  const row = page.locator('div.group').filter({ has: page.locator('p', { hasText: process.env.REMOVE_NAME! }) }).first();
  await row.hover();
  await row.locator('button').first().click({ force: true });
  await page.waitForTimeout(1000);
  console.log('Còn: ' + await page.getByText(/Thêm file \(\d+\/10\)/).first().innerText());
  await page.getByRole('button', { name: 'Hoàn tất' }).click(); await page.waitForTimeout(7000);
  console.log('✓ đã xóa ' + process.env.REMOVE_NAME);
});
