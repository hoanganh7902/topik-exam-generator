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
 *               LESSON_ATTACH=<tệp1>,<tệp2>,...: các tệp thêm vào "Tài liệu đính kèm" của bài (tối đa 10; ví dụ đáp án và script Nghe).
 *                 Dùng với LESSON_URL để thêm tệp vào bài đã có. Thêm lại tệp đã có sẽ bị trùng.
 *               DECK_JSON: nếu có, kiểm tên bộ thẻ trong file = tiêu đề bài học (có thể chèn "Nghe" hoặc "Đọc" ngay sau số đề)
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
/** Cấu trúc tiêu đề bài học của đề thi (người dùng chốt 2026-12-02): "[Mã đề] Đề tham khảo số N - <tiêu đề trong đề thi PDF>". */
const TITLE_RE = /^(\[PBT-T1-\d{4}\] Đề tham khảo số \d+ - \S.*|\[PBT-T2-\d{4}\] Đề tham khảo số \d+ - \S.* - (Nghe \+ Viết|Đọc))$/;   // TOPIK I không hậu tố; TOPIK II hậu tố kỹ năng ở cuối (2026-12-04)
const TITLE_BASE = (t: string) => t.replace(/ - (Nghe \+ Đọc|Nghe \+ Viết|Đọc)$/, '');
const ATTACH = (process.env.LESSON_ATTACH ?? '').split(',').map((x) => x.trim()).filter(Boolean);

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

/** Thêm tệp vào "Tài liệu đính kèm" (ô tải nhiều tệp, mục "Thêm file (n/10)") rồi chờ bộ đếm tăng đúng số tệp đã thêm. */
async function attachFiles(page: import('@playwright/test').Page) {
  for (const f of ATTACH) if (!fs.existsSync(f)) throw new Error('Không thấy tệp đính kèm: ' + f);
  const counter = page.getByText(/Thêm file \(\d+\/10\)/).first();
  await counter.waitFor({ timeout: 15_000 });
  const before = Number(((await counter.innerText()).match(/\((\d+)\//) ?? [])[1] ?? 0);
  // Tải từng tệp để Miwiz không gán cùng nội dung cho nhiều tên tệp.
  for (const [i, file] of ATTACH.entries()) {
    await page.locator('input[type="file"][multiple]').first().setInputFiles(path.resolve(file));
    await expect(page.getByText(`Thêm file (${before + i + 1}/10)`)).toBeVisible({ timeout: 90_000 });
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(2000);
  }
  console.log(`✓ Đã thêm ${ATTACH.length} tệp đính kèm (${before} → ${before + ATTACH.length}/10)`);
  await page.waitForTimeout(2000);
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
    if (!TITLE_RE.test(TITLE)) throw new Error(`Tiêu đề sai cấu trúc "[Mã đề] Đề tham khảo số N - <tiêu đề trong PDF>": ${TITLE}`);
    const code = TITLE.match(/^\[(PBT-T[12]-\d{4})\]/)![1];
    if (!path.resolve(PDF).includes(code) || ATTACH.some((f) => !path.resolve(f).includes(code))) throw new Error(`Tệp PDF hoặc tệp đính kèm không thuộc mã đề ${code} (đường dẫn phải chứa mã đề)`);
    if (process.env.DECK_JSON) {
      const dn = JSON.parse(fs.readFileSync(process.env.DECK_JSON, 'utf-8')).deckName;
      const ok = [TITLE_BASE(TITLE), ...['Nghe', 'Đọc', 'Viết'].map((k) => TITLE_BASE(TITLE).replace(/^(.*? số \d+) - /, `$1 - ${k} - `))];
      if (!ok.includes(dn)) throw new Error(`Tên bộ thẻ "${dn}" phải là tiêu đề bài học "${TITLE}", có thể chèn "Nghe" hoặc "Đọc" ngay sau số đề`);
    }
    if (DESC.length > 255) throw new Error('LESSON_DESC dài hơn 255 ký tự');
    await page.goto('https://miwiz.net/create-lesson');
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(2500);

    await page.locator('input[name="title"]').fill(TITLE);
    await chooseFieldAndTopic(page);
    await uploadPdf(page);
    if (ATTACH.length) await attachFiles(page);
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
    const replace = process.env.LESSON_REPLACE === '1' && !!PDF;
    if (replace || ATTACH.length) {
      await page.goto(URL_EXIST.replace(/\/?$/, '').replace(/\/update$/, '') + '/update');
      await page.waitForLoadState('networkidle');
      await page.waitForTimeout(2500);
      if (replace) await uploadPdf(page);
      if (ATTACH.length) await attachFiles(page);
      await page.getByRole('button', { name: 'Hoàn tất' }).click();
      await page.waitForTimeout(7000);
      console.log('Đã cập nhật bài | URL: ' + page.url());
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
  const att = await page.getByText(/Thêm file \(\d+\/10\)/).first().innerText().catch(() => '(không thấy)');
  console.log('Tài liệu đính kèm: ' + att);
  console.log('Link bài học: ' + viewUrl);
});
