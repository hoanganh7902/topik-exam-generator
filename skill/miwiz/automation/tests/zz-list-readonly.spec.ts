import { test } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';
// CHỈ ĐỌC: liệt kê mục có tên chứa PBT-T1-00xx trên các trang chỉ định (LIST_URLS, ngăn bằng dấu phẩy).
test('list readonly', async ({ page }) => {
  test.setTimeout(240_000);
  const lp = new LoginPage(page); await lp.goto(); await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  for (const u of (process.env.LIST_URLS ?? '').split(',')) {
    await page.goto(u); await page.waitForLoadState('networkidle'); await page.waitForTimeout(3000);
    for (let i = 0; i < 15; i++) { await page.mouse.wheel(0, 4000); await page.waitForTimeout(800); }
    const items = await page.evaluate(() => Array.from(document.querySelectorAll('a')).map(a => ({ t: (a.textContent||'').trim().replace(/\s+/g,' ').slice(0,150), h: a.getAttribute('href') })).filter(x => /PBT-T1-00/i.test(x.t) || /pbt-t1-00/i.test(x.h||'')));
    const seen = new Set<string>();
    console.log('== ' + u + ' (' + page.url() + ')');
    for (const x of items) { const k = x.h + x.t; if (seen.has(k)) continue; seen.add(k); console.log('ITEM ' + x.h + ' | ' + x.t); }
    const bt = await page.evaluate(() => Array.from(document.querySelectorAll('h1,h2,h3,p,span')).map(e => (e.textContent||'').trim()).filter(t => /PBT-T1-00/i.test(t) && t.length < 150));
    for (const t of Array.from(new Set(bt))) console.log('TEXT ' + t);
  }
});
