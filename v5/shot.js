// Screenshots an HTML file at 2x. Run: node shot.js preview.html preview.png
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [,, file, out, w] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +(w || 1650), height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(file));
  await p.waitForTimeout(300);
  await p.screenshot({ path: out, fullPage: true });
  await b.close();
})();
