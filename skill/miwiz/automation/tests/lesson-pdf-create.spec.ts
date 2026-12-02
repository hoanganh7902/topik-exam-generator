import { test, expect } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { LoginPage } from '../pages/LoginPage';

/**
 * Tạo bài học trên Miwiz mà nội dung là MỘT FILE PDF (dùng nút "Thay thế nội dung bằng PDF" của trang tạo bài học).
 * Kiểm chứng trên Miwiz thật ngày 2026-12-02: sau khi tải PDF, bài học hiện khung xem PDF (tên tệp, số trang, nút Tải về, Thay, Gỡ).
 *
 * Env bắt buộc: LESSON_PDF (đường dẫn file .pdf), LESSON_TITLE, LESSON_DESC (≤255 ký tự), LESSON_FIELD (Lĩnh vực), LESSON_TOPIC (Chủ đề)
 * Env tuỳ chọn: LESSON_DRY=1 (điền hết, tải PDF, KHÔNG bấm Hoàn tất)
 *               LESSON_PUBLIC=1 ("Công khai"; mặc định "Chỉ mình tôi")
 *               LESSON_URL=<link bài học đã lưu>: không tạo mới, mở bài đó để kiểm tra (và thay PDF nếu có LESSON_PDF + LESSON_REPLACE=1)
 *               LESSON_SHOT_DIR: thư mục ghi ảnh chụp (mặc định outputs/)
 * Ghi chú: Miwiz tự đổi tên tệp PDF thành dãy số khi tải lên. Gắn bộ thẻ vào bài học dùng lesson-create.spec.ts
 * (LESSON_URL + LESSON_DECK_NAME), không cần HTML.
 */
const PDF = process.env.LESSON_PDF;
const TITLE = process.env.LESSON_TITLE ?? '';
const DESC = process.env.LESSON_DESC ?? '';
const FIELD = process.env.LESSON_FIELD ?? '';
const TOPIC = process.env.LESSON_TOPIC ?? '';
const DRY = process.env.LESSON_DRY === '1';
const URL_EXIST = process.env.LESSON_URL;
const SHOT = process.env.LESSON_SHOT_DIR ?? 'outputs';

async function chooseFieldAndTopic(page: import('@playwright/test').Page) {
  await page.locator('button, [role=combobox]').filter({ hasText: 'LĨNH VỰC' }).first().click();
  await page.getByRole('option', { name: FIELD, exact: true }).click();
  await page.waitForTimeout(1200);
  await page.locator('button, [role=combobox]').filter({ hasText: 'CHỦ ĐỀ' }).first().click();
  await page.getByRole('option', { name: TOPIC, exact: true }).click();
  await page.waitForTimeout(800);
}

async function uploadPdf(page: import('@playwright/test').Page) {
  const input = page.locator('input[type="file"][accept="application/pdf"]').first();
  await input.waitFor({ state: 'attached', timeout: 15_000 });
  await input.setInputFiles(path.resolve(PDF!));
  // khung xem PDF xuất hiện: có huy hiệu "PDF" và nút "Tải về"
  await expect(page.getByRole('button', { name: /Tải về/ })).toBeVisible({ timeout: 60_000 });
  await page.waitForTimeout(3000);
}

test('tạo bài học từ PDF', async ({ page }) => {
  test.setTimeout(240_000);
  fs.mkdirSync(SHOT, { recursive: true });
  const lp = new LoginPage(page);
  await lp.goto();
  await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);

  if (!URL_EXIST) {
    if (!PDF || !fs.existsSync(PDF)) throw new Error('Thiếu LESSON_PDF hoặc không thấy file: ' + PDF);
    if (!TITLE || !FIELD || !TOPIC) throw new Error('Thiếu LESSON_TITLE, LESSON_FIELD hoặc LESSON_TOPIC');
    if (DESC.length > 255) throw new Error('LESSON_DESC dài hơn 255 ký tự');
    await page.goto('https://miwiz.net/create-lesson');
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(2500);

    await page.locator('input[name="title"]').fill(TITLE);
    await chooseFieldAndTopic(page);
    await uploadPdf(page);
    await page.locator('textarea[name="description"]').fill(DESC);
    await page.getByRole('radio').nth(process.env.LESSON_PUBLIC === '1' ? 1 : 0).click(); // 0 = "Chỉ mình tôi", 1 = "Công khai"
    await page.waitForTimeout(800);
    await page.screenshot({ path: path.join(SHOT, 'lesson-pdf-before-save.png'), fullPage: true });
    if (DRY) { console.log('DRY: dừng trước khi bấm Hoàn tất'); return; }

    await page.getByRole('button', { name: 'Hoàn tất' }).click();
    await page.waitForTimeout(7000);
    console.log('URL sau khi lưu: ' + page.url());
  } else {
    await page.goto(URL_EXIST);
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(2500);
    if (process.env.LESSON_REPLACE === '1' && PDF) {
      await page.goto(URL_EXIST.replace(/\/?$/, '').replace(/\/update$/, '') + '/update');
      await page.waitForLoadState('networkidle');
      await page.waitForTimeout(2500);
      await uploadPdf(page);
      await page.getByRole('button', { name: 'Hoàn tất' }).click();
      await page.waitForTimeout(7000);
      console.log('Đã thay PDF | URL: ' + page.url());
    }
  }

  // kiểm tra: trang XEM vẽ PDF bằng canvas (không có nút Tải về); trang SỬA (/update) có huy hiệu PDF, nút Tải về và nút Thay
  const viewUrl = (URL_EXIST ?? page.url()).replace(/\/update\/?$/, '');
  await page.goto(viewUrl);
  await page.waitForLoadState('networkidle');
  await page.waitForTimeout(4000);
  await page.screenshot({ path: path.join(SHOT, 'lesson-pdf-after-save.png'), fullPage: true });
  const canvases = await page.locator('canvas').count();
  await page.goto(viewUrl + '/update');
  await page.waitForLoadState('networkidle');
  await page.waitForTimeout(3000);
  const badge = (await page.getByText('PDF', { exact: true }).count()) > 0 && (await page.getByRole('button', { name: /Tải về/ }).count()) > 0;
  console.log(canvases > 0 && badge ? `✓ Bài học hiển thị PDF (có khung vẽ PDF, có nút Tải về ở trang sửa)` : `⚠ Chưa thấy PDF đúng (canvas=${canvases}, huy hiệu PDF/Tải về=${badge}), xem ảnh chụp`);
  console.log('Link bài học: ' + viewUrl);
});
