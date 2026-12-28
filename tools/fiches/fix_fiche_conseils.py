#!/usr/bin/env python3
"""Conseils d'achat sur les 30 fiches principales de la sélection (23/12/2026).

Ajoute deux blocs à /fiches/<slug>/ :
  - « <Modèle> : pour qui ? » (à choisir si / regardez ailleurs si), avant les caractéristiques ;
  - « <Modèle> face à… » (tableau) et « Questions fréquentes », avant « Pour aller plus loin ».
Les valeurs du tableau sont lues dans les pages 55 pouces (65 si `z=65`) et data/catalogue.json. Les textes reprennent
les fiches du site : aucun essai personnel, aucune note, aucun prix en dur. Le tableau de caractéristiques
ne change pas. Idempotent. À lancer après fix_maillage.js et fix_fiche_accueil.js."""
import html, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_guides_taille import R, TRANCHES, cat, fiche, lignes, lire, par_slug

A1, A2 = '<!-- conseils:qui -->', '<!-- conseils:qui-fin -->'
B1, B2 = '<!-- conseils:comparer -->', '<!-- conseils:comparer-fin -->'
# 4K à 120 Hz : ce que la fiche du fabricant ne dit pas, confirmé par le test publié utilisé dans /reglages/
HZ = {'samsung-qn80h': 100}  # donné par la page 65 pouces, absent de la fiche principale
K120 = {'philips-oled761': 'Oui, selon un test publié', 'tcl-c8l': 'Oui',
        # HDMI 2.1 et dalle 144 Hz, mais 4K à 120 Hz non écrite dans la fiche
        'tcl-c6l': 'Non précisé', 'tcl-rm7l': 'Non précisé'}

