// Renders the signature images (2x) from gen-assets.html into assets/.
// Headshots: one per person in team.json with "photo": true, read from src/photos/<slug>.png.
// Run: node gen-assets.js   (needs Playwright with Chromium)
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const team = JSON.parse(fs.readFileSync('team.json', 'utf8'));
  const photos = team.people.filter(p => p.photo && fs.existsSync(`src/photos/${p.slug}.png`)).map(p => p.slug);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 700, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve('gen-assets.html'));
  await p.evaluate(slugs => {
    for (const s of slugs) {
      const d = document.createElement('div');
      d.className = 'el photo'; d.id = 'photo-' + s;
      d.style.backgroundImage = `url(src/photos/${s}.png)`;
      document.body.prepend(d);
    }
  }, photos);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  const map = { 'badge': 'f1-badge.png', 'badge-sm': 'f1-badge-sm.png', 'icon-email': 'icon-email.png', 'icon-web': 'icon-web.png', 'icon-linkedin': 'icon-linkedin.png', 'banner': 'banner.png', 'cardbottom': 'card-bottom.png', 'cardtop': 'card-top.png' };
  for (const s of photos) map['photo-' + s] = `photo-${s}.png`;
  for (const [id, f] of Object.entries(map)) await p.locator('#' + id).screenshot({ path: 'assets/' + f, omitBackground: true });
  await b.close();
})();
