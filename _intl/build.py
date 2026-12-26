"""Run from repository root with Python 3.10+."""
import json, re
from html import escape
from pathlib import Path
from urllib.parse import urlsplit, parse_qs

site = 'https://monbonecran.fr'
markets = json.loads(Path('_intl/markets.json').read_text())
copy = json.loads(Path('_intl/copy.json').read_text())
fr = 'fr-FR'
names = {fr:'France', **{k:v['name'] for k,v in markets.items()}}
local = {'en-US':'com','en-GB':'co.uk','de-DE':'de','es-ES':'es','it-IT':'it','nl-NL':'nl','pl-PL':'pl'}
pages = []

def route(lang, model):
    if lang == fr:
        return f'/fiches/lg-oled-evo-{model}/65/' if model else '/'
    return '/' + lang.lower() + '/' + (f'lg-{model}-65/' if model else '')

def links(model):
    return '\n'.join(f'<link rel="alternate" hreflang="{k}" href="{site}{route(k,model)}">' for k in names)

def menu(model):
    return ' '.join(f'<a lang="{k}" href="{route(k,model)}">{v}</a>' for k,v in names.items())

def shop(lang, item, t):
    parts = []
    for offer in item['offers']:
        if offer.get('approved') is not True:
            continue
        if offer['market'] != lang or offer['sku'] != item['sku']:
            raise ValueError('Offer does not match local model')
        url = urlsplit(offer['url'])
        if url.scheme != 'https' or url.username or url.password or url.port:
            raise ValueError('Invalid shop URL')
        shopname = offer['shop']
        notice = t['disclosure']
        if shopname == 'Amazon':
            if (url.hostname != 'www.amazon.' + local[lang] or
                not re.fullmatch('/dp/[A-Z0-9]{10}/?',url.path) or
                not parse_qs(url.query).get('tag')):
                raise ValueError('Check local Amazon link')
            notice += ' ' + t['amazon']
        elif shopname not in ('LG','Joybuy','Electro Dépôt') or url.hostname not in ('www.awin1.com','www.awin.com','track.effiliation.com'):
            raise ValueError('Unverified partner or network')
        parts.append(f"""<p>{notice}</p><a class="btn" rel="sponsored nofollow" href="{escape(offer['url'])}">{shopname} · {t['affiliate']}</a>""")
    return ''.join(parts)

def render(lang, market, model):
    t = copy[lang[:2]].copy()
    if lang == 'en-GB':
        t['size'] = t['size'].replace('57 inches','144 cm')
        t['g6'] += ' This UK version includes a wall mount.'
    if lang == 'en-US':
        t['g6'] += ' The WUA version includes a wall mount.'
        t['enter'] = 'Include sales tax, delivery and installation in both totals.'
    name, currency = market['name'], market['currency']
    home = route(lang,'')
    path = route(lang,model)
    title = f"{t['compare']} · {t['guide']} | {name}"
    desc = t['intro']
    if not model:
        cards = ''
        for key,item in market['models'].items():
            cards += f"""<article><small>LG {key.upper()} · {item['sku']}</small>
<h2>{t[key+'Title']}</h2><p>{t[key]}</p>
<a class="btn" href="{route(lang,key)}">{t['details']} · {key.upper()} →</a></article>"""
        body = f"""<div class="hero"><div><small>{t['guide']} · 2026</small>
<h1>{t['compare']}</h1><p>{desc}</p></div>
<img src="/images/tv/lg-oled-evo-c6.webp" width="384" style="height:auto" alt="LG OLED C6"></div>
<div class="grid">{cards}</div>
<section data-currency="{currency}" hidden><h2>{t['total']}</h2><p>{t['enter']}</p>
<div class="grid"><label>LG C6 · {currency}<input id="c" type="number" required min="0" max="9999999" step="0.01" inputmode="decimal"></label>
<label>LG G6 · {currency}<input id="g" type="number" required min="0" max="9999999" step="0.01" inputmode="decimal"></label></div>
{t['diff']} <output for="g c">—</output></section>
<script src="/international/calc.js" defer></script>"""
    else:
        item = market['models'][model]
        sku = item['sku']
        other = 'g6' if model=='c6' else 'c6'
        title = f"LG {model.upper()} 65″ · {sku} | {name} 2026"
        desc = sku + ' · ' + t[model]
        body = f"""<div class="hero"><small>{sku} · 2026</small>
<h1>LG OLED evo {model.upper()} 65″</h1><strong>4K UHD · VRR ≤ 165 Hz</strong>
<p>{t[model]}</p><a href="{item['url']}">{t['source']} ↗</a>
{shop(lang,item,t)}</div>
<div class="grid"><article><h2>{t['check']}</h2><p>{t['size']}</p>{t[model+'Tip']}</article>
<article><h2>{t['compare']}</h2><p>{t[other]}</p>
<a href="{route(lang,other)}">LG {other.upper()} · {market['models'][other]['sku']} →</a></article></div>
<a class="btn" href="{home}">{t['total']} · {currency} →</a>"""
    html = f"""<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{site}{path}">
{links(model)}
<link rel="stylesheet" href="/international/style.css">
</head><body>
<header><a class="brand" href="{home}">Mon Bon <span>Écran</span></a>
<a href="#markets">{name} · {currency} ↓</a></header>
<main>{body}</main>
<footer><strong id="markets">{t['country']}</strong><nav>{menu(model)}</nav>
<a href="/mentions-legales.html" lang="fr">Mentions légales (FR)</a>
<a href="/confidentialite.html" lang="fr">Confidentialité (FR)</a></footer>
</body></html>
"""
    dest = Path(path.strip('/')) / 'index.html'
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(html)
    pages.append(f'<url><loc>{site}{path}</loc></url>')

def inject(src, anchor, key, content):
    start,end = f'<!-- intl-{key} -->',f'<!-- /intl-{key} -->'
    src = re.sub(re.escape(start)+'.*?'+re.escape(end),'',src,flags=re.S)
    if src.count(anchor)!=1:
        raise ValueError(anchor)
    return src.replace(anchor,start+content+end+anchor)

for model in ('','c6','g6'):
    page = Path(route(fr,model).strip('/')) / 'index.html'
    src = inject(page.read_text(),'</head>','head',links(model))
    selector = f'<details style="font:500 14px/2 system-ui;margin:12px 0"><summary style="cursor:pointer;color:#6022a3">France · Country / Langue</summary><div style="display:flex;flex-wrap:wrap;gap:4px 14px">{menu(model)}</div></details>'
    page.write_text(inject(src,'<h1>' if model else '</header>','menu',selector))
    for lang,market in markets.items():
        render(lang,market,model)

Path('sitemap-international.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+'\n'.join(pages)+'\n</urlset>\n')
robots = Path('robots.txt')
line = f'Sitemap: {site}/sitemap-international.xml'
if line not in robots.read_text().splitlines():
    robots.write_text(robots.read_text().rstrip()+'\n'+line+'\n')
