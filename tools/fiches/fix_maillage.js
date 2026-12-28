// Maillage interne (04/12/2026) : relie chaque fiche technique, chaque page de réglages et les pages
// Classements / Comparateur entre elles, à partir des données de l'appli (aucune donnée dupliquée).
//   NODE_PATH=$(npm root -g) node tools/fiches/fix_maillage.js
//
// - Fiche principale /fiches/<slug>/ : bloc « Pour aller plus loin » (classement, concurrents, même gamme, guides),
//   placé avant les liens de bas de page.
// - Page /reglages/<slug>/ : bloc « Fiche technique et modèles à comparer » (fiche du modèle, concurrents,
//   ou modèles récents de la marque pour un ancien téléviseur, classements, comparateur), avant « Autres réglages ».
// Le bloc est encadré par <!-- maillage:debut --> / <!-- maillage:fin --> : il est remplacé à chaque passage
// (idempotent). Jamais de lien vers une page inexistante, jamais de lien externe ni de nom de source.
// À relancer après gen_reglages_modeles.js (qui l'appelle lui-même), seo_aff.py ou toute nouvelle fiche.
const fs = require("fs"), path = require("path");
const gelee = require("./gel.js");
const { chromium } = require("playwright");
const root = path.join(__dirname, "..", "..");
const esc = t => String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const B = "<!-- maillage:debut -->", E = "<!-- maillage:fin -->";
const exists = u => u && fs.existsSync(path.join(root, u, "index.html"));
const BUDGETS_SHORT = ["moins de 500 €", "de 500 à 900 €", "de 900 à 1 500 €", "de 1 500 à 2 500 €", "plus de 2 500 €"];

function techCat(t) { // identique à techCat() de index.html
  if (/confirmer/.test(t)) return "À confirmer";
  if (/OLED/.test(t)) return "OLED";
  if (/RGB|Micro/.test(t)) return "RGB / Micro LED";
  if (/QNED/.test(t)) return "QNED";
  if (/Mini LED|ULED X/.test(t)) return "Mini LED";
  if (/QLED/.test(t)) return "QLED";
  if (/Lifestyle/.test(t)) return "Lifestyle";
  return "LED";
}
// catégorie pour le maillage : techCat(), sauf Neo QLED et QNED Mini LED rangés avec le Mini LED (comme catOf() de l'appli)
const cat = t => /Neo QLED|QNED Mini LED/.test(t) ? "Mini LED" : techCat(t);
// familles proches pour trouver des concurrents quand la technologie exacte manque chez les autres marques
const NEAR = { "Mini LED": ["QNED", "RGB / Micro LED", "QLED"], "QNED": ["QLED", "Mini LED"], "RGB / Micro LED": ["Mini LED"], "QLED": ["QNED", "LED"], "LED": ["QLED"], "OLED": [], "Lifestyle": ["QLED"], "À confirmer": [] };

