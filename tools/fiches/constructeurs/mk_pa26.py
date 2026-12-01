"""Panasonic 2026 : fiches complètes (principale + pages par taille), clonées depuis philips-oled811.
Sources : fiches techniques Panasonic (PDF constructeur) des références 2026 W80C (TV-xxW80CEZS), W83C (TV-xxW83CE7S),
W60C (TB-xxW60CEZS), W92C/W95C (TN-xxW9xCEZS), S40C (TB-32S40CEZS), S45C (TB-40S45CEZS), S65C (TV-xxS65CEZS), relevées le 1er déc. 2026.
Valeurs recopiées telles quelles (dont 55W60C : 8,6 kg sans pied / 8,4 kg avec pied, tel que publié) ; « — » si non publié.
Usage : python3 tools/fiches/constructeurs/mk_pa26.py  (depuis la racine du dépôt)"""
import sys
sys.path.insert(0, 'tools/fiches/constructeurs')
from clone26 import build

SRC = dict(slug='philips-oled811', name='OLED811', brand='Philips', size='65', tech='OLED', os='Titan OS')

build(SRC, dict(slug='panasonic-w80c', name='W80C', brand='Panasonic', tech='QLED', techfull='QLED', os='Fire TV',
    hz='60 Hz natif', rows=[
        ('Fréquence', '60 Hz natif · jusqu’à 120 Hz en mode HSR (55, 65 et 75″)'), ('Plateforme', 'Fire TV'), ('Processeur', '—'),
        ('HDR', 'Dolby Vision, HDR10+, HLG'),
        ('HDMI', '3 entrées HDMI · fonctions HDMI 2.1 : VRR jusqu’à 60 Hz (120 Hz HSR sur 55, 65 et 75″)'),
        ('USB', '1 × USB'), ('Son', '20 W (2 × 10 W) en 43, 50 et 55″ · 30 W (2 × 15 W) en 65 et 75″'),
        ('Connectivité', 'Wi-Fi double bande (802.11ac) · Bluetooth · Ethernet'),
        ('Antireflet', 'Glare Free Pro (43 et 50″) · Glare Free Max (55, 65 et 75″)')],
    sizes={'43': ('957 × 560 × 68', '957 × 612 × 257', '5,5', '6', '200 × 200'),
           '50': ('1 110 × 646 × 70', '1 110 × 700 × 257', '7,1', '7,6', '200 × 200'),
           '55': ('1 227 × 710 × 70', '1 227 × 764 × 257', '8,4', '8,9', '200 × 200'),
           '65': ('1 446 × 841 × 73', '1 446 × 895 × 363', '13,7', '14,4', '400 × 300'),
           '75': ('1 668 × 968 × 75', '1 668 × 1 020 × 363', '19,1', '19,9', '500 × 300')}))

W8 = {'43': ('957 × 560 × 68', '957 × 612 × 257', '5,5', '6', '200 × 200'),
      '50': ('1 110 × 646 × 70', '1 110 × 700 × 257', '7,1', '7,6', '200 × 200'),
      '55': ('1 227 × 710 × 70', '1 227 × 764 × 257', '8,4', '8,9', '200 × 200'),
      '65': ('1 446 × 841 × 73', '1 446 × 895 × 363', '13,7', '14,4', '400 × 300'),
      '75': ('1 668 × 968 × 75', '1 668 × 1 020 × 363', '19,1', '19,9', '500 × 300')}
WIFI = 'Wi-Fi double bande (802.11ac) · Bluetooth · Ethernet'

build(SRC, dict(slug='panasonic-w83c', name='W83C', brand='Panasonic', tech='QLED', techfull='Vivid QLED+', os='Fire TV',
    hz='60 Hz natif', rows=[
        ('Fréquence', '60 Hz natif · jusqu’à 120 Hz en mode HSR (55, 65 et 75″)'), ('Plateforme', 'Fire TV'), ('Processeur', 'AI 4K Colour Engine'),
        ('HDR', 'Dolby Vision, HDR10+, HLG'),
        ('HDMI', '3 entrées HDMI · fonctions HDMI 2.1 : eARC, ALLM, VRR jusqu’à 60 Hz (120 Hz HSR sur 55, 65 et 75″)'),
        ('USB', '1 × USB'), ('Son', '20 W (2 × 10 W) en 43, 50 et 55″ · 30 W (2 × 15 W) en 65 et 75″ · Dolby Atmos'),
        ('Connectivité', WIFI), ('Antireflet', 'Glare Free Pro (43 et 50″) · Glare Free Max (55, 65 et 75″)')],
    sizes=W8))

