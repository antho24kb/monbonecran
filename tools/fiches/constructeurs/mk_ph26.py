"""Philips 2026 : OLED951, MLED981, PUS8550 (fiche principale + pages par taille).
Données : fiches techniques philips.fr (65/77OLED951/12, 85MLED981/12, 43/50/55/65PUS8550/12), relevées le 1er déc. 2026.
Usage : python3 tools/fiches/constructeurs/mk_ph26.py  (depuis la racine du dépôt)"""
import sys; sys.path.insert(0, 'tools/fiches/constructeurs')
from clone26 import build

SRC = dict(slug='philips-oled811', name='OLED811', brand='Philips', size='65', tech='OLED')
WIFI6 = 'Wi-Fi 802.11ax (2×2, double bande) · Bluetooth 5.4 · AirPlay'

build(SRC, dict(slug='philips-oled951', name='OLED951', brand='Philips', tech='OLED+', techfull='OLED+',
    hz='120 Hz natif', rows=[
        ('Fréquence', '120 Hz natif · VRR jusqu’à 165 Hz'), ('Plateforme', 'Titan OS'), ('Processeur', 'P5 AI Dual Picture Engine'),
        ('HDR', 'HDR10, HDR10+, HLG · Dolby Vision (y compris en jeu)'),
        ('HDMI', '4 entrées HDMI 2.1 (48 Gbps, jusqu’à 4K 165 Hz) · VRR et ALLM sur toutes les entrées · eARC sur HDMI 3 · FreeSync Premium, compatible G-SYNC'),
        ('USB', '2 × USB'), ('Son', '70 W RMS (4 × 10 W + 2 × 15 W) · Dolby Atmos'), ('Connectivité', WIFI6), ('Ambilight', '4 côtés')],
    sizes={'65': ('1 444 × 824 × 40', '1 444 × 847 × 296', '21,19', '21,46', '300 × 300'),
           '77': ('1 714 × 978 × 40', '1 714 × 1 000 × 355', '28,25', '28,68', '400 × 300')}))

build(SRC, dict(slug='philips-mled981', name='MLED981', brand='Philips', tech='RGB Mini LED', techfull='RGB Mini LED',
    hz='120 Hz natif', rows=[
        ('Fréquence', '120 Hz natif · VRR jusqu’à 165 Hz'), ('Plateforme', 'Titan OS'), ('Processeur', 'P5 AI Perfect Picture Engine'),
        ('HDR', 'HDR10, HDR10+, HLG · Dolby Vision (y compris en jeu)'),
        ('HDMI', '4 entrées HDMI (HDMI 1 et 2 en HDMI 2.1, 48 Gbps) · ALLM · eARC sur HDMI 2 · FreeSync Premium Pro'),
        ('USB', '2 × USB'), ('Son', '70 W RMS · 4.1 canaux (4 × 10 W + 30 W) · Dolby Atmos, DTS:X'), ('Connectivité', WIFI6),
        ('Ambilight', '3 côtés')],
    sizes={'85': ('1 894 × 1 087 × 96', '1 894 × 1 158 × 390', '50,02', '50,83', '600 × 400')}))

build(SRC, dict(slug='philips-pus8550', name='PUS8550', brand='Philips', tech='QLED', techfull='QLED',
    hz='60 Hz natif', rows=[
        ('Fréquence', '60 Hz natif'), ('Plateforme', 'Titan OS'), ('Processeur', 'Pixel Precise Ultra HD'),
        ('HDR', 'HDR10, HDR10+, HLG'), ('HDMI', '3 entrées HDMI · eARC sur HDMI 1 · VRR · ALLM'),
        ('USB', '2 × USB'), ('Son', '20 W RMS · 2.0 canaux · Dolby Atmos, DTS:X'),
        ('Connectivité', 'Wi-Fi 802.11ac (2×2, double bande) · Bluetooth 5.2 · AirPlay'), ('Ambilight', '3 côtés')],
    sizes={'43': ('958 × 563 × 87', '958 × 625 × 243', '6,76', '7,08', '200 × 100'),
           '50': ('1 111 × 649 × 88', '1 111 × 713 × 280', '8,78', '9,19', '200 × 100'),
           '55': ('1 226 × 715 × 88', '1 226 × 778 × 280', '9,9', '10,3', '200 × 100'),
           '65': ('1 446 × 838 × 91', '1 446 × 900 × 322', '14,88', '15,35', '400 × 300')}))

# PUS8550 : pas de page de réglages, on retire le lien hérité du gabarit
import re, glob
for f in glob.glob('fiches/philips-pus8550/**/index.html', recursive=True):
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'<a class="lk" href="/reglages/philips-pus8550/"><span>[^<]*</span><i>›</i></a>', '', s)
    open(f, 'w', encoding='utf-8').write(s)
