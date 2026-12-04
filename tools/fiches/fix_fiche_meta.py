#!/usr/bin/env python3
"""Titres et descriptions des fiches principales /fiches/<slug>/ (04/12/2026).

Objectif : meilleur taux de clic dans Google. Le titre commence par le nom du modèle (ce que les gens tapent)
et la description donne des valeurs concrètes, lues UNIQUEMENT dans le tableau de la page
(technologie, tailles, fréquence, HDMI). La phrase d'introduction visible reprend la même description.
Les anciennes URL /fiches/<marque>/<modèle>/ (canonical vers l'URL actuelle) ne sont jamais modifiées.
Idempotent. Usage : python3 tools/fiches/fix_fiche_meta.py [racine]
"""
import os, re, sys, html, json

R = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
TMAX, DMAX = 65, 160
S = ' | Mon Bon Écran'


def esc(s): return html.escape(s, quote=True)


def txt(v): return html.unescape(re.sub(r'<[^>]+>', '', v)).strip()


def first(v):
    v = re.split(r' · | ; |\s\(', v)[0].strip()
    return v.rstrip(',;')


def sizes(v):
    n = re.findall(r'\d{2,3}', v.split('pouces')[0])
    n = [int(x) for x in n]
    if not n: return ''
    if len(n) == 1: return '%d pouces' % n[0]
    if len(n) == 2: return '%d et %d pouces' % (n[0], n[1])
    return 'de %d à %d pouces' % (min(n), max(n))


def build(name, year, th, has_sizes):
    yr = ' (%s)' % year if year else ''
    tech = first(th.get('Technologie', ''))
    res = th.get('Résolution', '')
    if tech and '4K' in res and '4K' not in tech: tech += ' 4K'
    elif tech and '8K' in res and '8K' not in tech: tech += ' 8K'
    sz = sizes(th.get('Tailles relevées') or th.get('Tailles annoncées') or th.get('Taille relevée') or th.get('Taille') or '')
    fr = first(th.get('Fréquence', ''))
    hd = first(th.get('HDMI', ''))
    parts = [p for p in (tech, sz, fr, hd) if p and p not in ('—', 'None')]
    tail = ' Caractéristiques taille par taille.' if has_sizes else ' Toutes les caractéristiques.'
    while parts:
        d = '%s%s : %s.%s' % (name, yr, ', '.join(parts), tail)
        if len(d) <= DMAX: break
        if tail != ' Toutes les caractéristiques.' and len(d) - len(tail) + len(' Toutes les caractéristiques.') <= DMAX:
            tail = ' Toutes les caractéristiques.'; continue
        parts.pop()
    else:
        return None, None
    for t in ('%s%s : fiche technique et tailles%s' % (name, yr, S), '%s%s : fiche technique et tailles' % (name, yr),
              '%s%s : fiche technique' % (name, yr)):
        if len(t) <= TMAX: return t, d
    return None, d


def main():
    n = 0; skip = []
    for slug in sorted(os.listdir(os.path.join(R, 'fiches'))):
        p = os.path.join(R, 'fiches', slug, 'index.html')
        if not os.path.isfile(p): continue
        s = open(p, encoding='utf-8').read()
        mc = re.search(r'<link rel="canonical" href="([^"]*)"', s)
        if not mc or mc.group(1) != 'https://monbonecran.fr/fiches/%s/' % slug: continue  # ancienne URL
        mh = re.search(r'<h1>(.*?)</h1>', s, re.S)
        h1 = txt(mh.group(1)) if mh else ''
        if not h1.startswith('Fiche technique ') or 'pouces' in h1: skip.append(slug); continue
        name = h1[len('Fiche technique '):]
        my = re.search(r'\s(20\d\d)$', name)
        year = my.group(1) if my else ''
        if my: name = name[:my.start()]
        th = {k: txt(v) for k, v in re.findall(r'<th scope="row">(.*?)</th><td>(.*?)</td>', s)}
        has_sizes = bool(re.search(r'href="/fiches/%s/\d+/"' % re.escape(slug), s))
        t, d = build(name, year, th, has_sizes)
        if not t or not d: skip.append(slug); continue
        mt = re.search(r'<title>([^<]*)</title>', s); md = re.search(r'<meta name="description" content="([^"]*)"', s)
        t0, d0 = html.unescape(mt.group(1)), html.unescape(md.group(1))
        if (t0, d0) == (t, d): continue
        s = s.replace(mt.group(0), '<title>%s</title>' % esc(t), 1)
        s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + esc(t), s, count=1)
        s = re.sub(r'(<meta name="twitter:title" content=")[^"]*', lambda m: m.group(1) + esc(t), s, count=1)
        for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
            s = re.sub(r'(<meta %s content=")[^"]*' % k, lambda m: m.group(1) + esc(d), s, count=1)
        s = s.replace('"description":%s' % json.dumps(d0, ensure_ascii=False), '"description":%s' % json.dumps(d, ensure_ascii=False))
        # introduction visible : seulement si elle reprenait l'ancienne description
        ml = re.search(r'<p class="lead">(.*?)</p>', s, re.S)
        if ml and txt(ml.group(1)) == d0:
            s = s.replace(ml.group(0), '<p class="lead">%s</p>' % esc(d), 1)
        open(p, 'w', encoding='utf-8').write(s)
        n += 1
    print('fiches modifiées :', n, '| ignorées :', skip)


if __name__ == '__main__':
    main()


def og_image():
    """Image de partage (og:image) sur les fiches qui n'en ont pas, comme sur le reste du site. Anciennes URL exclues."""
    n = 0
    tag = '<meta property="og:image" content="https://monbonecran.fr/icon-512.png">'
    for d, _, fs in os.walk(os.path.join(R, 'fiches')):
        if 'index.html' not in fs: continue
        p = os.path.join(d, 'index.html'); rel = '/' + os.path.relpath(d, R).replace(os.sep, '/') + '/'
        s = open(p, encoding='utf-8').read()
        mc = re.search(r'<link rel="canonical" href="([^"]*)"', s)
        if not mc or mc.group(1) != 'https://monbonecran.fr' + rel or 'og:image' in s: continue
        m = re.search(r'<meta property="og:url" content="[^"]*">', s) or re.search(r'<meta property="og:description" content="[^"]*">', s)
        if not m: continue
        s = s.replace(m.group(0), m.group(0) + tag, 1)
        open(p, 'w', encoding='utf-8').write(s); n += 1
    print('og:image ajoutée :', n)


if __name__ == '__main__':
    og_image()
