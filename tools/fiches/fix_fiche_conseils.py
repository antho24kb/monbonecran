#!/usr/bin/env python3
"""Conseils d'achat sur les fiches principales des TV du guide 55 pouces (23/12/2026).

Ajoute deux blocs à /fiches/<slug>/ :
  - « <Modèle> : pour qui ? » (à choisir si / regardez ailleurs si), avant les caractéristiques ;
  - « <Modèle> face à… » (tableau) et « Questions fréquentes », avant « Pour aller plus loin ».
Les valeurs du tableau sont lues dans les pages 55 pouces et data/catalogue.json. Les textes reprennent
les fiches du site : aucun essai personnel, aucune note, aucun prix en dur. Le tableau de caractéristiques
ne change pas. Idempotent. À lancer après fix_maillage.js et fix_fiche_accueil.js."""
import html, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_guides_taille import R, TRANCHES, cat, fiche, lignes, lire, par_slug

A1, A2 = '<!-- conseils:qui -->', '<!-- conseils:qui-fin -->'
B1, B2 = '<!-- conseils:comparer -->', '<!-- conseils:comparer-fin -->'
# 4K à 120 Hz : ce que la fiche du fabricant ne dit pas, confirmé par le test publié utilisé dans /reglages/
HZ = {'samsung-qn80h': 100}  # donné par la page 65 pouces, absent de la fiche principale
K120 = {'philips-oled761': 'Oui, selon un test publié', 'tcl-c8l': 'Oui'}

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
}

CSS = ('<style>.cq p{margin:0 0 6px}.cq .cq-t{font-weight:800;margin:12px 0 4px}.cq .cq-l{position:relative;padding-left:22px;margin:0 0 7px}'
       '.cq .cq-l::before{content:"✓";position:absolute;left:0;color:#15803D;font-weight:800}.cq .cq-n::before{content:"–";color:#C2410C}'
       '.cc h3{font:800 16.5px/1.3 Manrope,-apple-system,sans-serif;margin:16px 0 4px}.cc p{margin:0 0 8px}.cc-t{table-layout:fixed;margin-bottom:12px}'
       '.cc-t th,.cc-t td{font-size:14.5px;line-height:1.35;padding:9px 5px;width:auto;overflow-wrap:anywhere}.cc-t tr>:first-child{width:24%}.cc-t tbody td:nth-child(2){font-weight:700}'
       '@media(max-width:480px){.cc-t th,.cc-t td{font-size:13px;padding:8px 3px}.cc-t tr>:first-child{width:26%;font-size:12.5px;letter-spacing:0}}</style>')
nom = lambda s: cat[s]['marque'] + ' ' + cat[s]['nom'].replace(cat[s]['marque'] + ' ', '', 1)


def valeurs(s):
    l, f = lignes(s, 55), cat[s]['fonctionnalites']
    brut = cat[s]['caracteristiques_brutes']
    natif = f['hz_natif']['v'] or HZ[s]
    hdr = [n for n, k in (('Dolby Vision', 'dolby_vision'), ('HDR10+', 'hdr10_plus')) if f[k]['v']]
    t = cat[s]['info_hors_note']['tailles']['v']
    son = (l.get('Son') or brut.get('Son') or 'Non précisé')
    son = 'Onkyo 2.0' if s == 'tcl-p8l' else re.split(r' · | \(', html.unescape(son))[0].replace(' RMS', '')
    return {
        'Écran': par_slug[s]['techno'],
        'Fréquence': '%d Hz' % natif,
        '4K 120 Hz': K120.get(s) or ('Oui' if par_slug[s]['jeu'] else 'Non'),
        'HDR': ' et '.join(hdr) or 'HDR10',
        'Son': son,
        'Tailles': '%d à %d″' % (min(t), max(t)),
        'Système': html.unescape(brut['Plateforme']).split(' · ')[0],
        'Budget': TRANCHES[par_slug[s]['tranche']],
    }


def blocs(s, d):
    n = nom(s)
    qui = (A1 + CSS + '<section class="card cq" id="pour-qui"><h2>%s : pour qui ?</h2><p class="cq-t">À choisir si</p>%s<p class="cq-t">Regardez ailleurs si</p>%s'
           '<p class="note">Avis fondé sur la fiche technique du fabricant, pas sur un essai de notre part.</p></section>' % (
               n, ''.join('<p class="cq-l">%s</p>' % x for x in d['oui']), ''.join('<p class="cq-l cq-n">%s</p>' % x for x in d['non'])) + A2)
    cols = [s] + d['face']
    v = [valeurs(c) for c in cols]
    court = lambda c: cat[c]['nom'].replace(cat[c]['marque'] + ' ', '', 1) if cat[c]['marque'] == cat[s]['marque'] else nom(c)
    tete = '<th scope="col"></th><th scope="col">%s</th>' % court(s) + ''.join('<th scope="col"><a href="/%s">%s</a></th>' % (fiche(c, 55), court(c)) for c in d['face'])
    # class sur le th : build_catalogue.py ne lit que les <th scope="row"> nus du tableau technique
    corps = ''.join('<tr><th scope="row" class="cc-r">%s</th>%s</tr>' % (k, ''.join('<td>%s</td>' % x[k] for x in v)) for k in v[0])
    comp = (B1 + '<section class="card cc" id="comparatif"><h2>%s face à ses voisins</h2><table class="cc-t"><thead><tr>%s</tr></thead><tbody>%s</tbody></table><p>%s</p>'
            '<p class="note">Son et caractéristiques en 55 pouces. Budget indicatif de la gamme. Autres modèles : <a href="/comparateur/">comparateur</a> et guide <a href="/meilleures-tv/55-pouces/">Meilleure TV 55 pouces</a>.</p></section>'
            '<section class="card cc" id="questions"><h2>Questions fréquentes</h2>%s</section>' % (
                n, tete, corps, d['bilan'], ''.join('<h3>%s</h3><p>%s</p>' % (q.replace(' ?', '\u00a0?').replace(' :', '\u00a0:'), a) for q, a in d['faq'])) + B2)
    return qui, comp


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
