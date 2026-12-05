"""Veille nouveaux téléviseurs du 5 déc. 2026 : TCL RM7L, TCL P79L, Samsung M90H. Fiches complètes clonées depuis philips-oled811.
Sources officielles uniquement :
- TCL : données « Spécifications » de tcl.com/fr (fichier product_spec.<…>.json de chaque page taille, ex. /fr/fr/tvs/65rm7l), relevées le 05/12/2026.
- Samsung : onglet Spécifications de samsung.com/fr (TU100M90HUXXC), relevé le 05/12/2026.
« — » quand la valeur n'est pas publiée par le fabricant.
Usage : python3 tools/fiches/constructeurs/mk_veille_2026_12_05.py  (depuis la racine du dépôt)"""
import sys
sys.path.insert(0, 'tools/fiches/constructeurs')
from clone26 import build

SRC = dict(slug='philips-oled811', name='OLED811', brand='Philips', size='65', tech='OLED', os='Titan OS')


def n(v):  # 1444 -> '1 444' ; 69.5 -> '69,5'
    s = f'{v:,.1f}'.replace(',', ' ').replace('.', ',')
    return s[:-2] if s.endswith(',0') else s


def D(l, h, p):
    return ' × '.join(n(x) for x in (l, h, p))


def S(sans, avec, ps, pa, vesa):  # sans/avec = (L, H, P) en mm
    return (D(*sans), D(*avec), ps, pa, vesa)


# TCL RM7L (RGB-Mini LED, 2026). tcl.com/fr publie les dimensions dans l'ordre L × P × H : remises ici en L × H × P.
build(SRC, dict(slug='tcl-rm7l', name='RM7L', brand='TCL', tech='RGB Mini LED', techfull='RGB Mini LED ; dalle HVA Pro', os='Google TV',
                hz='144 Hz natif', rows=[
    ('Fréquence', '144 Hz natif · VRR jusqu’à 288 Hz (accélérateur de jeu)'), ('Plateforme', 'Google TV'), ('Processeur', '—'),
    ('HDR', 'Dolby Vision IQ, Dolby Vision, HDR10+, HDR10, HLG · IMAX Enhanced'),
    ('HDMI', '4 entrées HDMI 2.1 · eARC · AMD FreeSync Premium Pro'), ('USB', '—'),
    ('Son', 'Système Hi-Fi Onkyo · Dolby Atmos · DTS Virtual:X'), ('Connectivité', 'Wi-Fi 6 · Bluetooth 5.4'),
    ('Luminosité', 'Pic de 2 000 nits'), ('Couleurs', '100 % BT.2020')],
    sizes={'65': S((1444, 832, 56), (1444, 869, 369), '18', '19,9', '300 × 300'),
           '75': S((1666, 960, 57), (1666, 995, 367), '24,6', '26,6', '300 × 300'),
           '85': S((1888, 1084, 58), (1888, 1124, 379), '33,6', '36,1', '600 × 400'),
           '98': S((2180, 1247, 64), (2180, 1285, 420), '52,3', '53,3', '600 × 500')}))

# TCL P79L (QLED, 2026)
build(SRC, dict(slug='tcl-p79l', name='P79L', brand='TCL', tech='QLED', techfull='QLED', os='Google TV', hz='60 Hz natif', rows=[
    ('Fréquence', '60 Hz natif'), ('Plateforme', 'Google TV'), ('Processeur', '—'),
    ('HDR', 'Dolby Vision, HDR10+, HLG'), ('HDMI', 'HDMI 2.1 · eARC · nombre de ports : —'), ('USB', '—'),
    ('Son', '2 × 10 W, 2.0 (43 à 65″) · 2 × 15 W, 2.0 (75″) · 2 × 10 W + 20 W, 2.1 (85″) · Dolby Atmos · DTS Virtual:X'),
    ('Connectivité', 'Wi-Fi 5 · Bluetooth 5.4'), ('Luminosité', '400 nits (450 nits en 85″)'), ('Couleurs', '93 % DCI-P3')],
    sizes={'43': S((956, 559, 72), (956, 600, 185), '6,6', '6,7', '200 × 100'),
           '50': S((1111, 646, 68.7), (1111, 697, 280), '8,7', '8,9', '300 × 300'),
           '55': S((1224, 708, 69.5), (1224, 763, 274), '10,5', '10,7', '300 × 300'),
           '65': S((1444, 831, 69.5), (1444, 893, 320), '15,8', '16', '400 × 300'),
           '75': S((1666, 958, 69.5), (1666, 1035, 347), '22,9', '23,2', '400 × 400'),
           '85': S((1889.6, 1086, 63), (1889.6, 1152, 372), '30,3', '31', '600 × 400')}))

# Samsung M90H (Mini LED, 2026), 100 pouces (seule taille proposée sur samsung.com/fr)
build(SRC, dict(slug='samsung-m90h', name='M90H', brand='Samsung', tech='Mini LED', techfull='Mini LED', os='Tizen',
                hz='100 Hz natif', rows=[
    ('Fréquence', '100 Hz natif · VRR jusqu’à 144 Hz · DLG 240 Hz'), ('Plateforme', 'Tizen'), ('Processeur', 'NQ4 AI Gen2'),
    ('HDR', 'Mini LED HDR+ · HDR10+ · Auto HDR Remastering'),
    ('HDMI', '3 ports HDMI (4K 144 Hz sur HDMI 1, 2 et 3) · eARC · AMD FreeSync Premium · ALLM'), ('USB', '2 × USB-A'),
    ('Son', '20 W RMS · 2 canaux · OTS Lite · Q-Symphony'),
    ('Connectivité', 'Wi-Fi 5 · Bluetooth 5.3 · Ethernet · sortie audio optique · AirPlay · Google Cast')],
    sizes={'100': S((2226.5, 1278.1, 78.3), (2226.5, 1320.5, 383.9), '42,5', '43,5', '600 × 400')}))
