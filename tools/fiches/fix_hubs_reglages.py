#!/usr/bin/env python3
"""Pages marque /reglages/samsung/, /reglages/lg/, /reglages/tcl/ (04/12/2026), /reglages/philips/, hisense, sony, panasonic et xiaomi (23/12/2026).

Le tableau « Réglages <marque> par modèle » ne listait qu'une partie des pages /reglages/<marque>-*/
(TCL : seulement le C8K). Ce script ajoute une ligne pour chaque page de réglages existante de la marque
qui n'y figure pas encore (technologie et année lues dans la description de la page du modèle, colonne
« Repères » = « voir la page »), puis trie le tableau du plus récent au plus ancien.
Aucune page créée ni supprimée, aucune URL changée. Idempotent.
"""
import os, re, sys, html

R = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BRANDS = {'samsung': 'Samsung', 'lg': 'LG', 'tcl': 'TCL', 'philips': 'Philips', 'hisense': 'Hisense', 'sony': 'Sony', 'panasonic': 'Panasonic', 'xiaomi': 'Xiaomi'}


def rd(p): return open(os.path.join(R, p), encoding='utf-8').read()


def info(slug, brand):
    s = rd('reglages/%s/index.html' % slug)
    c = re.search(r'<link rel="canonical" href="([^"]*)"', s)
    if not c or not c.group(1).endswith('/reglages/%s/' % slug): return None
    d = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
    m = re.match(r'%s (.+?) \(([^()]+), (20\d\d)\) :' % re.escape(brand), d)
    if not m: return None
    return m.group(1), m.group(2), m.group(3)


def year_of(row):
    m = re.search(r'<td>[^<]*, (20\d\d)</td>', row)
    return int(m.group(1)) if m else 0


def name_of(row):
    return html.unescape(re.search(r'<a href="[^"]+">(.*?)</a>', row).group(1))


def main():
    for b, B in BRANDS.items():
        p = 'reglages/%s/index.html' % b
        s = rd(p)
        m = re.search(r'(<section class="card"><h2>)(Réglages %s par modèle|Réglages détaillés du TCL C8K)(</h2>.*?<tbody>)(.*?)(</tbody>)' % B, s, re.S)
        assert m, p
        rows = re.findall(r'<tr>.*?</tr>', m.group(4), re.S)
        linked = set(re.findall(r'href="/reglages/([^"/]+)/"', m.group(4)))
        add = 0
        for slug in sorted(os.listdir(os.path.join(R, 'reglages'))):
            if not slug.startswith(b + '-') or slug in linked: continue
            if not os.path.isfile(os.path.join(R, 'reglages', slug, 'index.html')): continue
            i = info(slug, B)
            if not i: print('ignoré', slug); continue
            name, tech, year = i
            rows.append('<tr><td><a href="/reglages/%s/">%s</a></td><td>%s, %s</td><td>voir la page</td></tr>' % (slug, html.escape(name, quote=False), html.escape(tech, quote=False), year))
            add += 1
        rows.sort(key=lambda r: (-year_of(r), name_of(r).lower()))
        new = m.group(1) + 'Réglages %s par modèle' % B + m.group(3) + ''.join(rows) + m.group(5)
        if new != m.group(0):
            s = s.replace(m.group(0), new, 1)
            open(os.path.join(R, p), 'w', encoding='utf-8').write(s)
        print(p, 'lignes ajoutées :', add, '| total :', len(rows))


if __name__ == '__main__':
    main()
