// Fiches des téléviseurs mis en avant sur l'accueil (15/12/2026).
//   node tools/fiches/fix_fiche_accueil.js
//
// Ordre de la fiche principale /fiches/<slug>/ (mobile et ordinateur) :
//   1. nom du modèle (h1) puis photo constructeur (/images/tv/<slug>.webp), image entière, pied compris ;
//   2. « L'essentiel » : technologie, tailles, fréquence native, HDR, HDMI 2.1, Smart TV (toujours visible) ;
//   3. « Réglages de cette TV » : bouton vers /reglages/<slug>/, ou mention claire s'il n'y a pas de réglages dédiés ;
//   4. « Voir le prix » : un ou deux boutons au maximum (Amazon, Joybuy, Electro Dépôt), seulement pour une offre
//      vérifiée sur la référence exacte et la bonne diagonale ; sinon « aucune offre vérifiée » ;
//   puis le tableau détaillé existant, inchangé, et la suite de la page.
// Les valeurs de « L'essentiel » sont reprises du tableau de la fiche (aucune autre source). Une valeur que la fiche
// ne donne pas est écrite « Non précisé ». L'introduction (p.lead) est placée après « Voir le prix », avant le tableau détaillé. Le bloc « Où acheter » du haut et la section data-seo="aff" d'origine
// sont remplacés par le bloc « Voir le prix » (qui garde data-seo="aff" : seo_aff.py ne le recrée pas, et
// fix_achat.js ignore les pages marquées <!-- fiche-accueil:… -->). Idempotent. À lancer après fix_achat.js.
const fs = require("fs"), path = require("path");
const root = path.join(__dirname, "..", "..");
const esc = t => String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const REL = 'target="_blank" rel="sponsored nofollow noopener noreferrer"';
const B1 = "<!-- fiche-accueil:photo -->", E1 = "<!-- fiche-accueil:photo-fin -->";
const B2 = "<!-- fiche-accueil:debut -->", E2 = "<!-- fiche-accueil:fin -->";
const lg = u => "https://www.awin1.com/cread.php?awinmid=29611&awinaffid=3131233&ued=" + encodeURIComponent("https://www.lg.com/fr/tv-barres-de-son/" + u);
const joy = u => "https://www.awin1.com/cread.php?awinmid=123928&awinaffid=3131233&ued=" + encodeURIComponent(u);

