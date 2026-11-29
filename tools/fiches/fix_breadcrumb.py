#!/usr/bin/env python3
"""Fil d'Ariane des fiches techniques : la marque renvoie vers sa page dédiée quand elle existe
(/reglages/<marque>/), sinon elle reste du texte simple ; sur une page par taille, le modèle renvoie vers la fiche principale.
Idempotent. Usage : python3 tools/fiches/fix_breadcrumb.py [racine du dépôt]"""
import os, re, glob, sys
R = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
R = os.path.abspath(R)
changed = 0
for f in sorted(glob.glob(R + '/fiches/*/index.html') + glob.glob(R + '/fiches/*/*/index.html')):
    rel = os.path.relpath(f, R).split(os.sep)
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<nav>(<a href="/">Accueil</a> › )(.*?)</nav>', s)
    if not m: continue
    mid = m.group(2)
    mm = re.match(r'(?:<a href="[^"]*">([^<]+)</a>|([^<›]+?)) › (?:<a href="[^"]*">([^<]+)</a>|([^<]+))$', mid)
    if not mm: continue
    brand = (mm.group(1) or mm.group(2)).strip(); model = (mm.group(3) or mm.group(4)).strip()
    page = '/reglages/' + brand.lower() + '/'
    b = '<a href="%s">%s</a>' % (page, brand) if os.path.exists(R + page + 'index.html') else brand
    size = len(rel) == 4 and rel[2].isdigit()  # fiches/<slug>/<taille>/index.html
    legacy = len(rel) == 4 and not size  # anciennes URL /fiches/<marque>/<modèle>/ : jamais modifiées
    if legacy: continue
    mo = '<a href="/fiches/%s/">%s</a>' % (rel[1], model) if size else model
    new = '<nav>%s%s › %s</nav>' % (m.group(1), b, mo)
    if new != m.group(0):
        open(f, 'w', encoding='utf-8').write(s.replace(m.group(0), new, 1)); changed += 1
print('pages modifiées :', changed)