build(SRC, dict(slug='panasonic-w60c', name='W60C', brand='Panasonic', tech='LED', techfull='LED', os='TiVo',
    hz='60 Hz natif', rows=[
        ('Fréquence', '60 Hz natif'), ('Plateforme', 'TiVo'), ('Processeur', 'AI 4K Colour Engine'), ('HDR', 'HDR10'),
        ('HDMI', '3 entrées HDMI · fonctions HDMI 2.1 : eARC, ALLM'),
        ('USB', '1 × USB (43 à 65″) · 2 × USB (75″)'), ('Son', '16 W (2 × 8 W) en 43, 50 et 55″ · 24 W (2 × 12 W) en 65 et 75″ · Dolby Atmos'),
        ('Connectivité', WIFI)],
    sizes={'43': ('957 × 560 × 68', '957 × 617,5 × 175,5', '5,4', '5,5', '—'),
           '50': ('1 110 × 646 × 70', '1 110 × 719 × 202', '7,1', '7,3', '200 × 200'),
           '55': ('1 226,8 × 710,4 × 70,3', '1 226,8 × 781,9 × 202,4', '8,6', '8,4', '200 × 200'),
           '65': ('1 446 × 841 × 73', '1 446 × 913 × 319', '13,7', '13,9', '400 × 300'),
           '75': ('1 668 × 963,7 × 74,9', '1 668 × 1 043,7 × 318,5', '18,6', '19', '500 × 300')}))

QD = '3 entrées HDMI · fonctions HDMI 2.1 : eARC, ALLM, VRR jusqu’à 144 Hz, 4K HFR · AMD FreeSync Premium'
build(SRC, dict(slug='panasonic-w92c', name='W92C', brand='Panasonic', tech='QD-Mini LED', techfull='QD-Mini LED', os='Google TV',
    hz='144 Hz natif', rows=[
        ('Fréquence', '144 Hz natif · VRR jusqu’à 144 Hz'), ('Plateforme', 'Google TV'), ('Processeur', 'AI 4K Colour Engine Pro'),
        ('HDR', 'Dolby Vision, HDR10+, HLG'), ('HDMI', QD), ('USB', '2 × USB'),
        ('Son', '50 W · 2.1 canaux (2 × 15 W + caisson 20 W) · Dolby Atmos'), ('Connectivité', WIFI), ('Antireflet', 'Glare Free Ultra')],
    sizes={'55': ('1 226 × 717 × 82', '1 226 × 764 × 257', '12,8', '13,3', '200 × 200'),
           '65': ('1 446 × 841 × 79', '1 446 × 895 × 363', '17,7', '18,4', '400 × 300'),
           '75': ('1 668 × 968 × 85', '1 668 × 1 020 × 363', '24', '24,8', '500 × 300')}))

build(SRC, dict(slug='panasonic-w95c', name='W95C', brand='Panasonic', tech='QD-Mini LED', techfull='QD-Mini LED', os='Google TV',
    hz='144 Hz natif', rows=[
        ('Fréquence', '144 Hz natif · VRR jusqu’à 144 Hz'), ('Plateforme', 'Google TV'), ('Processeur', 'AI 4K Colour Engine Ultra'),
        ('HDR', 'Dolby Vision, HDR10+, HLG'), ('HDMI', QD), ('USB', '2 × USB'),
        ('Son', '80 W · 4.1 canaux (2 × 15 W façade, 2 × 15 W latéraux, caisson 20 W) · Dolby Atmos'), ('Connectivité', WIFI),
        ('Antireflet', 'Glare Free Ultra')],
    sizes={'55': ('1 233 × 722 × 87', '1 233 × 762 × 261', '16,2', '16,6', '300 × 200'),
           '65': ('1 453 × 845 × 88', '1 453 × 889 × 303', '24,2', '24,6', '400 × 200'),
           '75': ('1 675 × 974 × 87', '1 675 × 1 020 × 365', '34,1', '34,9', '400 × 300'),
           '86': ('1 925 × 1 109 × 97', '1 925 × 1 163 × 399', '50,7', '51,5', '600 × 400')}))

S32 = ('718 × 427 × 70', '718 × 467 × 154', '3,3', '3,33', '200 × 100')
S40 = ('892 × 511 × 74', '892 × 572 × 176', '4,7', '4,8', '200 × 100')
HD = dict(res='HD Ready · 1 366 × 768', rshort='HD', rlong='HD Ready')
FHD = dict(res='Full HD · 1 920 × 1 080', rshort='Full HD', rlong='Full HD')
def srows(os, hdr):
    return [('Fréquence', '60 Hz natif'), ('Plateforme', os), ('Processeur', 'AI Colour Engine'), ('HDR', hdr),
            ('HDMI', '2 entrées HDMI'), ('USB', '2 × USB'), ('Son', '16 W (2 × 8 W)'), ('Connectivité', WIFI)]
build(SRC, dict(slug='panasonic-s40c', name='S40C', brand='Panasonic', tech='LED', techfull='LED', os='TiVo', hz='60 Hz natif',
    rows=srows('TiVo', 'HLG'), sizes={'32': S32}, **HD))
build(SRC, dict(slug='panasonic-s45c', name='S45C', brand='Panasonic', tech='LED', techfull='LED', os='TiVo', hz='60 Hz natif',
    rows=srows('TiVo', 'HLG'), sizes={'40': S40}, **FHD))
build(SRC, dict(slug='panasonic-s65c', name='S65C', brand='Panasonic', tech='QLED', techfull='QLED', os='Fire TV', hz='60 Hz natif',
    rows=srows('Fire TV', 'HDR10, HLG'), sizes={'32': S32, '40': S40}, **FHD))