// Offres : ajouter une ligne seulement après vérification sur la page du marchand (référence exacte, diagonale,
// produit en vente). Date de vérification affichée sous les boutons. Deux offres au maximum par modèle.
const VERIF = "22/12/2026";
const TV = {
  "lg-oled-evo-c6": {
    nom: "LG OLED evo C6",
    ess: ["OLED evo", "42, 48, 55, 65, 77 et 83 pouces", "120 Hz (VRR jusqu'à 165 Hz)", "Dolby Vision, HDR10, HLG",
      "4 entrées 4K 120 Hz (VRR, ALLM, eARC)", "webOS 26"],
    reglages: true,
    max: 5, verif: "22, 23 et 26/12/2026", // LG en vente directe (lg.com/fr, 23/12), en premier
    offres: [{shop: "lg", nom: "LG", size: 55, ref: "LG OLED55C66LB (2026)", url: lg("oled-evo/lg-oled55c66lb/")},
      {shop: "lg", nom: "LG", size: 65, ref: "LG OLED65C66LB (2026)", url: lg("oled-evo/lg-oled65c66lb/")},
      {shop: "joybuy", nom: "Joybuy", size: 55, ref: "LG 55C6 (2026)",
      url: joy("https://www.joybuy.fr/dp/lg-55c6-2026-tv-oled-55/100010205029860?requestIdentity=searchCategory")},
      {shop: "joybuy", nom: "Joybuy", size: 65, ref: "LG OLED65C6 (2026)", url: joy("https://www.joybuy.fr/dp/lg-oled65c6-tv-65-164-cm/100032085224326")},
      {shop: "amazon", nom: "Amazon", size: 55, ref: "LG 55C6 (2026)", url: "https://www.amazon.fr/dp/B0H3M9CQC2?tag=monbonecranfr-21"}]
  },
  "tcl-p7l": {
    nom: "TCL P7L",
    ess: ["QLED (rétroéclairage DLED)", "43, 50, 55, 65, 75 et 85 pouces", "60 Hz", "Dolby Vision, HDR10+, HLG",
      "1 × HDMI 2.1 (+ 2 × HDMI 2.0)", "Google TV"],
    reglages: false,
    offres: [{shop: "amazon", nom: "Amazon", size: 65, ref: "TCL 65P7L (2026)", url: "https://www.amazon.fr/dp/B0HW1LBBQZ?tag=monbonecranfr-21"}]
  },
  "tcl-c8l": {
    nom: "TCL C8L",
    ess: ["SQD-Mini LED (Super QLED)", "55, 65, 75, 85 et 98 pouces", "144 Hz", "Dolby Vision, HDR10+",
      "4 × HDMI 2.1", "Google TV"],
    reglages: true,
    offres: [{shop: "amazon", nom: "Amazon", size: 55, ref: "TCL C8L (2026)", url: "https://www.amazon.fr/dp/B0GTZS35X6?tag=monbonecranfr-21"},
      {shop: "amazon", nom: "Amazon", size: 65, ref: "TCL C8L (2026)", url: "https://www.amazon.fr/dp/B0GTZLF677?tag=monbonecranfr-21"}]
  },
  "philips-oled811": {
    nom: "Philips OLED811",
    ess: ["OLED", "42, 48, 55, 65 et 77 pouces", "120 Hz (VRR jusqu'à 165 Hz)", "Dolby Vision 2 Max, HDR10, HDR10+, HLG",
      "4 × HDMI 2.1 (jusqu'à 4K 165 Hz)", "Titan OS"],
    reglages: true,
    offres: [{shop: "amazon", nom: "Amazon", size: 55, ref: "Philips 55OLED811 (2026)",
      url: "https://www.amazon.fr/dp/B0H346SZ5J?tag=monbonecranfr-21"}]
  },
  "samsung-qn80h": {
    nom: "Samsung QN80H",
    ess: ["Neo QLED (Quantum Mini LED)", "50, 55, 65, 75, 85 et 100 pouces", "Non précisé (VRR jusqu'à 144 Hz)",
      "HDR10+ (Adaptive, Advanced)", "Non précisé (4 ports HDMI annoncés en 4K 60 Hz)", "Tizen"],
    reglages: true, verif: "22 et 26/12/2026",
    offres: [{shop: "amazon", nom: "Amazon", size: 55, ref: "Samsung QN80H (2026)", url: "https://www.amazon.fr/dp/B0GKGL31MC?tag=monbonecranfr-21"},
      {shop: "joybuy", nom: "Joybuy", size: 75, ref: "Samsung 75QN80H (2026)", url: joy("https://www.joybuy.fr/dp/samsung-75qn80h-tv-75-neo-qled/100022175058764")}]
  },
  "sony-bravia-6": {
    nom: "Sony Bravia 6",
    ess: ["OLED", "48, 55, 65, 77 et 83 pouces", "120 Hz", "Dolby Vision, HDR10, HLG",
      "4 × HDMI 2.1 (4K 120 Hz, VRR, ALLM)", "Google TV"],
    reglages: true,
    offres: [{shop: "amazon", nom: "Amazon", size: 55, ref: "Sony BRAVIA 6 (2026)", url: "https://www.amazon.fr/dp/B0HD8TJTZH?tag=monbonecranfr-21"},
      {shop: "amazon", nom: "Amazon", size: 65, ref: "Sony BRAVIA 6 (2026)", url: "https://www.amazon.fr/dp/B0HD87B246?tag=monbonecranfr-21"}]
  }
};
const LABELS = ["Technologie", "Tailles disponibles", "Fréquence native", "Formats HDR", "Ports HDMI 2.1", "Smart TV"];

