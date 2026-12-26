// Boutons d'achat (étape 1 du plan commercial, 04/12/2026).
//   node tools/fiches/fix_achat.js
//
// - Fiche principale /fiches/<slug>/ et fiche taille /fiches/<slug>/<taille>/ : bloc « Où acheter … ? » sous l'introduction
//   (Amazon + ElectroDepot / Joybuy quand un lien vérifié existe déjà dans index.html), et barre d'achat fixe sur mobile
//   (/mbe-achat.js : visible une fois le bloc du haut dépassé, masquée quand un autre bouton est à l'écran, refermable).
// - Page /reglages/<slug>/ ayant déjà un bloc « Voir le prix » : texte du bloc du haut ajusté, bloc discret en fin de page.
// Aucune URL modifiée, aucun prix, aucune photo. Les liens ElectroDepot / Joybuy sont lus dans ED_OFFERS / JOY_URL
// de index.html (source unique). Blocs encadrés par <!-- achat:debut --> / <!-- achat:fin --> (et achatfin:…) :
// remplacés à chaque passage (idempotent). Suivi : data-bloc / data-pos lus par mbe-analytics.js (affiliate_click).
// À relancer après seo_aff.py, gen_reglages_modeles.js (qui l'appelle) ou toute nouvelle fiche.
// LG (23/12/2026) : bouton LG en premier pour la sélection, bloc LG seul (<!-- lg:debut -->) pour toutes les autres TV LG.
const fs = require("fs"), path = require("path"), vm = require("vm");
const gelee = require("./gel.js");
const root = path.join(__dirname, "..", "..");
const esc = t => String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const B = "<!-- achat:debut -->", E = "<!-- achat:fin -->", B2 = "<!-- achatfin:debut -->", E2 = "<!-- achatfin:fin -->";
const REL = 'target="_blank" rel="sponsored nofollow noopener noreferrer"';

// --- données marchands : lues dans index.html (aucune duplication) ---
const app = fs.readFileSync(path.join(root, "index.html"), "utf8");
const grab = re => { const m = app.match(re); if (!m) throw new Error("introuvable dans index.html : " + re); return m[0]; };
const ctx = {};
vm.runInNewContext([
  grab(/var ED_ID = [^\n]*/), grab(/function edLink[^\n]*/),
  grab(/var ED_OFFERS = \{[\s\S]*?\n\};/),
  grab(/var JOY_MID = [^\n]*/), grab(/function joyLink[^\n]*/),
  grab(/var JOY_URL = \{[\s\S]*?\n\};/),
  grab(/var LG_MID = [^\n]*/), grab(/function lgLink[^\n]*/), "this.lgLink=lgLink;",
  grab(/var SANS_AMAZON = [^\n]*/), "this.SANS_AMAZON=SANS_AMAZON;",
  grab(/var AFF_TAG = [^\n]*/), grab(/var AMZ_ASIN = \{[\s\S]*?\n\};/), "this.AMZ_ASIN=AMZ_ASIN;this.AFF_TAG=AFF_TAG;",
  "this.ED_OFFERS=ED_OFFERS;this.JOY_URL=JOY_URL;this.edLink=edLink;this.joyLink=joyLink;"
].join("\n"), ctx);
const H = u => u.replace(/&/g, "&amp;");

