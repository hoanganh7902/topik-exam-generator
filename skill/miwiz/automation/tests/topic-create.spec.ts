import { test, expect } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';
/** Tạo Chủ đề mới trong một Lĩnh vực. Env: FIELD_URL (trang /study/field/...), TOPIC_NAME. Bỏ qua nếu chủ đề đã có. */
test('tạo chủ đề', async ({ page }) => {
  test.setTimeout(120_000);
  const { FIELD_URL, TOPIC_NAME } = process.env;
  if (!FIELD_URL || !TOPIC_NAME) throw new Error('Cần FIELD_URL và TOPIC_NAME');
  const lp = new LoginPage(page); await lp.goto(); await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  await page.goto(FIELD_URL); await page.waitForLoadState('networkidle'); await page.waitForTimeout(3000);
  if (await page.getByText(TOPIC_NAME, { exact: true }).count()) { console.log('Chủ đề đã có, bỏ qua'); return; }
  await page.getByText('Tạo chủ đề mới').click();
  await page.getByPlaceholder('Nhập tên chủ đề').fill(TOPIC_NAME);
  await page.getByRole('button', { name: 'Tạo mới' }).click();
  await page.waitForTimeout(3500);
  await page.reload(); await page.waitForLoadState('networkidle'); await page.waitForTimeout(2500);
  await expect(page.getByText(TOPIC_NAME, { exact: true }).first()).toBeVisible();
  console.log('✓ Đã tạo chủ đề:', TOPIC_NAME);
});
