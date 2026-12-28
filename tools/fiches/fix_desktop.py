#!/usr/bin/env python3
"""Habillage ordinateur : ajoute /mbe-desktop.css et la barre du haut aux pages. Idempotent, à relancer après tout générateur."""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
CSS = '<link rel="stylesheet" href="/mbe-desktop.css">'
NAV = ('<nav class="mbe-top" aria-label="Menu principal"><div><a class="mbe-logo" href="/">Mon Bon <b>Écran</b></a>'
       '<a href="/choisir-sa-tele/">Choisir sa TV</a><a href="/classements-par-budget/">Classements</a><a href="/comparateur/">Comparateur</a>'
       '<a href="/regler-sa-tele/">Réglages</a><a href="/fiches/">Fiches techniques</a><a href="/guide-des-technologies/">Technologies</a></div></nav>')
n = 0
for f in glob.glob('**/*.html', recursive=True):
    if f.startswith('tools') or f.startswith('google') or f == 'stats.html':
        continue
    s = open(f, encoding='utf-8').read()
    if CSS in s or '</head>' not in s:
        continue
    s = s.replace('</head>', CSS + '</head>', 1)
    head, body = s.split('</head>', 1)
    cls = 'mbe-fiche' if f.startswith('fiches') else 'mbe-reglages' if f.startswith('reglages') else ''
    def tag(m):
        a = m.group(1)
        if cls:
            a = re.sub(r'class="', 'class="%s ' % cls, a) if 'class="' in a else a + ' class="%s"' % cls
        return '<body%s>%s' % (a, NAV)
    body = re.sub(r'<body([^>]*)>', tag, body, count=1)
    open(f, 'w', encoding='utf-8').write(head + '</head>' + body)
    n += 1
print(n, 'pages habillées')
