#!/usr/bin/env node
// Omniwright motion check. Opens ONE page in a real browser, scrolls it, measures, and saves pictures.
// Needs "playwright" or "playwright-core" in the project. Sends nothing anywhere.
import { createRequire } from 'node:module';
import { mkdirSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const args = process.argv.slice(2), url = args.find((a) => /^(https?|file):/.test(a));
const opt = (n, d) => { const i = args.indexOf('--' + n); return i < 0 ? d : args[i + 1]; };
if (!url) { console.log('Use: node motion-check.mjs http://localhost:3000 [--out folder] [--slow 4] [--mobile] [--channel chrome] [--click ".menu"]'); process.exit(2); }
const out = resolve(opt('out', 'motion-report')), slow = Number(opt('slow', 4)), mobile = args.includes('--mobile');
const need = createRequire(join(process.cwd(), 'package.json'));
let pw;
for (const n of ['playwright', 'playwright-core', '@playwright/test']) { try { pw = await import(pathToFileURL(need.resolve(n)).href); break; } catch { /* try the next */ } }
if (!pw) { console.log('Playwright is not installed in this project. Ask the user, then: npm install --save-dev playwright'); process.exit(2); }
const chromium = pw.chromium ?? pw.default.chromium;
mkdirSync(out, { recursive: true });

const browser = await chromium.launch({ channel: opt('channel'), args: ['--enable-unsafe-swiftshader'] });
const view = mobile ? { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true } : { viewport: { width: 1280, height: 800 } };

async function open(extra = {}) {
  const ctx = await browser.newContext({ ...view, ...extra }), page = await ctx.newPage(), errors = [];
  let bytes = 0;
  page.on('pageerror', (e) => errors.push(e.message.split('\n')[0]));
  page.on('console', (m) => { if (m.type() === 'error' && !/favicon\.ico/.test(m.location().url)) errors.push(m.text().slice(0, 200)); });
  page.on('response', async (r) => { try { bytes += Number((await r.allHeaders())['content-length'] ?? (await r.body()).length); } catch { /* cancelled */ } });
  await page.addInitScript(() => {
    window.__m = { shift: 0, lcp: 0, long: [] };
    const watch = (type, fn) => { try { new PerformanceObserver((l) => l.getEntries().forEach(fn)).observe({ type, buffered: true }); } catch { /* not supported */ } };
    watch('layout-shift', (e) => { if (!e.hadRecentInput) window.__m.shift += e.value; });
    watch('largest-contentful-paint', (e) => { window.__m.lcp = e.startTime; });
    watch('longtask', (e) => window.__m.long.push(Math.round(e.duration)));
  });
  await page.goto(url, { waitUntil: 'load' });
  await page.waitForTimeout(1500);
  return { ctx, page, errors, size: () => bytes };
}

// 1. Normal visitor: measure while scrolling down and up.
const a = await open(), { page } = a;
if (opt('click')) { await page.click(opt('click')); await page.waitForTimeout(700); await page.screenshot({ path: join(out, 'after-click.png') }); }
const cdp = await a.ctx.newCDPSession(page);
if (slow > 1) await cdp.send('Emulation.setCPUThrottlingRate', { rate: slow });
const scroll = await page.evaluate(async () => {
  const el = document.scrollingElement, max = el.scrollHeight - innerHeight, times = [];
  const before = window.__m.long.length;
  await new Promise((done) => {
    const start = performance.now(), dur = Math.min(9000, 1500 + max * 0.9); let last = start;
    const step = (t) => { times.push(t - last); last = t; const p = (t - start) / dur; scrollTo({ top: max * (p < .6 ? p / .6 : Math.max(0, 1 - (p - .6) / .4)), behavior: 'instant' }); p < 1 ? requestAnimationFrame(step) : done(); };
    requestAnimationFrame(step);
  });
  return { height: Math.round(el.scrollHeight), frames: times.slice(2), long: window.__m.long.slice(before) };
});
if (slow > 1) await cdp.send('Emulation.setCPUThrottlingRate', { rate: 1 });
const m = await page.evaluate(() => {
  let gpu = 'none';
  try { const g = document.createElement('canvas').getContext('webgl'), x = g.getExtension('WEBGL_debug_renderer_info'); gpu = g.getParameter(x ? x.UNMASKED_RENDERER_WEBGL : g.RENDERER); } catch { /* no WebGL */ }
  return { shift: window.__m.shift, lcp: window.__m.lcp, gpu, canvas: document.querySelectorAll('canvas').length };
});
const f = scroll.frames.sort((x, y) => x - y), n = f.length || 1;

// 2. Pictures along the way.
const max = Math.max(0, scroll.height - view.viewport.height), shots = Math.min(9, 1 + Math.ceil(max / (view.viewport.height * 0.8)));
for (let i = 0; i < shots; i++) { await page.evaluate((y) => scrollTo({ top: y, behavior: 'instant' }), shots > 1 ? max * i / (shots - 1) : 0); await page.waitForTimeout(900); await page.screenshot({ path: join(out, `scroll-${i}.png`) }); }
const wide = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
await a.ctx.close();

// 3. Reduced motion: does something still move by itself, and is all text there?
const text = (p) => p.evaluate(() => { let seen = 0, hidden = 0; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); while (w.nextNode()) { const e = w.currentNode.parentElement, len = w.currentNode.textContent.trim().length; if (!len || e.closest('script,style,noscript,template,dialog:not([open]),[hidden],[popover]:not(:popover-open)') || (e.closest('[id]') && document.querySelector('[aria-expanded=false][aria-controls="' + CSS.escape(e.closest('[id]').id) + '"]'))) continue; let o = 1, vis = getComputedStyle(e).visibility !== 'hidden' && e.getClientRects().length > 0; for (let q = e; q; q = q.parentElement) o *= Number(getComputedStyle(q).opacity); (vis && o > .5) ? seen += len : hidden += len; } return { seen, hidden }; });
const r = await open({ reducedMotion: 'reduce' });
const running = await r.page.evaluate(() => document.getAnimations().filter((x) => x.playState === 'running' && x.effect?.getTiming().iterations === Infinity).length);
const s1 = await r.page.screenshot(); await r.page.waitForTimeout(1200); const s2 = await r.page.screenshot({ path: join(out, 'reduced-motion.png') });
const reducedText = await text(r.page); await r.ctx.close();

