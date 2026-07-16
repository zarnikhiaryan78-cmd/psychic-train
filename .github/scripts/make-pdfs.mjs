// Regenerates the downloadable resume PDFs from the deployed pages.
// Run from the repo root (CI): node .github/scripts/make-pdfs.mjs
import { chromium } from 'playwright';
import { resolve } from 'path';

const jobs = [
  ['index.html', 'Ary-Zar-Resume-EN.pdf'],
  ['de/index.html', 'Ary-Zar-Resume-DE.pdf'],
  ['fa/index.html', 'Ary-Zar-Resume-FA.pdf'],
];

const browser = await chromium.launch();
for (const [src, out] of jobs) {
  const page = await browser.newPage();
  await page.goto('file://' + resolve(src), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  await page.pdf({ path: 'assets/' + out, format: 'Letter', printBackground: true });
  console.log('wrote assets/' + out);
  await page.close();
}
await browser.close();
