# Fiches techniques : scripts de construction et de contrôle

Les fiches (`/fiches/…`) ne sont pas produites par un générateur unique : chaque lot est écrit par un constructeur
(`constructeurs/mk*.py` + modèles `tpl_*.html` + données `*.json`), puis normalisé par les scripts ci-dessous.
Après toute nouvelle fiche ou page de réglages, relancer dans cet ordre (tous idempotents, testés sur l'arbre courant : 0 modification) :

1. `python3 tools/fiches/seo_aff.py`        : bloc « Voir le prix » (Amazon, lien signalé) et liens utiles. ATTENTION (02/12/2026) : il reconstruit aussi le hub `/fiches/`, retouché depuis à la main ; restaurer `fiches/index.html` (`git checkout`) après l'avoir lancé
2. `python3 tools/fiches/premium2.py`       : thème clair premium
3. `python3 tools/fiches/fix_sizes.py`      : titres, descriptions et introduction des pages par taille (données de la page uniquement)
4. `python3 tools/fiches/fix_breadcrumb.py` : fil d'Ariane visible et structuré (JSON-LD BreadcrumbList)
5. `python3 tools/fiches/fix_liens_reglages.py` : bouton « Voir les réglages » (jamais de lien vers une page inexistante)
6. `python3 tools/fiches/fix_meta_len.py`   : titres 65 caractères max., descriptions 160 max. (tout le site)
7. `python3 tools/fiches/fix_fiche_meta.py` : titres et descriptions des fiches principales (nom du modèle en tête, valeurs lues dans le tableau) et image de partage (04/12/2026)
8. `python3 tools/fiches/fix_hubs_reglages.py` : tableau « Réglages <marque> par modèle » des pages de marque complété avec toutes les pages de réglages existantes (04/12/2026)
8 bis. `python3 tools/fiches/fix_hubs_essentiel.py` : pages de marque Samsung, LG et TCL (23/12/2026). Tableau du meilleur réglage image en haut, modèles les plus demandés et questions fréquentes ; valeurs reprises des pages de réglages du site. Idempotent.
8 ter. `python3 tools/fiches/gen_guides_taille.py` : guides `/meilleures-tv/55-pouces/` et `/meilleures-tv/65-pouces/` (23/12/2026), choix par usage sans note ni rang. À relancer après un changement de la sélection ou des fiches citées.
9. `NODE_PATH=$(npm root -g) node tools/fiches/fix_maillage.js` : maillage interne (04/12/2026). Bloc « Pour aller plus loin » sur chaque fiche principale (réglages du modèle s'il manque, classement, concurrents, même gamme, guides), bloc « Fiche technique et modèles à comparer » sur chaque page /reglages/ (ou « Remplacer votre téléviseur ? » pour un ancien modèle sans fiche), noms des modèles reliés à leur fiche sur Classements et Comparateur. Entre `<!-- maillage:debut -->` et `<!-- maillage:fin -->`, remplacé à chaque passage. Appelé automatiquement à la fin de `gen_reglages_modeles.js`
10. `node tools/fiches/fix_achat.js` : boutons d'achat (04/12/2026). Fiches principales et pages taille : bloc « Où acheter … ? » sous l'introduction (Amazon + ElectroDepot/Joybuy lus dans ED_OFFERS/JOY_URL de index.html) et barre d'achat fixe sur mobile (/mbe-achat.js). Pages /reglages/ : texte du bloc du haut ajusté et bloc « Vous comptez acheter … ? » en fin de page. Entre `<!-- achat:debut -->`/`<!-- achat:fin -->` et `<!-- achatfin:debut -->`/`<!-- achatfin:fin -->`, remplacé à chaque passage. Appelé automatiquement à la fin de `gen_reglages_modeles.js`. Aucun prix, aucune photo. TV LG (23/12/2026) : liens Awin LG France lus dans `tools/data/liens-lg.json` (`vente` = vendue en direct sur lg.com/fr). Sélection : bouton LG en premier ; autres modèles et tailles : bloc `<!-- lg:debut -->` seul. Revérifier `vente` de temps en temps
10 bis. `node tools/fiches/fix_fiche_accueil.js` : fiches des 6 TV de l'accueil (15/12/2026). Photo sous le nom, « L'essentiel » (6 caractéristiques), « Réglages de cette TV », « Voir le prix » (1 ou 2 offres vérifiées au maximum, sinon « aucune offre vérifiée »), puis le tableau détaillé. Offres et valeurs dans la table `TV` du script ; `fix_achat.js` ignore ces pages. À lancer après `fix_achat.js`
10 quater. `python3 tools/fiches/fix_fiche_conseils.py` : les 30 fiches de la sélection (23/12/2026). « Pour qui ? », comparatif avec deux modèles voisins et questions fréquentes, d'après les fiches du site. À lancer après fix_maillage.js et fix_fiche_accueil.js.
10 ter. `python3 tools/fiches/fix_signature.py` : signature « Par Mon Bon Écran » et date de mise à jour (23/12/2026), auteur et dateModified dans les données structurées. La date vient de l'historique git : seul un changement de réglages ou de caractéristiques la fait avancer. Remplace aussi le type Product du sujet des fiches par Thing (« Marque Modèle ») : sans offre ni avis, Product est une erreur critique dans Search Console. À lancer après la création de toute nouvelle fiche
10 quater. `python3 tools/fiches/fix_tailles.py` : tableau « Dimensions, poids et VESA par taille » des fiches principales, lu dans les pages par taille (23/12/2026)
10 quinquies. `python3 tools/fiches/fix_desktop.py` : habillage ordinateur (28/12/2026), lien `/mbe-desktop.css` et barre du haut sur toutes les pages. Tout le style est dans `mbe-desktop.css` (écrans de 1000 px et plus à la souris ; mobile inchangé). À lancer après toute création ou régénération de page
11. `python3 tools/fiches/fix_sitemap.py`    : dates de modification du sitemap (git, lots ignorés)

**Pages gelées** : les pages listées dans `tools/fiches/pages-gelees.json` ne sont réécrites par aucun script jusqu'à la date indiquée (`fix_achat.js` et `fix_maillage.js` les sautent). Ne pas les modifier à la main non plus.

`retrait_sources.py` (02/12/2026) : migration unique, aucune source ni nom de source affichés (liens sortants retirés). Ne jamais réintroduire de lien ou de nom de source dans une page.
`fix_audit.py` est une migration unique (déjà appliquée) : ne pas la relancer.
Les anciennes URL `/fiches/<marque>/<modèle>/` ne sont jamais modifiées (canonical vers l'URL actuelle, hors sitemap).
Pages /reglages/ générées : `NODE_PATH=$(npm root -g) node tools/gen_reglages_modeles.js` (inclut désormais le bloc Amazon, le lien vers la fiche et les guides associés).
