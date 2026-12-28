# Outils de génération

`index.html` est la **source unique** de l'application. Les pages suivantes en sont dérivées :

| Commande | Génère |
|---|---|
| `node tools/gen_pages.js "Marque|Modèle"` | une page de réglages `/reglages/<modèle>/` |
| `node tools/gen_sections.js` | les 5 pages de rubriques, `sitemap.xml`, et le lien « Régler sa télé » des pages `/reglages/` |

**À relancer `node tools/gen_sections.js` après chaque modification de `index.html`**, puis publier tout le dossier
(les pages de rubriques sont des copies de `index.html` avec leur propre contenu).

Les titres des rubriques viennent de `ROUTE_TITLES` dans `index.html` (une seule source).

## Guides « non calibrés » (niveau 3)
`node tools/gen_principes.js` génère les pages guides à partir de `principes.json`. Ce fichier de travail est **privé** : il est conservé hors du dépôt (dossier `monbonecran-prive/` à côté du dépôt, ou variable `MBE_PRIVATE`). Les pages générées sont, elles, publiées. Lancer ensuite `node tools/gen_sections.js`.

## Ajouter une page marque ou technologie
Dans `tools/gen_sections.js`, ajouter une entrée à `BRAND_PAGES` ou `TECH_PAGES` (`path`, `name`, `title`, `desc`, `html`),
relancer le script : la page, son fil d'Ariane (JSON-LD) et son entrée de sitemap sont créés.

## Mesure d'audience (Google Analytics 4) et consentement

Tout est dans **un seul fichier commun : `/mbe-analytics.js`** (identifiant `G-1SSN7H2506`, bandeau, Consent Mode v2, `page_view`, `affiliate_click`, lien « Gérer mes cookies »).

- Une page est instrumentée dès qu'elle contient `<script src="/mbe-analytics.js" defer></script>` avant `</body>`.
- Les générateurs (`gen_pages.js`, `gen_sections.js`, y compris `BRAND_PAGES` / `TECH_PAGES`) l'ajoutent automatiquement. `gen_sections.js` l'ajoute aussi, de façon idempotente, aux pages `/reglages/` existantes.
- Pour une page écrite à la main : copier la ligne ci-dessus. Rien d'autre à faire.
- Rien n'est chargé chez Google avant « Accepter ». Pour changer l'identifiant, la durée (6 mois) ou les textes du bandeau : modifier uniquement `mbe-analytics.js`.
- Ce fichier est indépendant du suivi Supabase (`index.html`) et de Cloudflare.
- `stats.html` n'est volontairement pas instrumenté.

## Sections ajoutées à la main sur des guides générés (maintenance)
Certaines pages générées par `gen_principes.js` contiennent une section ajoutée **manuellement**, absente de `principes.json` (fichier privé, introuvable hors de la machine de son propriétaire).

| Page | Section manuelle | Date |
|---|---|---|
| `/reglages/lg-oled-evo-c6/` | « Réglages SDR / HDR10 / Dolby Vision » (3 sections `s-reglages-sdr`, `s-reglages-hdr10`, `s-reglages-dolby-vision`, indicatif niveau 3) + phrases d'introduction, résumé, sommaire et note des sources ajustés | 2026-11-20 |
| `/reglages/lg-oled-evo-g6/` | « Dolby Vision Cinema Home » (`id="s-dolby-vision-cinema-home"`, réglages indicatifs niveau 3) + 2 phrases d'introduction ajustées (sous le titre et dans « Présentation ») + entrée du sommaire et du « Résumé rapide » | 2026-11-20 |

**Consigne : ne jamais régénérer ces pages (`node tools/gen_principes.js`) sans avoir d'abord réintégré la section dans `principes.json`**, sinon elle sera supprimée sans avertissement. Après toute régénération, comparer la page avec la version précédente (`git diff`) et vérifier que la section et ses 20 réglages sont toujours présents. Ne pas contourner l'absence de `principes.json` en recréant le fichier de mémoire. La provenance détaillée de ces valeurs est conservée dans les données internes du projet (hors dépôt public) ; elle ne doit pas apparaître sur le site.

**Pages créées à la main (2026-11-20)** : `/reglages/lg-oled-evo-w6/`, `lg-oled-b6/`, `lg-oled-evo-m5/`, `lg-oled-evo-g5/`, `lg-oled-evo-c5/`, `lg-oled-b5/` (gabarit de la fiche C6, sections SDR / HDR10 / Dolby Vision indicatives, niveau 3, sans bloc « Sources »). Elles ne sont pas produites par `gen_principes.js` : ne pas les régénérer ni les supprimer en relançant ce script. Les sections `s-reglages-*` de C6 et G6 sont aussi manuelles (voir tableau). `/reglages/lg-oled-evo-g6/` contient en plus la variante « Dolby Vision Cinema Home » ; ses valeurs (Adjust Sharpness 5, ramené de 10 à 5 le 2026-11-20 sur décision du propriétaire) restent distinctes des réglages Dolby Vision standard de la même page (Adjust Sharpness 0) ; un renvoi relie les deux sections. Les 5 pages de rubriques embarquent encore l'ancien `GUIDES` : à traiter dans le chantier séparé.

**Pages QNED créées à la main (2026-11-20)** : 14 fiches `/reglages/lg-qned*` (2024 : 99t, 90t, 85t, 80t ; 2025 : 9m, 85, 93-2025, 82-2025 ; 2026 : 93-gamme-qned90, 87, 86-2026, 82-2026, 80, 70), gabarit de la fiche OLED B5, sections SDR / HDR10 / Dolby Vision indicatives (niveau 3, sans « Sources »). Les lignes Panel Brightness et LED Local Dimming ne figurent que sur les modèles QNED Mini LED (QNED85, QNED9M, QNED87, QNED82 2026). `GUIDES` accepte une clé par année (`"LG|QNED86|2026"`, `"LG|QNED82|2025"`) quand un même nom existe sur deux années ; `lg-qned86` (2025) est restée inchangée. Non produites par `gen_principes.js` : ne pas les régénérer ni les supprimer.

## Mettre à jour la sélection d’achat

La liste est dans `data/selection-achat.js`. Remplacer une gamme par une nouvelle pour conserver 30 entrées distinctes. Indiquer ses diagonales proposées, sa tranche de prix indicative et la compatibilité console vérifiée. Le guide d’achat, le comparateur et les boutons marchands des pages de modèle utilisent cette liste.

**Lien direct obligatoire (26/12/2026).** « Trouver sa télé », les classements et le bouton du comparateur ne proposent une TV que dans une taille qui a un lien direct vers sa page de vente (`directLinks` : LG en vente directe, Joybuy, ElectroDepot, ASIN Amazon avec diagonale). Pour ajouter une taille : ajouter le lien dans les tables de `index.html` et des rubriques, puis la taille dans `data/selection-achat.js`, relancer `fix_achat.js` et `fix_fiche_accueil.js`, puis le test `mesure_affiliation.test.js`. Une gamme sans lien reste dans la liste (fiche, comparateur) mais n'est pas proposée.

Après une rotation, générer les rubriques avec `OUT=/chemin/temporaire node tools/gen_sections.js`. Reporter les blocs `stage`, `seo` et, pour les classements, les données structurées `ItemList` dans les rubriques publiées après avoir relu le diff.
