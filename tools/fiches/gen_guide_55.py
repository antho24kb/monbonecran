#!/usr/bin/env python3
"""Guide d'achat /meilleures-tv/55-pouces/ (23/12/2026).

Sept choix par usage, sans note ni rang : les mesures publiées manquent encore pour appliquer
la méthode de classement. Les caractéristiques, les tailles et les liens marchands sont lus dans
les fiches du site, la liste des modèles dans data/selection-achat.js. Aucun prix en dur : le prix
daté est ajouté par mbe-achat.js. Le choix des modèles ne dépend ni du prix relevé ni du marchand.
Relancer après une mise à jour de la sélection ou des fiches."""
import html, json, os, re

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
URL = 'https://monbonecran.fr/meilleures-tv/55-pouces/'
DATE, DATE_FR = '2026-12-23', '23 décembre 2026'
TITRE = 'Meilleure TV 55 pouces 2026 : 7 choix selon votre usage'
DESC = "Quelle TV 55 pouces choisir ? 7 modèles 2026 selon l'usage et le budget : films, console, salon lumineux, déco. Tableau de 28 modèles."
TRANCHES = {1: '500 à 900\u00a0€', 2: '900 à 1\u00a0500\u00a0€', 3: '1\u00a0500 à 2\u00a0500\u00a0€', 4: 'Plus de 2\u00a0500\u00a0€'}
MARCHANDS = {'amazon': 'Voir le prix sur Amazon', 'joybuy': 'Voir le prix chez Joybuy',
             'electrodepot': 'Voir le prix chez ElectroDepot'}

# slug, usage, ancre, pourquoi, limite
CHOIX = [
    ('lg-oled-evo-c6', 'Polyvalent : films et console', 'polyvalent',
     "Une dalle OLED à 120 Hz, quatre entrées HDMI en 4K à 120 Hz et Dolby Vision. C'est le modèle qui couvre le plus d'usages : cinéma le soir, PS5 ou Xbox Series X, séries.",
     "Pas de HDR10+. En plein jour, une Mini LED est mieux adaptée."),
    ('philips-oled761', "L'OLED le plus accessible", 'oled-accessible',
     "Des noirs OLED, un Ambilight sur trois côtés, Dolby Vision et HDR10+. Un bon choix pour des films en soirée sans viser le haut de gamme.",
     "Son de 20 W. La fiche ne précise pas la 4K à 120 Hz : pour une console récente, préférez le LG C6."),
    ('tcl-c7l', 'Salon lumineux et sport', 'salon-lumineux',
     "Le rétroéclairage Mini LED convient mieux à une pièce claire qu'un OLED. Dalle 144 Hz, Dolby Vision, HDR10+ et Google TV.",
     "Un léger halo peut apparaître autour des objets clairs sur fond noir, comme sur les autres Mini LED."),
    ('tcl-p8l', 'Console avec un budget serré', 'console-budget',
     "Quatre entrées HDMI 2.1 en 4K à 144 Hz, VRR et ALLM : tout ce qu'il faut pour une PS5 ou une Xbox Series X. Dolby Vision et HDR10+ en plus.",
     "En 55 pouces, le son est en 2.0, sans le caisson des plus grandes tailles."),
    ('philips-oled811', 'Films avec Ambilight', 'ambilight',
     "Un OLED avec Ambilight sur trois côtés, Dolby Vision et HDR10+, et un son de 70 W. Les quatre entrées HDMI 2.1 conviennent aussi aux consoles.",
     "La TV tourne sous Titan OS, pas sous Google TV : vérifiez que vos applications y sont."),
    ('samsung-s95h', 'Haut de gamme antireflet', 'haut-de-gamme',
     "Un OLED avec filtre Sans reflet, un son de 70 W et la 4K à 165 Hz. Samsung annonce au moins 7 ans de mises à jour du système.",
     "Pas de Dolby Vision, comme sur les autres Samsung : le HDR dynamique passe par HDR10+."),
    ('samsung-the-frame', 'Déco : une TV qui se fait oublier', 'deco',
     "Un écran mat certifié sans reflet et un mode Art qui affiche des tableaux quand la TV ne sert pas. La 4K à 120 Hz est prise en charge.",
     "C'est un QLED : pour des noirs profonds, l'OLED reste au-dessus. Pas de Dolby Vision."),
]
FAQ = [
    ("Quelle distance pour une TV 55 pouces ?",
     "Comptez environ 2 à 2,5 m entre le canapé et l'écran. Une TV 55 pouces mesure 140 cm de diagonale et environ 1,23 m de large, sans compter la place autour."),
    ("OLED ou Mini LED en 55 pouces ?",
     "OLED si vous regardez surtout des films le soir : les noirs sont parfaits. Mini LED si la pièce est claire ou si la TV est allumée toute la journée. Le détail est dans notre <a href=\"/guide-des-technologies/\">guide des technologies</a>."),
    ("Quelle TV 55 pouces pour une PS5 ou une Xbox Series X ?",
     "Cherchez une entrée HDMI 2.1 en 4K à 120 Hz, le VRR et l'ALLM. Dans ce guide, le <a href=\"/fiches/lg-oled-evo-c6/55/\">LG OLED evo C6</a> et le <a href=\"/fiches/tcl-p8l/55/\">TCL P8L</a> réunissent les trois. Pensez ensuite à <a href=\"/regler-sa-tv-pour-la-ps5/\">régler la TV pour la PS5</a>."),
    ("Quelle marque choisir en 55 pouces ?",
     "Aucune marque n'est la meilleure partout. Pour le HDR, les OLED de LG et de Sony lisent Dolby Vision mais pas HDR10+, et Samsung fait l'inverse. Les OLED Philips et les TCL de ce guide lisent les deux."),
]

