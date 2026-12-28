#!/usr/bin/env python3
"""Pages marque /reglages/samsung/, /lg/ et /tcl/ : la réponse en premier (23/12/2026).

Remplace la section « Quel mode d'image choisir » par « Le meilleur réglage image » (tableau cinéma, sport, jeu),
placée en tête, puis ajoute « Les réglages les plus demandés » et les questions fréquentes.
Toutes les valeurs viennent des pages de réglages du site et de l'outil « Régler sa télé » : rien d'inventé.
Titre, description, introduction et date suivent. Le tableau par modèle n'est pas touché. Idempotent.
"""
import os, re, sys, html

R = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
JOUR, JOUR_FR = '2026-12-23', '23 décembre 2026'

D = {
 'samsung': dict(B='Samsung',
  title='Meilleur réglage image TV Samsung : OLED, QLED, Crystal UHD',
  desc="Le meilleur réglage image pour une TV Samsung : mode, couleurs, contraste, netteté et fluidité pour les films, le sport et le jeu, puis les valeurs par modèle.",
  lead="Mode d'image, couleurs, contraste, netteté : les réglages à appliquer d'abord sur une TV Samsung, puis les valeurs de chaque modèle, de 2023 à 2026.",
  rows=[("Mode d'image", 'Filmmaker Mode', 'Sport ou Standard', 'Jeu'),
        ('Nuance des couleurs', 'Chaud 2', 'Chaud 1', 'Par défaut'),
        ('Contraste', '45', '45 à 48', 'Par défaut'),
        ('Netteté', '0', '0 à 5', 'Par défaut'),
        ('Fluidité', 'Désactivée', 'Flou 10, saccades 3 à 4', 'Désactivée')],
  top=[('samsung-s95h', 'S95H', "Luminosité 13, ou 45 pour une image deux fois plus lumineuse. Valeurs relevées sur le S99H, un modèle proche."),
       ('samsung-s92h', 'S92H', "Choix de modes tirés d'un test publié, sans valeur chiffrée."),
       ('samsung-s85h', 'S85H', "Luminosité 100 avec luminosité maximale désactivée, ou 64 avec luminosité maximale sur Élevé."),
       ('samsung-qn80h', 'QN80H', "Luminosité 11 avec atténuation locale Standard, ou 23 avec atténuation locale Élevé."),
       ('samsung-q7f', 'Q7F', "Luminosité 30, contraste 45, gamma 2.2.")],
  faq=[("Quel réglage image pour une TV Samsung QLED ?",
        "Partez de Filmmaker Mode ou Cinéma, avec la nuance des couleurs sur Chaud 2, le contraste sur 45 et le gamma sur 2.2. Pour la luminosité, nos repères sont de 30 sur le <a href=\"/reglages/samsung-q7f/\">Q7F</a> et de 11 à 23 sur le <a href=\"/reglages/samsung-qn80h/\">QN80H</a>. Augmentez-la si la pièce est claire."),
       ("Quel réglage choisir pour un film en HDR ?",
        "Gardez Filmmaker Mode, le contraste sur 50 et la nuance des couleurs sur Chaud 2. Le mappage des tons HDR sur Statique respecte mieux l'image d'origine. Sur Activé, l'image est plus lumineuse."),
       ("L'image est trop sombre, que faire ?",
        "Montez d'abord la luminosité, sans toucher au contraste. Sur un OLED récent comme le <a href=\"/reglages/samsung-s85h/\">S85H</a>, passez aussi la luminosité maximale sur Élevé.")]),
 'lg': dict(B='LG',
  title='Meilleur réglage image TV LG : OLED et QNED, par modèle',
  desc="Le meilleur réglage image pour une TV LG OLED ou QNED : mode, température de couleur, contraste, netteté et TruMotion pour les films, le sport et le jeu.",
  lead="Mode d'image, température de couleur, contraste, TruMotion : les réglages à appliquer d'abord sur une TV LG, puis les valeurs de chaque modèle, de 2023 à 2026.",
  rows=[("Mode d'image", 'Filmmaker Mode', 'Sport ou Standard', 'Optimiseur de jeu'),
        ('Température', 'Chaud 40', 'Chaud 20', 'Par défaut'),
        ('Contraste', '80 à 95 selon le modèle', 'Par défaut', 'Par défaut'),
        ('Netteté', '0', '10', 'Par défaut'),
        ('TruMotion', 'Désactivé', 'Saccades 2 à 3, flou 8 à 10', 'Désactivé')],
  top=[('lg-oled-evo-c6', 'OLED evo C6', "Luminosité des pixels OLED 12, ou 43 pour une image deux fois plus lumineuse. Contraste 95."),
       ('lg-oled-evo-g6', 'OLED evo G6', "Luminosité des pixels OLED 3, ou 17 pour une image deux fois plus lumineuse. Contraste 95."),
       ('lg-oled-b6', 'OLED B6', "Luminosité des pixels OLED 29, ou 77 pour une image deux fois plus lumineuse. Contraste 95."),
       ('lg-oled-evo-g5', 'OLED evo G5', "Luminosité des pixels OLED 17, contraste 85, mode Expert (pièce sombre)."),
       ('lg-oled-evo-c5', 'OLED evo C5', "Luminosité des pixels OLED 25, contraste 85, mode Expert (pièce sombre).")],
  faq=[("Quel est le meilleur mode HDR sur un téléviseur LG ?",
        "Filmmaker Mode, avec le contraste et la luminosité des pixels OLED sur 100, et la luminosité maximale sur Élevé. Laissez le mappage des tons dynamique désactivé pour une image fidèle. Activez-le si vous voulez une image plus lumineuse."),
       ("Quel réglage pour une TV LG OLED dans une pièce claire ?",
        "Gardez Filmmaker Mode et montez la luminosité des pixels OLED. Sur le <a href=\"/reglages/lg-oled-b6/\">B6</a>, notre repère pour une pièce lumineuse est de 100, avec la luminosité maximale sur Élevé."),
       ("Les films saccadent sur ma TV LG, que régler ?",
        "Dans TruMotion, essayez Cinematic Movement, ou placez De-Judder sur 3. Un niveau plus haut donne vite un effet « feuilleton ».")]),
 'tcl': dict(B='TCL',
  title='Meilleur réglage image TV TCL : Mini LED, QLED, par modèle',
  desc="Le meilleur réglage image pour une TV TCL, du 43 au 98 pouces : mode, couleurs, contraste, netteté et fluidité pour les films, le sport et le jeu, par modèle.",
  lead="Mode d'image, couleurs, contraste, netteté : les réglages à appliquer d'abord sur une TV TCL, puis les valeurs de chaque modèle, de 2023 à 2026.",
  rows=[("Mode d'image", 'Filmmaker Mode ou Film', 'Sport ou Standard', 'Jeu'),
        ('Température', 'Chaud', 'Chaud 1', 'Chaud'),
        ('Contraste', '80 à 100 selon le modèle', '90', '90'),
        ('Netteté', '0 à 10', '0 à 10', '0'),
        ('Fluidité', 'Désactivée', 'Flou 10, saccades 3 à 5', 'Désactivée')],
  top=[('tcl-c89l', 'C89L', "Luminosité 0, ou 9 pour une image deux fois plus lumineuse. Valeurs relevées sur le C8L, un modèle proche."),
       ('tcl-c8l', 'C8L', "Luminosité 0, ou 9 pour une image deux fois plus lumineuse. Contraste 100, Chaud 5."),
       ('tcl-c7l', 'C7L', "Luminosité 10, ou 31 pour une image deux fois plus lumineuse. Contraste 100, Chaud 5."),
       ('tcl-c79l', 'C79L', "Luminosité 10, ou 31. Valeurs relevées sur le C7L, un modèle proche."),
       ('tcl-c8k', 'C8K', "Luminosité 80, contraste 80, local dimming Fort. Valeurs indicatives.")],
  faq=[("Quels sont les meilleurs réglages pour une TV TCL de 85 pouces ?",
        "Partez de Filmmaker Mode, température Chaud, netteté entre 0 et 10. Réglez la luminosité à l'œil : sur certains modèles, comme le C8L, la version 55 pouces diffère et les valeurs relevées sur 65 pouces ne se transposent pas automatiquement. Ouvrez ensuite la page de votre modèle, par exemple le <a href=\"/reglages/tcl-c8l/\">C8L</a> ou le <a href=\"/reglages/tcl-c7l/\">C7L</a>."),
       ("À quoi sert le mode Sport sur un téléviseur TCL ?",
        "C'est un préréglage pensé pour les matchs en direct. S'il rend la pelouse trop vive, passez en mode Standard avec la température sur Chaud 1, la réduction du flou sur 10 et la réduction de la saccade entre 3 et 5."),
       ("Quel réglage pour une TV TCL Mini LED ?",
        "Sur les <a href=\"/reglages/tcl-c7l/\">C7L</a>, <a href=\"/reglages/tcl-c8l/\">C8L</a> et <a href=\"/reglages/tcl-x11l/\">X11L</a>, nos repères sont les mêmes : Filmmaker Mode, contraste 100, contraste local sur Élevé et température Chaud 5. Seule la luminosité change d'un modèle à l'autre.")]),
}


