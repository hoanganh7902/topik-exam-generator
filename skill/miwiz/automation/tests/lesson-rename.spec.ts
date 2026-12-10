import { test, expect } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';
/**
 * Đổi tiêu đề một bài học đã có. Env: LESSON_URL, NEW_TITLE (đúng cấu trúc "[Mã đề] Đề tham khảo số N - <tiêu đề PDF> - <kỹ năng>"),
 * OLD_PREFIX (bắt buộc: tiêu đề hiện tại phải bắt đầu bằng chuỗi này, chốt an toàn). Chỉ đổi ô tiêu đề; sau khi lưu nên chạy
 * lesson-visibility.spec.ts để đặt lại chế độ hiển thị.
 */
test('đổi tiêu đề bài học', async ({ page }) => {
  test.setTimeout(180_000);
  const { LESSON_URL, NEW_TITLE, OLD_PREFIX } = process.env;
  if (!LESSON_URL || !NEW_TITLE || !OLD_PREFIX) throw new Error('Cần LESSON_URL, NEW_TITLE, OLD_PREFIX');
  // TOPIK I: không hậu tố; TOPIK II: hậu tố kỹ năng ở cuối
  const okT1 = /^\[PBT-T1-\d{4}\] Đề tham khảo số \d+ - \S.*$/.test(NEW_TITLE) && !/ - (Nghe \+ Đọc|Nghe \+ Viết|Đọc)$/.test(NEW_TITLE);
  const okT2 = /^\[PBT-T2-\d{4}\] Đề tham khảo số \d+ - \S.* - (Nghe \+ Viết|Đọc)$/.test(NEW_TITLE);
  if (!okT1 && !okT2) throw new Error('Tiêu đề mới sai cấu trúc: ' + NEW_TITLE);
  const lp = new LoginPage(page); await lp.goto(); await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  await page.goto(LESSON_URL.replace(/\/update\/?$/, '') + '/update'); await page.waitForLoadState('networkidle'); await page.waitForTimeout(2500);
  const input = page.locator('input[name="title"]');
  const cur = await input.inputValue();
  if (!cur.startsWith(OLD_PREFIX)) throw new Error(`Tiêu đề hiện tại "${cur}" không bắt đầu bằng OLD_PREFIX`);
  await input.fill(NEW_TITLE);
  await page.getByRole('button', { name: 'Hoàn tất' }).click(); await page.waitForTimeout(7000);
  await page.goto(LESSON_URL.replace(/\/update\/?$/, '')); await page.waitForLoadState('networkidle'); await page.waitForTimeout(2500);
  await expect(page.getByText(NEW_TITLE, { exact: false }).first()).toBeVisible();
  console.log('✓ Đã đổi tiêu đề: ' + NEW_TITLE);
});