lire = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
e = html.escape
cat = {m['id']: m for m in json.loads(lire('data/catalogue.json'))['modeles']}
SEL = [dict(slug=a, marque=b, nom=c, techno=d, tranche=int(t), jeu=j == 'true') for a, b, c, d, t, s, j in
       re.findall(r'\["([a-z0-9-]+)", \["([^"]+)", "([^"]+)", "\d+", "([^"]+)", "[^"]+"\], (\d), \[([\d, ]+)\], (true|false)',
                  lire('data/selection-achat.js')) if '55' in s]
par_slug = {m['slug']: m for m in SEL}


def fiche(slug):
    p = 'fiches/%s/55/' % slug
    return p if os.path.exists(os.path.join(R, p, 'index.html')) else 'fiches/%s/' % slug


def lignes(slug):
    """Caractéristiques de la page 55 pouces (tableau th/td)."""
    return {k: v for k, v in re.findall(r'<tr><th[^>]*>(.*?)</th><td[^>]*>(.*?)</td></tr>', lire(fiche(slug) + 'index.html'), re.S)}


def offres(slug):
    res = []
    for a in re.findall(r'<a [^>]*rel="sponsored[^>]*>', lire(fiche(slug) + 'index.html')):
        g = lambda k: (re.search(k + r'="([^"]*)"', a) or [0, ''])[1]
        if g('data-bloc') in ('achat_haut', 'prix_fiche') and '55 pouces' in g('data-l'):
            res.append((g('data-shop'), g('href'), g('data-l')))
    # le marchand au prix relevé en premier, pour montrer un prix daté quand il existe
    return sorted(res, key=lambda o: o[0] == 'amazon')[:2]


def dolby(m, k):
    f = cat[m['slug']]['fonctionnalites'][k]
    return 'À vérifier' if f['etat'] == 'a_verifier' else ('Oui' if f['v'] else 'Non')


def k120(m):
    f = cat[m['slug']]['fonctionnalites']
    if m['jeu']:
        return 'Oui'
    if f['hdmi_4k_120hz']['etat'] == 'sourcee' and f['hdmi_4k_120hz']['v'] is False or (f['hz_natif']['v'] or 999) <= 60:
        return 'Non'
    return 'Non précisé'


def bloc(i, c):
    slug, usage, ancre, pour, limite = c
    m, l = par_slug[slug], lignes(slug)
    nom = m['marque'] + ' ' + m['nom']
    img = 'images/tv/%s.webp' % slug
    photo = ('<img src="/%s" width="384" height="240" alt="%s" loading="lazy" decoding="async">' % (img, e(nom))
             if os.path.exists(os.path.join(R, img)) else '')
    pied = next(d for d in l['Dimensions'].split(' · ') if 'avec pied' in d).replace(' avec pied', '')
    puces = [('Technologie', m['techno']), ('Fréquence', l['Fréquence'].split(' · ')[0].split(' (')[0]), ('HDR', l['HDR']),
             ('Son', l['Son'].split(' · ')[0].split(' (')[0] if slug != 'tcl-p8l' else 'Onkyo 2.0'),
             ('Avec le pied', pied), ('Budget', TRANCHES[m['tranche']])]
    btn = ''.join('<a class="g-buy%s" href="%s" target="_blank" rel="sponsored nofollow noopener noreferrer" data-shop="%s" data-l="%s" data-bloc="guide_55" data-pos="%d">%s</a>'
                  % ('' if n == 0 else ' g-2', h, s, e(lb), i, MARCHANDS[s]) for n, (s, h, lb) in enumerate(offres(slug)))
    regl = '/reglages/%s/' % slug
    liens = '<a href="/%s">Fiche technique</a>' % fiche(slug)
    if os.path.exists(R + regl + 'index.html'):
        liens += ' · <a href="%s">Réglages image</a>' % regl
    return ('<section class="card pick" id="%s"><p class="g-us">%s</p><h2>%s</h2>%s<p>%s</p><p><b>À savoir :</b> %s</p><dl>%s</dl>%s<p class="g-l">%s</p></section>'
            % (ancre, e(usage), e(nom), photo, e(pour, quote=False), e(limite, quote=False),
               ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (a, b) for a, b in puces), btn, liens))


