import { test } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import type { Page } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';

/**
 * Tạo bài học trên Miwiz từ file HTML (generic, đọc tham số từ env).
 * Env bắt buộc: LESSON_HTML (đường dẫn file .html), LESSON_TITLE, LESSON_DESC (≤255 ký tự), LESSON_FIELD, LESSON_TOPIC
 * Env tuỳ chọn: LESSON_DRY=1 (điền hết nhưng không bấm Hoàn tất), LESSON_URL (mở bài học đã lưu để gắn bộ thẻ),
 *               LESSON_DECK_NAME (tên bộ thẻ cần gắn vào "Bộ thẻ liên quan")
 *               LESSON_PUBLIC=1: đặt "Công khai" (mặc định "Chỉ mình tôi")
 *               LESSON_RAW=1: giữ nguyên HTML gốc (div, nền, viền bảng...) bằng cách thay trường content khi Miwiz lưu (trình soạn thường bỏ các style này)
 *               LESSON_REPLACE=1 + LESSON_URL + LESSON_HTML: thay toàn bộ nội dung bài học đã lưu bằng HTML mới
 */

/** Thay mỗi đoạn "[[ANH:ten.png]]" bằng ảnh tải lên từ thư mục bai-hoc-anh cạnh file HTML (bảng dạng ảnh có đường kẻ). */
async function insertImages(page: Page, htmlPath: string) {
  const dir = path.join(path.dirname(htmlPath), 'bai-hoc-anh');
  for (;;) {
    const marker = page.locator('.ProseMirror p', { hasText: '[[ANH:' }).first();
    if ((await marker.count()) === 0) break;
    const name = ((await marker.innerText()).match(/\[\[ANH:([^\]]+)\]\]/) ?? [])[1];
    await marker.click({ clickCount: 3 });
    await page.keyboard.press('Backspace');
    await page.getByRole('button', { name: 'Thêm tùy chọn định dạng' }).click();
    await page.getByRole('button', { name: 'Chèn ảnh' }).click();
    const fc = page.waitForEvent('filechooser');
    await page.getByRole('button', { name: 'Tải ảnh lên' }).click();
    await (await fc).setFiles(path.join(dir, name));
    await page.waitForTimeout(6000);
  }
}

const HTML_PATH = process.env.LESSON_HTML;
const TITLE = process.env.LESSON_TITLE ?? '';
const DESC = process.env.LESSON_DESC ?? '';
const FIELD = process.env.LESSON_FIELD ?? 'SGroup';
const TOPIC = process.env.LESSON_TOPIC ?? '';
const DRY = process.env.LESSON_DRY === '1';
const URL_EXIST = process.env.LESSON_URL;
const DECK_NAME = process.env.LESSON_DECK_NAME;
const RAW = process.env.LESSON_RAW === '1';

/** Chặn lệnh lưu bài học và thay content bằng HTML gốc. */
async function installRaw(page: Page, html: string) {
  await page.route('**/api/lession**', async (route) => {
    const req = route.request();
    if (['PUT', 'POST'].includes(req.method()) && req.postData()?.includes('"content"')) {
      const body = JSON.parse(req.postData()!);
      body.content = html;
      await route.continue({ postData: JSON.stringify(body) });
    } else await route.continue();
  });
}

