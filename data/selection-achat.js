/* Sélection d’achat. Pour ajouter une gamme, remplacer une ligne et une entrée par gamme.
   Chaque ligne contient la fiche, le modèle, la tranche indicative, les diagonales
   proposées à l’achat, la compatibilité console vérifiée, les URL de réglages et, si besoin,
   la tranche d’une taille quand elle diffère de celle de la gamme (relevé du 26/12/2026).
   Le guide d’achat ne propose une taille que si un lien direct existe (directLinks dans index.html). */
(function () {
  "use strict";
  var entries = [
    ["lg-qned70", ["LG", "QNED70", "2026", "Mini LED", "Une première option Mini LED chez LG."], 1, [55, 65], false, ["/reglages/lg-qned70/"]],
    ["philips-pqs8601", ["Philips", "PQS8601", "2026", "QLED", "Ambilight et écran QLED."], 1, [55, 65, 75], false, [], {75: 2}],
    ["tcl-p8l", ["TCL", "P8L", "2026", "Mini LED", "Un modèle polyvalent pour les jeux et le streaming."], 1, [55, 65], true, ["/reglages/tcl-p8l/"]],
    ["tcl-c6l", ["TCL", "C6L", "2026", "Mini LED", "Mini LED et Google TV."], 1, [55, 65], false],
    ["samsung-qn70h", ["Samsung", "QN70H", "2026", "Mini LED", "Une entrée dans la gamme Neo QLED."], 1, [43, 50, 55, 65, 75, 85], false, ["/reglages/samsung-qn70h/"], {75: 2, 85: 3}],
    ["lg-qned82-2026", ["LG", "QNED82", "2026", "Mini LED", "Une option Mini LED avec VRR."], 1, [55, 65], true, ["/reglages/lg-qned82-2026/"]],
    ["philips-the-one-pqs9001", ["Philips", "The One PQS9001", "2026", "QLED", "Ambilight avec une entrée 4K à 120 Hz."], 1, [43, 50, 55, 65, 75], true, ["/reglages/philips-the-one-pqs9001/"], {75: 2}],
    ["tcl-p7l", ["TCL", "P7L", "2026", "QLED", "Un QLED abordable pour les chaînes et le streaming."], 1, [55, 65], false, ["/reglages/tcl-p7l/"]],
    ["philips-pqs8501", ["Philips", "PQS8501", "2026", "QLED", "Une TV QLED avec Ambilight."], 1, [43, 55, 65, 85], false, [], {43: 0, 85: 2}],
    ["tcl-p79l", ["TCL", "P79L", "2026", "QLED", "Un QLED abordable, aussi proposé en 65 pouces."], 1, [55, 65], false],
    ["tcl-c7l", ["TCL", "C7L", "2026", "Mini LED", "Un Mini LED polyvalent pour le salon."], 2, [55, 65], true, ["/reglages/tcl-c7l/"]],
    ["lg-qned86-2026", ["LG", "QNED86", "2026", "Mini LED", "Un Mini LED avec Dolby Vision."], 2, [55, 65], true, ["/reglages/lg-qned86-2026/"]],
    ["samsung-qn80h", ["Samsung", "QN80H", "2026", "Mini LED", "Une option Neo QLED pour un salon lumineux."], 2, [55, 65, 75], false, ["/reglages/samsung-qn80h/"], {75: 2}],
    ["samsung-the-frame", ["Samsung", "The Frame", "2026", "QLED", "Un écran mat avec mode Art."], 2, [43, 55, 65], true, ["/reglages/samsung-the-frame/"], {43: 1}],
    ["lg-qned93-gamme-qned90", ["LG", "QNED93", "2026", "Mini LED", "Une option QNED pour le sport et les films HDR."], 2, [55, 65], true, ["/reglages/lg-qned93-gamme-qned90/"]],
    ["tcl-c8l", ["TCL", "C8L", "2026", "Mini LED", "Un Mini LED à privilégier pour un salon lumineux."], 2, [55, 65, 85, 98], true, ["/reglages/tcl-c8l/"], {85: 4, 98: 4}],
    ["lg-oled-b6", ["LG", "OLED B6", "2026", "OLED", "L’entrée de gamme OLED de LG."], 2, [48, 55, 65, 77, 83], true, ["/reglages/lg-oled-b6/"], {48: 2, 77: 3, 83: 4}],
    ["samsung-s85h", ["Samsung", "S85H", "2026", "OLED", "Une option OLED pour les films et les jeux."], 2, [48, 55, 65], true, ["/reglages/samsung-s85h/"]],
    ["philips-oled761", ["Philips", "OLED761", "2026", "OLED", "Une option OLED avec Ambilight."], 2, [55, 65], false, ["/reglages/philips-oled761/"]],
    ["lg-oled-evo-c6", ["LG", "OLED evo C6", "2026", "OLED", "Un OLED polyvalent pour le cinéma et la console."], 3, [42, 48, 55, 65, 77, 83], true, ["/reglages/lg-oled-evo-c6/"], {42: 1, 48: 2, 77: 3, 83: 4}],
    ["samsung-s92h", ["Samsung", "S92H", "2026", "OLED", "Un OLED polyvalent avec HDR10+."], 3, [55, 65], true, ["/reglages/samsung-s92h/"]],
    ["philips-oled811", ["Philips", "OLED811", "2026", "OLED", "Un OLED avec Ambilight et Titan OS."], 3, [42, 48, 55, 65, 77], true, ["/reglages/philips-oled811/"], {42: 2, 48: 2, 77: 4}],
    ["sony-bravia-6", ["Sony", "Bravia 6", "2026", "OLED", "Un OLED Sony avec Google TV."], 3, [48, 55, 65], true, ["/reglages/sony-bravia-6/"], {48: 2}],
    ["samsung-the-frame-pro", ["Samsung", "The Frame Pro", "2026", "Mini LED", "Un Mini LED mat avec mode Art."], 3, [55, 65], true, ["/reglages/samsung-the-frame-pro/"]],
    ["tcl-rm7l", ["TCL", "RM7L", "2026", "Mini LED", "Rétroéclairage RGB Mini LED."], 3, [65, 75, 85, 98], false, [], {85: 4, 98: 4}],
    ["sony-bravia-7-ii", ["Sony", "Bravia 7 II", "2026", "True RGB Mini LED", "Un choix Sony pour le sport et les films en journée."], 3, [55, 65, 75, 85], true, ["/reglages/sony-bravia-7-ii/"], {75: 4, 85: 4}],
    ["lg-oled-evo-g6", ["LG", "OLED evo G6", "2026", "OLED", "Un OLED haut de gamme pour le cinéma."], 4, [48, 55, 65, 77], true, ["/reglages/lg-oled-evo-g6/"], {48: 2, 77: 4}],
    ["samsung-s95h", ["Samsung", "S95H", "2026", "OLED", "Un OLED haut de gamme avec écran antireflet."], 4, [48, 55, 65, 77], true, ["/reglages/samsung-s95h/"], {48: 3}],
    ["philips-oled911", ["Philips", "OLED911", "2026", "OLED", "Un OLED avec Ambilight et son Bowers & Wilkins."], 4, [55, 65], true, ["/reglages/philips-oled911/"]],
    ["sony-bravia-9-ii", ["Sony", "Bravia 9 II", "2026", "True RGB Mini LED", "Le haut de gamme True RGB de Sony."], 4, [65], true, ["/reglages/sony-bravia-9-ii/"]],
    ["samsung-u8005h", ["Samsung", "U8005H", "2026", "LED", "Une 4K simple et abordable chez Samsung."], 0, [43, 50, 65, 75], false, ["/reglages/samsung-u8005h/"], {65: 1, 75: 1}],
    ["hisense-a6s", ["Hisense", "A6S", "2026", "LED", "Un petit prix pour les chaînes et le streaming."], 0, [65], false, []],
    ["lg-nanocell-nu80-2026", ["LG", "NanoCell NU80", "2026", "LED", "Une 4K LG abordable avec webOS."], 0, [55, 85], false, [], {85: 2}],
    ["lg-nanocell-nu85-2026", ["LG", "NanoCell NU85", "2026", "LED", "Une 4K LG NanoCell pour le salon."], 1, [65, 75], false, []],
    ["samsung-m70h", ["Samsung", "M70H", "2026", "Mini LED", "Le Mini LED Samsung à petit prix."], 0, [43, 50, 55, 65], false, ["/reglages/samsung-m70h/"], {65: 1}],
    ["samsung-m80h", ["Samsung", "M80H", "2026", "Mini LED", "Un Mini LED 100 Hz pour le sport et la console."], 1, [55, 65], true, ["/reglages/samsung-m80h/"]],
    ["hisense-u7se", ["Hisense", "U7SE", "2026", "Mini LED", "Un Mini LED 144 Hz pour jouer."], 1, [55, 65], true, []],
    ["hisense-e7s", ["Hisense", "E7S", "2026", "QLED", "Un QLED abordable aux couleurs vives."], 1, [65, 75, 85], false, [], {85: 2}],
    ["samsung-q7f", ["Samsung", "Q7F", "2025", "QLED", "Un QLED Samsung à petit prix."], 0, [65], false, ["/reglages/samsung-q7f/"]],
    ["sony-bravia-3", ["Sony", "Bravia 3", "2025", "LED", "Une 4K Sony simple avec Google TV."], 0, [43, 55, 65, 75, 85], false, ["/reglages/sony-bravia-3/"], {55: 1, 65: 1, 75: 1, 85: 2}],
    ["sony-bravia-5", ["Sony", "Bravia 5", "2025", "Mini LED", "Un Mini LED Sony à 120 Hz."], 1, [55, 65, 75], true, ["/reglages/sony-bravia-5/"], {65: 2, 75: 2}],
    ["samsung-u9005h", ["Samsung", "U9005H", "2026", "LED", "Un très grand écran LED de 98 pouces."], 2, [98], false, ["/reglages/samsung-u9005h/"]],
    ["samsung-r85h", ["Samsung", "R85H", "2026", "Micro RGB Mini LED", "La nouvelle technologie RGB de Samsung."], 1, [55, 65, 75], true, ["/reglages/samsung-r85h/"], {65: 2, 75: 3}],
    ["samsung-r95h", ["Samsung", "R95H", "2026", "Micro RGB Mini LED", "Le haut de gamme RGB de Samsung."], 3, [65], true, ["/reglages/samsung-r95h/"]],
    ["samsung-s99h", ["Samsung", "S99H", "2026", "OLED", "L’OLED le plus haut de gamme de Samsung."], 4, [65], true, ["/reglages/samsung-s99h/"]],
    ["lg-mrgb87", ["LG", "MRGB87", "2026", "RGB Mini LED", "Un RGB Mini LED LG à 120 Hz."], 1, [55], true, []],
    ["lg-mrgb88", ["LG", "MRGB88", "2026", "RGB Mini LED", "Le RGB Mini LED vendu en direct par LG."], 2, [65, 75], true, ["/reglages/lg-mrgb88/"]],
    ["lg-mrgb96", ["LG", "MRGB96", "2026", "RGB Mini LED", "Le très grand RGB haut de gamme de LG."], 4, [86, 100], true, ["/reglages/lg-mrgb96/"]],
    ["lg-oled-evo-w6", ["LG", "OLED evo W6", "2026", "OLED", "L’OLED ultra fin de LG."], 4, [77], true, ["/reglages/lg-oled-evo-w6/"]],
    ["hisense-e8s", ["Hisense", "E8S", "2026", "Mini LED", "Un Mini LED 144 Hz en grand format."], 1, [75], true, []],
    ["hisense-u7s-pro", ["Hisense", "U7S Pro", "2026", "Mini LED", "Un Mini LED rapide pour les consoles."], 2, [65], true, ["/reglages/hisense-u7s-pro/"]],
    ["panasonic-w95c", ["Panasonic", "W95C", "2026", "Mini LED", "Un QD-Mini LED Panasonic à 144 Hz."], 2, [55, 65, 75, 86], true, ["/reglages/panasonic-w95c/"], {65: 3, 75: 3, 86: 4}]
  ];
  var models = entries.map(function (entry) {
    var c = entry[1];
    return {slug: entry[0], c: c, p: entry[2], sizes: entry[3], gaming: entry[4],
      settings: entry[5] || [], tiers: entry[6] || {}, k: c[0] + "|" + c[1]};
  });
  window.MBE_SELECTION = models;

  var path = location.pathname.replace(/index\.html$/, "").replace(/\/$/, "");
  var page = /^\/(fiches|reglages)\/([^/]+)(?:\/(\d+))?$/.exec(path);
  if (!page) return;

  var eligible = models.some(function (model) {
    if (page[1] === "reglages") {
      return model.slug === page[2] || model.settings.indexOf(path + "/") >= 0;
    }
    return model.slug === page[2] && (!page[3] || model.sizes.indexOf(Number(page[3])) >= 0);
  });
  document.documentElement.classList.toggle("mbe-tv-buy-eligible", eligible);
})();
