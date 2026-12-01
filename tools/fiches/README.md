# Fiches techniques : scripts de construction et de contrôle

Les fiches (`/fiches/…`) ne sont pas produites par un générateur unique : chaque lot est écrit par un constructeur
(`constructeurs/mk*.py` + modèles `tpl_*.html` + données `*.json`), puis normalisé par les scripts ci-dessous.
Après toute nouvelle fiche, relancer dans cet ordre (tous idempotents, testés sur l'arbre courant : 0 modification) :

1. `python3 tools/fiches/seo_aff.py`        : bloc « Voir le prix » (Amazon, lien signalé) et liens utiles
2. `python3 tools/fiches/premium2.py`       : thème clair premium
3. `python3 tools/fiches/fix_sizes.py`      : titres, descriptions et introduction des pages par taille (données de la page uniquement)
4. `python3 tools/fiches/fix_breadcrumb.py` : fil d'Ariane (marque -> sa page dédiée si elle existe, sinon texte)
5. `python3 tools/fiches/fix_sitemap.py`    : dates de modification du sitemap (git, lots ignorés)

`fix_audit.py` est une migration unique (déjà appliquée) : ne pas la relancer.
Les anciennes URL `/fiches/<marque>/<modèle>/` ne sont jamais modifiées (canonical vers l'URL actuelle, hors sitemap).
Pages /reglages/ générées : `NODE_PATH=$(npm root -g) node tools/gen_reglages_modeles.js` (inclut désormais le bloc Amazon, le lien vers la fiche et les guides associés).