// 4. No JavaScript: is the text there?
const ctx = await browser.newContext({ ...view, javaScriptEnabled: false }), plain = await ctx.newPage();
await plain.goto(url); await plain.screenshot({ path: join(out, 'no-javascript.png') });
const words = (await plain.locator('body').innerText().catch(() => '')).trim().length;
await browser.close();

const pct = (x) => Math.round(1000 * x / n) / 10, late = pct(f.filter((t) => t > 33.4).length), worst = Math.round(f[n - 1] ?? 0);
const weak = m.canvas > 0 && /swiftshader|llvmpipe|software|none/i.test(m.gpu); // 3D is drawn by the processor here, so frame numbers mean little
const rows = [
  ['Frames over 33 ms while scrolling', late + ' %', late < 5, late > 15 && !weak], ['Longest frame', worst + ' ms', worst < 100, worst > 200 && !weak],
  ['Long tasks while scrolling', scroll.long.length + (scroll.long.length ? ` (longest ${Math.max(...scroll.long)} ms)` : ''), scroll.long.length === 0, false],
  ['Layout shift', m.shift.toFixed(3), m.shift < .1, m.shift > .25], ['Largest content visible, this computer', Math.round(m.lcp) + ' ms', m.lcp < 2500, m.lcp > 4000],
  ['Loaded in total', (a.size() / 1e6).toFixed(2) + ' MB', a.size() < 3e6, false], ['Page wider than the screen', wide + ' px', wide <= 0, wide > 0],
  ['Errors', a.errors.length ? a.errors.slice(0, 3).join(' | ') : 'none', !a.errors.length, a.errors.length > 0],
  ['Reduced motion: endless animations', String(running), running === 0, running > 0], ['Reduced motion: picture changes by itself', s1.equals(s2) ? 'no' : 'yes', s1.equals(s2), false],
  ['Reduced motion: hidden letters', `${reducedText.hidden} of ${reducedText.seen + reducedText.hidden}`, reducedText.hidden === 0, reducedText.seen === 0], ['Text without JavaScript', words + ' letters', words > 50, false],
];
const md = ['# Motion check', '', `${url}, ${mobile ? 'phone size' : 'desktop size'}, processor slowed ${slow} times`, '', '| | Measured | |', '|---|---|---|', ...rows.map(([a1, b, good, bad]) => `| ${a1} | ${b} | ${good ? 'good' : bad ? 'FIX' : 'look'} |`), ...(weak ? ['', 'This computer has no graphics card for the browser, so 3D is much slower here than on a phone. Compare before and after, and test on a real device.'] : []), '', 'Pictures in this folder: look at every one. Numbers do not say whether it feels right.', ''].join('\n');
writeFileSync(join(out, 'report.md'), md);
console.log(md);
process.exit(rows.some(([, , good, bad]) => !good && bad) ? 1 : 0);
