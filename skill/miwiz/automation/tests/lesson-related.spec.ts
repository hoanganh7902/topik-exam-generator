import { test, expect } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';
/**
 * Thêm một bài học vào "Tài liệu liên quan" (bài học liên quan) của một bài khác, trên trang sửa (/update). Dùng cho đề TOPIK II:
 * bài "Nghe + Viết" và bài "Đọc" của cùng một mã đề liên kết với nhau (người dùng chốt 2026-12-04).
 * Env: LESSON_URL (bài được thêm liên quan), RELATED_TITLE (tiêu đề đầy đủ của bài cần thêm; phải khớp nguyên văn một kết quả tìm).
 * Bỏ qua nếu bài đó đã có trong danh sách. Sau khi lưu nên chạy lesson-visibility.spec.ts.
 */
test('thêm bài học liên quan', async ({ page }) => {
  test.setTimeout(180_000);
  const { LESSON_URL, RELATED_TITLE } = process.env;
  if (!LESSON_URL || !RELATED_TITLE) throw new Error('Cần LESSON_URL và RELATED_TITLE');
  const lp = new LoginPage(page); await lp.goto(); await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  await page.goto(LESSON_URL.replace(/\/update\/?$/, '') + '/update'); await page.waitForLoadState('networkidle'); await page.waitForTimeout(2500);
  const panel = page.locator('div').filter({ hasText: /^TÀI LIỆU LIÊN QUAN/ }).first();
  const count = async () => Number(((await page.locator('body').innerText()).match(/TÀI LIỆU LIÊN QUAN\s*\n?\s*(\d+)/) ?? [])[1] ?? -1);
  const before = await count();
  if ((await page.locator('body').innerText()).split('TÀI LIỆU LIÊN QUAN')[1]?.slice(0, 600).includes(RELATED_TITLE.slice(0, 40)) && before > 0) { console.log('Bài liên quan đã có, bỏ qua'); return; }
  await page.getByText('Thêm từ thư viện').first().click(); await page.waitForTimeout(1500);
  const search = page.getByPlaceholder('Tìm bài học...'); await search.fill(RELATED_TITLE.slice(0, 40)); await page.waitForTimeout(2500);
  const item = page.locator('div').filter({ hasText: RELATED_TITLE.slice(0, 40) }).filter({ has: page.getByRole('button', { name: 'Thêm', exact: true }) }).last();
  await item.getByRole('button', { name: 'Thêm', exact: true }).click(); await page.waitForTimeout(2000);
  await page.getByRole('button', { name: 'Hoàn tất' }).click(); await page.waitForTimeout(7000);
  await page.goto(LESSON_URL.replace(/\/update\/?$/, '') + '/update'); await page.waitForLoadState('networkidle'); await page.waitForTimeout(2500);
  const after = await count();
  expect(after).toBe(before + 1);
  console.log(`✓ Tài liệu liên quan: ${before} → ${after} (${RELATED_TITLE})`);
});
