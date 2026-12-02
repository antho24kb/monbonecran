#!/usr/bin/env python3
"""Migration unique (02/12/2026) : aucune source ni nom de source affichés sur le site (règle du projet).
Retire les liens sortants vers les sources (tests, fiches constructeur) des pages /reglages/, de la page PS5,
des anciennes fiches Hisense et des notes de l'outil « Régler sa télé ». Le nom du modèle testé est conservé, sans lien.
Les liens d'affiliation et les pages légales ne sont pas concernés. Idempotent."""
import os, re, glob, sys, html
R = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
AFF = ('amazon.', 'amzn', 'effiliation', 'awin', 'electrodepot', 'joybuy', 'tradedoubler', 'kwanko')
OFF = ('samsung.com', 'lg.com', 'sony.', 'hisense', 'philips', 'panasonic', 'tcl.com', 'mi.com', 'playstation.com', 'darty.com')
EXT = r'<a [^>]*href="(https?://(?!(?:www\.)?monbonecran\.fr)[^"]+)"[^>]*>(.*?)</a>'
def is_aff(u): return any(a in u for a in AFF)
def sentence(urls):
    off = any(any(o in u for o in OFF) for u in urls); tst = any(not any(o in u for o in OFF) for u in urls)
    if off and tst: return "Ce guide s'appuie sur la documentation officielle du fabricant et sur des tests spécialisés publiés, recoupés entre eux."
    if tst: return "Ce guide s'appuie sur des tests spécialisés publiés, recoupés entre eux."
    return "Ce guide s'appuie sur la documentation officielle du fabricant (fiche produit, notice et assistance)."
def note(m):
    t = html.unescape(re.sub('<[^>]+>', '', m.group(2))).strip()
    rest = t.split(', ', 1)[1] if ', ' in t else t
    if rest.startswith('test du '): return '<p class="note">Source : test spécialisé publié du %s.</p>' % html.escape(rest[8:], quote=False)
    if rest.startswith('réglages du '): return '<p class="note">Source : réglages publiés par un test spécialisé du %s.</p>' % html.escape(rest[12:], quote=False)
    return '<p class="note">Source : test spécialisé publié.</p>'
n = 0
files = sorted(glob.glob(R + '/reglages/*/index.html')) + [R + '/regler-sa-tv-pour-la-ps5/index.html'] + glob.glob(R + '/fiches/hisense/*/index.html')
for f in files:
    s = o = open(f, encoding='utf-8').read()
    # 1. encadré « Source : <lien> »
    s = re.sub(r'<p class="note">Source : <a [^>]*href="(https?://[^"]+)"[^>]*>(.*?)</a>\.</p>', lambda m: m.group(0) if is_aff(m.group(1)) else note(m), s)
    # 2. sections « Sources » / « Sources et vérifications » : la liste de liens devient une phrase
    def sec(m):
        body = m.group(0)
        def ul(u):
            urls = [x for x in re.findall(r'href="(https?://[^"]+)"', u.group(0)) if not is_aff(x)]
            return '<p>%s</p>' % sentence(urls) if urls else u.group(0)
        body = re.sub(r'<ul>.*?</ul>', ul, body, count=1, flags=re.S)
        return body.replace('<h2>Sources et vérifications</h2>', '<h2>Vérifications</h2>').replace('<h2>Sources</h2>', '<h2>Vérifications</h2>')
    s = re.sub(r'<section class="card" id="(?:s-sources|sources-et-verifications)">.*?</section>', sec, s, flags=re.S)
    s = s.replace('<a href="#sources-et-verifications">Sources et vérifications</a>', '<a href="#sources-et-verifications">Vérifications</a>')
    s = s.replace('<a href="#s-sources">Sources</a>', '<a href="#s-sources">Vérifications</a>')
    # 3. anciennes fiches Hisense : « Sources : <lien> et <lien>. »
    s = re.sub(r'Sources : <a [^>]*>[^<]*</a>(?: et <a [^>]*>[^<]*</a>)?\.', 'Fiche vérifiée à partir de la source officielle du fabricant.', s)
    # 4. tout autre lien sortant restant (hors affiliation) : le texte est conservé, sans lien
    s = re.sub(EXT, lambda m: m.group(0) if is_aff(m.group(1)) else m.group(2), s)
    if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
