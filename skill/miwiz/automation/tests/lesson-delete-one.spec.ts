import { test } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';

/**
 * Xóa ĐÚNG MỘT bài học trùng của một đề PBT-T1 (do lần chạy bị lặp). Rất chặt:
 *  - LESSON_URL (bài cần xóa) và KEEP_URL (bài gốc phải giữ) bắt buộc; hai URL phải khác nhau;
 *  - tiêu đề trên trang phải bắt đầu bằng TITLE_PREFIX (ví dụ "[PBT-T1-0021]") và bằng tiêu đề của bài gốc;
 *  - bài gốc phải mở được và có tên đúng thì mới xóa;
 *  - DRY=1: chỉ in tiêu đề, KHÔNG xóa.
 */
test('xóa một bài trùng', async ({ page }) => {
  test.setTimeout(180_000);
  const del = process.env.LESSON_URL!, keep = process.env.KEEP_URL!, prefix = process.env.TITLE_PREFIX!;
  if (!del || !keep || !prefix) throw new Error('thiếu LESSON_URL, KEEP_URL hoặc TITLE_PREFIX');
  if (del === keep) throw new Error('DỪNG: bài cần xóa trùng với bài cần giữ');
  const lp = new LoginPage(page); await lp.goto(); await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  const titleOf = async (u: string) => { await page.goto(u); await page.waitForLoadState('networkidle'); await page.waitForTimeout(2500); return (await page.locator('h1, h2').first().innerText().catch(() => '')).trim(); };
  const tKeep = await titleOf(keep); const tDel = await titleOf(del);
  console.log(`GIỮ: ${tKeep}\nXÓA: ${tDel}`);
  if (!tKeep.startsWith(prefix)) throw new Error(`DỪNG: bài gốc không mở được hoặc tên sai ("${tKeep}")`);
  if (!tDel.startsWith(prefix) || tDel !== tKeep) throw new Error(`DỪNG: tiêu đề bài cần xóa ("${tDel}") không giống bài gốc`);
  if (process.env.DRY === '1') { console.log('DRY=1: không xóa'); return; }
  await page.getByRole('button', { name: 'Mời bạn bè' }).locator('xpath=following::button[1]').click();
  await page.getByText('Xóa bài học').first().click();
  await page.waitForTimeout(1000);
  const dlg = page.locator('[role="alertdialog"], [role="dialog"]').last();
  await dlg.getByRole('button', { name: /Xóa|Đồng ý|Xác nhận/ }).last().click();
  await page.waitForTimeout(4000);
  const after = await titleOf(keep);
  if (!after.startsWith(prefix)) throw new Error('CẢNH BÁO: sau khi xóa, bài gốc không còn mở được');
  console.log(`✅ Đã xóa bài trùng ${del}; bài gốc vẫn còn: ${after}`);
});
