#!/usr/bin/env python3
"""Longueur des titres (65 caractères max.) et des descriptions (160 max.) pour l'affichage dans Google.
Titres : on retire d'abord « | Mon Bon Écran » ; sur les pages par taille, « fiche technique, dimensions et VESA/poids »
devient « fiche technique et dimensions », puis « fiche technique ».
Descriptions : formules raccourcies sans perte d'information utile (réglages génériques), poids retiré en dernier
recours sur les pages par taille. Met à jour og:, twitter: et le JSON-LD identiques. Anciennes URL non modifiées. Idempotent."""
import os, re, glob, sys, html, json
R = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
S = ' | Mon Bon Écran'
TMAX, DMAX = 65, 160
def short_title(t):
    if len(t) > TMAX and t.endswith(S): t = t[:-len(S)]
    for a, b in ((' : fiche technique, dimensions et VESA', ' : fiche technique et dimensions'),
                 (' : fiche technique, dimensions et poids', ' : fiche technique et dimensions'),
                 (' : fiche technique et dimensions', ' : fiche technique')):
        if len(t) > TMAX and t.endswith(a): t = t[:-len(a)] + b
    return t
def short_desc(d):
    for a, b in ((' : chemin des menus et valeurs de départ', ' : menus et valeurs de départ'),
                 ('Valeurs génériques de la marque, non calibrées.', 'Valeurs génériques, non calibrées.')):
        if len(d) > DMAX: d = d.replace(a, b)
    if len(d) > DMAX and d.startswith('Fiche technique du '): d = re.sub(r', poids [0-9 ]+(?:,[0-9]+)? kg(?: (?:avec|sans) pied)?', '', d, count=1)
    if len(d) > DMAX and d.startswith('Fiche technique du '):
        a, _, b = d.partition('. Dimensions'); d = re.sub(r' \([^)]*\)(?=,)', '', a, count=1) + _ + b
    return d
n = 0; rest = []
for f in sorted(glob.glob(R + '/**/*.html', recursive=True)):
    rel = os.path.relpath(f, R)
    if rel.startswith('tools') or re.match(r'fiches/[a-z]+/[^/]+/index\.html$', rel) and not re.match(r'fiches/[^/]+/\d+/', rel): continue
    s = o = open(f, encoding='utf-8').read()
    mt = re.search(r'<title>([^<]*)</title>', s); md = re.search(r'<meta name="description" content="([^"]*)"', s)
    if mt:
        t0 = html.unescape(mt.group(1)); t1 = short_title(t0)
        if t1 != t0:
            e0, e1 = mt.group(1), html.escape(t1, quote=True)
            s = s.replace('<title>%s</title>' % e0, '<title>%s</title>' % e1, 1)
            for k in ('og:title', 'twitter:title'):
                s = re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*' % k, lambda m: m.group(1) + e1, s, count=1)
            s = s.replace('"headline":%s' % json.dumps(t0, ensure_ascii=False), '"headline":%s' % json.dumps(t1, ensure_ascii=False))
        if len(t1) > TMAX: rest.append(('titre', rel, len(t1)))
    if md:
        d0 = html.unescape(md.group(1)); d1 = short_desc(d0)
        if d1 != d0:
            e1 = html.escape(d1, quote=True)
            for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
                s = re.sub(r'(<meta %s content=")[^"]*' % k, lambda m: m.group(1) + e1, s, count=1)
            s = s.replace('"description":%s' % json.dumps(d0, ensure_ascii=False), '"description":%s' % json.dumps(d1, ensure_ascii=False))
        if len(d1) > DMAX: rest.append(('description', rel, len(d1)))
    if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
print('pages modifiées :', n)
for r in rest: print('encore trop long :', *r)