def page():
    noms = {c[0]: par_slug[c[0]]['marque'] + ' ' + par_slug[c[0]]['nom'] for c in CHOIX}
    resume = ''.join('<tr><td>%s</td><td><a href="#%s">%s</a></td><td>%s</td></tr>' % (e(c[1]), c[2], e(noms[c[0]]), TRANCHES[par_slug[c[0]]['tranche']]) for c in CHOIX)
    tab = ''
    for t in TRANCHES:
        tab += '<tr class="g-t"><th colspan="5" scope="colgroup">%s</th></tr>' % TRANCHES[t]
        for m in sorted((m for m in SEL if m['tranche'] == t), key=lambda m: (m['marque'], m['nom'])):
            tab += '<tr><td><a href="/%s">%s %s</a></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
                fiche(m['slug']), e(m['marque']), e(m['nom']), e(m['techno']), k120(m), dolby(m, 'dolby_vision'), dolby(m, 'hdr10_plus'))
    ld = [
        {"@context": "https://schema.org", "@type": "Article", "headline": TITRE, "description": DESC, "inLanguage": "fr-FR",
         "datePublished": DATE, "dateModified": DATE, "mainEntityOfPage": URL,
         "author": {"@type": "Organization", "name": "Mon Bon Écran", "url": "https://monbonecran.fr/methodologie.html"},
         "publisher": {"@type": "Organization", "name": "Mon Bon Écran", "url": "https://monbonecran.fr/"}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": "https://monbonecran.fr/"},
            {"@type": "ListItem", "position": 2, "name": "Choisir sa télé", "item": "https://monbonecran.fr/choisir-sa-tele/"},
            {"@type": "ListItem", "position": 3, "name": "Meilleure TV 55 pouces", "item": URL}]}]
    base = lire('reglages/samsung/index.html')
    styles = ''.join(re.search(r'<style%s>.*?</style>' % a, base, re.S)[0] for a in ('', ' id="desk"', ' id="nav-ux"'))
    polices = re.search(r'<link rel="preconnect".*?</noscript>', base, re.S)[0]
    css = ('<style id="guide-css">.card dl{display:grid;grid-template-columns:1fr 1fr;gap:0 16px;margin:4px 0 12px}.card dl div{padding:8px 0;border-bottom:1px solid rgba(90,50,160,.12);min-width:0}'
           '.card dt{font-size:13px;color:var(--muted);font-weight:600}.card dd{margin:0;font-weight:600;font-size:15px;line-height:1.35}'
           '.pick{scroll-margin-top:12px}.pick img{display:block;width:100%;max-width:320px;height:auto;margin:4px auto 12px}.g-us{color:var(--accent);font:800 14px Manrope,sans-serif}.card .g-us{margin:0 0 2px}'
           '.g-buy{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;min-height:48px;text-align:center;background:#C2410C;color:#fff;text-decoration:none;border-radius:999px;padding:10px 18px;font-weight:800;margin:8px 0}'
           '.g-buy.g-2{background:#fff;color:var(--fg);border:1px solid rgba(90,50,160,.3)}.card .g-l{margin:6px 0 0}.g-l a{display:inline-flex;align-items:center;min-height:44px}.g-t th{padding-top:18px;color:var(--fg);font-size:15px;font-weight:700}'
           '.card h3{font:800 17px Manrope,sans-serif;margin:16px 0 4px}.g-res td{line-height:1.35}.g-res td:last-child{white-space:nowrap}@media (max-width:480px){.g-tab,.g-res{font-size:13px}.g-tab td,.g-tab th,.g-res td,.g-res th{padding:8px 3px}.g-res td:last-child{white-space:normal}}'
           '@media (min-width:1000px) and (hover:hover){main>section.card:nth-of-type(1),main>section.card:nth-of-type(2){grid-column:1/-1}main>section.card.pick{grid-column:auto;height:calc(100% - 28px)}main>section.card#deco{grid-column:1/-1}}</style>')
    faq = ''.join('<h3>%s</h3><p>%s</p>' % (e(q, quote=False).replace(' ?', '\u00a0?'), a) for q, a in FAQ)
    return f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(TITRE)}</title>
