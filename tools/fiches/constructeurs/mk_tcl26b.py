"""TCL 2026 (suite) : P8L, P6L, S5L, A400, A400 Pro NXTVISION, A400U. Fiches complètes clonées depuis philips-oled811.
Valeurs relevées le 2 déc. 2026 (aperçus Google et fiches revendeurs transmis par Antho, recoupés avec tcl.com/fr). « — » si non publié.
Usage : python3 tools/fiches/constructeurs/mk_tcl26b.py  (depuis la racine du dépôt, après mk_tcl26.py)"""
import sys
sys.path.insert(0, 'tools/fiches/constructeurs')
from clone26 import build
from mk_tcl26 import SRC, S, mm  # noqa (mk_tcl26 se réexécute : idempotent)

FHD = dict(res='Full HD · 1 920 × 1 080', rshort='Full HD', rlong='Full HD')
CONN = 'Wi-Fi 5 · Bluetooth 5.4 · Ethernet · AirPlay 2 · HomeKit · Chromecast intégré'

build(SRC, dict(slug='tcl-p8l', name='P8L', brand='TCL', tech='Mini LED', techfull='Mini LED ; QLED', os='Google TV', hz='144 Hz natif', rows=[
    ('Fréquence', '144 Hz natif · VRR jusqu’à 288 Hz en Full HD (DLG) sur HDMI 1 et 2'), ('Plateforme', 'Google TV'),
    ('HDR', 'Dolby Vision IQ, HDR10+, HDR10, HLG · IMAX Enhanced'),
    ('HDMI', '4 entrées HDMI 2.1 (4K 144 Hz, VRR, FreeSync Premium, ALLM, eARC)'), ('USB', '1 × USB 3.0'),
    ('Son', 'Onkyo 2.1 · Onkyo 2.0 en 55″'), ('Connectivité', 'Wi-Fi 5 · Bluetooth 5.4 · Ethernet · AirPlay 2')],
    sizes={'55': S('122,4 × 70,8 × 7,0', '122,4 × 77,0 × 29,2', '11,0', '11,3', '300 × 300'),
           '65': S('144,4 × 83,1 × 7,0', '144,4 × 89,3 × 29,5', '16,9', '17,2', '400 × 300'),
           '75': S('166,6 × 95,8 × 7,0', '166,6 × 102,8 × 34,3', '23,6', '24,0', '400 × 400'),
           '85': S('189,0 × 108,6 × 6,3', '189,0 × 115,2 × 37,2', '30,3', '31,0', '600 × 400'),
           '98': S('217,8 × 124,7 × 6,4', '217,8 × 128,5 × 42,0', '51,8', '52,8', '600 × 500')}))

build(SRC, dict(slug='tcl-p6l', name='P6L', brand='TCL', tech='LED', techfull='LED', os='Google TV', hz='60 Hz natif', rows=[
    ('Fréquence', '60 Hz natif · VRR 60 Hz · 120 Hz en Full HD (DLG)'), ('Plateforme', 'Google TV'), ('HDR', 'HDR10'),
    ('HDMI', '3 entrées HDMI · 1 × HDMI 2.1 (eARC, ALLM, VRR 60 Hz) + 2 × HDMI 2.0 (4K 60 Hz)'), ('USB', '2 × USB (USB 3.0 + USB 2.0)'),
    ('Son', 'Dolby Audio'), ('Connectivité', 'Wi-Fi 5 · Bluetooth 5.4 · Ethernet')],
    sizes={'55': S('122,6 × 71,1 × 7,2', '122,6 × 75,0 × 25,5', '9,0', '9,2', '200 × 200'),
           '65': S('144,6 × 83,3 × 7,3', '144,6 × 87,8 × 30,0', '12,2', '12,3', '200 × 200'),
           '75': S('166,7 × 95,9 × 7,4', '166,7 × 102,7 × 34,9', '18,0', '18,2', '300 × 300')}))

