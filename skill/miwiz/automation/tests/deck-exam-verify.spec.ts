import { test } from '@playwright/test';
import * as path from 'path';

/**
 * Kiểm từng thẻ của một bộ thẻ đề thi trên Miwiz so với bo-the-*.json: câu hỏi, đáp án, loại thẻ, audio, ảnh; không còn ❶ trong câu hỏi.
 * Env: DECK_URL, DECK_JSON; tuỳ chọn FROM, TO (khoảng câu; mặc định cả bộ), RESULT_FILE (ghi kết quả JSON để b9_check_media.py đưa vào báo cáo vòng 2).
 * Kiểm cả MEDIA: audio phải tải được và ĐÚNG DUNG LƯỢNG tệp gốc; ảnh phải hiển thị và tải được (Miwiz nén lại ảnh nên không so dung lượng; đặt MEDIA_DUMP=<thư mục> để lưu ảnh tải về, b9_check_media.py so nội dung hình với ảnh gốc). Mỗi thẻ mất khoảng 8 giây nên chia lô nếu bộ dài.
 */
import * as fs from 'fs';
import { LoginPage } from '../pages/LoginPage';
const norm = (s: string) => s.replace(/\s+/g, ' ').trim();
test('kiểm bộ thẻ', async ({ page }) => {
  test.setTimeout(900_000);
  const deckName = JSON.parse(fs.readFileSync(process.env.DECK_JSON!, 'utf-8')).deckName as string;
  const cards = JSON.parse(fs.readFileSync(process.env.DECK_JSON!, 'utf-8')).cards as any[];
  const first = cards[0].cau;
  const from = Number(process.env.FROM ?? first), to = Number(process.env.TO ?? cards[cards.length - 1].cau);
  const lp = new LoginPage(page); await lp.goto(); await lp.login(process.env.MIWIZ_USER!, process.env.MIWIZ_PASS!);
  const pencil = 'button:has([class*="pencil"]), button:has([class*="ri-edit"]), button:has([class*="edit-line"])';
  const bad: string[] = []; let ok = 0; const errsMedia: string[] = []; let mediaOk = 0;
  const BASE = path.dirname(path.resolve(process.env.DECK_JSON!));
  for (const c of cards.filter(x => x.cau >= from && x.cau <= to)) {
    console.log(`  … câu ${c.cau}`);
    await page.goto(process.env.DECK_URL!); await page.waitForLoadState('networkidle'); await page.waitForTimeout(1800);
    const b = page.locator(pencil).nth(c.cau - first + 1); await b.scrollIntoViewIfNeeded(); await b.click();
    const dlg = page.locator('[role="dialog"]'); await dlg.locator('textarea[name="question"]').waitFor({ timeout: 15000 }); await page.waitForTimeout(1200);
    const got = await dlg.evaluate((el) => ({
      q: (el.querySelector('textarea[name="question"]') as HTMLTextAreaElement).value,
      type: (el.querySelector('select') as HTMLSelectElement | null)?.selectedOptions[0]?.textContent?.trim() ?? el.textContent?.match(/\d\. (Trắc nghiệm hình ảnh|Trắc nghiệm)/)?.[0] ?? '',
      ans: [...el.querySelectorAll('input[name^="answers."][name$=".answer_text"]')].map(i => (i as HTMLInputElement).value),
      correct: [...el.querySelectorAll('button[role="radio"]')].map(b => b.getAttribute('aria-checked') === 'true'),
      audio: el.querySelectorAll('audio').length,
      img: el.querySelectorAll('img').length,
      audioSrc: [...el.querySelectorAll('audio')].map((a) => (a as HTMLAudioElement).currentSrc || (a as HTMLAudioElement).src || (a.querySelector('source') as HTMLSourceElement | null)?.src || ''),
      imgSrc: [...el.querySelectorAll('img')].map((i) => ({ src: (i as HTMLImageElement).src, ok: (i as HTMLImageElement).complete && (i as HTMLImageElement).naturalWidth > 0 })).filter((x) => /storage|googleapis/.test(x.src)),
    }));
    // MEDIA: tải về từ Miwiz và so dung lượng với tệp gốc
    const raw = (u: string) => (u.includes('/_next/image') ? decodeURIComponent((u.match(/[?&]url=([^&]+)/) ?? [])[1] ?? u) : u);
    const sizeOf = async (u: string) => { try { const r = await page.request.get(raw(u), { timeout: 20_000 }); return r.ok() ? (await r.body()).length : -r.status(); } catch { return -1; } };
    const media: string[] = [];
    if (c.audio) {
      if (got.audioSrc[0]) { const sz = await sizeOf(got.audioSrc[0]); const want = fs.statSync(path.join(BASE, c.audio)).size; if (sz !== want) media.push(`audio tải về ${sz} byte khác tệp gốc ${want}`); }
    }
    const wantImgs: string[] = c.type === 8 ? c.answers.map((a: any) => a.image) : (c.image ? [c.image] : []);
    if (got.imgSrc.length < wantImgs.length) media.push(`chỉ thấy ${got.imgSrc.length}/${wantImgs.length} ảnh`);
    else for (let k = 0; k < wantImgs.length; k++) {
      // Miwiz nén lại ảnh khi lưu nên KHÔNG so dung lượng; kiểm ảnh hiển thị được, rồi lưu bản tải về để b9_check_media.py so nội dung hình với ảnh gốc
      if (!got.imgSrc[k].ok) { media.push(`ảnh ${k + 1} không hiển thị`); continue; }
      let r;
      try { r = await page.request.get(raw(got.imgSrc[k].src), { timeout: 20_000 }); } catch (e) { media.push(`ảnh ${k + 1} tải quá 20 giây`); continue; }
      if (!r.ok()) { media.push(`ảnh ${k + 1} không tải được (${r.status()})`); continue; }
      if (process.env.MEDIA_DUMP) {
        fs.mkdirSync(process.env.MEDIA_DUMP, { recursive: true });
        fs.writeFileSync(path.join(process.env.MEDIA_DUMP, `${c.cau}_${k + 1}.bin`), await r.body());
      }
    }
    if (media.length) errsMedia.push(`câu ${c.cau}: ${media.join('; ')}`); else mediaOk++;
    const errs: string[] = [];
    if (norm(got.q) !== norm(c.question)) errs.push('câu hỏi khác bản dữ liệu');
    if (/[❶❷❸❹]/.test(got.q)) errs.push('còn ❶ trong câu hỏi');
    if (JSON.stringify(got.correct) !== JSON.stringify(c.answers.map((a: any) => !!a.correct))) {
      errs.push('đánh dấu đáp án đúng khác bản dữ liệu');
    }
    if (c.type === 2) {
      const want = c.answers.map((a: any) => norm(a.text));
      if (JSON.stringify(got.ans.map(norm)) !== JSON.stringify(want)) errs.push('đáp án khác: ' + JSON.stringify(got.ans));
      for (const t of want) if (t.length > 6 && norm(got.q).includes(t)) errs.push('đáp án lọt vào câu hỏi: ' + t);
      if (!/Trắc nghiệm/.test(got.type) || /hình ảnh/.test(got.type)) errs.push('sai loại: ' + got.type);
    } else if (!/hình ảnh/.test(got.type)) errs.push('sai loại: ' + got.type);
    if (c.audio && got.audio < 1) errs.push('mất audio');
    if (!c.audio && got.audio > 0) errs.push('có audio thừa');
    const wantImg = c.type === 8 ? c.answers.length : (c.image ? 1 : 0);
    if (got.img < wantImg) errs.push(`thiếu ảnh (${got.img}/${wantImg})`);
    if (errs.length) bad.push(`câu ${c.cau}: ${errs.join('; ')}`); else ok++;
    await page.keyboard.press('Escape'); await page.waitForTimeout(400);
  }
  console.log(`KIỂM ${from}-${to}: nội dung đạt ${ok}, lỗi ${bad.length}; media đạt ${mediaOk}, lỗi ${errsMedia.length}`); bad.concat(errsMedia).forEach(x => console.log('  LỖI', x));
  if (process.env.RESULT_FILE) {
    const rows = [
      { ma: 'U1', muc: 'GHI CHÚ', mo_ta: `bộ thẻ "${deckName}": kiểm ${ok + bad.length} thẻ (câu ${from}-${to}), nội dung đạt ${ok}; audio và ảnh tải được ở ${mediaOk} thẻ (audio đúng dung lượng gốc)` },
      ...bad.map((x) => ({ ma: 'U1', muc: /chỉ có đáp án lọt|đáp án lọt vào câu hỏi/.test(x) && !/;/.test(x.replace(/^câu \d+: /, '')) ? 'CẢNH BÁO' : 'CHẶN', mo_ta: `${deckName}: ${x}` })),
      ...errsMedia.map((x) => ({ ma: 'U1', muc: 'CHẶN', mo_ta: `${deckName}: ${x}` })),
    ];
    fs.mkdirSync(path.dirname(process.env.RESULT_FILE), { recursive: true });
    fs.writeFileSync(process.env.RESULT_FILE, JSON.stringify({ doi_tuong: 'bo-the', ten: deckName, rows }, null, 1));
  }
});
