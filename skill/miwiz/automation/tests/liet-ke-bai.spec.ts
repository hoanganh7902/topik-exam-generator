import { test } from '@playwright/test';
import * as fs from 'fs';
import { LoginPage } from '../pages/LoginPage';

/**
 * CHỈ ĐỌC (không tạo, không sửa, không xóa): liệt kê các bài học có mã đề PBT-T1-xxxx / PBT-T2-xxxx trên Miwiz và báo mã nào có bài TRÙNG.
 * Env: FIELD_URL (trang lĩnh vực, mặc định Tiếng Hàn), LIST_URLS (các trang chủ đề, ngăn bằng dấu phẩy; bỏ trống thì tự tìm các chủ đề TOPIK/Đề thi
 *      ở trang lĩnh vực), MA_PATTERN (mặc định PBT-T[12]-\d{4}), MA_LIST (chỉ xét các mã này, ngăn bằng dấu phẩy; bỏ trống = mọi mã), RESULT_FILE.
 * Quy ước kiểm: TOPIK I mỗi mã đúng 1 bài; TOPIK II mỗi mã đúng 2 bài (Nghe + Viết, Đọc). Nhiều hơn = TRÙNG, ít hơn = THIẾU (hoặc nằm ở trang chủ đề không được quét).
 * Giới hạn: chỉ thấy những bài hiện trên trang chủ đề (đã cuộn xuống 15 lần); bài ở chủ đề không được quét hoặc riêng tư ở nơi khác thì không thấy.
 */
test('liệt kê bài đề thi', async ({ page }) => {
  test.setTimeout(900_000);
  const lp = new LoginPage(page); await lp.goto(); await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  const pat = new RegExp(process.env.MA_PATTERN ?? 'PBT-T[12]-\\d{4}', 'i');
  const only = (process.env.MA_LIST ?? '').split(',').map((x) => x.trim().toUpperCase()).filter(Boolean);
  const cuon = async () => {
    for (let i = 0; i < 20; i++) {
      await page.mouse.wheel(0, 4000); await page.waitForTimeout(700);
      const them = page.getByRole('button', { name: /xem thêm|tải thêm|hiển thị thêm|load more/i }).first();   // trang có nút "Xem thêm" thì bấm hết
      if (await them.count().catch(() => 0)) { await them.click({ timeout: 3000 }).catch(() => {}); await page.waitForTimeout(1200); }
    }
  };
  const links = () => page.evaluate(() => Array.from(document.querySelectorAll('a')).map((a) => ({
    t: (a.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 200), h: (a as HTMLAnchorElement).href })));
  let urls = (process.env.LIST_URLS ?? '').split(',').map((x) => x.trim()).filter(Boolean);
  if (!urls.length) {
    await page.goto(process.env.FIELD_URL ?? 'https://miwiz.net/study/field/tieng-han-32893'); await page.waitForLoadState('networkidle'); await page.waitForTimeout(3000); await cuon();
    urls = Array.from(new Set((await links()).filter((x) => /topik|đề thi/i.test(x.t) && /\/study\//.test(x.h)).map((x) => x.h))).slice(0, 12);
    console.log('CHU_DE_TIM_THAY ' + (urls.join(' , ') || '(không thấy chủ đề nào; truyền LIST_URLS)'));
  }
  const byMa = new Map<string, Map<string, { t: string; h: string; trang: string }>>();
  for (const u0 of urls) {
    // trang chủ đề có phân trang (?page=N): đọc lần lượt tới khi một trang không còn bài mới (tối đa 40 trang)
    for (let pg = 1; pg <= 40; pg++) {
      const u = u0.replace(/[?&]page=\d+/, '') + (pg === 1 ? '' : (u0.includes('?') ? '&' : '?') + 'page=' + pg);
      await page.goto(u); await page.waitForLoadState('networkidle'); await page.waitForTimeout(3000); await cuon();
      const tatca = await links(); let coMa = 0, moi = 0;
      for (const x of tatca) {
        const m = (x.t + ' ' + x.h).match(pat);
        if (m) coMa++;
        if (!m) continue;
        const ma = m[0].toUpperCase();
        if (only.length && !only.includes(ma)) continue;
        if (!/\/[a-z0-9-]*\d+\/?$/.test(x.h.split('?')[0]) || /\/study\//.test(x.h)) continue;   // chỉ link tới một bài học (slug kết thúc bằng id số), không phải trang chủ đề
        if (!byMa.has(ma)) byMa.set(ma, new Map());
        const k = x.h.split('?')[0];
        if (!byMa.get(ma)!.has(k)) moi++;
        byMa.get(ma)!.set(k, { t: x.t, h: k, trang: u });
      }
      console.log(`DIAG ${u}: ${tatca.length} link trên trang, ${coMa} link có mã đề, ${moi} bài mới`);
      if (moi === 0) break;
    }
  }
  const out: string[] = [];
  for (const ma of Array.from(byMa.keys()).sort()) {
    for (const b of byMa.get(ma)!.values()) out.push(`BAI ${ma} | ${b.h} | ${b.t}`);
  }
  const tomtat: string[] = [];
  for (const ma of (only.length ? only : Array.from(byMa.keys())).sort()) {
    const n = byMa.get(ma)?.size ?? 0, can = /-T2-/.test(ma) ? 2 : 1;
    tomtat.push(`TOMTAT ${ma}: ${n} bài (cần ${can}) -> ${n > can ? 'TRÙNG BÀI' : n < can ? 'THIẾU (hoặc ở chủ đề không quét)' : 'ĐỦ'}`);
  }
  const text = [...out, ...tomtat].join('\n');
  console.log(text);
  if (process.env.RESULT_FILE) fs.writeFileSync(process.env.RESULT_FILE, text + '\n');
});