(async () => {
  const b = await chromium.launch(), page = await b.newPage();
  await page.goto("file://" + path.join(root, "index.html")); await page.waitForTimeout(300);
  const app = await page.evaluate(() => {
    const list = [];
    Object.keys(BRANDS).forEach(br => Object.keys(BRANDS[br].models).forEach(y => BRANDS[br].models[y].forEach((m, i) =>
      list.push({ brand: br, model: m[0], year: y, tech: m[1], hidden: !!m[2], i, fiche: ficheUrl([br, m[0], y]) }))));
    const ranks = BUDGETS.map((x, k) => { state = freshState("rank"); state.rb = k; renderCore(); return Array.from(stage.querySelectorAll(".pick b")).map(el => el.textContent.trim()); });
    return { list, ranks, pool: poolModels().map(m => ({ brand: m.c[0], model: m.c[1], p: m.p })) };
  });
  await page.goto("file://" + path.join(root, "regler-sa-tele/index.html")); await page.waitForTimeout(300);
  const reg = await page.evaluate(() => {
    const list = [];
    Object.keys(BRANDS).forEach(br => Object.keys(BRANDS[br].models).forEach(y => BRANDS[br].models[y].forEach(m =>
      list.push({ brand: br, model: m[0], year: y, tech: m[1] }))));
    return { list, pages: MODEL_PAGES };
  });
  await b.close();

  /* ---------- catalogue unique ---------- */
  const key = (br, m, y) => br + "|" + m + "|" + y;
  const M = new Map();
  app.list.forEach(m => M.set(key(m.brand, m.model, m.year), Object.assign({}, m, { fiche: exists(m.fiche) ? m.fiche : null })));
  reg.list.forEach(m => { const k = key(m.brand, m.model, m.year); if (!M.has(k)) M.set(k, Object.assign({}, m, { hidden: true, i: 99, fiche: null, old: true })); });
  M.forEach((m, k) => { const r = reg.pages[k]; m.reglages = exists(r) ? r : null; m.cat = cat(m.tech); m.name = m.brand + " " + m.model; });
  // fiches et réglages qui se citent déjà (fiche -> bouton « Voir les réglages ») : complète les correspondances manquantes
  const byFiche = new Map(), byReg = new Map(), all0 = [...M.values()];
  M.forEach(m => { if (m.fiche) byFiche.set(m.fiche, m); if (m.reglages) byReg.set(m.reglages, m); });
  fs.readdirSync(path.join(root, "fiches")).forEach(d => {
    const u = "/fiches/" + d + "/"; if (!exists(u)) return;
    const s = fs.readFileSync(path.join(root, u, "index.html"), "utf8");
    const r = (/<a class="lk" href="(\/reglages\/[^"]+\/)"/.exec(s) || [])[1];
    const own = s.replace(/<!-- maillage:debut -->[\s\S]*?<!-- maillage:fin -->/, "");
    let m = byFiche.get(u);
    if (!m) { // fiche absente de ficheUrl() : on la rattache par son titre « Fiche technique <Marque> <Modèle> <Année> »
      const t = /<h1>Fiche technique (.+?) (20\d\d)<\/h1>/.exec(s);
      const c = t && all0.find(x => !x.fiche && x.name === t[1] && x.year === t[2]);
      if (c) { m = c; m.fiche = u; byFiche.set(u, m); }
    }
    if (!m && r && byReg.get(r) && !byReg.get(r).fiche) { m = byReg.get(r); m.fiche = u; byFiche.set(u, m); }
    if (m && !m.reglages && exists(r) && !/^\/reglages\/(samsung|lg|tcl)\/$/.test(r)) { m.reglages = r; byReg.set(r, m); }
    if (m) m.hasRegLink = !!(m.reglages && own.includes('href="' + m.reglages + '"'));
  });
  // pages hors catalogue de l'appli (ex. 116UXS, Z85C, PQS8501/8601/8701 regroupés sous « QLED 8000 ») : fiche rattachée par son titre et sa technologie
  const pseudo = (h1, tech, y) => { const n = h1.trim(), br = n.split(" ")[0]; return { brand: br, model: n.slice(br.length + 1), name: n, year: y, tech, cat: cat(tech), hidden: true, i: 50, fiche: null, reglages: null, pseudo: true }; };
  fs.readdirSync(path.join(root, "fiches")).forEach(d => {
    const u = "/fiches/" + d + "/"; if (!exists(u) || byFiche.has(u)) return;
    const s = fs.readFileSync(path.join(root, u, "index.html"), "utf8");
    const t = /<h1>Fiche technique (.+?) (20\d\d)<\/h1>/.exec(s), tech = (/Technologie<\/th><td>([^<]+)/.exec(s) || [])[1];
    if (!t || !tech) return;
    const m = pseudo(t[1], tech, t[2]); m.fiche = u;
    const r = (/<a class="lk" href="(\/reglages\/[^"]+\/)"/.exec(s) || [])[1];
    if (exists(r) && !/^\/reglages\/(samsung|lg|tcl)\/$/.test(r)) { m.reglages = r; m.hasRegLink = true; byReg.set(r, m); }
    byFiche.set(u, m); M.set("pseudo|" + u, m);
  });
  fs.readdirSync(path.join(root, "reglages")).forEach(d => {
    const u = "/reglages/" + d + "/"; if (!exists(u) || byReg.has(u) || /^(samsung|lg|tcl)$/.test(d)) return;
    const s = fs.readFileSync(path.join(root, u, "index.html"), "utf8");
    const t = /<h1>Réglages ([^<(]+?)(?: \((20\d\d)\))?<\/h1>/.exec(s), l = /class="lead">([^<·]+) · gamme (20\d\d)/.exec(s);
    if (!t || !l) return;
    const m = pseudo(t[1].replace(/&quot;/g, '"'), l[1], l[2]); m.reglages = u; byReg.set(u, m); M.set("pseudo|" + u, m);
  });
  const sel = new Map(); app.pool.forEach(x => sel.set(x.brand + "|" + x.model, x.p));
  M.forEach(m => {
    m.p = sel.has(m.brand + "|" + m.model) ? sel.get(m.brand + "|" + m.model) : null; // présent dans le comparateur
    m.rank = app.ranks.findIndex(r => r.includes(m.name)); if (m.rank < 0 || m.pseudo) m.rank = null; // top 3 d'un classement par budget
  });
  const all = [...M.values()];
  const targets = all.filter(m => m.fiche && !m.hidden);
  const yearOf = m => +m.year;

  function rivals(m, n) {
    const y = Math.max(yearOf(m), 2025);
    const cats = [m.cat].concat(NEAR[m.cat] || []);
    const score = x => {
      let s = 0;
      if (m.p != null && x.p != null) s += Math.abs(x.p - m.p) <= 0 ? 0 : Math.abs(x.p - m.p) * 10; else if (x.p != null) s += 25; else s += 40;
      s += cats.indexOf(x.cat) * 30 + Math.abs(yearOf(x) - y) * 20 + x.i * 0.1;
      return s;
    };
    const pool = targets.filter(x => x.brand !== m.brand && cats.includes(x.cat) && yearOf(x) >= y - 1).sort((a, c) => score(a) - score(c) || (a.name < c.name ? -1 : 1));
    const out = [], brands = new Set();
    pool.forEach(x => { if (out.length < n && !brands.has(x.brand)) { out.push(x); brands.add(x.brand); } });
    return out;
  }
  function family(m, n) { // même marque, même année, voisins dans la gamme
    const fam = targets.filter(x => x.brand === m.brand && x.year === m.year && x !== m).sort((a, c) => Math.abs(a.i - m.i) - Math.abs(c.i - m.i) || a.i - c.i);
    return fam.slice(0, n).sort((a, c) => a.i - c.i);
  }
  function successors(m, n) { // ancien modèle sans fiche : modèles récents de la marque, même technologie d'abord
    const cats = [m.cat].concat(NEAR[m.cat] || []);
    return targets.filter(x => x.brand === m.brand && yearOf(x) >= 2025 && cats.includes(x.cat))
      .sort((a, c) => cats.indexOf(a.cat) - cats.indexOf(c.cat) || yearOf(c) - yearOf(a) || a.i - c.i).slice(0, n);
  }
  const li = (u, t) => `<li><a href="${u}">${esc(t)}</a></li>`;
  const lbl = x => x.name + " (" + x.tech + (x.name.endsWith(x.year) ? "" : ", " + x.year) + ")";

  function ficheBlock(m) {
    let h = `<section class="card" id="maillage" data-rel="maillage"><h2>Pour aller plus loin</h2>`;
    if (m.reglages && !m.hasRegLink) h += `<p><a href="${m.reglages}">Réglages du ${esc(m.name)}</a> : modes d'image et valeurs de départ pour le cinéma, le jeu et le sport.</p>`;
    if (m.rank != null) h += `<p>Le ${esc(m.name)} figure dans notre top 3 ${esc(BUDGETS_SHORT[m.rank])} : voir les <a href="/classements-par-budget/">classements par budget</a>${m.p != null ? ` ou le mettre face à un autre modèle dans le <a href="/comparateur/">comparateur</a>` : ""}.</p>`;
    else if (m.p != null) h += `<p>Le ${esc(m.name)} fait partie de notre sélection : mettez-le face à 1 ou 2 autres modèles dans le <a href="/comparateur/">comparateur</a>.</p>`;
    const r = rivals(m, 4);
    if (r.length) h += `<p class="hint">À comparer avec</p><ul>${r.map(x => li(x.fiche, lbl(x))).join("")}</ul>`;
    const f = family(m, 4);
    if (f.length) h += `<p class="hint">Dans la même gamme ${esc(m.brand)} ${esc(m.year)}</p><ul>${f.map(x => li(x.fiche, x.name)).join("")}</ul>`;
    h += `<p class="hint">Bien choisir</p><ul>${li("/classements-par-budget/", "Meilleures TV par budget")}${li("/guide-des-technologies/", "OLED, Mini LED ou QLED ?")}${li("/choisir-sa-tele/", "Quelle TV choisir ?")}${m.p == null ? li("/comparateur/", "Comparer 2 ou 3 TV") : ""}</ul>`;
    return h + "</section>";
  }
  // pages /reglages/ : liens présentés en tuiles, aux couleurs de ces pages (variables --line, --fg, --soft, --accent)
  const REG_CSS = "<style>#maillage ul{list-style:none;padding:0;margin:8px 0 14px;display:grid;grid-template-columns:1fr 1fr;gap:8px}#maillage li a{display:flex;align-items:center;min-height:44px;box-sizing:border-box;padding:9px 12px;border:1px solid var(--line);border-radius:12px;color:var(--fg);text-decoration:none;font-size:14.5px;line-height:1.3;background:var(--soft)}#maillage li a:hover{border-color:var(--accent)}@media(max-width:380px){#maillage ul{grid-template-columns:1fr}}</style>";
  function regBlock(m) {
    let h;
    if (m.fiche) {
      h = `<section class="card" id="maillage" data-rel="maillage"><h2>Fiche technique et modèles à comparer</h2>`;
      h += `<p><a href="${m.fiche}">Fiche technique du ${esc(m.name)}</a> : tailles, ports HDMI, son, dimensions et poids.</p>`;
      if (m.rank != null) h += `<p>Ce modèle figure dans notre top 3 ${esc(BUDGETS_SHORT[m.rank])} : voir les <a href="/classements-par-budget/">classements par budget</a>.</p>`;
      const r = rivals(m, 4);
      if (r.length) h += `<p class="hint">Ses concurrents directs</p><ul>${r.map(x => li(x.fiche, lbl(x))).join("")}</ul>`;
    } else {
      const s = successors(m, 4), r = rivals(m, 4);
      h = `<section class="card" id="maillage" data-rel="maillage"><h2>Remplacer votre téléviseur ?</h2>`;
      if (s.length) h += `<p class="hint">Les modèles ${esc(m.brand)} récents</p><ul>${s.map(x => li(x.fiche, lbl(x))).join("")}</ul>`;
      if (r.length) h += `<p class="hint">Chez les autres marques</p><ul>${r.map(x => li(x.fiche, lbl(x))).join("")}</ul>`;
    }
    h += `<p class="hint">Bien choisir</p><ul>${li("/classements-par-budget/", "Meilleures TV par budget")}${li("/comparateur/", "Comparer 2 ou 3 TV")}${li("/choisir-sa-tele/", "Quelle TV choisir ?")}${li("/fiches/", "Toutes les fiches techniques")}</ul>`;
    return REG_CSS + h + "</section>";
  }
  function put(file, block, anchors) {
    let s = fs.readFileSync(file, "utf8");
    const before = s;
    const a = s.indexOf(B);
    if (a >= 0) s = s.slice(0, a) + s.slice(s.indexOf(E, a) + E.length);
    const at = anchors.map(x => s.indexOf(x)).find(i => i >= 0);
    if (at === undefined) { console.log("emplacement introuvable :", path.relative(root, file)); return "absent"; }
    s = s.slice(0, at) + B + block + E + s.slice(at);
    if (s === before) return "same";
    if (gelee(file)) return "gelée";
    fs.writeFileSync(file, s); return "ok";
  }

  /* ---------- écriture ---------- */
  const stats = { fiches: {}, reglages: {} }, inc = (o, k) => (o[k] = (o[k] || 0) + 1);
  byFiche.forEach((m, u) => inc(stats.fiches, put(path.join(root, u, "index.html"), ficheBlock(m), ['<div class="links">', '<p class="source">', "</main>"])));
  const seenReg = new Set();
  all.filter(m => m.reglages).sort((a, c) => (a.hidden - c.hidden) || yearOf(c) - yearOf(a)).forEach(m => {
    if (seenReg.has(m.reglages)) return; seenReg.add(m.reglages);
    inc(stats.reglages, put(path.join(root, m.reglages, "index.html"), regBlock(m), ['<section class="card" id="autres-reglages"']));
  });
  // Classements par budget et Comparateur : noms des modèles du texte de présentation (section .seo) reliés à leur fiche
  const ficheOf = n => { const m = targets.find(x => x.name === n) || all.find(x => x.name === n && x.fiche); return m && m.fiche; };
  const seoLinks = (rel, re) => {
    const f = path.join(root, rel, "index.html"); let s = fs.readFileSync(f, "utf8");
    const a = s.indexOf('<section class="seo" id="seo">'), z = s.indexOf("</section>", a); if (a < 0) return 0;
    let n = 0;
    const part = s.slice(a, z).replace(re, (all, pre, name, post) => { const u = ficheOf(name); if (!u) return all; n++; return pre + `<a href="${u}">${esc(name)}</a>` + post; });
    const out = s.slice(0, a) + part + s.slice(z); if (out !== s && !gelee(f)) fs.writeFileSync(f, out); return n;
  };
  console.log("classements : liens", seoLinks("classements-par-budget", /(<li><b>)([^<]+)(<\/b>)/g),
    "· comparateur : liens", seoLinks("comparateur", /((?:<\/b> : |, ))([A-Z][^,<(]+?)( \([^)]+\))/g));
  const orphF = fs.readdirSync(path.join(root, "fiches")).filter(d => exists("/fiches/" + d + "/") && !byFiche.has("/fiches/" + d + "/"));
  const orphR = fs.readdirSync(path.join(root, "reglages")).filter(d => exists("/reglages/" + d + "/") && !seenReg.has("/reglages/" + d + "/"));
  console.log("fiches", JSON.stringify(stats.fiches), "réglages", JSON.stringify(stats.reglages));
  console.log("fiches sans modèle reconnu", orphF.join(" ") || "aucune");
  console.log("réglages sans modèle reconnu", orphR.join(" ") || "aucune");
})();
