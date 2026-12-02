// Ukens produkt — grafiky pre jeden týždeň z JSON-u v uker/.
// Použitie: node render.js uker/2026-12-06_kjoleskapsrens.json <výstupný priečinok>
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const cfg = path.resolve(process.argv[2]);
const out = path.resolve(process.argv[3] || '.');
const U = JSON.parse(fs.readFileSync(cfg, 'utf8'));
fs.mkdirSync(out, { recursive: true });

const jobs = [
  ['portrait', 'kort', null, 1080, 1350],
  ['square', 'kort', null, 1080, 1080],
  ['story', 'kort', null, 1080, 1920],
  ['portrait', 'forside', null, 1080, 1350, 'karusell_1'],
  ...U.steg.map((_, i) => ['portrait', 'steg', i, 1080, 1350, `karusell_${i + 2}`]),
  ['portrait', 'kort', null, 1080, 1350, `karusell_${U.steg.length + 2}`],
  ...(U.epost_tittel ? [['epost', 'epost', null, 1200, 800, 'email']] : []),
];

(async () => {
  const b = await chromium.launch();
  for (const [f, m, i, w, h, name] of jobs) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    await p.addInitScript(u => { window.UKE = u; }, U);
    await p.goto('file://' + __dirname + `/ukens.html?f=${f}&m=${m}` + (i !== null ? `&i=${i}` : ''));
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(700);
    const file = `${out}/ukens_${U.slug}_${name || f}.jpg`;
    await p.screenshot({ path: file, type: 'jpeg', quality: 92 });
    console.log(file);
    await p.close();
  }
  await b.close();
})();