// liens marchands secondaires pour un modèle (et une taille, sur une page taille)
function others(name, size) {
  const l = [], ed = ctx.ED_OFFERS[name], jy = ctx.JOY_URL[name];
  if (ed) Object.keys(ed).map(Number).sort((a, b) => a - b).forEach(s => {
    if (size && s !== size) return;
    l.push({ shop: "electrodepot", nom: "ElectroDepot", size: s, url: ctx.edLink("https://www.electrodepot.fr/" + ed[s] + ".html") });
  });
  [].concat(jy || []).forEach(j => {
    if (!size || j.size === size) l.push({ shop: "joybuy", nom: "Joybuy", size: j.size, url: ctx.joyLink(j.url) });
  });
  return l.slice(0, 3);
}
// LG France (Awin 29611) : toutes les pages produit lg.com/fr des modèles du site, dans tools/data/liens-lg.json.
// vente = true : bouton « Acheter » actif sur lg.com (« Voir le prix chez LG ») ; sinon la page présente le produit (« Voir sur LG.com »).
const LG = JSON.parse(fs.readFileSync(path.join(root, "tools", "data", "liens-lg.json"), "utf8")).modeles;
const selCtx = { window: {}, location: { pathname: "/" }, document: {} };
vm.runInNewContext(fs.readFileSync(path.join(root, "data", "selection-achat.js"), "utf8"), selCtx);
const SEL = Object.fromEntries(selCtx.window.MBE_SELECTION.map(m => [m.slug, m.sizes]));
let slug = ""; // modèle de la page en cours
const selected = size => !!SEL[slug] && (!size || SEL[slug].includes(size));
function lgOffers(size) {
  const m = LG[slug] || {}, only = !size && SEL[slug];
  return Object.keys(m).map(Number).sort((a, b) => a - b).filter(s => size ? s === size : !only || only.includes(s))
    .map(s => ({ size: s, vente: m[s].vente, url: ctx.lgLink("https://www.lg.com/fr/tv-barres-de-son/" + m[s].page) }));
}
const lgText = o => (o.vente ? "Voir le prix chez LG" : "Voir sur LG.com") + " · " + o.size + " pouces";
const lgA = (o, i, bloc, cls, name) => '<a class="' + cls + '" href="' + H(o.url) + '" ' + REL + ' data-shop="lg" data-size="' + o.size + '" data-l="' + esc(name + " " + o.size + " pouces") +
  '" data-bloc="' + bloc + '" data-pos="' + (i + 1) + '">' + lgText(o) + "</a>";
// modèle ou taille hors sélection d'achat : bloc LG seul (les autres marchands y restent masqués par mbe-analytics.js)
const LGCSS = "<style>.achat-lg h2{margin-bottom:4px}.achat-lg>p.sub{margin:0;color:var(--muted);font-size:15px}.lg-t{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:8px;margin-top:12px}" +
  ".lg-t .buy{display:flex;align-items:center;justify-content:center;min-height:48px;text-align:center;color:#fff;background:#6D28D9;text-decoration:none;border-radius:999px;padding:10px 14px;font-weight:800;margin:0}" +
  ".achat-lg .aff{font-size:12.5px;color:var(--muted);margin:10px 0 0;line-height:1.45}</style>";
