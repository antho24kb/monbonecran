#!/usr/bin/env python3
"""Bouton « Voir les réglages » des fiches techniques (fiche principale et pages par taille).
- Lien vers une page /reglages/ inexistante : redirigé vers la page réelle du modèle (nom long, ex. tcl-a400-pro-nxtvision),
  sinon vers la page de la marque (/reglages/<marque>/) avec le libellé « Voir les réglages <Marque> ».
- Fiche sans aucun bouton de réglages alors que /reglages/<slug>/ existe : bouton ajouté en tête du bloc de liens.
Les anciennes URL /fiches/<marque>/<modèle>/ ne sont jamais modifiées. Idempotent.
Usage : python3 tools/fiches/fix_liens_reglages.py [racine du dépôt]"""
import os, re, glob, sys
R = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
REG = set(d for d in os.listdir(R + '/reglages') if os.path.exists(R + '/reglages/' + d + '/index.html'))
BR = {'samsung': 'Samsung', 'lg': 'LG', 'tcl': 'TCL'}
LK = '<a class="lk" href="/reglages/%s/"><span>%s</span><i>›</i></a>'
fixed = added = 0
for f in sorted(glob.glob(R + '/fiches/*/index.html') + glob.glob(R + '/fiches/*/*/index.html')):
    rel = os.path.relpath(f, R).split(os.sep)
    if len(rel) == 4 and not rel[2].isdigit(): continue  # ancienne URL
    slug = rel[1]
    s = o = open(f, encoding='utf-8').read()
    def repl(m):
        global fixed
        t = m.group(1)
        if t in REG: return m.group(0)
        cand = sorted(d for d in REG if d.startswith(t + '-'))
        fixed += 1
        if len(cand) == 1: return LK % (cand[0], m.group(2))
        b = t.split('-')[0]
        if b in REG: return LK % (b, 'Voir les réglages ' + BR.get(b, b.title()))
        return ''
    s = re.sub(r'<a class="lk" href="/reglages/([^"/]+)/"><span>([^<]*)</span><i>›</i></a>', repl, s)
    if slug in REG and '<a class="lk" href="/reglages/' not in s and '<div class="links">' in s:
        s = s.replace('<div class="links">', '<div class="links">' + LK % (slug, 'Voir les réglages du modèle'), 1); added += 1
    if s != o: open(f, 'w', encoding='utf-8').write(s)
print('liens corrigés :', fixed, '| boutons ajoutés :', added)