<meta name="description" content="{e(DESC)}">
<link rel="canonical" href="{URL}">
<meta name="theme-color" content="#FFF8F1">
<meta property="og:type" content="article"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="Mon Bon Écran">
<meta property="og:title" content="{e(TITRE)}"><meta property="og:description" content="{e(DESC)}"><meta property="og:url" content="{URL}"><meta property="og:image" content="https://monbonecran.fr/icon-512.png">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/icon-180.png">
{polices}
{styles}
{css}
{''.join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in ld)}
</head><body><main>
<nav class="crumb" aria-label="Fil d'Ariane"><a href="/">Accueil</a><i aria-hidden="true">›</i><a href="/choisir-sa-tele/">Choisir sa télé</a><i aria-hidden="true">›</i><span aria-current="page">Meilleure TV 55 pouces</span></nav>
<h1>Quelle est la meilleure TV 55 pouces en 2026 ?</h1>
<p class="lead">Pour la plupart des salons, notre choix est le LG OLED evo C6. Selon votre pièce, votre console ou votre budget, un autre modèle peut mieux convenir.</p>
<p class="maj" style="font-size:13.5px;line-height:1.5;color:var(--muted);margin:-8px 0 16px">Par <a href="/methodologie.html" style="color:inherit">Mon Bon Écran</a> · Mis à jour le <time datetime="{DATE}">{DATE_FR}</time></p>
<section class="card" id="resume"><h2>Nos 7 choix en 55 pouces</h2><div class="tw"><table class="g-res"><thead><tr><th>Votre usage</th><th>Modèle</th><th>Budget</th></tr></thead><tbody>{resume}</tbody></table></div>
<p class="note" style="margin-top:12px">Budget indicatif, promotions non comprises. Les boutons ci-dessous mènent chez les marchands par des liens d'affiliation : nous touchons une commission, sans surcoût pour vous. En tant que Partenaire Amazon, je réalise un bénéfice sur les achats remplissant les conditions requises.</p></section>
{''.join(bloc(i, c) for i, c in enumerate(CHOIX, 1))}
<section class="card" id="tableau"><h2>Les {len(SEL)} TV 55 pouces de notre sélection</h2><p>Tous ces modèles datent de 2026. Dans chaque tranche, ils sont rangés par marque : ce n'est pas un classement.</p>
<div class="tw"><table class="g-tab"><thead><tr><th>Modèle</th><th>Écran</th><th>4K 120 Hz</th><th>Dolby Vision</th><th>HDR10+</th></tr></thead><tbody>{tab}</tbody></table></div>
<p class="note" style="margin-top:12px">« Non précisé » : la fiche du fabricant ne le dit pas clairement. Pour mettre deux modèles face à face, utilisez le <a href="/comparateur/">comparateur</a>.</p></section>
<section class="card" id="questions"><h2>Bien choisir une TV 55 pouces</h2>{faq}</section>
<section class="card" id="methode"><h2>Comment nous avons choisi</h2><p>Nous comparons les fiches techniques des fabricants : type d'écran, fréquence, entrées HDMI, formats HDR et son. Nous n'avons pas testé ces téléviseurs nous-mêmes, c'est pourquoi ce guide donne des choix par usage et non des notes.</p><p>Ni le prix ni la commission n'influencent le choix des modèles. Le détail est dans notre <a href="/methodologie.html">méthodologie</a>.</p>
<p>Un autre budget ? Voyez les <a href="/classements-par-budget/">classements par budget</a> ou répondez à quelques questions dans <a href="/choisir-sa-tele/">Choisir sa télé</a>.</p></section>
<p style="font-size:14px;color:var(--muted)">Site indépendant des marques citées. <a href="/mentions-legales.html" style="color:inherit">Mentions légales</a></p>
</main><script src="/mbe-achat.js" defer></script><script src="/mbe-analytics.js" defer></script></body></html>
'''


if __name__ == '__main__':
    assert len(TITRE) <= 65 and len(DESC) <= 160, (len(TITRE), len(DESC))
    assert 'Tableau de %d modèles' % len(SEL) in DESC
    d = os.path.join(R, 'meilleures-tv', '55-pouces')
    os.makedirs(d, exist_ok=True)
    h = page()
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(h)
    for u in set(re.findall(r'(?:href|src)="(/[^"#?]*)', h)):
        assert os.path.exists(R + u + ('index.html' if u.endswith('/') else '')), u
    print(len(SEL), 'modèles 55 pouces,', len(h), 'octets')