D = {
'lg-oled-evo-c6': dict(
    face=['lg-oled-b6', 'lg-oled-evo-g6'],
    oui=["vous regardez surtout des films et des séries le soir : la dalle OLED donne des noirs parfaits ;",
         "vous branchez une PS5 ou une Xbox Series X : les quatre entrées acceptent la 4K à 120 Hz, avec VRR et ALLM ;",
         "vous cherchez une petite diagonale OLED : la gamme commence à 42 pouces."],
    non=["la pièce est très claire en journée : un Mini LED comme le <a href=\"/fiches/tcl-c8l/\">TCL C8L</a> est mieux adapté ;",
         "vous tenez au HDR10+ : LG ne le propose pas sur ce modèle."],
    bilan="Le C6 garde les quatre entrées en 4K à 120 Hz du B6, avec un VRR qui monte à 165 Hz au lieu de 120 Hz et un son annoncé à 40 W au lieu de 20 W. Le G6 a le même processeur que le C6 et un son plus puissant.",
    faq=[("LG C6 ou LG B6 : lequel choisir ?", "Pour des films et une console de salon, le <a href=\"/fiches/lg-oled-b6/\">B6</a> suffit : même 4K à 120 Hz, même Dolby Vision. Le C6 se justifie pour un PC de jeu (165 Hz), un meilleur son intégré ou une TV de 42 pouces, taille absente du B6."),
         ("Le LG C6 convient-il à la PS5 ?", "Oui. Ses quatre entrées HDMI gèrent la 4K à 120 Hz, le VRR et l'ALLM : le port utilisé ne change rien. Voyez aussi comment <a href=\"/regler-sa-tv-pour-la-ps5/\">régler sa TV pour la PS5</a>."),
         ("Quelle place faut-il pour un LG C6 ?", "En 55 pouces, comptez 122 cm de large et 23 cm de profondeur avec le pied. En 65 pouces, 144 cm de large pour la même profondeur.")]),
'philips-oled761': dict(
    face=['philips-oled811', 'lg-oled-b6'],
    oui=["vous voulez l'Ambilight et des noirs OLED sans monter dans le haut de gamme ;",
         "vous regardez des films en Dolby Vision comme en HDR10+ : il lit les deux ;",
         "vous cherchez une TV de 55, 65 ou 77 pouces."],
    non=["vous voulez un bon son sans barre de son : la puissance annoncée est de 20 W ;",
         "vous tenez à Google TV : ce modèle tourne sous Titan OS."],
    bilan="L'OLED811 ajoute un son de 70 W, un VRR jusqu'à 165 Hz et des tailles de 42 et 48 pouces. Le B6 de LG n'a ni Ambilight ni HDR10+, mais sa fiche annonce la 4K à 120 Hz sur ses quatre entrées.",
    faq=[("Philips OLED761 ou OLED811 ?", "Prenez l'OLED761 si la TV sert surtout aux films et que vous avez déjà une barre de son. L'<a href=\"/fiches/philips-oled811/\">OLED811</a> vise ceux qui jouent beaucoup ou qui comptent sur le son de la TV."),
         ("L'OLED761 convient-il à une console ?", "Philips annonce le VRR et l'ALLM, sans préciser la 4K à 120 Hz. Un test publié de ce modèle mentionne bien un réglage HDMI pour jouer en 4K à 120 Hz."),
         ("Quelle différence avec l'OLED760 de 2025 ?", "Sur la fiche, les deux sont très proches : même dalle à 120 Hz, même son de 20 W, même Ambilight sur trois côtés. Le processeur change de version. Nos données de l'<a href=\"/fiches/philips-oled760/\">OLED760</a> couvrent les tailles 65 et 77 pouces.")]),
'tcl-c7l': dict(
    face=['tcl-p8l', 'tcl-c8l'],
    oui=["votre salon est lumineux : le Mini LED s'y prête mieux qu'un OLED ;",
         "vous suivez du sport ou jouez : la dalle monte à 144 Hz ;",
         "vous voulez une grande taille : la gamme va jusqu'à 98 pouces."],
    non=["vous regardez surtout des films dans le noir : un OLED donne des noirs plus profonds ;",
         "vous avez plus de deux consoles ou PC récents : seules les entrées HDMI 1 et 2 dépassent 60 Hz en VRR."],
    bilan="Le P8L est une tranche en dessous et garde quatre entrées HDMI 2.1. Le C8L, dans la même tranche que le C7L, annonce un son de 200 W et quatre entrées HDMI 2.1.",
    faq=[("TCL C7L ou C8L ?", "Le <a href=\"/fiches/tcl-c8l/\">C8L</a> est au-dessus : son Bang & Olufsen annoncé à 200 W et HDMI 2.1 sur les quatre entrées. Si l'écart de prix est important le jour de l'achat, le C7L garde l'essentiel : Mini LED, 144 Hz, Dolby Vision et HDR10+."),
         ("Sur quelle prise brancher une PS5 ?", "Sur HDMI 1 ou HDMI 2. D'après la fiche, ce sont les deux entrées qui montent à 144 Hz ; HDMI 3 et 4 restent à 60 Hz en VRR."),
         ("Quel meuble pour un TCL C7L ?", "Le pied est profond : 27 cm en 55 pouces et 37 cm en 65 pouces. La largeur est de 123 cm en 55 pouces et de 145 cm en 65 pouces.")]),
'tcl-p8l': dict(
    face=['lg-qned82-2026', 'tcl-c7l'],
    oui=["vous branchez plusieurs consoles : les quatre entrées sont en HDMI 2.1, jusqu'à 4K à 144 Hz ;",
         "votre budget est serré mais vous voulez Dolby Vision et HDR10+ ;",
         "votre pièce est plutôt claire : c'est un Mini LED."],
    non=["vous regardez surtout des films dans le noir : un OLED donne des noirs plus profonds ;",
         "vous prenez le 55 pouces sans barre de son : le son y est en 2.0, contre 2.1 sur les plus grandes tailles."],
    bilan="Dans la même tranche, le QNED82 de LG a trois entrées HDMI et se passe de Dolby Vision et de HDR10+. Le C7L est une tranche au-dessus, avec un son annoncé à 60 W.",
    faq=[("TCL P8L ou C7L ?", "Pour jouer, le P8L est déjà très complet : quatre entrées HDMI 2.1. Le <a href=\"/fiches/tcl-c7l/\">C7L</a> est placé plus haut dans la gamme TCL, mais seules deux de ses entrées montent à 144 Hz."),
         ("Le TCL P8L est-il bon pour la PS5 et la Xbox Series X ?", "Sur la fiche, oui : 4K jusqu'à 144 Hz, VRR et ALLM sur ses entrées HDMI 2.1. Les consoles, elles, s'arrêtent à 120 Hz."),
         ("Que veut dire « 288 Hz » sur la fiche ?", "C'est une fréquence obtenue en Full HD seulement, sur HDMI 1 et 2, utile avec un PC de jeu. En 4K, la limite est de 144 Hz.")]),
'philips-oled811': dict(
    face=['philips-oled761', 'lg-oled-evo-c6'],
    oui=["vous aimez l'Ambilight, présent ici sur trois côtés ;",
         "vous voulez Dolby Vision et HDR10+ sur la même TV, ce que LG et Samsung ne proposent pas ;",
         "vous n'avez pas de barre de son : la puissance annoncée est de 70 W."],
    non=["vous tenez à Google TV : l'OLED811 est passé à Titan OS ;",
         "la pièce est très claire en journée : un Mini LED est mieux adapté."],
    bilan="Face à l'OLED761, l'OLED811 gagne un son de 70 W et un VRR jusqu'à 165 Hz. Face au LG C6, il ajoute l'Ambilight et le HDR10+.",
    faq=[("Quelle différence entre l'OLED811 et l'OLED810 ?", "L'<a href=\"/fiches/philips-oled810/\">OLED810</a> de 2025 tourne sous Google TV et n'a que deux entrées HDMI 2.1, jusqu'à 144 Hz. L'OLED811 passe sous Titan OS, avec quatre entrées HDMI 2.1 et un maximum de 165 Hz. Il existe aussi en 42 pouces."),
         ("Philips OLED811 ou LG C6 ?", "L'OLED811 si vous voulez l'Ambilight, le HDR10+ et un son plus puissant. Le <a href=\"/fiches/lg-oled-evo-c6/\">LG C6</a> si vous préférez webOS ou une taille de 83 pouces."),
         ("Sur quelle prise brancher un PC de jeu ?", "Sur HDMI 1 ou HDMI 2, les deux entrées à 48 Gbit/s. La barre de son se branche sur HDMI 3, qui porte l'eARC.")]),
'samsung-s95h': dict(
    face=['samsung-s92h', 'lg-oled-evo-g6'],
    oui=["des fenêtres ou des lampes se reflètent dans votre écran : il a un filtre Sans reflet ;",
         "vous voulez l'accrocher au mur : l'écran fait 11 mm d'épaisseur en 55 et 65 pouces ;",
         "vous gardez vos TV longtemps : Samsung annonce au moins 7 ans de mises à jour du système."],
    non=["vous tenez à Dolby Vision : Samsung ne le propose pas ;",
         "votre budget est limité : le S92H reprend le filtre Sans reflet et la 4K à 165 Hz une tranche en dessous."],
    bilan="Le S92H reprend l'essentiel du S95H, avec un son de 60 W au lieu de 70 W et un écran plus épais. Le G6 de LG lit Dolby Vision, mais pas le HDR10+.",
    faq=[("Samsung S95H ou S92H ?", "Les deux ont le filtre Sans reflet, la 4K à 165 Hz et le même processeur annoncé. Le S95H se distingue par sa finesse, un son de 70 W en 4.2.2 canaux et le port USB-C. Le <a href=\"/fiches/samsung-s92h/\">S92H</a> existe en plus de tailles, de 42 à 83 pouces."),
         ("Quelle différence entre le S95H et le S95F ?", "Les fiches se ressemblent beaucoup : filtre Sans reflet, 4K à 165 Hz et 70 W sur les deux. Le S95H existe en 48 pouces, le <a href=\"/fiches/samsung-s95f/\">S95F</a> de 2025 en 83 pouces. Le Wi-Fi passe du Wi-Fi 5 au Wi-Fi 6E."),
         ("Les tests américains du S95H sont-ils valables ici ?", "Pas directement. Le S95H testé aux États-Unis correspond au <a href=\"/fiches/samsung-s99h/\">S99H</a> vendu en France. Vérifiez bien le nom du modèle avant de vous fier à un test.")]),
'samsung-the-frame': dict(
    face=['samsung-the-frame-pro', 'samsung-qn80h'],
    oui=["la TV est au milieu du salon et vous ne voulez pas d'un écran noir : le mode Art affiche des tableaux ;",
         "la pièce est lumineuse : l'écran est mat, certifié sans reflet ;",
         "vous la fixez au mur : elle fait 2,5 cm d'épaisseur sans le pied, en 55 et 65 pouces."],
    non=["la qualité des noirs passe avant la déco : à budget proche, un OLED comme le <a href=\"/fiches/samsung-s85h/\">Samsung S85H</a> est mieux placé ;",
         "vous branchez plusieurs consoles récentes : la 4K à 144 Hz n'est annoncée que sur HDMI 4."],
    bilan="The Frame Pro passe au Mini LED et ajoute le boîtier One Connect sans fil, une tranche au-dessus. Le QN80H est un Mini LED classique, sans mode Art ni écran mat.",
    faq=[("The Frame ou The Frame Pro ?", "The Frame suffit pour la déco et un usage courant. <a href=\"/fiches/samsung-the-frame-pro/\">The Frame Pro</a> ajoute un rétroéclairage Mini LED, un boîtier One Connect sans fil qui éloigne les branchements de l'écran, et les tailles 75 et 85 pouces."),
         ("Sur quelle prise brancher une PS5 ?", "Sur HDMI 4, en 55 et 65 pouces : c'est l'entrée annoncée en 4K à 144 Hz. Le 43 pouces se limite à la 4K à 60 Hz."),
         ("Le 43 pouces est-il identique aux autres ?", "Non. Il a trois entrées HDMI au lieu de quatre, une dalle à 50 Hz et un son de 20 W au lieu de 40 W.")]),
# 23 autres fiches de la sélection. {{slug|texte}} devient un lien vers la fiche.
'lg-qned70': dict(
    face=['lg-qned82-2026', 'tcl-p7l'],
    oui=["vous regardez surtout les chaînes, le streaming et des séries ;",
         "vous cherchez une petite taille : la gamme commence à 43 pouces ;",
         "vous voulez webOS sans monter en gamme."],
    non=["vous branchez une PS5 ou une Xbox Series X : la dalle s'arrête à 60 Hz ;",
         "vous tenez au Dolby Vision ou au HDR10+ : ce modèle lit le HDR10 et le HLG."],
    bilan="Le QNED82 passe à une dalle 120 Hz et accepte la 4K à 120 Hz, dans la même tranche de budget. Le P7L de TCL reste à 60 Hz, mais lit Dolby Vision et HDR10+.",
    faq=[("LG QNED70 ou QNED82 ?", "Le {{lg-qned82-2026|QNED82}} si vous jouez ou regardez beaucoup de sport : 120 Hz au lieu de 60 Hz. Le QNED70 suffit pour la télévision et le streaming, et il existe en 43 et 50 pouces."),
         ("Peut-on brancher une PS5 sur le LG QNED70 ?", "Oui, avec l'ALLM et un VRR jusqu'à 60 Hz. Vous n'aurez simplement pas les modes 120 Hz de la console."),
         ("Quel meuble pour un LG QNED70 ?", "En 55 pouces, comptez 123 cm de large et 24 cm de profondeur avec le pied. En 65 pouces, 145 cm de large et 26 cm de profondeur.")]),
'philips-pqs8601': dict(
    face=['philips-pqs8501', 'philips-the-one-pqs9001'],
    oui=["vous voulez l'Ambilight sans viser le haut de gamme : il est présent sur trois côtés ;",
         "vous regardez surtout les chaînes, des films et des séries ;",
         "vous cherchez un 75 pouces : le PQS8501 n'existe pas dans cette taille."],
    non=["vous jouez sur PS5 ou Xbox Series X : la dalle s'arrête à 60 Hz ;",
         "vous tenez au Dolby Vision : ce modèle lit le HDR10+, pas le Dolby Vision."],
    bilan="Le PQS8501 est très proche sur la fiche, avec un processeur différent et un écran plus épais. The One PQS9001 ajoute une dalle 120 Hz, Dolby Vision, une quatrième entrée HDMI et un son de 40 W.",
    faq=[("Philips PQS8601 ou PQS8501 ?", "Les deux ont l'Ambilight, 60 Hz, HDR10+ et 20 W. Le PQS8601 a le processeur P5 et un écran de 5,5 cm d'épaisseur en 55 pouces, contre 8,8 cm pour le {{philips-pqs8501|PQS8501}}. Si le prix est proche, prenez le PQS8601."),
         ("Le PQS8601 convient-il à une console ?", "Pour un usage occasionnel, oui : il gère le VRR et l'ALLM. Pour la 4K à 120 Hz, regardez {{philips-the-one-pqs9001|The One PQS9001}}."),
         ("Où brancher la barre de son ?", "Sur HDMI 1, l'entrée qui porte l'eARC.")]),
'tcl-c6l': dict(
    face=['tcl-p8l', 'tcl-c7l'],
    oui=["votre salon est lumineux : le Mini LED s'y prête mieux qu'un OLED ;",
         "vous suivez du sport : la dalle est à 144 Hz ;",
         "vous voulez Dolby Vision et HDR10+ avec un budget contenu."],
    non=["vous comptez sur le son de la TV : la puissance annoncée est de 2 × 10 W ;",
         "vous regardez surtout des films dans le noir : un OLED donne des noirs plus profonds."],
    bilan="Le P8L est dans la même tranche, avec un son signé Onkyo et une fiche plus précise sur le jeu. Le C7L est une tranche au-dessus : son de 60 W et taille de 98 pouces.",
    faq=[("TCL C6L ou P8L ?", "Les deux sont des Mini LED à 144 Hz avec Google TV, Dolby Vision et HDR10+. Pour une console, la fiche du {{tcl-p8l|P8L}} est plus claire : elle annonce la 4K à 144 Hz."),
         ("Le TCL C6L convient-il à la PS5 ?", "Il a quatre entrées HDMI 2.1 et le VRR. En revanche, notre fiche ne confirme pas noir sur blanc la 4K à 120 Hz. Si c'est votre critère principal, le P8L est un choix plus sûr."),
         ("Quel meuble pour un TCL C6L ?", "Comptez 30 cm de profondeur en 55 et 65 pouces, et 35 cm en 75 et 85 pouces. La largeur est de 123 cm en 55 pouces et de 145 cm en 65 pouces.")]),
'samsung-qn70h': dict(
    face=['samsung-qn80h', 'tcl-p8l'],
    oui=["vous regardez surtout les chaînes et le streaming ;",
         "vous cherchez une TV Samsung en 43 ou 50 pouces, ou au contraire en 85 pouces ;",
         "vous gardez vos TV longtemps : Samsung annonce 7 ans de mises à jour du système."],
    non=["vous jouez sur une console récente : les entrées HDMI s'arrêtent à la 4K à 60 Hz ;",
         "vous suivez beaucoup de sport : la dalle est à 50 Hz."],
    bilan="Le QN80H passe à 100 Hz, avec un son de 30 W et une quatrième entrée HDMI, une tranche au-dessus. Le P8L de TCL est dans la même tranche que le QN70H, avec une dalle à 144 Hz.",
    faq=[("Samsung QN70H ou QN80H ?", "Le {{samsung-qn80h|QN80H}} est plus adapté au sport grâce à sa dalle 100 Hz. Le QN70H suffit pour la télévision et les séries."),
         ("Quelle différence avec le QN70F de 2025 ?", "Sur la fiche, le {{samsung-qn70f|QN70F}} est plus complet pour jouer : 100 Hz et quatre ports HDMI en 4K à 144 Hz, contre 50 Hz et trois ports en 4K à 60 Hz pour le QN70H. Si vous trouvez encore l'ancien modèle, comparez les deux."),
         ("Quel meuble pour un Samsung QN70H ?", "En 55 pouces, comptez 124 cm de large et 24 cm de profondeur avec le pied. En 65 pouces, 146 cm de large et 28 cm de profondeur.")]),
'lg-qned82-2026': dict(
    face=['lg-qned70', 'lg-qned86-2026'],
    oui=["vous branchez une console récente : la 4K à 120 Hz, le VRR et l'ALLM sont annoncés ;",
         "vous suivez du sport : la dalle est à 120 Hz ;",
         "vous voulez webOS avec un budget contenu."],
    non=["vous tenez au Dolby Vision : il faut monter au {{lg-qned86-2026|QNED86}} ;",
         "vous cherchez une autre taille que 55 ou 65 pouces."],
    bilan="Le QNED70 est limité à 60 Hz. Le QNED86 ajoute Dolby Vision, une quatrième entrée HDMI et des tailles de 50, 75 et 86 pouces, une tranche au-dessus.",
    faq=[("LG QNED82 ou QNED86 ?", "Même dalle à 120 Hz et même processeur annoncé. Le {{lg-qned86-2026|QNED86}} se justifie pour Dolby Vision, une quatrième entrée HDMI ou un écran plus fin."),
         ("Le LG QNED82 est-il bon pour la PS5 ?", "Oui sur la fiche : 4K à 120 Hz, VRR jusqu'à 144 Hz et ALLM. Attention au nombre de prises : il y a trois entrées HDMI, barre de son comprise."),
         ("Quel meuble pour un LG QNED82 ?", "En 55 pouces, comptez 124 cm de large et 23 cm de profondeur avec le pied. En 65 pouces, 146 cm de large et 27 cm de profondeur.")]),
'philips-the-one-pqs9001': dict(
    face=['philips-pqs8601', 'tcl-p8l'],
    oui=["vous voulez l'Ambilight et une vraie TV pour jouer : quatre entrées HDMI 2.1, jusqu'à 4K à 144 Hz ;",
         "vous voulez Dolby Vision et HDR10+ sur la même TV ;",
         "vous cherchez une taille précise : la gamme va de 43 à 100 pouces."],
    non=["vous regardez surtout des films dans le noir : un OLED donne des noirs plus profonds ;",
         "vous tenez à Google TV : ce modèle tourne sous Titan OS."],
    bilan="Le PQS8601 garde l'Ambilight, mais s'arrête à 60 Hz, sans Dolby Vision. Le P8L de TCL est un Mini LED à 144 Hz sous Google TV, sans Ambilight.",
    faq=[("The One PQS9001 convient-il à la PS5 et à la Xbox Series X ?", "Oui sur la fiche : les quatre entrées HDMI 2.1 acceptent la 4K jusqu'à 144 Hz avec le VRR. L'ALLM est aussi annoncé."),
         ("Quelle différence avec The One PUS9000 de 2025 ?", "Le {{philips-the-one-pus9000|PUS9000}} annonce une dalle à 144 Hz, contre 120 Hz avec un VRR jusqu'à 144 Hz ici. Le PQS9001 passe au Wi-Fi 6 et existe aussi en 43, 50 et 100 pouces."),
         ("Où brancher la barre de son ?", "Sur HDMI 3, l'entrée qui porte l'eARC.")]),
'tcl-p7l': dict(
    face=['tcl-p79l', 'tcl-p8l'],
    oui=["vous regardez surtout les chaînes, le streaming et des séries ;",
         "vous voulez Google TV, Dolby Vision et HDR10+ sans monter en gamme ;",
         "vous cherchez une taille de 43 à 85 pouces."],
    non=["vous jouez sur une console récente : la dalle s'arrête à 60 Hz ;",
         "votre salon est très lumineux : un Mini LED comme le {{tcl-p8l|TCL P8L}} est mieux adapté."],
    bilan="Le P79L est presque identique sur la fiche. Le P8L, dans la même tranche, change de catégorie : Mini LED, 144 Hz et quatre entrées HDMI 2.1.",
    faq=[("TCL P7L ou P8L ?", "Le {{tcl-p8l|P8L}} si vous jouez, suivez du sport ou avez un salon clair. Le P7L suffit pour la télévision et le streaming."),
         ("TCL P7L ou P79L ?", "Mêmes tailles, même dalle QLED à 60 Hz, même Google TV, Dolby Vision et HDR10+. Entre les deux, choisissez selon la disponibilité et le prix du jour."),
         ("Le P7L a une prise HDMI 2.1 : gère-t-il la 4K à 120 Hz ?", "Non : la dalle est à 60 Hz. Une PS5 ou une Xbox Series X fonctionne, mais sans les modes 120 Hz.")]),
'philips-pqs8501': dict(
    face=['philips-pqs8601', 'tcl-p7l'],
    oui=["vous voulez l'Ambilight avec un budget contenu : il est présent sur trois côtés ;",
         "vous regardez surtout les chaînes, des films et des séries ;",
         "vous cherchez une taille de 43 à 65 pouces, ou un 85 pouces."],
    non=["vous jouez sur PS5 ou Xbox Series X : la dalle s'arrête à 60 Hz ;",
         "vous tenez au Dolby Vision : ce modèle lit le HDR10+, pas le Dolby Vision."],
    bilan="Le PQS8601 a un autre processeur et un écran plus fin, pour le reste très proche. Le P7L de TCL lit Dolby Vision et tourne sous Google TV, mais n'a pas d'Ambilight.",
    faq=[("Philips PQS8501 ou PQS8601 ?", "Sur la fiche, l'usage est le même. Le {{philips-pqs8601|PQS8601}} gagne le processeur P5 et un écran plus fin, utile au mur. Le PQS8501 existe en 85 pouces, le PQS8601 en 75 pouces."),
         ("Quelle différence avec le PUS8550 de 2025 ?", "Presque aucune sur la fiche : même dalle à 60 Hz, même processeur annoncé, même son de 20 W et même Ambilight. Le {{philips-pus8550|PUS8550}} ne figure pas en 85 pouces."),
         ("Quel meuble pour un Philips PQS8501 ?", "En 55 pouces, comptez 123 cm de large et 28 cm de profondeur avec le pied. En 65 pouces, 145 cm de large et 32 cm de profondeur.")]),
'tcl-p79l': dict(
    face=['tcl-p7l', 'tcl-p8l'],
    oui=["vous regardez surtout les chaînes, le streaming et des séries ;",
         "vous voulez Google TV, Dolby Vision et HDR10+ sans monter en gamme ;",
         "vous cherchez une taille de 43 à 85 pouces."],
    non=["vous jouez sur une console récente : la dalle s'arrête à 60 Hz ;",
         "votre salon est très lumineux : la luminosité annoncée est de 400 nits, 450 nits en 85 pouces."],
    bilan="Le P7L est presque identique sur la fiche. Le P8L, dans la même tranche, est un Mini LED à 144 Hz avec quatre entrées HDMI 2.1.",
    faq=[("TCL P79L ou P7L ?", "Les deux fiches se ressemblent beaucoup : QLED à 60 Hz, Google TV, Dolby Vision et HDR10+, mêmes tailles. Choisissez selon la disponibilité et le prix du jour du {{tcl-p7l|P7L}} et du P79L."),
         ("Combien de prises HDMI sur le TCL P79L ?", "Le nombre n'est pas précisé dans nos sources. Vérifiez-le chez le marchand si vous branchez une box, une console et une barre de son."),
         ("Le TCL P79L est-il adapté au sport ?", "Pour un usage courant, oui. Pour des mouvements plus nets, une dalle à 144 Hz comme celle du {{tcl-p8l|P8L}} est un meilleur choix.")]),
'lg-qned86-2026': dict(
    face=['lg-qned82-2026', 'lg-qned93-gamme-qned90'],
    oui=["vous branchez une console récente : 4K à 120 Hz, VRR et ALLM sont annoncés ;",
         "vous regardez des films en Dolby Vision dans une pièce plutôt claire ;",
         "vous la fixez au mur : l'écran fait 3 cm d'épaisseur en 55 et 65 pouces."],
    non=["vous n'avez pas de barre de son : la puissance annoncée est de 20 W ;",
         "vous regardez surtout des films dans le noir : un OLED donne des noirs plus profonds."],
    bilan="Le QNED82 n'a ni Dolby Vision ni quatrième entrée HDMI, mais il est une tranche en dessous. Le QNED93 double la puissance du son, à 40 W, avec un écran plus épais.",
    faq=[("LG QNED86 ou QNED93 ?", "Le {{lg-qned93-gamme-qned90|QNED93}} si vous comptez sur le son de la TV : 40 W en 2.2 canaux. Le QNED86 si vous voulez un écran fin ou une taille de 50 ou 86 pouces."),
         ("LG QNED86 ou LG OLED B6 ?", "Le QNED86 pour une pièce claire. L'{{lg-oled-b6|OLED B6}}, dans la même tranche de budget, pour les films en soirée grâce à ses noirs parfaits."),
         ("Où brancher la barre de son ?", "Sur HDMI 2, l'entrée qui porte l'eARC.")]),
'samsung-qn80h': dict(
    face=['samsung-qn70h', 'lg-qned86-2026'],
    oui=["votre salon est lumineux : le Mini LED s'y prête mieux qu'un OLED ;",
         "vous voulez une très grande taille : la gamme va jusqu'à 100 pouces ;",
         "vous gardez vos TV longtemps : Samsung annonce 7 ans de mises à jour du système."],
    non=["vous jouez en 4K à 120 Hz : la fiche limite les ports HDMI à la 4K à 60 Hz ;",
         "vous tenez au Dolby Vision : Samsung ne le propose pas."],
    bilan="Le QN70H est une tranche en dessous, avec une dalle à 50 Hz. Le QNED86 de LG annonce la 4K à 120 Hz et Dolby Vision, avec un son de 20 W.",
    faq=[("Le Samsung QN80H est-il bon pour la PS5 ?", "La console fonctionnera, mais la fiche annonce des ports HDMI en 4K à 60 Hz. Pour les modes 120 Hz, regardez plutôt le {{lg-qned86-2026|LG QNED86}} ou le {{tcl-c7l|TCL C7L}}."),
         ("Quelle différence avec le QN80F de 2025 ?", "Peu de choses sur la fiche : même processeur annoncé, même son de 30 W, mêmes ports en 4K à 60 Hz. Le QN80H passe au Wi-Fi 6E et existe aussi en 100 pouces. Voyez la {{samsung-qn80f|fiche du QN80F}}."),
         ("Quel meuble pour un Samsung QN80H ?", "En 55 pouces, comptez 123 cm de large et 22 cm de profondeur avec le pied. En 65 pouces, 145 cm de large et 26 cm de profondeur.")]),
'lg-qned93-gamme-qned90': dict(
    face=['lg-qned86-2026', 'tcl-c8l'],
    oui=["votre salon est lumineux et vous regardez du sport : Mini LED et dalle à 120 Hz ;",
         "vous n'avez pas de barre de son : 40 W en 2.2 canaux ;",
         "vous branchez une console récente : 4K à 120 Hz, VRR et ALLM sont annoncés."],
    non=["votre meuble est étroit : le pied demande 33 cm de profondeur en 55 pouces et 34 cm en 65 pouces ;",
         "vous tenez au HDR10+ : LG ne le propose pas sur ce modèle."],
    bilan="Le QNED86 est plus fin, avec un son de 20 W. Le C8L de TCL ajoute une dalle à 144 Hz, le HDR10+ et un son annoncé à 200 W, dans la même tranche.",
    faq=[("LG QNED93 ou TCL C8L ?", "Le {{tcl-c8l|C8L}} est plus complet sur la fiche : 144 Hz, HDR10+ et un son plus puissant. Le QNED93 se défend si vous préférez l'univers LG et webOS."),
         ("LG QNED93 ou QNED86 ?", "Le {{lg-qned86-2026|QNED86}} est plus simple à fixer au mur, avec 3 cm d'épaisseur contre 6 cm. Le QNED93 a un son deux fois plus puissant."),
         ("Où brancher la barre de son ?", "Sur HDMI 3, l'entrée qui porte l'eARC.")]),
'tcl-c8l': dict(
    face=['tcl-c7l', 'lg-qned93-gamme-qned90'],
    oui=["votre salon est lumineux : le Mini LED s'y prête mieux qu'un OLED ;",
         "vous n'avez pas de barre de son : 200 W annoncés, signés Bang & Olufsen ;",
         "vous branchez plusieurs consoles : les quatre entrées sont en HDMI 2.1."],
    non=["vous regardez surtout des films dans le noir : un OLED donne des noirs plus profonds ;",
         "votre meuble est étroit : il faut 37 cm de profondeur en 65 et 75 pouces."],
    bilan="Le C7L est dans la même tranche, avec un son de 60 W et seulement deux entrées au-delà de 60 Hz en VRR. Le QNED93 de LG reste à 120 Hz et ne lit pas le HDR10+.",
    faq=[("TCL C8L ou C7L ?", "Le C8L pour le son et les quatre entrées HDMI 2.1. Le {{tcl-c7l|C7L}} garde l'essentiel : Mini LED, 144 Hz, Dolby Vision et HDR10+."),
         ("TCL C8L ou un OLED ?", "Le C8L pour une pièce claire ou une TV allumée toute la journée. Un OLED comme le {{lg-oled-b6|LG B6}} pour les films en soirée."),
         ("Que veut dire « 288 Hz » sur la fiche ?", "C'est un maximum avec une source HDMI à 288 Hz, donc un PC de jeu. La dalle est à 144 Hz, et les consoles s'arrêtent à 120 Hz.")]),
'lg-oled-b6': dict(
    face=['samsung-s85h', 'lg-oled-evo-c6'],
    oui=["vous voulez des noirs OLED sans viser le haut de gamme ;",
         "vous branchez une PS5 ou une Xbox Series X : les quatre entrées acceptent la 4K à 120 Hz, avec VRR et ALLM ;",
         "vous regardez des films en Dolby Vision."],
    non=["vous n'avez pas de barre de son : la puissance annoncée est de 20 W ;",
         "la pièce est très claire en journée : un Mini LED comme le {{tcl-c8l|TCL C8L}} est mieux adapté."],
    bilan="Le S85H de Samsung est son rival direct : HDR10+ au lieu du Dolby Vision, et Wi-Fi 6E. Le C6 monte à 165 Hz en VRR, avec un son de 40 W, une tranche au-dessus.",
    faq=[("LG B6 ou C6 ?", "Pour des films et une console de salon, le B6 suffit. Le {{lg-oled-evo-c6|C6}} se justifie pour un PC de jeu, un meilleur son ou une TV de 42 pouces."),
         ("LG B6 ou Samsung S85H ?", "Le B6 pour Dolby Vision et webOS. Le {{samsung-s85h|S85H}} pour le HDR10+ et Tizen. Les deux ont quatre entrées en 4K à 120 Hz et un son de 20 W."),
         ("Quel meuble pour un LG B6 ?", "Le pied est peu profond : 22 cm en 55 comme en 65 pouces. La largeur est de 123 cm en 55 pouces et de 145 cm en 65 pouces.")]),
'samsung-s85h': dict(
    face=['lg-oled-b6', 'samsung-s92h'],
    oui=["vous voulez des noirs OLED sans viser le haut de gamme ;",
         "vous branchez une PS5 ou une Xbox Series X : les quatre ports acceptent la 4K à 120 Hz ;",
         "vous gardez vos TV longtemps : Samsung annonce au moins 7 ans de mises à jour du système."],
    non=["vous tenez au Dolby Vision : Samsung ne le propose pas ;",
         "vous n'avez pas de barre de son : la puissance annoncée est de 20 W."],
    bilan="Le B6 de LG lit Dolby Vision mais pas le HDR10+. Le S92H ajoute le filtre Sans reflet, la 4K à 165 Hz et un son de 60 W, une tranche au-dessus.",
    faq=[("Samsung S85H ou S92H ?", "Le {{samsung-s92h|S92H}} si des lampes ou des fenêtres se reflètent dans l'écran, si vous jouez sur PC ou si vous n'avez pas de barre de son. Sinon, le S85H garde l'essentiel de l'OLED."),
         ("Quelle différence avec le S85F de 2025 ?", "Les deux fiches sont proches : 4K à 120 Hz sur quatre ports, 20 W et le même processeur annoncé. Le S85H passe au Wi-Fi 6E et existe aussi en 48 pouces. Voyez la {{samsung-s85f|fiche du S85F}}."),
         ("Quel meuble pour un Samsung S85H ?", "En 55 pouces, comptez 123 cm de large et 24 cm de profondeur avec le pied. En 65 pouces, 145 cm de large et 27 cm de profondeur.")]),
'samsung-s92h': dict(
    face=['samsung-s85h', 'samsung-s95h'],
    oui=["des fenêtres ou des lampes se reflètent dans votre écran : il a un filtre Sans reflet ;",
         "vous jouez sur console ou sur PC : quatre ports jusqu'à la 4K à 165 Hz ;",
         "vous cherchez une taille précise : la gamme va de 42 à 83 pouces."],
    non=["vous tenez au Dolby Vision : Samsung ne le propose pas ;",
         "vous prenez le 42 pouces pour le son : il est à 20 W, contre 60 W sur les autres tailles."],
    bilan="Le S85H est une tranche en dessous, limité à 120 Hz et à 20 W. Le S95H reprend le même processeur annoncé, avec un écran plus fin et un son de 70 W.",
    faq=[("Samsung S92H ou S95H ?", "Le S92H garde l'essentiel du {{samsung-s95h|S95H}} : filtre Sans reflet et 4K à 165 Hz. Le S95H se justifie pour sa finesse au mur et son port USB-C."),
         ("Quelle différence avec le S90F de 2025 ?", "Le {{samsung-s90f|S90F}} s'arrête à 144 Hz, avec un son de 40 W. Le S92H monte à 165 Hz et 60 W, passe au Wi-Fi 6E et existe aussi en 42 pouces."),
         ("Samsung S92H ou LG C6 ?", "Le S92H pour le filtre Sans reflet, le HDR10+ et le son. Le {{lg-oled-evo-c6|LG C6}} pour Dolby Vision et webOS.")]),
'sony-bravia-6': dict(
    face=['lg-oled-evo-c6', 'sony-bravia-7-ii'],
    oui=["vous regardez surtout des films et des séries le soir : la dalle OLED donne des noirs parfaits ;",
         "vous voulez un OLED sous Google TV ;",
         "vous branchez une PS5 : quatre entrées HDMI 2.1, 4K à 120 Hz, VRR et ALLM."],
    non=["vous n'avez pas de barre de son : la puissance annoncée est de 20 W ;",
         "la pièce est très claire en journée : le {{sony-bravia-7-ii|Bravia 7 II}} est mieux adapté."],
    bilan="Le C6 de LG annonce un son de 40 W et existe aussi en 42 pouces. Le Bravia 7 II n'est pas un OLED : son rétroéclairage True RGB vise les pièces claires.",
    faq=[("Sony Bravia 6 ou LG C6 ?", "Les deux sont des OLED à 120 Hz avec Dolby Vision et la 4K à 120 Hz. Le Bravia 6 pour Google TV. Le {{lg-oled-evo-c6|C6}} pour un son plus puissant ou un PC de jeu, avec un VRR jusqu'à 165 Hz."),
         ("Quelle différence avec le Bravia 8 ?", "Le {{sony-bravia-8|Bravia 8}} annonce un son plus puissant, 5 × 10 W en 55 et 65 pouces, mais le VRR n'y est donné que sur HDMI 3 et 4. Le Bravia 6 existe en 48 et 83 pouces."),
         ("Quel meuble pour un Sony Bravia 6 ?", "En 55 pouces, comptez 123 cm de large et 28 cm de profondeur avec le pied. En 65 pouces, 145 cm de large et 31 cm de profondeur.")]),
'samsung-the-frame-pro': dict(
    face=['samsung-the-frame', 'samsung-s92h'],
    oui=["vous voulez une TV qui affiche des tableaux quand elle ne sert pas : c'est le mode Art ;",
         "vous ne voulez pas de câbles sous l'écran : le boîtier One Connect est sans fil ;",
         "la pièce est lumineuse : l'écran est mat, certifié sans reflet."],
    non=["la qualité des noirs passe avant la déco : à budget proche, le {{samsung-s92h|S92H}} est un OLED ;",
         "vous tenez au Dolby Vision : Samsung ne le propose pas."],
    bilan="The Frame garde le mode Art et l'écran mat une tranche en dessous, sans Mini LED ni boîtier sans fil. Le S92H est un OLED avec filtre Sans reflet, sans mode Art.",
    faq=[("The Frame Pro ou The Frame ?", "{{samsung-the-frame|The Frame}} suffit pour la déco et un usage courant. La version Pro ajoute le Mini LED, le boîtier One Connect sans fil et les tailles 75 et 85 pouces."),
         ("The Frame Pro convient-elle à une console ?", "Oui sur la fiche : la 4K à 144 Hz est annoncée sur ses ports HDMI, avec le VRR. The Frame ne l'annonce que sur HDMI 4."),
         ("Quelle épaisseur au mur ?", "L'écran fait 2,5 cm d'épaisseur sans le pied, en 55 comme en 65 pouces.")]),
'tcl-rm7l': dict(
    z=65, face=['tcl-c8l', 'sony-bravia-7-ii'],
    oui=["votre salon est lumineux : le Mini LED s'y prête mieux qu'un OLED ;",
         "vous voulez une grande taille : la gamme va de 65 à 98 pouces ;",
         "vous voulez Dolby Vision et HDR10+ sur la même TV."],
    non=["vous cherchez un 55 pouces : la gamme commence à 65 pouces ;",
         "votre meuble est étroit : il faut 37 cm de profondeur en 65 et 75 pouces."],
    bilan="Le C8L est une tranche en dessous, avec un son annoncé à 200 W. Le Bravia 7 II de Sony utilise aussi un rétroéclairage RGB, reste à 120 Hz et ne lit pas le HDR10+.",
    faq=[("Que change le RGB Mini LED ?", "Le rétroéclairage utilise des diodes rouges, vertes et bleues au lieu d'une lumière d'une seule teinte. L'objectif est d'afficher des couleurs plus étendues : TCL annonce 100 % de l'espace BT.2020."),
         ("TCL RM7L ou C8L ?", "Le RM7L pour les couleurs annoncées. Le {{tcl-c8l|C8L}} pour le son Bang & Olufsen, un budget plus bas ou une TV de 55 pouces."),
         ("Le TCL RM7L convient-il à une console ?", "Il a quatre entrées HDMI 2.1, une dalle à 144 Hz et FreeSync Premium Pro. Notre fiche ne confirme pas la 4K à 120 Hz noir sur blanc : vérifiez ce point avant l'achat si c'est décisif.")]),
'sony-bravia-7-ii': dict(
    z=65, face=['sony-bravia-6', 'sony-bravia-9-ii'],
    oui=["vous regardez du sport ou des films en journée : son rétroéclairage True RGB vise les pièces claires ;",
         "vous voulez Google TV et le processeur XR de Sony ;",
         "vous cherchez une taille précise : la gamme va de 50 à 98 pouces."],
    non=["vous regardez surtout des films dans le noir : un OLED comme le {{sony-bravia-6|Bravia 6}} donne des noirs plus profonds ;",
         "vous avez plus de deux consoles ou PC : le VRR n'est donné que sur HDMI 3 et 4."],
    bilan="Le Bravia 6 est l'OLED de la même tranche, avec un son de 20 W. Le Bravia 9 II est le haut de gamme True RGB : son de 80 W, à partir de 65 pouces.",
    faq=[("Sur quelle prise brancher une PS5 ?", "Sur HDMI 3 ou HDMI 4, les deux entrées qui gèrent le VRR."),
         ("Sony Bravia 7 II ou Bravia 9 II ?", "Le {{sony-bravia-9-ii|Bravia 9 II}} double la puissance du son, à 80 W, et monte à 115 pouces. Le Bravia 7 II partage le processeur XR et les mêmes entrées HDMI, une tranche en dessous."),
         ("Quelle différence avec le Bravia 7 ?", "Le {{sony-bravia-7|Bravia 7}} est un Mini LED classique. Le Bravia 7 II passe au rétroéclairage True RGB et existe aussi en 50, 55 et 98 pouces.")]),
'lg-oled-evo-g6': dict(
    face=['lg-oled-evo-c6', 'samsung-s95h'],
    oui=["vous voulez le haut de gamme OLED de LG pour le cinéma, avec Dolby Vision ;",
         "vous jouez sur console ou sur PC : quatre entrées en 4K à 120 Hz et un VRR jusqu'à 165 Hz ;",
         "vous n'avez pas de barre de son : 60 W en 4.2 canaux."],
    non=["votre budget est limité : le {{lg-oled-evo-c6|C6}} garde la dalle OLED et les mêmes entrées une tranche en dessous ;",
         "vous tenez au HDR10+ : LG ne le propose pas sur ce modèle."],
    bilan="Le C6 a le même processeur annoncé, avec un son de 40 W. Le S95H de Samsung ajoute un filtre Sans reflet et le HDR10+, mais pas le Dolby Vision.",
    faq=[("LG G6 ou C6 ?", "Le {{lg-oled-evo-c6|C6}} couvre déjà les films et les consoles. Le G6 se justifie pour le son et pour un écran plus haut de gamme, surtout au mur."),
         ("LG G6 ou Samsung S95H ?", "Le G6 pour Dolby Vision et webOS. Le {{samsung-s95h|S95H}} si des reflets vous gênent : il a un filtre Sans reflet."),
         ("Quel meuble pour un LG G6 ?", "Comptez 27 cm de profondeur avec le pied, en 55 comme en 65 pouces. La largeur est de 123 cm en 55 pouces et de 145 cm en 65 pouces.")]),
'philips-oled911': dict(
    face=['philips-oled811', 'lg-oled-evo-g6'],
    oui=["vous voulez l'Ambilight le plus complet : il est présent sur les quatre côtés ;",
         "vous n'avez pas de barre de son : 81 W, signés Bowers & Wilkins ;",
         "vous voulez Dolby Vision et HDR10+ sur la même TV."],
    non=["vous cherchez moins de 55 pouces ou plus de 77 pouces ;",
         "votre budget est limité : l'{{philips-oled811|OLED811}} garde les quatre entrées HDMI 2.1 une tranche en dessous."],
    bilan="L'OLED811 a un Ambilight sur trois côtés et un son de 70 W. Le G6 de LG n'a ni Ambilight ni HDR10+, mais il va de 48 à 97 pouces.",
    faq=[("Philips OLED911 ou OLED811 ?", "L'OLED911 pour l'Ambilight sur quatre côtés et le son Bowers & Wilkins. L'{{philips-oled811|OLED811}} pour un budget plus bas ou une taille de 42 ou 48 pouces."),
         ("Quelle différence avec l'OLED910 de 2025 ?", "L'{{philips-oled910|OLED910}} tourne sous Google TV et n'a que deux entrées HDMI 2.1, jusqu'à 144 Hz. L'OLED911 passe sous Titan OS, avec quatre entrées HDMI 2.1 et un maximum de 165 Hz."),
         ("Où brancher la barre de son ?", "Sur HDMI 3, l'entrée qui porte l'eARC.")]),
'sony-bravia-9-ii': dict(
    z=65, face=['sony-bravia-7-ii', 'lg-oled-evo-g6'],
    oui=["votre salon est lumineux et vous voulez le haut de gamme de Sony ;",
         "vous n'avez pas de barre de son : 80 W annoncés de 65 à 85 pouces ;",
         "vous voulez une très grande taille : la gamme monte à 115 pouces."],
    non=["vous cherchez un 55 pouces : la gamme commence à 65 pouces ;",
         "vous regardez surtout des films dans le noir : un OLED donne des noirs plus profonds."],
    bilan="Le Bravia 7 II partage le rétroéclairage True RGB et le processeur XR, avec un son de 40 W. Le G6 de LG est un OLED : plutôt pour le cinéma en soirée.",
    faq=[("Sur quelle prise brancher une PS5 ?", "Sur HDMI 3 ou HDMI 4, les deux entrées qui gèrent le VRR."),
         ("Quelle différence avec le Bravia 9 ?", "Le {{sony-bravia-9|Bravia 9}} est un Mini LED classique, de 65 à 85 pouces. Le Bravia 9 II passe au rétroéclairage True RGB et ajoute une taille de 115 pouces."),
         ("Quel meuble pour un Sony Bravia 9 II ?", "Il est profond : 35 cm en 65 pouces et 39 cm en 75 pouces avec le pied. Il pèse aussi 31 kg en 65 pouces.")]),
}

