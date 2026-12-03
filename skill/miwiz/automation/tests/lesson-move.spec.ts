import { test, expect } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';
/** Đổi Lĩnh vực, Chủ đề và chế độ hiển thị của bài học đã có. Env: LESSON_URL, LESSON_FIELD, LESSON_TOPIC, VISIBILITY=rieng-tu|cong-khai */
test('chuyển bài học', async ({ page }) => {
  test.setTimeout(150_000);
  const { LESSON_URL, LESSON_FIELD, LESSON_TOPIC, VISIBILITY } = process.env;
  if (!LESSON_URL || !LESSON_FIELD || !LESSON_TOPIC || !['rieng-tu', 'cong-khai'].includes(VISIBILITY ?? '')) throw new Error('Thiếu biến môi trường');
  const lp = new LoginPage(page); await lp.goto(); await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  const base = LESSON_URL.replace(/\/update\/?$/, '');
  await page.goto(base + '/update'); await page.waitForLoadState('networkidle'); await page.waitForTimeout(3500);
  await page.getByRole('combobox').filter({ hasText: 'LĨNH VỰC' }).click();
  await page.getByRole('option', { name: LESSON_FIELD, exact: true }).click(); await page.waitForTimeout(1500);
  await page.locator('button, [role=combobox]').filter({ hasText: 'CHỦ ĐỀ' }).first().click();
  await page.getByRole('option', { name: LESSON_TOPIC, exact: true }).click(); await page.waitForTimeout(800);
  await page.getByRole('radio').nth(VISIBILITY === 'rieng-tu' ? 0 : 1).click(); await page.waitForTimeout(800);
  await page.getByRole('button', { name: 'Hoàn tất' }).click(); await page.waitForTimeout(7000);
  await page.goto(base); await page.waitForLoadState('networkidle'); await page.waitForTimeout(4000);
  const txt = (await page.locator('body').innerText()).replace(/\s+/g, ' ');
  const got = (txt.match(/QUYỀN & GIÁ\s*(Chỉ mình tôi|Công khai)/i) ?? [])[1];
  const decks = Number((txt.match(/BỘ THẺ LIÊN QUAN\s*(\d+)/i) ?? [])[1] ?? 0);
  console.log(`Hiển thị: ${got} | bộ thẻ: ${decks} | có tên lĩnh vực: ${txt.includes(LESSON_FIELD)} | có chủ đề: ${txt.includes(LESSON_TOPIC)}`);
  expect(got).toBe(VISIBILITY === 'rieng-tu' ? 'Chỉ mình tôi' : 'Công khai');
});