def essentiel(d):
    B = d['B']
    t = ''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in d['rows'])
    return ('<section class="card" id="essentiel"><h2>Le meilleur réglage image pour une TV %s</h2>\n'
            '<div class="tw"><table class="ess"><thead><tr><th>Réglage</th><th>Films</th><th>Sport</th><th>Jeu vidéo</th></tr></thead><tbody>%s</tbody></table></div>\n'
            '<p>Commencez par le mode d\'image : il fixe d\'un coup les couleurs, le contraste et les traitements. Évitez Dynamique et Vif pour un film. Coupez la réduction de bruit si la source est de bonne qualité.</p>\n'
            '<p class="note">Repères communs aux modèles que nous détaillons, à ajuster selon votre pièce. La luminosité change d\'un modèle à l\'autre : voyez <a href="#demandes">les plus demandés</a>.</p></section>\n') % (B, t)


def demandes(d):
    li = ''.join('<li><a href="/reglages/%s/">%s %s</a><span>%s</span></li>' % (s, d['B'], n, x) for s, n, x in d['top'])
    return ('<section class="card" id="demandes"><h2>Réglages %s les plus demandés</h2>\n<p>Repères pour les films en qualité normale (SDR), dans une pièce sombre.</p>\n<ul class="dem">%s</ul></section>\n') % (d['B'], li)