test('tạo bài học', async ({ page }) => {
  test.setTimeout(170_000);
  const lp = new LoginPage(page);
  await lp.goto();
  await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);

  if (!URL_EXIST) {
    if (!HTML_PATH || !TITLE || DESC.length > 255) throw new Error('Thiếu LESSON_HTML/LESSON_TITLE hoặc LESSON_DESC > 255 ký tự');
    const html = fs.readFileSync(HTML_PATH, 'utf-8');
    await page.goto('https://miwiz.net/create-lesson');
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(2500);

    await page.locator('input[name="title"]').fill(TITLE);
    if (RAW) {
      await installRaw(page, html);
      await page.locator('.ProseMirror').first().click();
      await page.keyboard.type('x');
    } else {
    await page.locator('.ProseMirror').first().click();
    await page.evaluate((h) => {
      const el = document.querySelector('.ProseMirror') as HTMLElement;
      const dt = new DataTransfer();
      dt.setData('text/html', h);
      dt.setData('text/plain', 'x');
      el.dispatchEvent(new ClipboardEvent('paste', { clipboardData: dt, bubbles: true, cancelable: true }));
    }, html);
    await page.waitForTimeout(6000);
    await insertImages(page, HTML_PATH);
    }

    await page.getByRole('combobox').filter({ hasText: 'LĨNH VỰC' }).click();
    await page.getByRole('option', { name: FIELD, exact: true }).click();
    await page.waitForTimeout(1200);
    await page.locator('button, [role=combobox]').filter({ hasText: 'CHỦ ĐỀ' }).first().click();
    await page.getByRole('option', { name: TOPIC, exact: true }).click();
    await page.waitForTimeout(800);

    await page.locator('textarea[name="description"]').fill(DESC);
    await page.getByRole('radio').nth(process.env.LESSON_PUBLIC === '1' ? 1 : 0).click(); // 0 = "Chỉ mình tôi", 1 = "Công khai"
    await page.waitForTimeout(800);
    await page.screenshot({ path: 'outputs/lesson-before-save.png' });
    if (DRY) { console.log('DRY: dừng trước khi bấm Hoàn tất'); return; }

    await page.getByRole('button', { name: 'Hoàn tất' }).click();
    await page.waitForTimeout(6000);
    console.log('URL sau khi lưu: ' + page.url());
    await page.screenshot({ path: 'outputs/lesson-after-save.png' });
  } else {
    await page.goto(URL_EXIST);
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(2500);
    if (process.env.LESSON_REPLACE === '1' && HTML_PATH && RAW) {
      await installRaw(page, fs.readFileSync(HTML_PATH, 'utf-8'));
      await page.locator('.ProseMirror').first().click();
      await page.keyboard.press('End');
      await page.keyboard.type(' ');
      await page.keyboard.press('Backspace');
      await page.waitForTimeout(1500);
      if (TOPIC) { // trang sửa có lúc nạp lại Lĩnh vực/Chủ đề mặc định, chọn lại cho chắc
        await page.locator('button, [role=combobox]').filter({ hasText: 'LĨNH VỰC' }).first().click();
        await page.getByRole('option', { name: FIELD, exact: true }).click();
        await page.waitForTimeout(1200);
        await page.locator('button, [role=combobox]').filter({ hasText: 'CHỦ ĐỀ' }).first().click();
        await page.getByRole('option', { name: TOPIC, exact: true }).click();
        await page.waitForTimeout(800);
      }
      await page.getByRole('button', { name: 'Hoàn tất' }).click();
      await page.waitForTimeout(6000);
      console.log('Đã thay nội dung (HTML gốc) | URL: ' + page.url());
    } else if (process.env.LESSON_REPLACE === '1' && HTML_PATH) {
      const html = fs.readFileSync(HTML_PATH, 'utf-8');
      const pm = page.locator('.ProseMirror').first();
      await pm.click();
      await pm.press('Control+a');
      await pm.press('Backspace');
      await page.waitForTimeout(500);
      const left = (await pm.innerText()).trim().length;
      if (left > 0) throw new Error('Chưa xoá hết nội dung cũ (' + left + ' ký tự), dừng để tránh nội dung bị nhân đôi');
      await page.evaluate((h) => {
        const el = document.querySelector('.ProseMirror') as HTMLElement;
        const dt = new DataTransfer();
        dt.setData('text/html', h);
        dt.setData('text/plain', 'x');
        el.dispatchEvent(new ClipboardEvent('paste', { clipboardData: dt, bubbles: true, cancelable: true }));
      }, html);
      await page.waitForTimeout(6000);
      await insertImages(page, HTML_PATH);
      await page.screenshot({ path: 'outputs/lesson-before-replace-save.png' });
      await page.getByRole('button', { name: 'Hoàn tất' }).click();
      await page.waitForTimeout(5000);
      console.log('Đã thay nội dung | URL: ' + page.url());
      await page.screenshot({ path: 'outputs/lesson-replaced.png' });
    }
  }

  if (DECK_NAME && !DRY) {
    await page.setViewportSize({ width: 1280, height: 900 });
    if (!/\/update/.test(page.url())) {
      await page.goto(page.url().replace(/\/?$/, '') + '/update');
      await page.waitForLoadState('networkidle');
      await page.waitForTimeout(2500);
    }
    await page.getByRole('button', { name: 'Thêm từ thư viện' }).last().click();
    await page.getByPlaceholder('Tìm bộ thẻ...').fill(DECK_NAME);
    await page.waitForTimeout(2500);
    await page.getByRole('button', { name: 'Liên kết', exact: true }).first().click();
    await page.waitForTimeout(1500);
    await page.getByRole('button', { name: 'Hoàn tất' }).click();
    await page.waitForTimeout(5000);
    await page.screenshot({ path: 'outputs/lesson-deck-linked.png' });
    console.log('Đã gắn bộ thẻ: ' + DECK_NAME + ' | URL: ' + page.url());
  }
});
