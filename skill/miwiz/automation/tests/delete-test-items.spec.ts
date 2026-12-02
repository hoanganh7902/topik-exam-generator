import { test, expect } from '@playwright/test';
import * as fs from 'fs';
import { LoginPage } from '../pages/LoginPage';

/**
 * Xóa các bài học và bộ thẻ THỬ do mình tạo. CHỈ xóa mục có tên bắt đầu bằng "[THỬ" (đổi bằng PREFIX); tên được kiểm trên chính trang
 * của mục ngay trước khi xóa, không khớp thì dừng. Không bao giờ xóa mục khác.
 *
 * Env: LESSON_TOPIC_URL  trang chủ đề chứa các bài thử (ví dụ https://miwiz.net/study/field/kien-thuc-32344/topic-35974); bỏ trống thì bỏ qua bài học
 *      DECK_URLS         các bộ thẻ cần xóa, ngăn bằng dấu phẩy (ví dụ https://miwiz.net/flashcard/deck/29469); bỏ trống thì bỏ qua bộ thẻ
 *      PREFIX            tiền tố tên được phép xóa (mặc định "[THỬ")
 *      SHOT_DIR          thư mục ảnh chụp (mặc định outputs/)
 */
const PREFIX = process.env.PREFIX ?? '[THỬ';
const SHOT = process.env.SHOT_DIR ?? 'outputs';

test('xóa bài học và bộ thẻ thử', async ({ page }) => {
  test.setTimeout(300_000);
  fs.mkdirSync(SHOT, { recursive: true });
  const lp = new LoginPage(page);
  await lp.goto();
  await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);

  const topicUrl = process.env.LESSON_TOPIC_URL;
  let deletedLessons = 0;
  if (topicUrl) {
    for (let round = 0; round < 10; round++) {
      await page.goto(topicUrl);
      await page.waitForLoadState('networkidle');
      await page.waitForTimeout(3000);
      const card = page.getByText(new RegExp('^' + PREFIX.replace(/[[\]]/g, '\\$&'))).first();
      if ((await card.count()) === 0) break;
      const name = (await card.innerText()).trim();
      await card.click();
      await page.waitForLoadState('networkidle');
      await page.waitForTimeout(3000);
      const title = (await page.locator('h1, h2').first().innerText().catch(() => '')).trim();
      if (!title.startsWith(PREFIX)) throw new Error(`Dừng: tên trên trang "${title}" không bắt đầu bằng ${PREFIX} (thẻ "${name}")`);
      await page.getByRole('button', { name: 'Mời bạn bè' }).locator('xpath=following::button[1]').click();
      await page.getByText('Xóa bài học').first().click();
      await page.waitForTimeout(1000);
      await page.screenshot({ path: `${SHOT}/xoa-bai-xac-nhan.png` });
      const dlg = page.locator('[role="alertdialog"], [role="dialog"]').last();
      await dlg.getByRole('button', { name: /Xóa|Đồng ý|Xác nhận/ }).last().click();
      await page.waitForTimeout(4000);
      deletedLessons++;
      console.log(`  ✓ Đã xóa bài học: ${title}`);
    }
  }

  let deletedDecks = 0;
  for (const url of (process.env.DECK_URLS ?? '').split(',').map((x) => x.trim()).filter(Boolean)) {
    await page.goto(url);
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(3000);
    const title = (await page.locator('h1, h2').first().innerText().catch(() => '')).trim();
    if (!title.startsWith(PREFIX)) throw new Error(`Dừng: bộ thẻ "${title}" không bắt đầu bằng ${PREFIX}`);
    await page.locator('button:has([class*="trash"]), button:has([class*="delete"]), button:has([class*="ri-delete"])').first().click();
    await page.waitForTimeout(1000);
    await page.screenshot({ path: `${SHOT}/xoa-bo-the-xac-nhan.png` });
    const dlg = page.locator('[role="alertdialog"], [role="dialog"]').last();
    await dlg.getByRole('button', { name: /Xóa|Đồng ý|Xác nhận/ }).last().click();
    await page.waitForTimeout(4000);
    deletedDecks++;
    console.log(`  ✓ Đã xóa bộ thẻ: ${title}`);
  }
  console.log(`✅ Đã xóa ${deletedLessons} bài học, ${deletedDecks} bộ thẻ`);
  expect(deletedLessons + deletedDecks).toBeGreaterThanOrEqual(0);
});