# 5. notes de l'outil « Régler sa télé » (chaînes JavaScript) et texte de la fiche LG C6 dans l'application
for f in [R + '/regler-sa-tele/index.html']:
    s = o = open(f, encoding='utf-8').read()
    s = re.sub(r' Sources? : <a href=\\"https?://[^"]+\\"[^>]*>[^<]*</a>(?:, <a href=\\"https?://[^"]+\\"[^>]*>[^<]*</a>)* \(test sur la version 75\\"\)\.', r' Test sur la version 75\\".', s)
    s = re.sub(r' Sources? : <a href=\\"https?://[^"]+\\"[^>]*>[^<]*</a>(?:, <a href=\\"https?://[^"]+\\"[^>]*>[^<]*</a>)*\.', '', s)
    if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
OLD = "Testé par nos sources : 77 pouces (Expert Reviews, version britannique) ; Digital Trends ne précise pas la taille."
NEW = "Taille testée : 77 pouces (version britannique)."
for f in glob.glob(R + '/*.html') + glob.glob(R + '/*/index.html'):
    s = open(f, encoding='utf-8').read()
    if OLD in s: open(f, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); n += 1
print('pages modifiées :', n)
# 6. noms de sources cités dans le texte des pages /reglages/ : remplacés par « un test » (le modèle testé est conservé)
TXT = [
 (' (Trusted Reviews, TechRadar).', '.'), (' (Expert Reviews).', '.'), (' (TechRadar).', '.'), (' (Trusted Reviews).', '.'),
 (' (eCoustics) ;', ' ;'), (' et pour le HDR (Netzwelt).', ' et pour le HDR.'), (' (source : Digital Trends).', '.'),
 ('Tailles citées par Expert Reviews :', 'Tailles citées par le test :'), ('Expert Reviews juge le Dolby Vision', 'Le test juge le Dolby Vision'),
 ('Expert Reviews note un léger flou', 'Le test note un léger flou'), ("un test de magazine (Netzwelt)", "un test de magazine"),
 ('Netzwelt a testé la version 75 pouces.', 'Le test porte sur la version 75 pouces.'),
 ('Selon Expert Reviews, les 48', 'Selon un test publié, les 48'),
 ('Diagonale testée par les sources de cette page : 77 pouces pour Expert Reviews (version britannique) ; Digital Trends ne précise pas la taille.', 'Diagonale testée : 77 pouces (version britannique).'),
 ('Digital Trends recommande le mode son', 'Un test recommande le mode son'), ("Mesure d'Expert Reviews :", 'Mesure publiée :'),
 ('selon Expert Reviews (l', 'selon un test publié (l'), ('Expert Reviews juge le mode Dolby Atmos', 'Un test juge le mode Dolby Atmos'),
 ('mesurée par Trusted Reviews :', 'mesurée par un test :'), ('Trusted Reviews juge que', 'Un test juge que'),
 ('True Cinema : Trusted Reviews le trouve', 'True Cinema : un test le trouve'), ('Dynamic : Trusted Reviews relève', 'Dynamic : un test relève'),
 ('; Trusted Reviews le trouve', '; un test le trouve'), ('Latence mesurée par Trusted Reviews :', 'Latence mesurée par un test :'),
 ('Recommandations du test hifi.de du', "Recommandations d'un test publié du"), ('Recommandations du test Netzwelt du', "Recommandations d'un test publié du"),
 ('Recommandations du test Clubic du', "Recommandations d'un test publié du"), ("d'un test publié par Choose.tv, qui juge", "d'un test publié, qui juge"),
 ('Source : RTINGS, réglages du ', 'Source : réglages publiés par un test spécialisé du '),
 ('des modèles testés par Expert Reviews.', 'des modèles testés.'),
 ('recommandé par Expert Reviews ; Professionnel peut paraître trop sombre en SDR selon eCoustics.', 'recommandé par un test ; Professionnel peut paraître trop sombre en SDR selon un autre test.'),
 ("eCoustics l'a ajustée", "Un test l'a ajustée"), ('mesurés en mode Professionnel par Expert Reviews)', 'mesurés en mode Professionnel par un test)'),
 ("n'est pas mentionné par Expert Reviews.", "n'est pas mentionné par le test."), ('eCoustics les a désactivées', 'Un test les a désactivées'),
 ('conservé selon eCoustics pour', 'conservé selon un test pour'),
]
m6 = 0
for f in sorted(glob.glob(R + '/reglages/*/index.html')):
    s = o = open(f, encoding='utf-8').read()
    for a, b in TXT: s = s.replace(a, b)
    s = re.sub(r'<section class="card"><h2>Sources</h2><ul><li>[^<:]+ : test du ([^<]+)</li></ul>',
               lambda m: '<section class="card"><h2>Vérifications</h2><p>Ce guide s\'appuie sur un test spécialisé publié du %s.</p>' % m.group(1), s)
    if s != o: open(f, 'w', encoding='utf-8').write(s); m6 += 1
print('pages (noms de sources) :', m6)