const LGB = "<!-- lg:debut -->", LGE = "<!-- lg:fin -->";
function lgSection(name, size, bloc) {
  const l = lgOffers(size);
  if (!l.length || selected(size)) return "";
  const vend = l.some(o => o.vente);
  return LGB + LGCSS + '<section class="card achat-lg" data-seo="lg"><h2>' + (vend ? "Acheter le " : "Le ") + esc(name + (size ? " " + size + " pouces" : "")) + (vend ? " chez LG" : " sur LG.com") + "</h2>" +
    '<p class="sub">' + (vend ? "Commandez sur le site officiel de la marque." : "Retrouvez ce téléviseur sur le site officiel de la marque. LG ne le vend pas en direct en ce moment.") + "</p>" +
    '<div class="lg-t">' + l.map((o, i) => lgA(o, i, bloc, "buy", name)).join("") + "</div>" +
    '<p class="aff">Liens d\'affiliation (LG) : nous touchons une commission sur les achats, sans surcoût pour vous. Prix et disponibilité à vérifier chez LG.</p></section>' + LGE;
}
const sansLg = s => s.replace(new RegExp(LGB + "[\\s\\S]*?" + LGE, "g"), "");
function buttons(name, size, bloc, amazonHref, amazonSize = 0) {
  const labelSize = amazonSize || size;
  const lbl = labelSize ? name + " " + labelSize + " pouces" : name;
  const sizeAttribute = amazonSize ? ' data-size="' + amazonSize + '"' : "";
  const sizeText = amazonSize ? " · " + amazonSize + " pouces" : "";
  const lg = selected(size) ? lgOffers(size) : [], n = lg.length;
  let h = lg.map((m, i) => lgA(m, i, bloc, i ? "achat-m" : "buy", name)).join("");
  h += '<a class="' + (n ? "achat-m" : "buy") + '" href="' + amazonHref + '" ' + REL + ' data-shop="amazon" data-l="' + esc(lbl) + '"' +
    sizeAttribute + ' data-bloc="' + bloc + '" data-pos="' + (n + 1) + '">' + (n ? "<span>Voir chez Amazon</span>" : "Voir le prix sur Amazon") + sizeText + "</a>";
  const o = others(name, size);
  o.forEach((m, i) => {
    h += '<a class="achat-m" href="' + H(m.url) + '" ' + REL + ' data-shop="' + m.shop + '" data-l="' + esc(name + " " + m.size + " pouces") +
      '" data-bloc="' + bloc + '" data-pos="' + (i + n + 2) + '"><span>Voir chez ' + m.nom + "</span>" + (size ? "" : "<small>en " + m.size + " pouces</small>") + "</a>";
  });
  const shops = ["Partenaire Amazon"].concat(n ? ["LG"] : [], [...new Set(o.map(m => m.nom))]);
  const mention = '<p class="aff">Liens d\'affiliation (' + shops.join(", ") + ") : nous touchons une commission sur les achats, sans surcoût pour vous. En tant que Partenaire Amazon, je réalise un bénéfice sur les achats remplissant les conditions requises. Prix et disponibilité à vérifier chez le marchand.</p>";
  return { h, mention };
}
// styles : reprennent les variables de chaque gabarit (fiches : or, réglages : orange)
const CSS = "<style>.achat .buy,[data-seo=aff] .buy{display:flex;align-items:center;justify-content:center;min-height:48px;text-align:center;background:#ff9900;color:#111;text-decoration:none;border-radius:999px;padding:12px 18px;font-weight:800;margin:10px 0 6px}" +
  ".achat-m{display:flex;align-items:center;justify-content:space-between;gap:10px;min-height:46px;padding:10px 16px;margin:8px 0 0;border:1px solid var(--line);border-radius:999px;color:inherit;text-decoration:none;font-weight:700;background:var(--panel,var(--surface,#fff))}" +
  ".achat-m small{font-weight:500;color:var(--muted);font-size:13px}.achat-m:hover{border-color:var(--accent)}" +
  ".achat .aff,[data-seo=aff] .aff{font-size:12.5px;color:var(--muted);margin:10px 0 0;line-height:1.45}.achat h2{margin-bottom:4px}.achat>p.sub{margin:0;color:var(--muted);font-size:15px}" +
  ".achat-bar{display:none}@media(max-width:760px){.achat-bar.on{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:50;align-items:center;gap:10px;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:rgba(255,255,255,.97);border-top:1px solid var(--line);box-shadow:0 -8px 24px rgba(40,30,10,.10)}" +
  ".achat-bar .t{flex:1;min-width:0;font-size:12px;line-height:1.3;color:var(--muted)}.achat-bar .t b{display:block;font-size:14px;color:var(--ink,var(--fg));white-space:nowrap;overflow:hidden;text-overflow:ellipsis}" +
  ".achat-bar .buy{flex:none;display:flex;align-items:center;min-height:44px;margin:0;padding:0 16px;background:#ff9900;color:#111;border-radius:999px;font-weight:800;font-size:15px;text-decoration:none}" +
  ".achat-bar button{flex:none;width:36px;height:44px;border:0;background:none;color:var(--muted);font-size:22px;line-height:1;cursor:pointer}body.bar-on main{padding-bottom:110px}}</style>";

