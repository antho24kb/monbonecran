# Catalogue centralisé (étape 2a, 04/12/2026)

`data/catalogue.json` réunit les 138 téléviseurs qui ont une fiche technique. Il est produit par :

    python3 tools/catalogue/build_catalogue.py

Le script lit les fiches publiées (`/fiches/<modèle>/`) sans les modifier et affiche un rapport de couverture.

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
