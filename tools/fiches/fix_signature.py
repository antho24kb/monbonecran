#!/usr/bin/env python3
"""Signature et date de mise à jour (23/12/2026).

Pages /reglages/ et guide PS5 : ligne « Par Mon Bon Écran · Mis à jour le … » sous l'introduction (le nom mène à la méthode éditoriale).
Fiches (principales et par taille) : « Caractéristiques mises à jour le … » dans la note de bas de page.
Données structurées TechArticle : auteur (Mon Bon Écran), dateModified = date affichée,
mainEntityOfPage = canonique de la page.
Fiches : le sujet (« about ») est un Thing « Marque Modèle », comme sur /reglages/. Jamais de type Product : sans offre ni
avis, Google le signale en erreur critique (« Il faut indiquer "offers", "review", ou "aggregateRating" »).

La date est celle du dernier changement de CONTENU lu dans l'historique git : réglages (noms et valeurs) ou
tableau de caractéristiques. Retouches de forme, liens, boutons d'achat et maillage ne comptent pas.
Pages gelées (pages-gelees.json) jamais modifiées ; anciennes URL /fiches/<marque>/<modèle>/ : sujet seulement. Idempotent.
Usage : python3 tools/fiches/fix_signature.py
"""
import collections, datetime, glob, html, json, os, re, subprocess

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']
GELEES = set(json.load(open(R + '/tools/fiches/pages-gelees.json', encoding='utf-8'))['pages'])
AUTEUR = {"@type": "Organization", "name": "Mon Bon Écran", "url": "https://monbonecran.fr/methodologie.html"}
txt = lambda s: re.sub(r' +([,.;:)])', r'\1', html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)))).strip()


def fr(d):
    a, m, j = d.split('-')
    return '%s %s %s' % ('1er' if j == '01' else int(j), MOIS[int(m) - 1], a)


def contenu(s, reglage):
    """Ce qui compte comme contenu : réglages et valeurs, ou tableau de caractéristiques."""
    if not reglage:
        t = re.search(r'<table.*?</table>', s, re.S)
        return tuple(txt(x) for x in re.findall(r'<tr.*?</tr>', t.group(0), re.S)) if t else ()
    c = [txt(a) + '=' + txt(b) for a, b in re.findall(r'<div class="set"><span>(.*?)</span><b>(.*?)</b>', s, re.S)]
    if len(c) < 4 or '<table' in s:  # guides rédigés et pages de marque : le texte des sections fait foi
        for x in re.findall(r'<section class="card"(?: id="[^"]*")?>.*?</section>', s, re.S):
            if not re.search(r'id="(?:guides-associes|maillage|autres-reglages|acheter|accessoires)"', x): c.append(txt(x))
    return tuple(c)


def historique(paths):
    log = subprocess.run(['git', '-c', 'core.quotepath=off', 'log', '--no-merges', '--no-renames', '--format=C\t%H\t%cs', '--name-only', 'HEAD'], cwd=R, capture_output=True, text=True, check=True).stdout
    h = collections.defaultdict(list); cur = None; want = set(paths)
    for l in log.splitlines():
        if l.startswith('C\t'): cur = l.split('\t')[1:]
        elif l in want: h[l].append(cur)
    return h


