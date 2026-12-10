import { test } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';
test('list2', async ({ page }) => {
  test.setTimeout(240_000);
  const lp = new LoginPage(page); await lp.goto(); await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  for (const u of process.env.LIST_URLS!.split(',')) {
    await page.goto(u); await page.waitForLoadState('networkidle'); await page.waitForTimeout(3000);
    console.log('== ' + u + ' | ' + (await page.locator('h1,h2').first().innerText().catch(()=>'?')).replace(/\n/g,' '));
    if (u.includes('/study/')) {
      const l = await page.evaluate(() => Array.from(document.querySelectorAll('a')).map(a => (a.textContent||'').trim().replace(/\s+/g,' ').slice(0,60)+' -> '+a.getAttribute('href')).filter(x=>/topic|TOPIK|Đề thi/i.test(x)));
      console.log(Array.from(new Set(l)).join('\n'));
    }
  }
});
