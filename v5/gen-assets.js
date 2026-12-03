// Renders the signature images (2x) from gen-assets.html into assets/.
// Run: node gen-assets.js   (needs Playwright with Chromium)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 700, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve('gen-assets.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  const map = { 'photo-oliwer':'photo-oliwer.png',
    'badge':'f1-badge.png','badge-sm':'f1-badge-sm.png','banner':'banner.png','cardbottom':'card-bottom.png','cardtop':'card-top.png' };
  for (const [id, f] of Object.entries(map)) await p.locator('#' + id).screenshot({ path: 'assets/' + f, omitBackground: true });
  await b.close();
})();