def dates(paths):
    h = historique(paths); req = [(p, c, d) for p in paths for c, d in h[p]]
    pr = subprocess.Popen(['git', 'cat-file', '--batch'], cwd=R, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    vers = collections.defaultdict(list)
    for p, c, d in req:
        pr.stdin.write(('%s:%s\n' % (c, p)).encode()); pr.stdin.flush()
        e = pr.stdout.readline().split()
        if len(e) == 3 and e[1] == b'blob':
            b = pr.stdout.read(int(e[2])); pr.stdout.read(1); vers[p].append((d, contenu(b.decode('utf-8', 'replace'), not p.startswith('fiches/'))))
    pr.stdin.close(); out = {}
    for p in paths:
        now = contenu(open(R + '/' + p, encoding='utf-8').read(), not p.startswith('fiches/')); v = vers[p]  # du plus récent au plus ancien
        if not v or v[0][1] != now: out[p] = datetime.date.today().isoformat(); continue
        d = v[0][0]
        for dd, c in v:
            if c != now: break
            d = dd
        out[p] = d
    return out


def ld(s, date):
    url = re.search(r'<link rel="canonical" href="([^"]*)"', s).group(1)

    def f(m):
        try: j = json.loads(m.group(2))
        except ValueError: return m.group(0)
        if not isinstance(j, dict) or j.get('@type') != 'TechArticle': return m.group(0)
        n = {}
        for k, v in j.items():
            if k in ('dateModified', 'author'): continue
            if k == 'mainEntityOfPage' and isinstance(v, dict): v = dict(v, **{'@id': url})
            n[k] = v
            if k == 'inLanguage': n['dateModified'] = date; n['author'] = AUTEUR
        n.setdefault('dateModified', date); n.setdefault('author', AUTEUR)
        return m.group(1) + json.dumps(n, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>'
    return re.sub(r'(<script type="application/ld\+json"[^>]*>)(.*?)</script>', f, s, flags=re.S)


def sujet(s):
    def f(m):
        ma, mo = json.loads(m.group(1)), json.loads(m.group(2))
        nom = mo if mo.lower().startswith(ma.lower() + ' ') else ma + ' ' + mo
        return '"about":' + json.dumps({"@type": "Thing", "name": nom}, ensure_ascii=False, separators=(',', ':'))
    return re.sub(r'"about":\{"@type":"Product","brand":\{"@type":"Brand","name":("(?:[^"\\]|\\.)*")\},"name":("(?:[^"\\]|\\.)*")\}', f, s)


def main():
    P = [os.path.relpath(f, R) for f in glob.glob(R + '/reglages/*/index.html') + glob.glob(R + '/fiches/*/index.html') + glob.glob(R + '/fiches/*/*/index.html') + [R + '/regler-sa-tv-pour-la-ps5/index.html']]
    P = [p for p in sorted(P) if '/' + p[:-10] not in GELEES and not (p.count('/') == 3 and not p.split('/')[2].isdigit())]
    D = dates(P); n = 0; sans = []
    for p in P:
        s = o = open(R + '/' + p, encoding='utf-8', newline='').read(); d = D[p]
        if not p.startswith('fiches/'):
            s = re.sub(r'\n?<p class="maj".*?</p>', '', s, flags=re.S)
            l = '\n<p class="maj" style="font-size:13.5px;line-height:1.5;color:var(--muted);margin:-8px 0 16px">Par <a href="/methodologie.html" style="color:inherit">Mon Bon Écran</a> · Mis à jour le <time datetime="%s">%s</time></p>' % (d, fr(d))
            m = re.search(r'<p class="lead">.*?</p>', s, re.S)
            if not m: sans.append(p); continue
            s = s[:m.end()] + l + s[m.end():]
        else:
            a = 'Fiche vérifiée à partir de la source officielle du fabricant.'
            s = re.sub(re.escape(a) + r'( Caractéristiques mises à jour le <time.*?</time>\.)?', lambda _: a + ' Caractéristiques mises à jour le <time datetime="%s">%s</time>.' % (d, fr(d)), s, count=1)
            s = sujet(s)
            if 'Caractéristiques mises à jour le <time' not in s: sans.append(p); d = None
        if d: s = ld(s, d)
        if s != o: open(R + '/' + p, 'w', encoding='utf-8', newline='').write(s); n += 1
    for f in glob.glob(R + '/fiches/*/*/index.html'):  # anciennes URL : seul le sujet est corrigé
        if os.path.relpath(f, R) in D: continue
        o = open(f, encoding='utf-8', newline='').read(); s = sujet(o)
        if s != o: open(f, 'w', encoding='utf-8', newline='').write(s); n += 1
    print('pages', len(P), '| modifiées', n, '| sans emplacement', len(sans), sans[:8])
    print('réglages', sorted(collections.Counter(D[p] for p in P if not p.startswith('fiches/')).items()))
    print('fiches', sorted(collections.Counter(D[p] for p in P if p.startswith('fiches/')).items()))


if __name__ == '__main__':
    main()
