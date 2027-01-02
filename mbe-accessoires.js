/* Accessoires conseillés sur les pages de réglages : le visiteur a déjà la télé.
   Chargé par mbe-analytics.js sur /reglages/<marque>-<modèle>/ uniquement.
   Reprend l'idée du bloc accessoires de l'assistant « Choisir sa télé » (accHtml).
   Mesure : classe accgo = item_type « accessoire », bloc .accs = placement « accessoires ». */
(function () {
  "use strict";
  var page = /^\/reglages\/([^\/]+-[^\/]+)\/(?:index\.html)?$/.exec(location.pathname);
  var h1 = document.querySelector("h1");
  if (!page || !h1 || document.getElementById("accessoires")) return;
  var vrais = document.getElementById("s-reglages-modele");
  var repere = (vrais && vrais.nextElementSibling) || document.getElementById("s-notes") || document.getElementById("guides-associes");
  if (!repere) return;

  /* Télés dont la fiche ou la page indique le 4K 120 Hz ou le HDMI 2.1. Les autres voient la multiprise, jamais le câble. */
  var HDMI21 = (
    "hisense-a85q hisense-canvastv-s7 hisense-e7q-pro hisense-u7n hisense-u7q hisense-u7q-pro hisense-u7s-pro " +
    "hisense-u8n hisense-u8q hisense-ur8s hisense-ur9s lg-mrgb88 lg-mrgb96 lg-oled-b4 lg-oled-b6 lg-oled-evo-c4 " +
    "lg-oled-evo-c6 lg-oled-evo-g4 lg-oled-evo-g6 lg-oled-evo-m4 lg-oled-evo-w6 lg-qned82-2026 lg-qned85t " +
    "lg-qned86-2026 lg-qned90t lg-qned93-gamme-qned90 panasonic-w85b-2025 panasonic-w92c panasonic-w95c " +
    "panasonic-z95b philips-mled910 philips-mled950 philips-mled981 philips-oled760 philips-oled810 " +
    "philips-oled811 philips-oled849 philips-oled910 philips-oled911 philips-oled950 philips-oled951 " +
    "philips-the-one-pqs9001 philips-the-one-pus9000 samsung-m80h samsung-qn70f samsung-qn90d samsung-qn90f " +
    "samsung-r85h samsung-r95h samsung-s85d samsung-s85f samsung-s85h samsung-s90d samsung-s90f samsung-s92h " +
    "samsung-s95d samsung-s95f samsung-s95h samsung-s99h samsung-the-frame samsung-the-frame-pro samsung-u9005h " +
    "sony-bravia-3-ii sony-bravia-5 sony-bravia-6 sony-bravia-7-ii sony-bravia-8 sony-bravia-8-ii sony-bravia-9 " +
    "sony-bravia-9-ii tcl-c79l tcl-c7l tcl-c89l tcl-c8l tcl-p8l tcl-rm9l tcl-x11l xiaomi-tv-s-pro-mini-led-2026"
  ).split(" ");
  var console120 = HDMI21.indexOf(page[1]) >= 0;
  var tele = h1.textContent.replace(/^\s*Réglages\s+/, "").split(/[:(]/)[0].trim();
  var liste = [
    console120 ? ["🔌", "Câble HDMI 2.1", "Pour la PS5 et la Xbox en 4K 120 Hz.", "câble HDMI 2.1 ultra high speed certifié"]
      : ["⚡", "Multiprise parafoudre", "Protège votre télé des surtensions.", "multiprise parafoudre"],
    ["🔊", "Barre de son", "Un son bien plus riche que les haut-parleurs de la télé.", "barre de son pour tv"],
    ["📺", "Support mural", "Vérifiez d'abord la norme VESA de votre télé.", "support mural tv orientable"]
  ];

  var style = document.createElement("style");
  style.textContent = "#accessoires .acc{display:flex;align-items:center;gap:12px;padding:12px 0;border-top:1px solid var(--line)}" +
    "#accessoires .accs{margin-top:10px}" +
    "#accessoires .acci{flex:0 0 auto;width:44px;height:44px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:23px;background:linear-gradient(145deg,#FFE7D1 0%,#EADCFF 100%)}" +
    "#accessoires .acct{flex:1 1 auto;min-width:0}" +
    "#accessoires .acct b{display:block;font-size:1rem;line-height:1.3}" +
    "#accessoires .acct small{display:block;color:var(--muted);font-size:.86rem;line-height:1.35;margin-top:2px}" +
    "#accessoires .accgo{flex:0 0 auto;display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 16px;border-radius:999px;background:#ff9900;color:#111;font-weight:800;font-size:.9rem;text-decoration:none}";
  document.head.appendChild(style);

  function el(nom, classe, texte) {
    var e = document.createElement(nom);
    if (classe) e.className = classe;
    if (texte) e.textContent = texte;
    return e;
  }
  var section = el("section", "card"), lignes = el("div", "accs");
  section.id = "accessoires";
  section.appendChild(el("h2", "", "Pour compléter votre " + tele));
  liste.forEach(function (i) {
    var ligne = el("div", "acc"), icone = el("span", "acci", i[0]), texte = el("span", "acct"), lien = el("a", "accgo", "Amazon");
    icone.setAttribute("aria-hidden", "true");
    texte.appendChild(el("b", "", i[1]));
    texte.appendChild(el("small", "", i[2]));
    lien.href = "https://www.amazon.fr/s?k=" + encodeURIComponent(i[3]) + "&tag=monbonecranfr-21";
    lien.target = "_blank";
    lien.rel = "sponsored nofollow noopener noreferrer";
    lien.setAttribute("data-shop", "amazon");
    lien.setAttribute("data-l", i[1]);
    lien.setAttribute("aria-label", "Voir " + i[1] + " sur Amazon");
    ligne.appendChild(icone); ligne.appendChild(texte); ligne.appendChild(lien);
    lignes.appendChild(ligne);
  });
  section.appendChild(lignes);
  section.appendChild(el("p", "note", "Liens affiliés. En tant que Partenaire Amazon, nous réalisons un bénéfice sur les achats remplissant les conditions requises, sans surcoût pour vous."));
  repere.parentNode.insertBefore(section, repere);
})();