CSS = ('<style>.cq p{margin:0 0 6px}.cq .cq-t{font-weight:800;margin:12px 0 4px}.cq .cq-l{position:relative;padding-left:22px;margin:0 0 7px}'
       '.cq .cq-l::before{content:"✓";position:absolute;left:0;color:#15803D;font-weight:800}.cq .cq-n::before{content:"–";color:#C2410C}'
       '.cc h3{font:800 16.5px/1.3 Manrope,-apple-system,sans-serif;margin:16px 0 4px}.cc p{margin:0 0 8px}.cc-t{table-layout:fixed;margin-bottom:12px}'
       '.cc-t th,.cc-t td{font-size:14.5px;line-height:1.35;padding:9px 5px;width:auto;overflow-wrap:anywhere}.cc-t tr>:first-child{width:24%}.cc-t tbody td:nth-child(2){font-weight:700}'
       '@media(max-width:480px){.cc-t th,.cc-t td{font-size:13px;padding:8px 3px}.cc-t tr>:first-child{width:26%;font-size:12.5px;letter-spacing:0}}</style>')
nom = lambda s: cat[s]['marque'] + ' ' + cat[s]['nom'].replace(cat[s]['marque'] + ' ', '', 1)


def lien(x):
    # espaces insécables : pas de « ; » ni d'unité seuls en début de ligne
    x = re.sub(r' (?=[;:?!»])|(?<=«) |(?<=\d) (?=(?:W|Hz|cm|kg|nits|%)\b|%)', '\u00a0', x)
    return re.sub(r'\{\{([a-z0-9-]+)\|([^}]+)\}\}', r'<a href="/fiches/\1/">\2</a>', x.replace(' & ', ' &amp; '))