// modèle absent d'Amazon (SANS_AMAZON) : le premier marchand vérifié prend la place du bouton Amazon ; sans offre, aucun bouton
function ficheSansAmazon(s, aff, nom, name, size) {
  const o = others(name, size), m = o[0];
  const lien = (x, i, bloc, cls, txt) => '<a class="' + cls + '" href="' + H(x.url) + '" ' + REL + ' data-shop="' + x.shop + '" data-l="' + esc(name + " " + x.size + " pouces") +
    '"' + (bloc ? ' data-bloc="' + bloc + '" data-pos="' + (i + 1) + '"' : "") + ">" + txt + "</a>";
  const mention = '<p class="aff">Liens d\'affiliation (' + [...new Set(o.map(x => x.nom))].join(", ") + ") : nous touchons une commission sur les achats, sans surcoût pour vous. En tant que Partenaire Amazon, je réalise un bénéfice sur les achats remplissant les conditions requises. Prix et disponibilité à vérifier chez le marchand.</p>";
  const txt = x => "Voir le prix chez " + x.nom + " · " + x.size + " pouces";
  s = s.replace(aff, '<section class="card" data-seo="aff"><h2>Voir le prix du ' + esc(nom) + "</h2>" + (m
    ? "<p>Comparez le prix actuel de ce téléviseur chez un marchand, avant d'acheter.</p>" + lien(m, 0, "", "buy", txt(m)) + mention
    : "<p>Aucune offre vérifiée pour le " + esc(nom) + " chez nos marchands partenaires.</p>") + "</section>");
  s = s.replace(new RegExp(B + "[\\s\\S]*?" + E), "");
  if (!m) return s;
  const lead = s.match(/<h1[^>]*>[\s\S]*?<\/h1>\s*<p class="lead">[\s\S]*?<\/p>/);
  if (!lead) return null;
  return s.replace(lead[0], lead[0] + B + CSS + '<section class="card achat" data-seo="achat"><h2>Où acheter le ' + esc(nom) + "&nbsp;?</h2>" +
    '<p class="sub">Comparez le prix du moment chez un marchand.</p>' + o.map((x, i) => lien(x, i, "achat_haut", "buy", txt(x))).join("") + mention + "</section>" +
    '<div class="achat-bar" role="complementary" aria-label="Acheter"><span class="t"><b>' + esc(name) + " " + m.size + "″</b>Lien affilié · sans surcoût</span>" +
    lien(m, 0, "barre_mobile", "buy", "Voir le prix") + '<button type="button" aria-label="Fermer la barre d\'achat">×</button></div><script src="/mbe-achat.js" defer></script>' + E);
}

