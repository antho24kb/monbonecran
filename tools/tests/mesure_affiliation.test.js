/* Test du suivi GA4 (consentement, page_view, affiliate_click enrichi). Aucun appel réel à Google ni aux marchands.
 * Lancer depuis la racine du dépôt :
 *   python3 -m http.server 8765 &   puis   NODE_PATH=$(npm root -g) node tools/tests/mesure_affiliation.test.js
 * (Playwright et Chromium doivent être installés.) Sortie : une ligne OK / ÉCHEC par contrôle.
 */
const { chromium } = require('playwright');
const BASE = 'http://localhost:8765';
const results = []; let fail = 0;
function check(name, cond, info) { results.push((cond ? 'OK  ' : 'ÉCHEC ') + name + (info ? '  ' + info : '')); if (!cond) fail++; }
async function newPage(browser, consent) {
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
  await ctx.route(/googletagmanager|cloudflareinsights|supabase\.co|fonts\.g/, r => r.fulfill({ status: 200, body: '' }));
  await ctx.route(/amazon\.fr|awin1|effiliation|electrodepot\.fr|joybuy/, r => r.fulfill({ status: 200, body: 'marchand' }));
  if (consent) await ctx.addInitScript(v => localStorage.setItem('mbe_consent', JSON.stringify({ v, t: Date.now() })), consent);
  const page = await ctx.newPage(); page.setDefaultTimeout(8000);
  page.errors = []; page.on('pageerror', e => page.errors.push(String(e)));
  return { ctx, page };
}
const events = (page, name) => page.evaluate(n => (window.dataLayer || []).filter(a => a[0] === 'event' && (!n || a[1] === n)).map(a => [a[1], a[2]]), name);
async function clickAff(page, sel) { const a = page.locator(sel).first(); await a.scrollIntoViewIfNeeded(); await a.click({ modifiers: [] }); await page.waitForTimeout(150); }
(async () => {
  const browser = await chromium.launch();
  // 1. consentement refusé : aucun événement
  { const { ctx, page } = await newPage(browser, 'denied');
    await page.goto(BASE + '/fiches/lg-oled-evo-c6/'); await page.waitForTimeout(300);
    await clickAff(page, '#prix a.fa-buy');
    const dl = await page.evaluate(() => window.dataLayer ? window.dataLayer.length : 0);
    check('Refus : rien envoyé, GA4 non chargé', dl === 0, 'dataLayer=' + dl);
    await ctx.close(); }
  // 2. bandeau : Accepter puis page_view unique
  { const { ctx, page } = await newPage(browser, null);
    await page.goto(BASE + '/'); await page.waitForTimeout(300);
    const before = await page.evaluate(() => (window.dataLayer || []).length);
    await page.getByRole('button', { name: 'Accepter' }).click(); await page.waitForTimeout(300);
    const pv = await events(page, 'page_view');
    check('Sans choix : rien avant « Accepter »', before === 0);
    check('Accepter : un seul page_view', pv.length === 1, JSON.stringify(pv.map(x => x[1].page_path)));
    // bande partenaires
    await clickAff(page, '.partners a.pe');
    let ev = (await events(page, 'affiliate_click')).pop();
    check('Accueil bande partenaires', ev && ev[1].shop === 'electrodepot' && ev[1].item_type === 'rayon' && ev[1].placement === 'bande_partenaires' && ev[1].page_type === 'accueil' && ev[1].position === 2, JSON.stringify(ev && ev[1]));
    await ctx.close(); }
  // 3. fiche + page par taille + réglages
  // 3 a. fiche réorganisée d'une TV de l'accueil (15/12/2026) : bloc « Voir le prix » avec l'offre vérifiée
  { const { ctx, page } = await newPage(browser, 'granted');
    await page.goto(BASE + '/fiches/lg-oled-evo-c6/'); await page.waitForTimeout(300);
    const n = await page.locator('#prix a[rel~=sponsored]').count();
    await clickAff(page, '#prix a[data-shop=lg]');
    let all = await events(page, 'affiliate_click'); let ev = all.pop();
    check('Fiche accueil : LG 55 pouces = prix_fiche, position 1', n === 5 && all.length === 0 && ev && ev[1].shop === 'lg' && ev[1].item_size === '55' && ev[1].placement === 'prix_fiche' && ev[1].position === 1, JSON.stringify(ev && ev[1]));
    await clickAff(page, '#prix a[data-shop=joybuy]');
    ev = (await events(page, 'affiliate_click')).pop();
    check('Fiche accueil : Joybuy 55 pouces = prix_fiche, position 3', ev && ev[1].shop === 'joybuy' && ev[1].page_type === 'fiche' && ev[1].placement === 'prix_fiche' && ev[1].position === 3 && ev[1].item_slug === 'lg-oled-evo-c6', JSON.stringify(ev && ev[1]));
    const gen = await page.locator('a[href*="amazon.fr/s?"]').count();
    check('Fiche accueil : aucun lien de recherche générique', gen === 0, 'liens=' + gen);
    check('Fiche accueil sans erreur JS', page.errors.length === 0, page.errors.join(' | '));
    await ctx.close(); }
  for (const [path, type, size] of [['/fiches/lg-oled-evo-c6/55/', 'fiche_taille', '55'], ['/reglages/lg-oled-evo-c6/', 'reglages', ''], ['/reglages/samsung-s95h/', 'reglages', '']]) {
    const { ctx, page } = await newPage(browser, 'granted');
    await page.goto(BASE + path); await page.waitForTimeout(300);
    await clickAff(page, '[data-seo=aff] a.buy[data-shop=amazon]');
    const all = await events(page, 'affiliate_click'); const ev = all.pop();
    check(path, all.length === 0 && ev && ev[1].shop === 'amazon' && ev[1].page_type === type && ev[1].placement === 'bloc_prix' && ev[1].position === (path === '/reglages/lg-oled-evo-c6/' ? 3 : 1) && ev[1].item_size === size && ev[1].item_slug === 'lg-oled-evo-c6' || path.includes('s95h') && ev[1].item_slug === 'samsung-s95h' && ev[1].link_text, JSON.stringify(ev && ev[1]));
    check(path + ' sans erreur JS', page.errors.length === 0, page.errors.join(' | '));
    await ctx.close(); }
  // 3 bis. boutons d'achat (étape 1) : bloc du haut, marchands secondaires, barre mobile, fin des réglages
  // Depuis le 15/12/2026 (#125) les boutons ne s'affichent que pour les TV de data/selection-achat.js : TCL C7L en fait partie, Hisense E7Q non.
  { const { ctx, page } = await newPage(browser, 'granted');
    await page.goto(BASE + '/fiches/hisense-e7q/'); await page.waitForTimeout(300);
    check('Fiche hors sélection : bloc « Où acheter » masqué', await page.locator('section.achat').isHidden());
    await ctx.close(); }
  { const { ctx, page } = await newPage(browser, 'granted');
    await page.goto(BASE + '/fiches/samsung-the-frame/'); await page.waitForTimeout(300);
    const box = await page.locator('section.achat').boundingBox();
    check('Fiche : bloc « Où acheter » visible sans défiler (mobile)', box && box.y + 120 < 844, 'y=' + (box && Math.round(box.y)));
    await clickAff(page, 'section.achat a.buy');
    let ev = (await events(page, 'affiliate_click')).pop();
    check('Fiche : Amazon en haut = achat_haut, position 1', ev && ev[1].placement === 'achat_haut' && ev[1].position === 1 && ev[1].shop === 'amazon' && ev[1].page_type === 'fiche', JSON.stringify(ev && ev[1]));
    await clickAff(page, 'section.achat a[data-shop=joybuy]');
    ev = (await events(page, 'affiliate_click')).pop();
    check('Fiche : Joybuy 43 pouces = position 2', ev && ev[1].shop === 'joybuy' && ev[1].item_size === '43' && ev[1].position === 2 && ev[1].item_slug === 'samsung-the-frame', JSON.stringify(ev && ev[1]));
    const barHidden = await page.locator('.achat-bar').isHidden();
    await page.evaluate(() => window.scrollTo(0, 980)); await page.waitForTimeout(400);
    const barOn = await page.locator('.achat-bar').isVisible();
    check('Barre mobile : cachée en haut, visible après le bloc', barHidden && barOn);
    const inView = await page.locator('.achat-bar').evaluate(b => { const r = b.getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth && r.bottom <= innerHeight; });
    check('Barre mobile : entièrement dans l\'écran', inView);
    await page.locator('.achat-bar a.buy').click(); await page.waitForTimeout(150);
    ev = (await events(page, 'affiliate_click')).pop();
    check('Barre mobile : clic = barre_mobile', ev && ev[1].placement === 'barre_mobile' && ev[1].shop === 'amazon', JSON.stringify(ev && ev[1]));
    await page.locator('[data-seo=aff]').scrollIntoViewIfNeeded(); await page.waitForTimeout(400);
    check('Barre mobile : masquée quand un autre bouton est à l\'écran', await page.locator('.achat-bar').isHidden());
    await page.evaluate(() => window.scrollTo(0, 980)); await page.waitForTimeout(400);
    await page.locator('.achat-bar button').click(); await page.waitForTimeout(200);
    await page.reload(); await page.waitForTimeout(300); await page.evaluate(() => window.scrollTo(0, 980)); await page.waitForTimeout(400);
    check('Barre mobile : fermée pour la session', await page.locator('.achat-bar').isHidden());
    check('Fiche : sans erreur JS', page.errors.length === 0, page.errors.join(' | '));
    await page.goto(BASE + '/fiches/samsung-the-frame/55/'); await page.waitForTimeout(300);
    const shops = await page.locator('section.achat a[rel~=sponsored]').evaluateAll(l => l.map(a => a.dataset.shop + ':' + a.dataset.l));
    check('Fiche taille 55 : seulement les marchands de cette taille', JSON.stringify(shops) === JSON.stringify(['amazon:Samsung The Frame 55 pouces', 'joybuy:Samsung The Frame 55 pouces']), JSON.stringify(shops));
    await page.goto(BASE + '/reglages/samsung-the-frame/'); await page.waitForTimeout(300);
    check('Réglages : pas de barre mobile', await page.locator('.achat-bar').count() === 0);
    await clickAff(page, '#acheter a[data-shop=joybuy]');
    ev = (await events(page, 'affiliate_click')).pop();
    check('Réglages : fin de page = achat_fin, Joybuy position 2', ev && ev[1].placement === 'achat_fin' && ev[1].shop === 'joybuy' && ev[1].position === 2 && ev[1].item_size === '43' && ev[1].page_type === 'reglages', JSON.stringify(ev && ev[1]));
    await ctx.close(); }
  // 3 bis b. TV LG hors sélection d'achat : seul le bloc LG est visible ; sélection : bouton LG en premier
  { const { ctx, page } = await newPage(browser, 'granted');
    for (const path of ['/fiches/lg-qned80-2026/', '/fiches/lg-qned81-2026/43/', '/fiches/lg-qned80-2026/75/', '/reglages/lg-qned80t/']) {
      await page.goto(BASE + path); await page.waitForTimeout(300);
      const vis = await page.locator('main a[rel~=sponsored]:not(.accgo)').evaluateAll(l => l.filter(a => a.offsetParent).map(a => a.dataset.shop));
      check('LG hors sélection ' + path, vis.length > 0 && vis.every(x => x === 'lg'), JSON.stringify(vis)); }
    for (const path of ['/fiches/lg-oled-b6/', '/fiches/lg-oled-b6/77/', '/fiches/lg-qned82-2026/65/', '/fiches/lg-oled-evo-g6/']) {
      await page.goto(BASE + path); await page.waitForTimeout(300);
      check('LG en premier ' + path, await page.locator('section.achat a[rel~=sponsored]').first().getAttribute('data-shop') === 'lg'); }
    await page.goto(BASE + '/'); await page.waitForTimeout(300);
    check('Accueil : encart LG, 15 liens (toutes les tailles en vente)', await page.locator('.lgp-b a[data-shop=lg]').count() === 15);
    await ctx.close(); }
  // 3 ter. modèle absent d'Amazon (SANS_AMAZON) : aucun lien Amazon, Joybuy en position 1, aucun bouton sans offre
  { const { ctx, page } = await newPage(browser, 'granted');
    for (const [path, n] of [['/fiches/tcl-c7l/', 3], ['/fiches/tcl-c7l/55/', 3], ['/fiches/tcl-c7l/65/', 0]]) {
      await page.goto(BASE + path);
      const shops = await page.locator('a[rel~=sponsored]').evaluateAll(l => l.map(a => a.dataset.shop));
      check('Sans Amazon ' + path, shops.length === n && shops.every(x => x === 'joybuy'), JSON.stringify(shops)); }
    for (const path of ['/', '/comparateur/', '/choisir-sa-tele/', '/classements-par-budget/', '/guide-des-technologies/', '/regler-sa-tele/']) {
      await page.goto(BASE + path);
      const r = await page.evaluate(() => { const c = ['TCL', 'C7L', '2026', 'Mini LED', '']; return [amzUrl(c, 55), /amazon/i.test(pickCard(c, 0, 55)), /joybuy/.test(pickCard(c, 0, 55)), /class="(buy|shop)"/.test(pickCard(c, 0, 65)), /amazon/.test(pickCard(['TCL', 'C8L', '2026', 'Mini LED', ''], 0, 55))]; });
      check('Sans Amazon : cartes ' + path, JSON.stringify(r) === '["",false,true,false,true]', JSON.stringify(r)); }
    await ctx.close(); }
  // 4. assistant : budget 500-900, 55", pas de jeu, je ne sais pas
  { const { ctx, page } = await newPage(browser, 'granted');
    await page.goto(BASE + '/choisir-sa-tele/'); await page.waitForTimeout(300);
    await page.locator('[data-act=budget]').nth(0).click(); await page.waitForTimeout(400);
    await page.locator('[data-act=bsize]', { hasText: '55 pouces' }).click(); await page.waitForTimeout(400);
    await page.locator('[data-act=bnogame]').click(); await page.waitForTimeout(400);
    await page.locator('[data-act=btech]').first().click(); await page.waitForTimeout(600);
    const url = page.url();
    // un lien direct ou un panneau de marchands
    const shopsBtn = page.locator('.pick button[data-act=shops]');
    let sel;
    if (await shopsBtn.count()) { await shopsBtn.first().click(); await page.waitForTimeout(300); sel = '.pick .shops:not([hidden]) a.shop >> nth=0'; }
    else sel = '.pick a.buy';
    await clickAff(page, sel);
    const all = await events(page, 'affiliate_click'); const ev = all.pop();
    check('Assistant (' + url.replace(BASE, '') + ')', ev && ev[1].page_type === 'assistant' && ['choix_marchand', 'carte_selection'].includes(ev[1].placement) && ev[1].position >= 1 && ev[1].item_size === '55', JSON.stringify(ev && ev[1]));
    // second clic : position 2 ou 3
    { const third = page.locator('.pick').nth(2); const d = third.locator('a.buy');
      if (await d.count()) await clickAff(page, '.pick >> nth=2 >> a.buy');
      else { if (await third.locator('.shops').isHidden()) await third.locator('button[data-act=shops]').click(); await page.waitForTimeout(200); await clickAff(page, '.pick >> nth=2 >> .shops a.shop'); }
      const e3 = (await events(page, 'affiliate_click')).pop();
      check('Assistant : 3e carte = position 3', e3 && e3[1].position === 3, JSON.stringify(e3 && e3[1])); }
    const pvs = await events(page, 'page_view');
    check('Assistant : page_view par étape, sans doublon', new Set(pvs.map(x => x[1].page_path)).size === pvs.length, pvs.map(x => x[1].page_path).join(' > '));
    await ctx.close(); }
  // 4 bis. règle du 26/12/2026 : une TV proposée a toujours un lien direct, dans la taille demandée ; toutes les tailles liées sont proposées
  for (const path of ['/', '/choisir-sa-tele/', '/classements-par-budget/', '/comparateur/', '/guide-des-technologies/']) {
    const { ctx, page } = await newPage(browser, 'denied');
    await page.goto(BASE + path);
    const r = await page.evaluate(() => {
      const faux = [], oublis = []; let n = 0;
      const voir = (c, sz, tailles) => { n++; const h = pickCard(c, 0, sz); if (!/rel="sponsored/.test(h) || /amazon\.fr\/s\?/.test(h) || tailles && tailles.indexOf(sz) < 0) faux.push(c[1] + ' ' + sz); };
      for (let b = 1; b < BUDGETS.length; b++) {
        poolModels().filter(m => m.p === b && mainSize(m)).slice(0, 3).forEach(m => voir(m.c, mainSize(m)));
        BSIZES.forEach(z => [null, 'QLED', 'Mini LED', 'OLED'].forEach(t => [false, true].forEach(g => recommendations(b, z.rep, t, g).picks.forEach(o => voir(o.m.c, o.size, z.rep)))));
      }
      poolModels().forEach(m => { for (let sz = 32; sz <= 116; sz++) if (directLinks(m.c, sz).length && (m.sizes.indexOf(sz) < 0 || !BSIZES.some(z => z.rep.indexOf(sz) >= 0))) oublis.push(m.c[1] + ' ' + sz); });
      return { n, faux, oublis };
    });
    check('Lien direct obligatoire ' + path, r.n > 100 && !r.faux.length && !r.oublis.length, JSON.stringify(r));
    await ctx.close(); }
  // 5. comparateur
  { const { ctx, page } = await newPage(browser, 'granted');
    await page.goto(BASE + '/comparateur/'); await page.waitForTimeout(300);
    await page.locator('[data-act=cpick]', { hasText: 'TCL C7L' }).click(); await page.waitForTimeout(200);
    await page.locator('[data-act=cpick]', { hasText: 'LG OLED B6' }).click(); await page.waitForTimeout(200);
    await page.locator('[data-act=cgo]').click(); await page.waitForTimeout(400);
    await clickAff(page, 'table.cmp a.buy >> nth=1');
    const ev = (await events(page, 'affiliate_click')).pop();
    check('Comparateur, 2e colonne', ev && ev[1].page_type === 'comparateur' && ev[1].placement === 'comparateur_tableau' && ev[1].position === 2, JSON.stringify(ev && ev[1]));
    await ctx.close(); }
  // 6. classements
  { const { ctx, page } = await newPage(browser, 'granted');
    await page.goto(BASE + '/classements-par-budget/'); await page.waitForTimeout(300);
    await page.locator('[data-act=rbud]').nth(1).click(); await page.waitForTimeout(400);
    const b = page.locator('.pick a.buy');
    if (await b.count()) await clickAff(page, '.pick a.buy');
    else { await page.locator('.pick button[data-act=shops]').first().click(); await page.waitForTimeout(200); await clickAff(page, '.pick .shops:not([hidden]) a.shop'); }
    const ev = (await events(page, 'affiliate_click')).pop();
    check('Classements', ev && ev[1].page_type === 'classements' && ev[1].position >= 1, JSON.stringify(ev && ev[1]));
    await ctx.close(); }
  // 7. clic molette compté une fois ; double clic compté une fois
  { const { ctx, page } = await newPage(browser, 'granted');
    await page.goto(BASE + '/fiches/samsung-s95h/'); await page.waitForTimeout(300);
    const a = page.locator('a.buy').first(); await a.scrollIntoViewIfNeeded();
    await a.click({ button: 'middle' }); await page.waitForTimeout(200);
    let n = (await events(page, 'affiliate_click')).length;
    check('Clic molette compté', n === 1, 'n=' + n);
    await page.waitForTimeout(900);
    await a.dblclick(); await page.waitForTimeout(300);
    n = (await events(page, 'affiliate_click')).length;
    check('Double clic compté une seule fois', n === 2, 'n=' + n);
    await ctx.close(); }
  // 8. déduction marchand / taille hors attributs
  { const { ctx, page } = await newPage(browser, 'granted');
    await page.goto(BASE + '/'); await page.waitForTimeout(300);
    const r = await page.evaluate(() => {
      function mk(h, attrs) { const a = document.createElement('a'); a.href = h; a.rel = 'sponsored'; Object.entries(attrs || {}).forEach(([k, v]) => a.setAttribute(k, v)); document.body.appendChild(a); return window.__mbeAff.params(a); }
      return [mk('https://www.awin1.com/cread.php?awinmid=123928&awinaffid=3131233&ued=' + encodeURIComponent('https://www.joybuy.fr/dp/tcl-55c7l-tv'), { 'data-l': 'TCL C7L' }),
              mk('https://track.effiliation.com/servlet/effi.redir?id_compteur=23326676&url=' + encodeURIComponent('https://www.electrodepot.fr/qled-hisense-65e7s.html'), { 'data-l': 'Hisense E7S' }),
              mk('https://www.amazon.fr/s?k=Samsung%20S95H%2077%20pouces&tag=monbonecranfr-21'),
              mk('https://www.amazon.fr/dp/B0GYQ4CYGZ?tag=monbonecranfr-21', { 'data-l': 'LG OLED evo C6' })];
    });
    check('Joybuy déduit + taille 55', r[0].shop === 'joybuy' && r[0].item_size === '55', JSON.stringify(r[0]));
    check('ElectroDepot déduit + taille 65', r[1].shop === 'electrodepot' && r[1].item_size === '65', JSON.stringify(r[1]));
    check('Amazon recherche + taille 77', r[2].shop === 'amazon' && r[2].item_size === '77' && r[2].item_label === 'Samsung S95H 77 pouces', JSON.stringify(r[2]));
    check('Amazon ASIN, taille inconnue', r[3].shop === 'amazon' && r[3].item_size === '' && r[3].item_slug === 'lg-oled-evo-c6', JSON.stringify(r[3]));
    await ctx.close(); }
  // 9. accessoires des pages de réglages (mbe-accessoires.js)
  { const { ctx, page } = await newPage(browser, 'granted');
    const etat = () => page.evaluate(() => {
      const vu = s => [...document.querySelectorAll(s)].filter(a => a.getClientRects().length).length;
      return { bloc: document.querySelectorAll('#accessoires').length, noms: [...document.querySelectorAll('#accessoires .acct b')].map(b => b.textContent).join(', '), acc: vu('#accessoires a.accgo'), tele: vu('a[rel~=sponsored]:not(.accgo)') };
    });
    await page.goto(BASE + '/reglages/tcl-c89l/'); await page.waitForTimeout(500);
    let r = await etat();
    check('Réglages hors sélection : 3 accessoires, aucun bouton télé', r.bloc === 1 && r.acc === 3 && r.tele === 0 && /^Câble HDMI 2\.1/.test(r.noms), JSON.stringify(r));
    await clickAff(page, '#accessoires a.accgo');
    const ev = (await events(page, 'affiliate_click')).map(x => x[1]);
    check('Clic accessoire mesuré', ev.length === 1 && ev[0].item_type === 'accessoire' && ev[0].placement === 'accessoires' && ev[0].position === 1 && ev[0].item_size === '' && ev[0].page_type === 'reglages', JSON.stringify(ev[0]));
    await page.goto(BASE + '/reglages/samsung-s95h/'); await page.waitForTimeout(500); r = await etat();
    check('Réglages dans la sélection : boutons télé conservés', r.bloc === 1 && r.acc === 3 && r.tele >= 2, JSON.stringify(r));
    await page.goto(BASE + '/reglages/samsung-cu700c/'); await page.waitForTimeout(500); r = await etat();
    check('Télé sans HDMI 2.1 : pas de câble conseillé', r.bloc === 1 && /^Multiprise/.test(r.noms), JSON.stringify(r));
    for (const u of ['/reglages/samsung/', '/fiches/tcl-c89l/', '/regler-sa-tele/']) { await page.goto(BASE + u); await page.waitForTimeout(400); r = await etat(); check('Pas de bloc accessoires sur ' + u, r.bloc === 0, JSON.stringify(r)); }
    check('Accessoires : aucune erreur JS', page.errors.length === 0, page.errors.join(' | '));
    await ctx.close(); }
  await browser.close();
  console.log(results.join('\n')); console.log(fail ? fail + ' échec(s)' : 'Tous les tests passent');
  process.exit(fail ? 1 : 0);
})();