def valeurs(s, z):
    l, f = lignes(s, z), cat[s]['fonctionnalites']
    brut = cat[s]['caracteristiques_brutes']
    natif = f['hz_natif']['v'] or HZ[s]
    hdr = [n for n, k in (('Dolby Vision', 'dolby_vision'), ('HDR10+', 'hdr10_plus')) if f[k]['v']]
    t = cat[s]['info_hors_note']['tailles']['v']
    son = (l.get('Son') or brut.get('Son') or 'Non précisé')
    son = ('Onkyo 2.0' if z == 55 else 'Onkyo 2.1') if s == 'tcl-p8l' else re.split(r' · | \(', html.unescape(son))[0].replace(' RMS', '')
    son = {'2 × 10 W': '20 W', '2 × 10 W, 2.0': '20 W', 'Système Hi-Fi Onkyo': 'Onkyo'}.get(son, son)
    return {
        'Écran': par_slug[s]['techno'],
        'Fréquence': '%d Hz' % natif,
        '4K 120 Hz': K120.get(s) or ('Oui' if par_slug[s]['jeu'] else 'Non'),
        'HDR': ' et '.join(hdr) or 'HDR10',
        'Son': son,
        'Tailles': '%d à %d″' % (min(t), max(t)),
        'Système': html.unescape(brut.get('Plateforme') or {'LG': 'webOS'}[cat[s]['marque']]).split(' · ')[0],
        'Budget': TRANCHES[par_slug[s]['tranche']],
    }