const CSS = "<style>" +
  ".tv-photo{margin:4px 0 16px;background:#fff;border:1px solid var(--line);border-radius:20px;padding:12px;display:flex;justify-content:center}" +
  ".tv-photo img{display:block;width:100%;max-width:460px;height:auto;aspect-ratio:384/240;object-fit:contain}" +
  ".ess{display:grid;grid-template-columns:1fr 1fr;column-gap:16px;margin:0}.ess>div{padding:10px 0;border-bottom:1px solid rgba(60,40,10,.09);min-width:0}.ess>div:nth-last-child(-n+2){border-bottom:0}" +
  ".ess dt{color:var(--gold);font-weight:700;font-size:12.5px;letter-spacing:.02em;line-height:1.3}.ess dd{margin:3px 0 0;font-weight:600;font-size:15px;line-height:1.35;overflow-wrap:anywhere}" +
  "@media(min-width:600px){.ess{column-gap:24px}.ess dd{font-size:16px}}" +
  "#essentiel h2{margin-bottom:6px}" +
  ".fa-sub{margin:0 0 4px;color:var(--muted);font-size:15px}" +
  ".fa-btn{display:flex;align-items:center;justify-content:center;flex-direction:column;min-height:50px;text-align:center;text-decoration:none;border-radius:14px;padding:11px 18px;font:800 16px Manrope,-apple-system,sans-serif;margin:12px 0 0}" +
  ".fa-btn small{font:500 13px Inter,-apple-system,sans-serif;margin-top:2px}" +
  ".fa-reg{background:#fff;border:1px solid rgba(154,116,36,.55);color:var(--ink)}.fa-reg:hover{background:#fffdf9;border-color:var(--gold)}" +
  ".fa-buy{background:linear-gradient(135deg,#f2d8a0,#d9b46c 55%,#b98d3f);color:#17120a;box-shadow:0 10px 24px rgba(154,116,36,.22)}" +
  ".fa-none{margin:10px 0 0;padding:12px 14px;border-radius:12px;background:#faf7f1;color:var(--muted);font-size:14.5px}" +
  "[data-seo=aff] .aff{font-size:12.5px;color:var(--muted);margin:10px 0 0;line-height:1.45}" +
  ".achat-bar{display:none}@media(max-width:760px){.achat-bar.on{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:50;align-items:center;gap:10px;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:rgba(255,255,255,.97);border-top:1px solid var(--line);box-shadow:0 -8px 24px rgba(40,30,10,.10)}" +
  ".achat-bar .t{flex:1;min-width:0;font-size:12px;line-height:1.3;color:var(--muted)}.achat-bar .t b{display:block;font-size:14px;color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}" +
  ".achat-bar .buy{flex:none;display:flex;align-items:center;min-height:44px;margin:0;padding:0 16px;background:linear-gradient(135deg,#f2d8a0,#d9b46c 55%,#b98d3f);color:#17120a;border-radius:999px;font-weight:800;font-size:15px;text-decoration:none;box-shadow:none}" +
  ".achat-bar button{flex:none;width:36px;height:44px;border:0;background:none;color:var(--muted);font-size:22px;line-height:1;cursor:pointer}body.bar-on main{padding-bottom:110px}}" +
  "</style>";

