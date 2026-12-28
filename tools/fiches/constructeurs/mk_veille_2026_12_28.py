"""Veille nouveaux téléviseurs du 28 déc. 2026 : LG QNED72, Philips OLED801 et PUS7201, Hisense A5S (2026).
Sources officielles relevées le 28/12/2026 : « Toutes les caractéristiques » lg.com/fr (43/50/55/65QNED72B6B, 75/85QNED72B6A),
spécifications philips.fr (55/65OLED801/12, 43/50/55/65PUS7201/12) et hisense.fr (32/40/50A5S). « — » = non publié.
Gabarit : lg-qned8e-2026 sans ses blocs automatiques (les scripts les régénèrent).
Usage : python3 tools/fiches/constructeurs/mk_veille_2026_12_28.py  (depuis la racine du dépôt)"""
import sys, re, glob
sys.path.insert(0, 'tools/fiches/constructeurs')
from clone26 import build
SRC = dict(slug='lg-qned8e-2026', name='QNED8E', brand='LG', size='75', tech='QNED Mini LED', os='webOS 26')

def finir(slug, brand):
    for f in [f'fiches/{slug}/index.html'] + glob.glob(f'fiches/{slug}/*/index.html'):
        t = open(f, encoding='utf-8').read()
        t = re.sub(r'<!-- (lg|achat|achatfin|tailles|maillage):debut -->.*?<!-- \1:fin -->', '', t, flags=re.S)
        if brand != 'LG':
            t = t.replace('/reglages/lg/">LG<', f'/reglages/{brand.lower()}/">{brand}<').replace('/reglages/lg/', f'/reglages/{brand.lower()}/')
            t = t.replace('"name":"LG"', f'"name":"{brand}"').replace('réglages LG', f'réglages {brand}')
        open(f, 'w', encoding='utf-8').write(t)

def fiche(slug, name, brand, tech, techfull, os_, hz, rows, sizes, **k):
    build(SRC, dict(slug=slug, name=name, brand=brand, tech=tech, techfull=techfull, os=os_, hz=hz, rows=rows, sizes=sizes, **k))
    finir(slug, brand)

fiche('lg-qned72-2026', 'QNED72', 'LG', 'QNED Mini LED', 'QNED Mini LED', 'webOS 26', '60 Hz natif',
      [('Fréquence', '60 Hz natif · VRR jusqu’à 60 Hz'), ('Plateforme', 'webOS 26'), ('Processeur', 'Alpha 7 AI 4K Gen9'), ('HDR', 'HDR10, HLG'),
       ('HDMI', '3 ports HDMI · eARC (HDMI 2) · ALLM'), ('USB', '1 × USB 2.0'), ('Son', '20 W · 2.0 canaux'),
       ('Connectivité', 'Wi-Fi 5 · Bluetooth 5.3 · Ethernet'), ('Couleurs', 'Dynamic QNED Color (volume de couleur 100 % certifié)')],
      {'43': ('959 × 563 × 70,8', '959 × 617 × 216', '6,4', '6,5', '300 × 200'),
       '50': ('1 112 × 649 × 70,8', '1 112 × 708 × 231', '8,2', '8,3', '300 × 200'),
       '55': ('1 228 × 715 × 70,8', '1 228 × 774 × 231', '9,5', '9,6', '300 × 200'),
       '65': ('1 447 × 838 × 70,8', '1 447 × 903 × 269', '13,9', '14,2', '300 × 200'),
       '75': ('1 669 × 963 × 72,1', '1 669 × 1 026 × 361', '22,1', '22,5', '300 × 300'),
       '85': ('1 890 × 1 088 × 72,4', '1 890 × 1 148 × 362', '29,6', '30,3', '400 × 400')})

fiche('philips-oled801', 'OLED801', 'Philips', 'OLED', 'OLED', 'Titan OS', '120 Hz natif',
      [('Fréquence', '120 Hz natif · VRR'), ('Ambilight', '3 côtés'), ('Plateforme', 'Titan OS'), ('Processeur', 'P5 AI Perfect Picture Engine'),
       ('HDR', 'HDR10+ Adaptive, Dolby Vision, HLG, HGiG'),
       ('HDMI', '4 ports HDMI · eARC (HDMI 2) · ALLM · AMD FreeSync Premium · Compatible NVIDIA G-SYNC'),
       ('USB', '2 ports USB'), ('Son', '20 W · 2.0 canaux · Dolby Atmos · DTS:X'), ('Connectivité', 'Wi-Fi 5 · Bluetooth 5.2 · Apple AirPlay')],
      {'55': ('1 228 × 708 × 58', '1 228 × 728 × 240', '17,28', '17,55', '—'),
       '65': ('1 449 × 832 × 58', '1 449 × 852 × 248', '23,22', '23,52', '300 × 300')})

fiche('philips-pus7201', 'PUS7201', 'Philips', 'LED', 'LED', 'Titan OS', '60 Hz natif',
      [('Fréquence', '60 Hz natif · VRR 48 à 60 Hz'), ('Plateforme', 'Titan OS'), ('Traitement d’image', 'Pixel Precise Ultra HD'),
       ('HDR', 'HDR10+, HDR10, HLG'), ('HDMI', '3 ports HDMI · eARC (HDMI 1) · ALLM'), ('USB', '2 ports USB'),
       ('Son', '20 W · 2.0 canaux · DTS:X'), ('Connectivité', 'Wi-Fi 5 · Bluetooth 5.0 · Apple AirPlay')],
      {'43': ('958 × 555 × 87', '958 × 594 × 232', '6,22', '6,34', '200 × 100'),
       '50': ('1 111 × 640 × 88', '1 111 × 678 × 260', '7,5', '7,62', '200 × 100'),
       '55': ('1 226 × 705 × 88', '1 226 × 748 × 260', '9,5', '9,64', '200 × 100'),
       '65': ('1 446 × 829 × 91', '1 446 × 870 × 302', '13,47', '13,69', '400 × 300')})

fiche('hisense-a5s', 'A5S', 'Hisense', 'Hi-QLED', 'Hi-QLED', 'VIDAA Smart OS', '60 Hz',
      [('Fréquence', '60 Hz'), ('Rétroéclairage', 'DLED'), ('Plateforme', 'VIDAA Smart OS'), ('HDR', 'HDR10, HLG'),
       ('HDMI', '2 ports HDMI 1.4 · ARC sur HDMI 2'), ('USB', '1 × USB 2.0 (32″ et 40″) · 2 × USB 2.0 (50″)'),
       ('Son', '2 × 7 W (32″ et 40″) · 2 × 8 W (50″) · Dolby Atmos'), ('Connectivité', 'Wi-Fi 4 (2,4 GHz) · Ethernet')],
      {'32': ('722 × 426 × 78', '722 × 455 × 180', '3,4', '3,5', '100 × 100'),
       '40': ('898 × 511 × 78', '898 × 539 × 179', '4,8', '4,9', '100 × 200'),
       '50': ('1 111 × 655 × 72', '1 111 × 688 × 247', '7,4', '7,5', '200 × 400')},
      res='Full HD · 1 920 × 1 080', rshort='Full HD', rlong='Full HD')
