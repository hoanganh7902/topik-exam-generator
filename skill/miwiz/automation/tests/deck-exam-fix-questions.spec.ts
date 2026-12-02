import { test, expect } from '@playwright/test';
import * as fs from 'fs';
import { LoginPage } from '../pages/LoginPage';

/**
 * Sửa CÂU HỎI của các thẻ đã có trong bộ thẻ đề thi (khi bo-the.json được sinh lại và nội dung câu hỏi đổi).
 * Env bắt buộc: DECK_URL (link bộ thẻ), DECK_JSON (bo-the.json mới), OLD_JSON (bo-the.json cũ, để đối chiếu)
 * Env tuỳ chọn: ONLY_CARDS="1,2,3" (mặc định: mọi thẻ có câu hỏi khác giữa OLD_JSON và DECK_JSON), SHOT_DIR
 * Chốt an toàn: thẻ thứ N trong danh sách phải có ô câu hỏi đang trùng câu hỏi CŨ của câu N; không trùng thì dừng, không sửa.
 * Chỉ đổi ô câu hỏi, giữ nguyên đáp án, audio, ảnh và giải thích.
 */
const DECK_URL = process.env.DECK_URL!;
const CAU_DAU: number = process.env.DECK_JSON && fs.existsSync(process.env.DECK_JSON) ? (JSON.parse(fs.readFileSync(process.env.DECK_JSON, 'utf-8')).cau_dau ?? 1) : 1;
const norm = (s: string) => s.replace(/\s+/g, ' ').trim();
const load = (p?: string) => (JSON.parse(fs.readFileSync(p!, 'utf-8')).cards as { cau: number; question: string }[]);

test('sửa câu hỏi thẻ đề thi', async ({ page }) => {
  if (!DECK_URL || !process.env.DECK_JSON || !process.env.OLD_JSON) throw new Error('Thiếu DECK_URL, DECK_JSON hoặc OLD_JSON');
  const now = load(process.env.DECK_JSON);
  const old = new Map(load(process.env.OLD_JSON).map((c) => [c.cau, c.question]));
  const only = process.env.ONLY_CARDS ? new Set(process.env.ONLY_CARDS.split(',').map(Number)) : null;
  const todo = now.filter((c) => (only ? only.has(c.cau) : old.get(c.cau) !== c.question));
  test.setTimeout(todo.length * 45_000 + 120_000);
  const lp = new LoginPage(page);
  await lp.goto();
  await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  const pencil = 'button:has([class*="pencil"]), button:has([class*="ri-edit"]), button:has([class*="edit-line"])';
  for (const c of todo) {
    await page.goto(DECK_URL);
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(2500);
    const pos = c.cau - (CAU_DAU - 1); // vị trí trong bộ: bộ Đọc bắt đầu từ câu 31 nhưng là thẻ số 1
    const btn = page.locator(pencil).nth(pos); // 0 = sửa bộ thẻ; 1..N = từng thẻ theo thứ tự
    await btn.scrollIntoViewIfNeeded();
    await btn.click();
    const ta = page.locator('[role="dialog"] textarea[name="question"]');
    await ta.waitFor({ timeout: 15_000 });
    const cur = norm(await ta.inputValue());
    if (cur !== norm(old.get(c.cau) ?? '') && cur !== norm(c.question)) throw new Error(`Dừng: thẻ vị trí ${c.cau} có câu hỏi "${cur.slice(0, 60)}" không phải câu ${c.cau}`);
    if (cur === norm(c.question)) { console.log(`  = Câu ${c.cau} đã đúng, bỏ qua`); await page.keyboard.press('Escape'); continue; }
    await ta.fill(c.question);
    const [r] = await Promise.all([
      page.waitForResponse((x) => x.url().includes('card') && [200, 201].includes(x.status()), { timeout: 30_000 }),
      page.locator('[role="dialog"] button[type="submit"]:has-text("Cập nhật")').click(),
    ]);
    expect(r.ok()).toBeTruthy();
    console.log(`  ✓ Đã sửa câu hỏi thẻ ${c.cau}`);
    await page.waitForTimeout(1500);
  }
  console.log(`✅ Đã xử lý ${todo.length} thẻ`);
});
