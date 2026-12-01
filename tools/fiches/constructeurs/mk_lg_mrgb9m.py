"""LG MRGB9M 2026 : fiche principale + pages 65/75/86, clonées depuis lg-mrgb96 (même gabarit).
Données : pages produit LG UK (65/75/86MRGB9MB9B), relevées le 1er déc. 2026 (modèle absent de lg.com/fr).
Usage : python3 tools/fiches/constructeurs/mk_lg_mrgb9m.py  (depuis la racine du dépôt)"""
import re, os, html

SRC, DST, OLD, NEW = 'fiches/lg-mrgb96', 'fiches/lg-mrgb9m', 'MRGB96', 'MRGB9M'
TECH = 'Mini RGB (Precision Dimming)'
FREQ = '120 Hz natif (VRR jusqu’à 144 Hz)'
SIZE = {  # taille: (dims sans pied, dims avec pied, poids sans, poids avec, VESA)
    '65': ('1 456 × 846 × 49,9', '1 456 × 926/886 × 304', '23,6', '27,0', '300 × 200'),
    '75': ('1 677 × 972 × 51,6', '1 677 × 1 071/1 023 × 415', '30,7', '38,0', '300 × 200'),
    '86': ('1 929 × 1 114 × 51,9', '1 929 × 1 213/1 165 × 415', '45,5', '52,8', '600 × 400'),
}
COMMON = [('Technologie', TECH), ('Résolution', '4K UHD · 3 840 × 2 160')]
REST = [('Fréquence', FREQ), ('Plateforme', 'webOS 26'), ('Processeur', 'Alpha 11 AI 4K Gen3 (double moteur IA)'),
        ('HDR', 'Dolby Vision, HDR10, HLG'),
        ('HDMI', '4 entrées HDMI sur le Zero Connect Box · 4K 120 Hz · eARC (HDMI 3) · VRR · ALLM · QMS · QFT'),
        ('USB', '2 ports USB 2.0'), ('Son', '20 W · 2.0 canaux · Dolby Atmos'),
        ('Connectivité', 'Wi-Fi 6E · Bluetooth 5.3 · Ethernet')]
row = lambda k, v, raw=False: f'<tr><th scope="row">{k}</th><td>{v if raw else html.escape(v, quote=False)}</td></tr>'

def rename(s):
    return s.replace('lg-mrgb96', 'lg-mrgb9m').replace(OLD, NEW).replace('Micro RGB 4K', 'Mini RGB 4K')

# Page principale
s = rename(open(f'{SRC}/index.html', encoding='utf-8').read())
links = ' · '.join(f'<a href="/fiches/lg-mrgb9m/{t}/">{t}″</a>' for t in SIZE)
body = '<tbody>' + ''.join(row(k, v) for k, v in COMMON + [('Tailles relevées', '65, 75 et 86 pouces')] + REST) \
       + row('Dimensions, poids, VESA', 'Selon la taille : ' + links, True) + '</tbody>'
s = re.sub(r'<tbody>.*?</tbody>', lambda _: body, s, count=1, flags=re.S)
assert 'Micro' not in s, re.findall(r'.{40}Micro.{40}', s)
os.makedirs(DST, exist_ok=True)
open(f'{DST}/index.html', 'w', encoding='utf-8').write(s)

# Pages par taille (gabarit : page 86 pouces du MRGB96)
tpl = rename(open(f'{SRC}/86/index.html', encoding='utf-8').read())
for t, (ds, da, ps, pa, vesa) in SIZE.items():
    s = tpl.replace('MRGB9M 86 pouces', f'MRGB9M {t} pouces').replace('MRGB9M+86+pouces', f'MRGB9M+{t}+pouces') \
           .replace('/fiches/lg-mrgb9m/86/', f'/fiches/lg-mrgb9m/{t}/')
    rows = COMMON + [('Taille', f'{t} pouces')] + REST + [
        ('Dimensions', f'{ds} mm sans pied · {da} mm avec pied'),
        ('Poids', f'{ps} kg sans pied · {pa} kg avec pied'), ('VESA', f'{vesa} mm')]
    s = re.sub(r'<tbody>.*?</tbody>', lambda _: '<tbody>' + ''.join(row(k, v) for k, v in rows) + '</tbody>', s, count=1, flags=re.S)
    head = f'LG MRGB9M {t} pouces (2026) : {TECH}, 4K UHD'
    desc = f'Fiche technique du {head}. Dimensions {ds} mm sans pied, poids {ps} kg sans pied, VESA {vesa} mm.'
    s, n = re.subn(r'Fiche technique du LG MRGB9M \d+ pouces \(2026\) : [^"]*?VESA [0-9 ×]+ mm\.', desc, s)
    assert n == 3, (t, n)
    lead = (f'<p class="lead">{head}, {html.escape(FREQ)}. Pour cette taille : dimensions {ds} mm sans pied · {da} mm avec pied; '
            f'poids {ps} kg sans pied · {pa} kg avec pied; fixation murale VESA {vesa} mm.</p>')
    s = re.sub(r'<p class="lead">.*?</p>', lambda _: lead, s, count=1, flags=re.S)
    others = ''.join(f'<li><a href="/fiches/lg-mrgb9m/{o}/">{o} pouces</a></li>' for o in SIZE if o != t)
    s, n = re.subn(r'(<li><a href="/fiches/lg-mrgb9m/">Fiche principale · toutes les tailles</a></li>).*?(</ul>)',
                   lambda m: m.group(1) + others + m.group(2), s, count=1, flags=re.S)
    assert n == 1
    assert 'MRGB96' not in s and 'Micro' not in s and ' 86 pouces' not in s.replace(f' {t} pouces', '') or t == '86', t
    os.makedirs(f'{DST}/{t}', exist_ok=True)
    open(f'{DST}/{t}/index.html', 'w', encoding='utf-8').write(s)
print('ok', DST)
