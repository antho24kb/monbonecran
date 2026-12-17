# Catalogue centralisé (étape 2a, 04/12/2026)

`data/catalogue.json` réunit les téléviseurs qui ont une fiche technique. Il est produit par :

    python3 tools/catalogue/build_catalogue.py

Le script lit les fiches publiées (`/fiches/<modèle>/`) sans les modifier et affiche un rapport de couverture.

## Arrêt en cas d'anomalie

Une TV est reconnue à sa fiche (tableau technique ou section d'achat) et nommée par son titre `Fiche technique <nom> <année>`, jamais à ses boutons d'achat.
Les deux scripts refusent d'écrire et sortent en code 2 si une TV disparaît, change de nom, d'année ou de référence, ou perd des lignes de sa fiche.

**Veille et tâches automatiques : au premier code de sortie différent de 0, tout s'arrête. Ne rien commiter, ne rien fusionner, ne pas contourner avec `--accepter`, prévenir Antho avec le message affiché.**
`--accepter id1,id2` est réservé à un changement décidé par Antho (TV retirée, renommée).

Tests : `python3 -B tools/catalogue/test_catalogue.py` (aussi lancés par `tools/tests/catalogue.test.js`).

## Structure d'un modèle

- `id`, `marque`, `nom`, `modele`, `annee`, `source` (page de la fiche + date du dernier commit)
- `fonctionnalites` : famille de dalle, résolution, fréquence native, VRR (et fréquence max), ALLM, nombre d'entrées HDMI, ports HDMI 2.1, entrée 4K 120 Hz ou plus, Dolby Vision, HDR10+, Dolby Atmos, Wi-Fi, système, années de mises à jour
- `mesures` : vide. Mesures de tests publiés, chacune avec source, lien et date
- `prix` : vide. Prix relevés par taille, avec marchand, lien et date. Sert uniquement de filtre de budget
- `info_hors_note` : tailles et réglages documentés. Stockés pour information, jamais utilisés dans une note
- `caracteristiques_brutes` : le tableau de la fiche tel quel, pour contrôle

## États d'une valeur

| État | Sens |
| --- | --- |
| `sourcee` | Lue sans ambiguïté dans la fiche |
| `absente_de_la_fiche` | La ligne existe mais ne cite pas la fonction (ex. pas de HDR10+ dans la liste HDR) |
| `non_communiquee` | La fiche ne donne pas l'information |
| `a_verifier` | Texte trouvé mais ambigu : le texte brut est gardé, aucune valeur n'est devinée |

Aucune valeur n'est inventée ni complétée par une moyenne. La façon de traiter chaque état dans la note sera fixée dans `data/methode-2026.json`.
Règles de la méthode validée le 04/12/2026 : le prix, la commission, le nombre de tailles et les réglages documentés n'influencent jamais une note.

## Données du comparateur (05/12/2026)

`data/comparateur.json` est tiré de `data/catalogue.json` (donc des fiches publiées) par :

    python3 tools/catalogue/build_comparateur.py

À relancer après `build_catalogue.py`. Le comparateur le charge à l'ouverture du tableau. Une donnée absente de la fiche s'affiche « Non communiqué » ; une fonction que la fiche ne cite pas, « Non annoncé ». Seule déduction : une dalle de 60 Hz natifs ou moins = pas de 4K à 120 Hz. Une ligne « Non communiqué » pour tous les modèles comparés est masquée (décision d'Antho, 05/12) : contraste, input lag et consommation n'apparaissent donc pas tant que les fiches ne les donnent pas.
Le code du comparateur (`renderCmp`, `cmpSynth`, `IDEAL`) est dans `index.html` et dans les 5 pages de rubriques : les pages de rubriques n'ont pas été régénérées depuis longtemps (`gen_sections.js` y ferait entrer d'autres changements), le bloc a donc été recopié à l'identique dans chacune.