function fiche(rel, s) {
  s = sansLg(s);
  if (s.indexOf("<!-- fiche-accueil:debut -->") >= 0) return null; // fiche réorganisée par fix_fiche_accueil.js
  const aff = s.match(/<section class="card" data-seo="aff">[\s\S]*?<\/section>/);
  if (!aff) return null;
  const nom = (aff[0].match(/<h2>Voir le prix du ([^<]+)<\/h2>/) || [])[1], taille = rel.match(/^fiches\/[^/]+\/(\d+)\//);
  const base = nom && (taille ? nom.replace(" " + taille[1] + " pouces", "") : nom);
  if (ctx.SANS_AMAZON.includes(base)) return ficheSansAmazon(s, aff[0], nom, base, taille ? +taille[1] : 0);
  // ASIN confirmé par Antho : la recherche Amazon de la page devient un lien direct (55 pouces sur la fiche principale)
  const asins = ctx.AMZ_ASIN[base], taillePage = taille ? +taille[1] : 55, asin = asins && typeof asins === "object" && asins[taillePage];
  if (asin) {
    const dp = "https://www.amazon.fr/dp/" + asin + "?tag=" + ctx.AFF_TAG, recherche = /href="https:\/\/www\.amazon\.fr\/s\?[^"]*"/g;
    const neuf = aff[0].replace(recherche, 'href="' + dp + '"' + (taille ? "" : ' data-size="55"'));
    if (neuf !== aff[0]) { s = s.replace(aff[0], neuf); aff[0] = neuf; }
  }
  const href = aff[0].match(/href="(https:\/\/www\.amazon\.fr\/[^"]+)"/)[1];
  const lbl = aff[0].match(/data-l="([^"]+)"/)[1].replace(/&amp;/g, "&");
  const m = rel.match(/^fiches\/[^/]+\/(\d+)\/index\.html$/), size = m ? +m[1] : 0;
  const name = size ? lbl.replace(new RegExp("\\s+" + size + " pouces$"), "") : lbl;
  const amazonSize = size ? 0 : Number(aff[0].match(/data-size="(\d+)"/)?.[1] || 0);
  const displaySize = amazonSize || size;
  const sizeAttribute = amazonSize ? ' data-size="' + amazonSize + '"' : "";
  const top = buttons(name, size, "achat_haut", href, amazonSize);
  const lg0 = selected(size) && lgOffers(size).find(o => o.vente);
  const bar = lg0 ? '<div class="achat-bar" role="complementary" aria-label="Acheter"><span class="t"><b>' + esc(name + " " + lg0.size + "″") + "</b>Chez LG · lien affilié</span>" +
    '<a class="buy" href="' + H(lg0.url) + '" ' + REL + ' data-shop="lg" data-l="' + esc(name + " " + lg0.size + " pouces") + '" data-bloc="barre_mobile" data-pos="1">Voir le prix</a>' +
    '<button type="button" aria-label="Fermer la barre d\'achat">×</button></div>' : '<div class="achat-bar" role="complementary" aria-label="Acheter"><span class="t"><b>' + esc(displaySize ? name + " " + displaySize + "″" : name) + "</b>Lien affilié · sans surcoût</span>" +
    '<a class="buy" href="' + href + '" ' + REL + ' data-shop="amazon" data-l="' + esc(displaySize ? name + " " + displaySize + " pouces" : name) + '"' +
    sizeAttribute + ' data-bloc="barre_mobile" data-pos="1">Voir le prix</a>' +
    '<button type="button" aria-label="Fermer la barre d\'achat">×</button></div>';
  const block = B + CSS + '<section class="card achat" data-seo="achat"><h2>Où acheter le ' + esc(size ? name + " " + size + " pouces" : name) + "&nbsp;?</h2>" +
    '<p class="sub">Comparez le prix du moment chez un marchand.</p>' + top.h + top.mention + "</section>" + bar + '<script src="/mbe-achat.js" defer></script>' + E;
  s = s.replace(new RegExp(B + "[\\s\\S]*?" + E), "");
  const lead = s.match(/<h1[^>]*>[\s\S]*?<\/h1>\s*<p class="lead">[\s\S]*?<\/p>/);
  if (!lead) return null;
  return s.replace(lead[0], lead[0] + lgSection(name, size, "achat_lg") + block);
}

