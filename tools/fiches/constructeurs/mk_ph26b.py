"""Philips 2026 : The One PQS9001 et gamme QLED PQS8501 / PQS8601 / PQS8701 (fiche principale + pages par taille).
Données : fiches techniques philips.fr (<taille>PQS…/12), relevées le 1er déc. 2026, recopiées telles quelles.
Valeurs non publiées ou incohérentes sur philips.fr : « — » (100PQS9001 VESA ; hauteur avec pied du 65PQS8701 publiée « 9001 »).
Usage : python3 tools/fiches/constructeurs/mk_ph26b.py  (depuis la racine du dépôt)"""
import re, sys, glob
sys.path.insert(0, 'tools/fiches/constructeurs')
from clone26 import build

def n(v):  # "1111" -> "1 111", "8.22" -> "8,22"
    v = v.strip().replace(',', '.')
    if '.' in v:
        return v.replace('.', ',')
    return f'{int(v):,}'.replace(',', ' ')
def dims(t):
    return ' × '.join('—' if p.strip() == '—' else n(p) for p in t.replace('mm', '').split('x'))
def S(raw):
    sp, ap, ws, wa, vesa = [x.strip() for x in raw.split('|')]
    return (dims(sp), dims(ap), n(ws.replace('kg', '')), n(wa.replace('kg', '')), vesa.replace(' mm', '').replace('x', '×') if vesa else '—')

RAW = {
 'PQS9001': {'43': '958 x 554 x 55 | 958 x 627 x 217 | 8.13 | 9,93 | 200 x 200', '50': '1111 x 640 x 55 | 1111 x 713 x 244 | 10.48 | 13,26 | 300 x 300',
             '55': '1226 x 705 x 55 | 1226 x 777 x 244 | 12.64 | 15,43 | 300 x 300', '65': '1446 x 829 x 56 | 1446 x 901 x 278 | 18.37 | 21.62 | 300 x 300',
             '75': '1668 x 954 x 58 | 1668 x 1024 x 338 | 24.40 | 25.12 | 300 x 300', '85': '1890 x 1078 x 87 | 1890 x 1157 x 406 | 29.8 | 30.57 | 600 x 400',
             '100': '2227 x 1271 x 89 | 2227 x 1352 x 406 | 46 | 46.7 | '},
 'PQS8501': {'43': '957 x 554 x 87 | 957 x 624 x 246 | 6.55 | 6.99 | 200 x 100', '50': '1111 x 640 x 88 | 1111 x 711 x 278 | 8.22 | 8.67 | 200 x 100',
             '55': '1226 x 705 x 88 | 1226 x 776 x 278 | 9.88 | 10.35 | 200 x 100', '65': '1446 x 829 x 90 | 1446 x 899 x 311 | 14.96 | 15.49 | 400 x 300',
             '85': '1893 x 1087 x 80 | 1893 x 1141 x 440 | 30.18 | 30.7 | 600 x 400'},
 'PQS8601': {'43': '958 x 554 x 55 | 958 x 626 x 244 | 7.57 | 8.01 | 200 x 200', '50': '1111 x 640 x 55 | 1111 x 713 x 261 | 10.01 | 10.45 | 300 x 300',
             '55': '1226 x 705 x 55 | 1226 x 777 x 261 | 12.31 | 12.73 | 300 x 300', '65': '1446 x 829 x 56 | 1446 x 901 x 289 | 17.3 | 17.85 | 300 x 300',
             '75': '1668 x 954 x 58 | 1668 x 1024 x 338 | 24.37 | 25.09 | 300 x 300'},
 'PQS8701': {'43': '958 x 554 x 55 | 958 x 626 x 216 | 7.81 | 9.48 | 200 x 200', '50': '1111 x 640 x 55 | 1111 x 712 x 266 | 10.32 | 12.84 | 300 x 300',
             '55': '1226 x 705 x 55 | 1226 x 777 x 266 | 11.59 | 14.11 | 300 x 300', '65': '1446 x 829 x 56 | 1446 x — x 298 | 18.44 | 21.46 | 300 x 300'},
}
SRC = dict(slug='philips-oled811', name='OLED811', brand='Philips', size='65', tech='OLED')
WIFI5 = 'Wi-Fi 802.11ac (2×2, double bande) · Bluetooth 5.2'
H3 = '3 entrées HDMI · eARC sur HDMI 1 · VRR · ALLM'
SON = '20 W RMS (2 × 10 W) · 2.0 canaux · Dolby Atmos, DTS:X'

build(SRC, dict(slug='philips-the-one-pqs9001', name='The One PQS9001', brand='Philips', tech='QLED', techfull='QLED', hz='120 Hz natif',
    rows=[('Fréquence', '120 Hz natif · VRR jusqu’à 144 Hz'), ('Plateforme', 'Titan OS'), ('Processeur', 'P5 Perfect Picture Engine'),
          ('HDR', 'Dolby Vision, HDR10+, HLG'),
          ('HDMI', '4 entrées HDMI 2.1 (48 Gbps, jusqu’à 4K 144 Hz) · VRR sur toutes les entrées · ALLM · eARC sur HDMI 3'),
          ('USB', '2 × USB'), ('Son', '40 W RMS (4 × 10 W) · Dolby Atmos, DTS:X'),
          ('Connectivité', 'Wi-Fi 802.11ax (2×2, double bande) · Bluetooth 5.4 · AirPlay'), ('Ambilight', '3 côtés')],
    sizes={t: S(v) for t, v in RAW['PQS9001'].items()}))

for name, tech, cpu in [('PQS8501', 'QLED', 'Pixel Precise Ultra HD'), ('PQS8601', 'QLED', 'P5 Perfect Picture Engine'),
                        ('PQS8701', 'LED', 'P5 Perfect Picture Engine')]:
    build(SRC, dict(slug='philips-' + name.lower(), name=name, brand='Philips', tech=tech, techfull=tech, hz='60 Hz natif',
        rows=[('Fréquence', '60 Hz natif'), ('Plateforme', 'Titan OS'), ('Processeur', cpu), ('HDR', 'HDR10, HDR10+, HLG'),
              ('HDMI', H3), ('USB', '2 × USB'), ('Son', SON), ('Connectivité', WIFI5), ('Ambilight', '3 côtés')],
        sizes={t: S(v) for t, v in RAW[name].items()}))

# Pas de page de réglages pour ces modèles : on retire le lien hérité du gabarit quand la page n'existe pas
import os
for slug in ['philips-the-one-pqs9001', 'philips-pqs8501', 'philips-pqs8601', 'philips-pqs8701']:
    if os.path.isfile(f'reglages/{slug}/index.html'):
        continue
    for f in glob.glob(f'fiches/{slug}/**/index.html', recursive=True):
        s = open(f, encoding='utf-8').read()
        s = re.sub(r'<a class="lk" href="/reglages/' + slug + r'/"><span>[^<]*</span><i>›</i></a>', '', s)
        open(f, 'w', encoding='utf-8').write(s)
