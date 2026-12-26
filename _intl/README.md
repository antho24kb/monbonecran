# Mon Bon Écran international

Depuis la racine, exécuter `python3 _intl/build.py` après toute régénération des pages françaises ou modification des données. Versionner ensemble les sources, les pages générées, robots.txt et sitemap-international.xml. Les trois pages françaises gardent leurs adresses. Ne pas mettre les liens internationaux dans le catalogue affilié français.

Les références et les liens officiels sont dans markets.json. Pour activer une offre, vérifier le contrat pour le pays, la référence complète, le marchand, le suivi et la mention de rémunération. Dans offers, ajouter un objet avec market (ex. en-GB), sku, shop (Amazon, LG, Joybuy ou Electro Dépôt), url (lien public fourni par le réseau) et approved (booléen). Garder approved à false avant vérification. Ne jamais déposer de secrets. Amazon attend une URL locale /dp/ASIN avec tag local. Pour les autres réseaux, vérifier manuellement la destination et le programme des liens de suivi. Les URL de suivi non prises en charge sont refusées.

Tester avec `python3 _intl/check.py`. Après mise en ligne, contrôler les URL dans Search Console et suivre chaque répertoire par pays. Aucun prix ni stock n'est collecté. La saisie du comparateur reste locale.