const REG_OLD = "<p>Comparez le prix actuel de ce téléviseur chez un marchand, avant d'acheter.</p>";
const REG_NEW = "<p>Vous n'avez pas encore ce modèle ? Comparez son prix actuel chez un marchand avant d'acheter.</p>";
const LGT = "<!-- lgtop:debut -->", LGTE = "<!-- lgtop:fin -->";
function reglages(s) {
  s = sansLg(s).replace(new RegExp(LGT + "[\\s\\S]*?" + LGTE, "g"), "");
  const aff = s.match(/<section class="card" data-seo="aff">[\s\S]*?<\/section>/);
  if (!aff) return null;
  const href = aff[0].match(/href="(https:\/\/www\.amazon\.fr\/[^"]+)"/)[1];
  const name = aff[0].match(/data-l="([^"]+)"/)[1].replace(/&amp;/g, "&");
  // LG en vente directe : ses boutons passent avant celui d'Amazon dans le bloc du haut (2 tailles au plus)
  const lgHaut = lgOffers(0).filter(o => o.vente);
  lgHaut.sort((a, b) => ![55, 65].includes(a.size) - ![55, 65].includes(b.size) || a.size - b.size).splice(2); // 55 et 65 pouces d'abord
  const haut = lgHaut.length ? LGT + lgHaut.map((o, i) => lgA(o, i, "bloc_prix", "buy", name.replace(/ \(\d{4}\)$/, ""))).join(" ") + " " + LGTE : "";
  s = s.replace(aff[0], aff[0].replace(REG_OLD, REG_NEW).replace(/<a [^>]*href="https:\/\/www\.amazon\.fr\//, m => haut + m)
    .replace(/\(Partenaire Amazon(?:, LG)?\) : nous sommes/, "(Partenaire Amazon" + (haut ? ", LG" : "") + ") : nous sommes"));
  s = s.replace(new RegExp(B2 + "[\\s\\S]*?" + E2 + "\\n?"), "");
  const b = buttons(name, 0, "achat_fin", href);
  const block = B2 + CSS + '<section class="card achat" data-seo="achat" id="acheter"><h2>Vous comptez acheter le ' + esc(name) + "&nbsp;?</h2>" +
    '<p class="sub">Comparez son prix du moment chez un marchand.</p>' + b.h + b.mention + "</section>" + E2;
  const lgs = lgSection(name.replace(/ \(\d{4}\)$/, ""), 0, "achat_lg");
  const at = s.indexOf("<!-- maillage:debut -->") >= 0 ? s.indexOf("<!-- maillage:debut -->") : s.lastIndexOf('<a class="cta" href="/">');
  if (at < 0) return null;
  return s.slice(0, at) + lgs + block + "\n" + s.slice(at);
}

let nF = 0, nT = 0, nR = 0, nM = 0, chg = 0;
const canonOk = (rel, s) => { const c = s.match(/<link rel="canonical" href="https:\/\/monbonecran\.fr\/([^"]*)"/); return c && c[1] + "index.html" === rel; };
for (const d of fs.readdirSync(path.join(root, "fiches"))) {
  const dir = path.join(root, "fiches", d);
  if (!fs.statSync(dir).isDirectory()) continue;
  const pages = ["fiches/" + d + "/index.html"].concat(fs.readdirSync(dir).filter(x => /^\d+$/.test(x)).map(x => "fiches/" + d + "/" + x + "/index.html"));
  for (const rel of pages) {
    const f = path.join(root, rel); if (!fs.existsSync(f)) continue;
    const s = fs.readFileSync(f, "utf8"); if (!canonOk(rel, s)) continue;
    slug = d; const out = fiche(rel, s); if (!out) continue;
    if (/\/\d+\/index\.html$/.test(rel)) nT++; else nF++;
    if (/class="achat-m"/.test(out.slice(out.indexOf(B), out.indexOf(E)))) nM++;
    if (out !== s) { fs.writeFileSync(f, out); chg++; }
  }
}
for (const d of fs.readdirSync(path.join(root, "reglages"))) {
  const f = path.join(root, "reglages", d, "index.html"); if (!fs.existsSync(f)) continue;
  const s = fs.readFileSync(f, "utf8"); slug = d; const out = reglages(s); if (!out) continue;
  nR++; if (out !== s && !gelee(f)) { fs.writeFileSync(f, out); chg++; }
}
console.log("fix_achat : " + nF + " fiches principales, " + nT + " fiches taille (" + nM + " pages avec ElectroDepot/Joybuy), " + nR + " pages réglages ; " + chg + " fichiers modifiés");
