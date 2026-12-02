import { test, expect } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';

/**
 * Đổi tên một bộ thẻ đã có. Env: DECK_URL, NEW_NAME, OLD_PREFIX (tiền tố tên cũ phải khớp, ví dụ "[PBT-T1-0001]"; không khớp thì dừng).
 * Nút sửa bộ thẻ là nút bút chì đầu tiên (index 0) ở góc trên bên phải trang bộ thẻ; nút lưu là "Cập nhật".
 */
test('đổi tên bộ thẻ', async ({ page }) => {
  test.setTimeout(120_000);
  const { DECK_URL, NEW_NAME, OLD_PREFIX } = process.env;
  if (!DECK_URL || !NEW_NAME || !OLD_PREFIX) throw new Error('Thiếu DECK_URL, NEW_NAME hoặc OLD_PREFIX');
  const lp = new LoginPage(page);
  await lp.goto();
  await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  await page.goto(DECK_URL);
  await page.waitForLoadState('networkidle');
  await page.waitForTimeout(2500);
  await page.locator('button:has([class*="pencil"]), button:has([class*="ri-edit"]), button:has([class*="edit-line"])').first().click();
  const input = page.locator('[role="dialog"] input[name="name"]');
  await input.waitFor({ timeout: 15_000 });
  const old = await input.inputValue();
  if (!old.startsWith(OLD_PREFIX)) throw new Error(`Dừng: tên hiện tại "${old}" không bắt đầu bằng ${OLD_PREFIX}`);
  await input.fill(NEW_NAME);
  const [r] = await Promise.all([
    page.waitForResponse((x) => x.request().method() !== 'GET' && [200, 201].includes(x.status()), { timeout: 30_000 }),
    page.locator('[role="dialog"] button[type="submit"]').click(),
  ]);
  expect(r.ok()).toBeTruthy();
  await page.waitForTimeout(2500);
  console.log(`✓ Đã đổi tên: "${old}" -> "${NEW_NAME}"`);
});
