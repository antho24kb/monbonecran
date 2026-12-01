"""Clonage de fiches 2026 multi-tailles à partir d'une fiche existante au format final.
Utilisé par mk_ph26.py. build(src, m) écrit fiches/<slug>/index.html et fiches/<slug>/<taille>/index.html."""
import re, os, html

def tb(rows):
    return '<tbody>' + ''.join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in rows) + '</tbody>'

def esc(v):
    return html.escape(v, quote=False)

def build(src, m):
    """src = dict(slug, name, brand, size, tech) : fiche gabarit et une de ses pages taille.
    m = dict(slug, name, brand, tech (court, description), techfull, hz, rows (sans taille ni dimensions), sizes={t:(ds,da,ps,pa,vesa)})"""
    full_old, full_new = f"{src['brand']} {src['name']}", f"{m['brand']} {m['name']}"
    def ren(s):
        s = s.replace(src['slug'], m['slug']).replace(full_old, full_new)
        s = s.replace(f'"name":"{src["name"]}"', f'"name":"{m["name"]}"').replace(f'› {src["name"]}</nav>', f'› {m["name"]}</nav>')
        s = s.replace(f'>{src["name"]}</a></nav>', f'>{m["name"]}</a></nav>')
        s = s.replace(f"{src['brand']}+{src['name'].replace(' ', '+')}", f"{m['brand']}+{m['name'].replace(' ', '+')}")
        s = s.replace(src['name'].replace(' ', '+'), m['name'].replace(' ', '+'))
        if m['brand'] != src['brand']:  # autre marque : fil d'Ariane et données structurées
            s = s.replace(f'› {src["brand"]} ›', f'› {m["brand"]} ›').replace(f'"Brand","name":"{src["brand"]}"', f'"Brand","name":"{m["brand"]}"')
        if m.get('os') and src.get('os'):
            s = s.replace(f"4K, {src['os']}, HDMI", f"4K, {m['os']}, HDMI")
        return s
    order = sorted(m['sizes'], key=int)
    head = [('Technologie', esc(m['techfull'])), ('Résolution', m.get('res', '4K UHD · 3 840 × 2 160'))]
    rest = [(k, esc(v)) for k, v in m['rows']]
    # page principale
    s = ren(open(f"fiches/{src['slug']}/index.html", encoding='utf-8').read())
    s = s.replace(f"TV {src['tech']} 4K", f"TV {m['tech']} {m.get('rshort', '4K')}")
    lab = 'Taille relevée' if len(order) == 1 else 'Tailles relevées'
    tail = (', '.join(order[:-1]) + ' et ' + order[-1]) if len(order) > 1 else order[0]
    links = 'Selon la taille : ' + ' · '.join(f'<a href="/fiches/{m["slug"]}/{t}/">{t}″</a>' for t in order)
    s = re.sub(r'<tbody>.*?</tbody>', lambda _: tb(head + [(lab, tail + ' pouces')] + rest + [('Dimensions, poids, VESA', links)]), s, count=1, flags=re.S)
    assert src['name'] not in s and src['slug'] not in s, 'reste gabarit (principale)'
    os.makedirs(f"fiches/{m['slug']}", exist_ok=True)
    open(f"fiches/{m['slug']}/index.html", 'w', encoding='utf-8').write(s)
    # pages par taille
    z = src['size']
    tpl = ren(open(f"fiches/{src['slug']}/{z}/index.html", encoding='utf-8').read())
    for t in order:
        ds, da, ps, pa, vesa = m['sizes'][t]
        vm = '—' if vesa == '—' else f'{vesa} mm'
        s = tpl.replace(f'{full_new} {z} pouces', f'{full_new} {t} pouces').replace(f"{m['name'].replace(' ', '+')}+{z}+pouces", f"{m['name'].replace(' ', '+')}+{t}+pouces")
        s = s.replace(f"/fiches/{m['slug']}/{z}/", f"/fiches/{m['slug']}/{t}/")
        rows = head + [('Taille', f'{t} pouces')] + rest + [('Dimensions', f'{ds} mm sans pied · {da} mm avec pied'),
                                                             ('Poids', f'{ps} kg sans pied · {pa} kg avec pied'), ('VESA', vm)]
        s = re.sub(r'<tbody>.*?</tbody>', lambda _: tb(rows), s, count=1, flags=re.S)
        hd = f"{full_new} {t} pouces (2026) : {m['techfull']}, {m.get('rlong', '4K UHD')}"
        desc = f'Fiche technique du {hd}. Dimensions {ds} mm sans pied, poids {ps} kg sans pied, VESA {vm}.'
        s, n = re.subn(re.escape(f'Fiche technique du {full_new} {t} pouces (2026) : ') + r'[^"]*?VESA [0-9 ×]+ mm\.', lambda _: esc(desc), s)
        assert n == 3, (m['slug'], t, n)
        lead = (f'<p class="lead">{esc(hd)}, {esc(m["hz"])}. Pour cette taille : dimensions {ds} mm sans pied · {da} mm avec pied; '
                f'poids {ps} kg sans pied · {pa} kg avec pied; fixation murale VESA {vm}.</p>')
        s = re.sub(r'<p class="lead">.*?</p>', lambda _: lead, s, count=1, flags=re.S)
        others = ''.join(f'<li><a href="/fiches/{m["slug"]}/{o}/">{o} pouces</a></li>' for o in order if o != t)
        s, n = re.subn(r'(<li><a href="/fiches/' + re.escape(m['slug']) + r'/">Fiche principale · toutes les tailles</a></li>).*?(</ul>)',
                       lambda mm: mm.group(1) + others + mm.group(2), s, count=1, flags=re.S)
        assert n == 1
        assert src['name'] not in s and src['slug'] not in s, ('reste gabarit', t)
        os.makedirs(f"fiches/{m['slug']}/{t}", exist_ok=True)
        open(f"fiches/{m['slug']}/{t}/index.html", 'w', encoding='utf-8').write(s)
    print('ok', m['slug'], order)