function build(slug, tv) {
  const photo = B1 + '<figure class="tv-photo" style="margin-left:0;margin-right:0"><img src="/images/tv/' + slug + '.webp" width="384" height="240" alt="Photo constructeur du ' +
    esc(tv.nom) + '" fetchpriority="high" decoding="async"></figure>' + E1;
  let h = B2 + CSS;
  h += '<section class="card" id="essentiel"><h2>L’essentiel du ' + esc(tv.nom) + '</h2><dl class="ess">';
  LABELS.forEach((l, i) => { h += "<div><dt>" + l + "</dt><dd>" + esc(tv.ess[i]) + "</dd></div>"; });
  h += "</dl></section>";
  h += '<section class="card" id="reglages-tv"><h2>Réglages de cette TV</h2>';
  if (tv.reglages) {
    h += '<p class="fa-sub">Des réglages d’image dédiés au ' + esc(tv.nom) + ' sont disponibles, avec leur niveau de fiabilité.</p>' +
      '<a class="fa-btn fa-reg" href="/reglages/' + slug + '/">Voir les réglages</a>';
  } else {
    h += '<p class="fa-none">Pas encore de réglages dédiés au ' + esc(tv.nom) + '. La page réglages propose pour l’instant des valeurs de départ génériques de la marque.</p>' +
      '<a class="fa-btn fa-reg" href="/reglages/' + slug + '/">Voir les valeurs de départ</a>';
  }
  h += "</section>";
  const of = tv.offres.slice(0, tv.max || 2);
  h += '<section class="card achat" data-seo="aff" id="prix"><h2>Voir le prix</h2>';
  if (of.length) {
    h += '<p class="fa-sub">Offre' + (of.length > 1 ? "s vérifiées" : " vérifiée") + (tv.verif ? " les " + tv.verif : " le " + VERIF) + " pour la référence exacte et la diagonale indiquée.</p>";
    of.forEach((o, i) => {
      h += '<a class="fa-btn fa-buy" href="' + esc(o.url) + '" ' + REL + ' data-shop="' + o.shop + '" data-l="' + esc(tv.nom + " " + o.size + " pouces") +
        (o.shop === "lg" ? '" data-size="' + o.size : "") + '" data-bloc="prix_fiche" data-pos="' + (i + 1) + '">Voir le prix chez ' + o.nom + "<small>" + esc(o.ref) + " · " + o.size + " pouces</small></a>";
    });
    h += '<p class="aff">Lien' + (of.length > 1 ? "s" : "") + " d'affiliation (" + [...new Set(of.map(o => o.nom))].join(", ") +
      ") : nous touchons une commission sur les achats, sans surcoût pour vous. En tant que Partenaire Amazon, je réalise un bénéfice sur les achats remplissant les conditions requises. Prix et disponibilité à vérifier chez le marchand.</p>";
  } else {
    h += '<p class="fa-none">Aucune offre n’a encore été vérifiée pour le ' + esc(tv.nom) + " chez nos marchands partenaires (Amazon, Joybuy, Electro Dépôt).</p>";
  }
  h += "</section>";
  if (of.length) {
    const o = of[0];
    h += '<div class="achat-bar" role="complementary" aria-label="Acheter"><span class="t"><b>' + esc(tv.nom + " " + o.size + "″") + "</b>Chez " + o.nom + " · lien affilié</span>" +
      '<a class="buy" href="' + esc(o.url) + '" ' + REL + ' data-shop="' + o.shop + '" data-l="' + esc(tv.nom + " " + o.size + " pouces") + '" data-bloc="barre_mobile" data-pos="1">Voir le prix</a>' +
      '<button type="button" aria-label="Fermer la barre d\'achat">×</button></div><script src="/mbe-achat.js" defer></script>';
  }
  return {photo, main: h + E2};
}

let chg = 0;
for (const [slug, tv] of Object.entries(TV)) {
  const f = path.join(root, "fiches", slug, "index.html");
  let s = fs.readFileSync(f, "utf8");
  if (!fs.existsSync(path.join(root, "images", "tv", slug + ".webp"))) throw new Error("photo absente : " + slug);
  if (!fs.existsSync(path.join(root, "reglages", slug, "index.html"))) throw new Error("réglages absents : " + slug);
  const before = s;
  s = s.replace(new RegExp(B1 + "[\\s\\S]*?" + E1), "").replace(new RegExp(B2 + "[\\s\\S]*?" + E2), "");
  s = s.replace(/<!-- achat:debut -->[\s\S]*?<!-- achat:fin -->/, "");
  s = s.replace(/<section class="card"(?: achat)? data-seo="aff"[^>]*>[\s\S]*?<\/section>/, "");
  const b = build(slug, tv);
  const h1 = s.match(/<h1[^>]*>[\s\S]*?<\/h1>/), lead = s.match(/<p class="lead">[\s\S]*?<\/p>/);
  if (!h1 || !lead) throw new Error("structure inattendue : " + slug);
  s = s.replace(lead[0], "");
  s = s.replace(h1[0], h1[0] + b.photo + b.main + lead[0]);
  if (s !== before) { fs.writeFileSync(f, s); chg++; }
}
console.log("fix_fiche_accueil : " + Object.keys(TV).length + " fiches, " + chg + " modifiées");
