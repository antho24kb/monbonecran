"""Panasonic W85B et TCL X11L : fiches complètes (principale + pages par taille), clonées depuis philips-oled811.
W85B : fiche technique Panasonic (PDF, TV-43/50/55/65W85BEZ). X11L : fiche technique TCL (75/85/98X11L) et pages tcl.com.
Valeurs non publiées ou contradictoires entre sources : « — ». Relevées le 1er déc. 2026.
Usage : python3 tools/fiches/constructeurs/mk_w85b_x11l.py  (depuis la racine du dépôt)"""
import sys
sys.path.insert(0, 'tools/fiches/constructeurs')
from clone26 import build

SRC = dict(slug='philips-oled811', name='OLED811', brand='Philips', size='65', tech='OLED', os='Titan OS')

build(SRC, dict(slug='panasonic-w85b-2025', name='W85B', brand='Panasonic', tech='QLED', techfull='QLED', os='Fire TV',
    hz='120 Hz', rows=[
        ('Fréquence', '120 Hz'), ('Plateforme', 'Fire TV'), ('Processeur', 'HCX Processor'), ('HDR', 'Dolby Vision, HDR10+'),
        ('HDMI', '3 entrées HDMI latérales · fonctions HDMI 2.1 : eARC sur HDMI 2, ALLM, VRR sur HDMI 1 et 2'),
        ('USB', '2 × USB 2.0'),
        ('Son', '20 W (2 × 10 W) + caisson 12 W en 43, 50 et 55″ · 24 W (2 × 12 W) + caisson 12 W en 65″ · Surround Sound Pro, Dolby Atmos'),
        ('Connectivité', 'Wi-Fi · Bluetooth · Ethernet')],
    sizes={'43': ('957 × 558 × 65', '957 × 600 × 230', '6,75', '8,1', '100 × 100'),
           '50': ('1 111 × 644 × 65', '1 111 × 688 × 230', '9,75', '11,3', '200 × 200'),
           '55': ('1 227 × 709 × 66', '1 227 × 753 × 230', '12,75', '14,3', '200 × 200'),
           '65': ('1 446 × 832 × 66', '1 446 × 876 × 275', '17,75', '20,4', '400 × 200')}))

build(SRC, dict(slug='tcl-x11l', name='X11L', brand='TCL', tech='SQD Mini LED', techfull='SQD Mini LED ; Super QLED', os='Google TV',
    hz='144 Hz natif', rows=[
        ('Fréquence', '144 Hz natif · VRR 48 à 288 Hz (DLG)'), ('Plateforme', 'Google TV'),
        ('Processeur', 'TSR AiPQ Processor · MediaTek MT9655 (4 × Cortex-A73)'),
        ('HDR', 'Dolby Vision IQ, HDR10+, HDR10, HLG · IMAX Enhanced · FreeSync Premium Pro'),
        ('HDMI', '4 entrées HDMI 2.1 (4K 144 Hz) · eARC sur HDMI 4'), ('USB', '1 × USB 3.0 · 1 × USB 2.0'),
        ('Son', 'Bang & Olufsen · Dolby Atmos, DTS:X'), ('Connectivité', 'Wi-Fi 6 · Bluetooth 5.4'),
        ('Zones de gradation', '11 520 (75″) · 14 400 (85″) · jusqu’à 20 736 (98″)'),
        ('Luminosité HDR', 'Jusqu’à 9 000 nits (75″) · jusqu’à 10 000 nits (85 et 98″)'), ('Dalle', 'Ultra WHVA 2.0')],
    sizes={'75': ('1 658 × 979 × 24', '1 658 × 1 024 × 380', '39', '40,5', '600 × 400'),
           '85': ('1 880 × 1 104 × 21', '1 880 × 1 150 × 380', '51,2', '52,6', '600 × 400'),
           '98': ('2 168 × 1 267 × 21', '2 168 × 1 313 × 420', '66', '67,5', '600 × 400')}))

# X11L : conserver le lien du fil d'Ariane vers la page TCL (présent avant la reconstruction)
import glob
for f in glob.glob('fiches/tcl-x11l/**/index.html', recursive=True):
    t = open(f, encoding='utf-8').read()
    open(f, 'w', encoding='utf-8').write(t.replace('Accueil</a> › TCL ›', 'Accueil</a> › <a href="/reglages/tcl/">TCL</a> ›'))
