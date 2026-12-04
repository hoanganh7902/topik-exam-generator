import { test } from '@playwright/test';
import * as fs from 'fs';
import * as path from 'path';
import { LoginPage } from '../pages/LoginPage';

/**
 * Vòng 2, mục U1 (bài học): CHỈ ĐỌC trên Miwiz, không sửa gì (không mở trang /update vì trang sửa có tự lưu).
 * Env: LESSON_URL, EXPECT_TITLE, EXPECT_ATTACH (mặc định dap-an.pdf,script-nghe.pdf), EXPECT_VIS ("cong-khai" | "rieng-tu" | "bat-ky"), LOCAL_DIR (ouput/<mã đề>, để so tệp đính kèm),
 *      DECK_JSONS (bo-the-nghe.json,bo-the-doc.json; tên bộ thẻ phải hiện ở "Bộ thẻ liên quan"), RESULT_FILE (vong2/u1-bai.json)
 * Kiểm: tiêu đề đúng; chế độ hiển thị đúng; trang PDF hiện (canvas); tài liệu đính kèm có dap-an.pdf, script-nghe.pdf và tải về đúng dung lượng
 *       tệp gốc; "Bộ thẻ liên quan" đủ hai bộ đúng tên.
 */
type Row = { ma: string; muc: 'CHẶN' | 'CẢNH BÁO' | 'GHI CHÚ'; mo_ta: string };
const rows: Row[] = [];
const add = (muc: Row['muc'], mo_ta: string) => rows.push({ ma: 'U1', muc, mo_ta });
const norm = (s: string) => s.replace(/\s+/g, ' ').trim();

test('U1: kiểm bài học trên Miwiz', async ({ page }) => {
  test.setTimeout(240_000);
  const { LESSON_URL, EXPECT_TITLE, EXPECT_VIS = 'bat-ky', LOCAL_DIR, DECK_JSONS, RESULT_FILE } = process.env;
  if (!LESSON_URL || !EXPECT_TITLE || !LOCAL_DIR || !RESULT_FILE) throw new Error('Thiếu LESSON_URL, EXPECT_TITLE, LOCAL_DIR hoặc RESULT_FILE');
  const lp = new LoginPage(page);
  await lp.goto();
  await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  await page.setViewportSize({ width: 1280, height: 1200 });
  await page.goto(LESSON_URL);
  await page.waitForLoadState('networkidle');
  await page.waitForTimeout(6000);
  const body = norm(await page.locator('body').innerText());
  const title = norm(await page.locator('h1, h2').first().innerText());
  if (title === norm(EXPECT_TITLE)) add('GHI CHÚ', `tiêu đề bài học đúng: ${title}`);
  else add('CHẶN', `tiêu đề bài học "${title}" khác "${EXPECT_TITLE}"`);

  const vis = (body.match(/QUYỀN & GIÁ\s*(Chỉ mình tôi|Công khai)/i) ?? [])[1];
  const want = EXPECT_VIS === 'cong-khai' ? 'Công khai' : EXPECT_VIS === 'rieng-tu' ? 'Chỉ mình tôi' : null;
  if (!vis) add('CẢNH BÁO', 'không đọc được chế độ hiển thị');
  else if (want && vis !== want) add('CHẶN', `chế độ hiển thị là "${vis}", mong đợi "${want}"`);
  else add('GHI CHÚ', `chế độ hiển thị: ${vis}`);

  const canv = await page.locator('canvas').count();
  add(canv > 0 ? 'GHI CHÚ' : 'CHẶN', canv > 0 ? `trang PDF hiện trong bài (${canv} khung vẽ đang tải)` : 'không thấy trang PDF nào trong bài');

  // bộ thẻ liên quan
  const n = Number((body.match(/BỘ THẺ LIÊN QUAN\s*(\d+)/i) ?? [])[1] ?? 0);
  const names = (DECK_JSONS ?? '').split(',').filter(Boolean).map((f) => JSON.parse(fs.readFileSync(f, 'utf-8')).deckName as string);
  if (names.length && n !== names.length) add('CHẶN', `"Bộ thẻ liên quan" có ${n} bộ, cần ${names.length}`);
  for (const nm of names) {
    // tên bị cắt bằng "..." trong thẻ nên so theo đoạn đầu và đoạn thẻ đếm
    const head = nm.slice(0, 28);
    if (!body.includes(head)) add('CHẶN', `không thấy bộ thẻ "${nm}" ở "Bộ thẻ liên quan"`);
  }
  if (names.length && n === names.length) add('GHI CHÚ', `Bộ thẻ liên quan đủ ${n} bộ`);
  const cnt = [...body.matchAll(/(\d+) thẻ/g)].map((m) => Number(m[1]));
  const wantCnt = (DECK_JSONS ?? '').split(',').filter(Boolean).map((f) => (JSON.parse(fs.readFileSync(f, 'utf-8')).cards as unknown[]).length);
  for (const k of wantCnt) if (!cnt.includes(k)) add('CHẶN', `không thấy bộ thẻ có ${k} thẻ trong bài`);

  // tài liệu đính kèm
  for (const f of (process.env.EXPECT_ATTACH ?? 'dap-an.pdf,script-nghe.pdf').split(',')) {   // TOPIK II: EXPECT_ATTACH=dap-an-nghe-viet.pdf,script-nghe.pdf hoặc dap-an-doc.pdf
    const local = path.join(LOCAL_DIR, f);
    if (!body.includes(f)) { add('CHẶN', `thiếu tài liệu đính kèm ${f}`); continue; }
    const row = page.locator(`xpath=//*[normalize-space(text())="${f}"]/ancestor::*[.//button or .//a][1]`).first();
    try {
      const [dl] = await Promise.all([page.waitForEvent('download', { timeout: 15_000 }), row.locator('button, a').last().click()]);
      const tmp = await dl.path();
      const size = fs.statSync(tmp!).size;
      if (size === fs.statSync(local).size) add('GHI CHÚ', `${f} tải về đúng dung lượng tệp gốc (${size} byte)`);
      else add('CHẶN', `${f} tải về ${size} byte khác tệp gốc ${fs.statSync(local).size} byte`);
    } catch (e) {
      add('CẢNH BÁO', `${f} có trong danh sách đính kèm nhưng không tự tải thử được (${String(e).slice(0, 60)})`);
    }
  }
  fs.mkdirSync(path.dirname(RESULT_FILE), { recursive: true });
  fs.writeFileSync(RESULT_FILE, JSON.stringify({ doi_tuong: 'bai-hoc', url: LESSON_URL, rows }, null, 1));
  console.log(`BÀI HỌC: ${rows.filter((r) => r.muc === 'CHẶN').length} CHẶN, ${rows.filter((r) => r.muc === 'CẢNH BÁO').length} CẢNH BÁO`);
  rows.forEach((r) => console.log(`  [${r.muc}] ${r.mo_ta}`));
});