def blocs(s, d):
    n, z = nom(s), d.get('z', 55)
    qui = (A1 + CSS + '<section class="card cq" id="pour-qui"><h2>%s : pour qui ?</h2><p class="cq-t">À choisir si</p>%s<p class="cq-t">Regardez ailleurs si</p>%s'
           '<p class="note">Avis fondé sur la fiche technique du fabricant, pas sur un essai de notre part.</p></section>' % (
               n, ''.join('<p class="cq-l">%s</p>' % x for x in d['oui']), ''.join('<p class="cq-l cq-n">%s</p>' % x for x in d['non'])) + A2)
    cols = [s] + d['face']
    v = [valeurs(c, z) for c in cols]
    court = lambda c: cat[c]['nom'].replace(cat[c]['marque'] + ' ', '', 1) if cat[c]['marque'] == cat[s]['marque'] else nom(c)
    tete = '<th scope="col"></th><th scope="col">%s</th>' % court(s) + ''.join('<th scope="col"><a href="/%s">%s</a></th>' % (fiche(c, z), court(c)) for c in d['face'])
    # class sur le th : build_catalogue.py ne lit que les <th scope="row"> nus du tableau technique
    corps = ''.join('<tr><th scope="row" class="cc-r">%s</th>%s</tr>' % (k, ''.join('<td>%s</td>' % x[k] for x in v)) for k in v[0])
    comp = (B1 + '<section class="card cc" id="comparatif"><h2>%s face à ses voisins</h2><table class="cc-t"><thead><tr>%s</tr></thead><tbody>%s</tbody></table><p>%s</p>'
            '<p class="note">Son et caractéristiques en %d pouces. Budget indicatif de la gamme. Autres modèles : <a href="/comparateur/">comparateur</a> et guide <a href="/meilleures-tv/%d-pouces/">Meilleure TV %d pouces</a>.</p></section>'
            '<section class="card cc" id="questions"><h2>Questions fréquentes</h2>%s</section>' % (
                n, tete, corps, d['bilan'], z, z, z, ''.join('<h3>%s</h3><p>%s</p>' % (q.replace(' ?', '\u00a0?').replace(' :', '\u00a0:'), a) for q, a in d['faq'])) + B2)
    return lien(qui), lien(comp)


if __name__ == '__main__':
    for s, d in D.items():
        p = os.path.join(R, 'fiches', s, 'index.html')
        t = avant = open(p, encoding='utf-8').read()
        for a, b in ((A1, A2), (B1, B2)):
            t = re.sub(re.escape(a) + '.*?' + re.escape(b), '', t, flags=re.S)
        qui, comp = blocs(s, d)
        for u in re.findall(r'href="(/[^"#]*)', qui + comp):
            assert os.path.exists(R + u + 'index.html'), (s, u)
        i = t.index('<h2>Caractéristiques principales')
        i = t.rindex('<section', 0, i)
        t = t[:i] + qui + t[i:]
        j = t.index('<section class="card" id="maillage"')
        t = t[:j] + comp + t[j:]
        if t != avant:
            open(p, 'w', encoding='utf-8').write(t)
        print(s, 'modifiée' if t != avant else 'inchangée')
