"""LG QNED81 2026 : fiche principale + pages par taille, clonées depuis lg-qned80-2026 (même gabarit).
Données : pages produit LG France (43/50QNED81B6C, 55/65/75/85QNED81B6A), relevées le 1er déc. 2026.
Usage : python3 tools/fiches/constructeurs/mk_lg_qned81_2026.py  (depuis la racine du dépôt)"""
import re, os, html

SRC_DIR, DST_DIR = 'fiches/lg-qned80-2026', 'fiches/lg-qned81-2026'
COMMON = [('Technologie', 'QNED Mini LED'), ('Résolution', '4K UHD · 3 840 × 2 160')]
SIZE = {  # taille: (dims sans pied, dims avec pied, poids sans, poids avec, VESA)
    '43': ('968 × 567 × 67,9', '968 × 621 × 216', '7,3', '7,4', '200 × 200'),
    '50': ('1 122 × 654 × 67,9', '1 122 × 715 × 231', '9,4', '9,6', '200 × 200'),
    '55': ('1 236 × 718 × 67,9', '1 236 × 797/767 × 302', '12,8', '18,5', '300 × 200'),
    '65': ('1 455 × 841 × 67,9', '1 455 × 919/889 × 302', '17,0', '19,1', '300 × 200'),
    '75': ('1 667 × 962 × 66,8', '1 667 × 1 059/1 011 × 390', '21,3', '23,7', '300 × 200'),
    '85': ('1 889 × 1 087 × 67', '1 889 × 1 183/1 135 × 390', '27,9', '30,3', '400 × 400'),
}
REST = [('Plateforme', 'webOS 26'), ('Fréquence', '60 Hz natif'), ('Processeur', 'Alpha 7 AI 4K Gen9'),
        ('HDR', 'HDR10, HLG'), ('HDMI', '3 entrées HDMI · eARC (HDMI 2), ALLM, VRR jusqu’à 60 Hz'),
        ('USB', '1 × USB 2.0'), ('Son', '20 W · 2.0 canaux · AI Sound Pro (virtualisation 9.1.2)'),
        ('Connectivité', 'Wi-Fi 5 · Bluetooth 5.3 · Ethernet')]

def tbody(rows):
    return '<tbody>' + ''.join(f'<tr><th scope="row">{k}</th><td>{html.escape(v, quote=False)}</td></tr>' for k, v in rows) + '</tbody>'

def rename(s):
    return s.replace('lg-qned80-2026', 'lg-qned81-2026').replace('QNED80', 'QNED81')

# Page principale
s = rename(open(f'{SRC_DIR}/index.html', encoding='utf-8').read())
main_rows = COMMON + [('Tailles relevées', '43, 50, 55, 65, 75 et 85 pouces')] + REST + [
    ('Dimensions, poids, VESA', 'Selon la taille : ' + ' · '.join(f'<a href="/fiches/lg-qned81-2026/{t}/">{t}″</a>' for t in SIZE))]
body = '<tbody>' + ''.join(f'<tr><th scope="row">{k}</th><td>{v if k.startswith("Dimensions") else html.escape(v, quote=False)}</td></tr>' for k, v in main_rows) + '</tbody>'
s = re.sub(r'<tbody>.*?</tbody>', lambda _: body, s, count=1, flags=re.S)
os.makedirs(DST_DIR, exist_ok=True)
open(f'{DST_DIR}/index.html', 'w', encoding='utf-8').write(s)

# Pages par taille
for t, (ds, da, ps, pa, vesa) in SIZE.items():
    s = rename(open(f'{SRC_DIR}/{t}/index.html', encoding='utf-8').read())
    rows = COMMON + [('Taille', f'{t} pouces')] + REST + [
        ('Dimensions', f'{ds} mm sans pied · {da} mm avec pied'),
        ('Poids', f'{ps} kg sans pied · {pa} kg avec pied'), ('VESA', f'{vesa} mm')]
    s = re.sub(r'<tbody>.*?</tbody>', lambda _: tbody(rows), s, count=1, flags=re.S)
    head = f'LG QNED81 {t} pouces (2026) : QNED Mini LED, 4K UHD'
    desc = f'Fiche technique du {head}. Dimensions {ds} mm sans pied, poids {ps} kg sans pied, VESA {vesa} mm.'
    s, n = re.subn(r'Fiche technique du LG QNED81 \d+ pouces \(2026\) : [^"]*?VESA [0-9 ×]+ mm\.', desc, s)
    assert n == 3, (t, n)
    lead = (f'<p class="lead">{head}, 60 Hz natif. Pour cette taille : dimensions {ds} mm sans pied · {da} mm avec pied; '
            f'poids {ps} kg sans pied · {pa} kg avec pied; fixation murale VESA {vesa} mm.</p>')
    s, n = re.subn(r'<p class="lead">.*?</p>', lambda _: lead, s, count=1, flags=re.S)
    assert n == 1
    assert 'QNED80' not in s and 'qned80' not in s
    os.makedirs(f'{DST_DIR}/{t}', exist_ok=True)
    open(f'{DST_DIR}/{t}/index.html', 'w', encoding='utf-8').write(s)
print('ok', DST_DIR)
