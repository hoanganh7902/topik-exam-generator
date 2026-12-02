import { test, expect } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';

/**
 * Đặt chế độ hiển thị của một bài học đã có và in lại kết quả đọc từ trang xem.
 * Env: LESSON_URL (link bài), VISIBILITY = "rieng-tu" ("Chỉ mình tôi") hoặc "cong-khai" ("Công khai").
 * Ghi chú: các lần lưu ở trang sửa (gắn bộ thẻ, thêm tệp) có thể làm đổi chế độ hiển thị; luôn chạy lại script này rồi đọc kết quả.
 */
test('đặt chế độ hiển thị bài học', async ({ page }) => {
  test.setTimeout(150_000);
  const { LESSON_URL, VISIBILITY } = process.env;
  if (!LESSON_URL || !['rieng-tu', 'cong-khai'].includes(VISIBILITY ?? '')) throw new Error('Cần LESSON_URL và VISIBILITY=rieng-tu|cong-khai');
  const want = VISIBILITY === 'rieng-tu' ? 'Chỉ mình tôi' : 'Công khai';
  const lp = new LoginPage(page);
  await lp.goto();
  await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  const base = LESSON_URL.replace(/\/update\/?$/, '');
  await page.goto(base + '/update');
  await page.waitForLoadState('networkidle');
  await page.waitForTimeout(3500);
  await page.getByRole('radio').nth(VISIBILITY === 'rieng-tu' ? 0 : 1).click();
  await page.waitForTimeout(800);
  await page.getByRole('button', { name: 'Hoàn tất' }).click();
  await page.waitForTimeout(7000);
  await page.goto(base);
  await page.waitForLoadState('networkidle');
  await page.waitForTimeout(4000);
  const txt = (await page.locator('body').innerText()).replace(/\s+/g, ' ');
  const got = (txt.match(/QUYỀN & GIÁ\s*(Chỉ mình tôi|Công khai)/i) ?? [])[1];
  const decks = Number((txt.match(/BỘ THẺ LIÊN QUAN\s*(\d+)/i) ?? [])[1] ?? 0);
  console.log(`Chế độ hiển thị hiện tại: ${got} | bộ thẻ liên quan: ${decks}`);
  expect(got).toBe(want);
});
