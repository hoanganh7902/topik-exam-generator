import { test } from '@playwright/test';
import * as fs from 'fs';
import { LoginPage } from '../pages/LoginPage';

/**
 * CHỈ ĐỌC: đếm số thẻ trong một bộ thẻ trên Miwiz (không tạo, không sửa, không xóa).
 * Env: DECK_URL, RESULT_FILE (ghi số thẻ vào đây). In dòng "SO_THE=<n>".
 * Cách đếm giống deck-exam-verify.spec.ts: nút bút chì đầu tiên là của bộ thẻ, các nút sau là của từng thẻ.
 */
test('đếm thẻ của bộ', async ({ page }) => {
  test.setTimeout(120_000);
  const lp = new LoginPage(page); await lp.goto(); await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  await page.goto(process.env.DECK_URL!); await page.waitForLoadState('networkidle'); await page.waitForTimeout(2500);
  const pencil = 'button:has([class*="pencil"]), button:has([class*="ri-edit"]), button:has([class*="edit-line"])';
  let prev = -1, n = 0;
  for (let i = 0; i < 8; i++) {   // cuộn xuống để chắc đã tải hết thẻ
    n = await page.locator(pencil).count();
    if (n === prev) break;
    prev = n; await page.mouse.wheel(0, 6000); await page.waitForTimeout(1200);
  }
  const soThe = Math.max(0, n - 1);
  console.log(`SO_THE=${soThe}`);
  if (process.env.RESULT_FILE) fs.writeFileSync(process.env.RESULT_FILE, String(soThe));
});