def questions(d):
    q = ''.join('<h3>%s</h3><p>%s</p>' % x for x in d['faq'])
    return '<section class="card" id="questions"><h2>Questions fréquentes sur les TV %s</h2>%s</section>\n' % (d['B'], q)


CSS = ('<style id="ess-css">.ess td,.ess th{font-size:14px;line-height:1.35;padding:9px 5px}@media (max-width:480px){.ess td,.ess th{font-size:13px;padding:9px 3px}}.ess{margin-bottom:12px}.ess tbody th{color:var(--fg)}.ess td:nth-child(2){font-weight:700}'
       '.dem{list-style:none;margin:0;padding:0}.dem li{padding:6px 0 10px;border-bottom:1px solid rgba(90,50,160,.12)}.dem li:last-child{border:0}.dem a{font-weight:700}.dem span{display:block;font-size:15px}'
       '#questions h3{font:800 17px/1.3 Manrope,sans-serif;margin:16px 0 4px}</style>\n')


def main():
    for b, d in D.items():
        assert len(d['title']) <= 65 and len(d['desc']) <= 160, (b, len(d['title']), len(d['desc']))
        p = os.path.join(R, 'reglages', b, 'index.html')
        s = s0 = open(p, encoding='utf-8').read()
        for x in d['top']: assert os.path.isfile(os.path.join(R, 'reglages', x[0], 'index.html')), x
        s = re.sub(r'<style id="ess-css">.*?</style>\n', '', s, flags=re.S)
        s = re.sub(r'<section class="card" id="(essentiel|demandes|questions)">.*?</section>\n', '', s, flags=re.S)
        s = re.sub(r'<section class="card"><h2>Quel mode d\'image choisir sur une TV [^<]*</h2>.*?</section>\n', '', s, count=1, flags=re.S)
        ou, mod = '<section class="card"><h2>Où se trouvent', '<section class="card"><h2>Réglages %s par modèle' % d['B']
        fin = '<section class="card" data-seo="fiches">'
        for a in (ou, mod, fin): assert s.count(a) == 1, (b, a, s.count(a))
        s = s.replace(ou, essentiel(d) + ou).replace(mod, demandes(d) + mod).replace(fin, questions(d) + fin)
        s = s.replace('</head>', CSS + '</head>', 1)
        s = s.replace('<p>Cette page donne les valeurs documentées pour ce modèle, menu par menu.', '<p>Chaque page donne les valeurs documentées pour ce modèle, menu par menu.')
        t, de = html.escape(d['title']), html.escape(d['desc'])
        s = re.sub(r'<title>[^<]*', lambda m: '<title>' + t, s, count=1)
        s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m[1] + t, s, count=1)
        for k in ('name="description"', 'property="og:description"'):
            s = re.sub(r'(<meta %s content=")[^"]*' % k, lambda m: m[1] + de, s, count=1)
        s = re.sub(r'<h1>[^<]*', '<h1>Réglage TV %s : le meilleur réglage image' % d['B'], s, count=1)
        s = re.sub(r'<p class="lead">[^<]*', lambda m: '<p class="lead">' + d['lead'], s, count=1)
        s = re.sub(r'<time datetime="[^"]*">[^<]*', '<time datetime="%s">%s' % (JOUR, JOUR_FR), s, count=1)
        if s != s0: open(p, 'w', encoding='utf-8').write(s)
        print(b, 'modifiée' if s != s0 else 'inchangée')


main()