build(SRC, dict(slug='tcl-s5l', name='S5L', brand='TCL', tech='QLED', techfull='QLED', os='Android TV', hz='60 Hz natif', rows=[
    ('Fréquence', '60 Hz natif'), ('Plateforme', 'Android TV'), ('Processeur', 'MediaTek MT9221 · TCL IPQ 2.0'),
    ('HDR', 'HDR10'), ('HDMI', '2 entrées HDMI 1.4 (ARC, CEC)'), ('USB', '1 × USB 2.0'),
    ('Son', 'Dolby Audio'), ('Connectivité', 'Wi-Fi 4 · Bluetooth 5.0 · Ethernet · Chromecast intégré')],
    sizes={'32': S('71,5 × 42,2 × 7,5', '71,5 × 46,5 × 18,0', '3,16', '3,20', '100 × 100'),
           '40': S('89,2 × 50,7 × 7,7', '89,2 × 55,8 × 18,4', '4,58', '4,63', '100 × 100'),
           '43': S('95,4 × 55,4 × 7,7', '95,4 × 60,2 × 18,4', '5,03', '5,09', '100 × 100'),
           '50': S('111,1 × 64,4 × 7,0', '111,1 × 68,4 × 25,4', '7,21', '7,31', '200 × 200')}, **FHD))

LIFE = [('HDR', 'Dolby Vision IQ, HDR10+ Adaptive, HDR10, HLG'), ('Connectivité', CONN)]
A400 = {'55': S('122,8 × 71,0 × 4,0', '122,8 × 76,2 × 29,5', '13,4', '14,5', '400 × 400'),
        '65': S('144,6 × 83,3 × 4,0', '144,6 × 88,3 × 29,5', '17,7', '19,4', '400 × 400'),
        '75': S('166,8 × 95,9 × 4,0', '166,8 × 101,0 × 35,0', '24,6', '26,2', '400 × 400'),
        '85': S('189,2 × 108,5 × 4,2', '189,2 × 113,4 × 35,0', '32,5', '33,5', '600 × 400'),
        '98': S('218,0 × 125,0 × 4,5', '218,0 × 128,0 × 42,0', '52,7', '53,7', '600 × 400')}
HD4 = ('HDMI', '4 entrées HDMI · 2 × HDMI 2.1 (4K 144 Hz, VRR, FreeSync Premium Pro, ALLM, eARC) + 2 × HDMI 2.0 (4K 60 Hz)')
build(SRC, dict(slug='tcl-a400', name='A400', brand='TCL', tech='QLED', techfull='QLED', os='—', hz='Dolby Vision IQ', rows=[
    LIFE[0], HD4, ('USB', '1 × USB 3.0'), LIFE[1]], sizes=A400))
build(SRC, dict(slug='tcl-a400u', name='A400U', brand='TCL', tech='Mini LED', techfull='QD-Mini LED', os='—', hz='Dolby Vision IQ', rows=[
    LIFE[0], HD4, ('USB', '1 × USB 3.0'), LIFE[1], ('Luminosité', 'Jusqu’à 2 500 nits')], sizes=A400))
build(SRC, dict(slug='tcl-a400-pro', name='A400 Pro NXTVISION', brand='TCL', tech='QLED', techfull='QD-Mini LED ; QLED', os='—', hz='Dolby Vision IQ', rows=[
    LIFE[0], ('HDMI', '4 entrées HDMI · 2 × HDMI 2.1 (4K 144 Hz, VRR, ALLM, eARC) + 2 × HDMI 2.0 (4K 60 Hz) · 32″ : 4 × HDMI 2.0 (60 Hz)'),
    ('USB', '1 × USB 3.0 + 1 × USB 2.0 (32″ : 1 × USB 3.0)'), LIFE[1],
    ('Rétroéclairage', 'QLED sans gradation locale Mini LED en 32 et 43″ · dalle 60 Hz en 32″')],
    sizes={'32': S('73,2 × 43,0 × 4,0', '73,2 × 46,5 × 20,5', '3,16', '3,20', '100 × 100'),
           '43': S('96,6 × 56,0 × 4,0', '96,6 × 59,7 × 20,5', '7,50', '7,70', '100 × 100'),
           '55': S('123,4 × 71,0 × 4,0', '123,4 × 76,6 × 29,5', '13,0', '13,4', '400 × 400'),
           '65': S('145,2 × 83,3 × 4,0', '145,2 × 88,9 × 29,5', '17,6', '18,0', '400 × 400'),
           '75': S('167,4 × 95,9 × 4,0', '167,4 × 101,5 × 35,0', '24,5', '25,2', '400 × 400'),
           '85': S('189,8 × 108,5 × 4,2', '189,8 × 114,1 × 35,0', '34,8', '35,5', '600 × 400'),
           '98': S('218,8 × 125,0 × 4,5', '218,8 × 128,5 × 42,0', '52,7', '53,7', '600 × 400')}))
