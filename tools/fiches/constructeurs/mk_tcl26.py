"""TCL 2026 : C79L, C89L, V6D, P89L, RM9L, C6K Pro / C69K Pro. Fiches complètes (principale + pages par taille), clonées depuis philips-oled811.
Valeurs relevées le 2 déc. 2026 (aperçus et fiches revendeurs transmis par Antho, recoupés avec tcl.com/fr). « — » si divergent ou non publié.
Usage : python3 tools/fiches/constructeurs/mk_tcl26.py  (depuis la racine du dépôt)"""
import sys
sys.path.insert(0, 'tools/fiches/constructeurs')
from clone26 import build

SRC = dict(slug='philips-oled811', name='OLED811', brand='Philips', size='65', tech='OLED', os='Titan OS')

def mm(v):  # '122,6 × 71,1 × 5,7' (cm) -> '1 226 × 711 × 57' (mm)
    out = []
    for p in v.split('×'):
        n = round(float(p.strip().replace(',', '.')) * 10)
        out.append(f'{n:,}'.replace(',', ' '))
    return ' × '.join(out)

def S(sd, ad, ps, pa, vesa):
    return (mm(sd), mm(ad), ps, pa, vesa)

HDR = 'Dolby Vision IQ, Dolby Vision Gaming, HDR10+, HDR10, HLG · IMAX Enhanced'

build(SRC, dict(slug='tcl-c79l', name='C79L', brand='TCL', tech='Mini LED', techfull='QD-Mini LED ; QLED', os='Google TV', hz='144 Hz natif', rows=[
    ('Fréquence', '144 Hz natif · VRR 48 à 144 Hz en 4K · jusqu’à 288 Hz en Full HD (DLG) sur HDMI 1 et 2'), ('Plateforme', 'Google TV'),
    ('HDR', HDR), ('HDMI', '4 entrées HDMI · 2 × HDMI 2.1 (4K 144 Hz, VRR 288 Hz, ALLM, FreeSync Premium Pro) · 2 × HDMI 2.0 (eARC sur un port)'),
    ('USB', '1 × USB 3.0'), ('Son', 'Bang & Olufsen'), ('Connectivité', 'Wi-Fi 5 · Bluetooth 5.4 · Ethernet · AirPlay 2 · HomeKit'),
    ('Luminosité HDR', 'Jusqu’à 3 000 nits'), ('Dalle', 'CSOT HVA 2.0 Pro')],
    sizes={'55': S('122,6 × 71,1 × 5,7', '122,6 × 76,0 × 27,1', '13,3', '14,5', '300 × 300'),
           '65': S('144,4 × 83,2 × 5,6', '144,4 × 86,9 × 36,9', '18', '19,9', '300 × 300'),
           '75': S('166,6 × 96,0 × 5,7', '166,6 × 99,5 × 36,7', '24,6', '26,6', '300 × 300'),
           '85': S('188,8 × 108,4 × 5,8', '188,8 × 112,4 × 37,9', '34,1', '36,6', '600 × 400'),
           '98': S('218,0 × 124,7 × 6,1', '218,0 × 128,5 × 42,0', '53,8', '54,8', '600 × 500')}))

build(SRC, dict(slug='tcl-c89l', name='C89L', brand='TCL', tech='Mini LED', techfull='QD-Mini LED ; QLED', os='Google TV', hz='144 Hz natif', rows=[
    ('Fréquence', '144 Hz natif · VRR 48 à 144 Hz en 4K · jusqu’à 288 Hz en Full HD (DLG)'), ('Plateforme', 'Google TV'),
    ('HDR', HDR), ('HDMI', '4 entrées HDMI · HDMI 2.1 (4K 144 Hz, VRR, ALLM, FreeSync Premium Pro) · répartition 2.1 / 2.0 sur le 55″ : —'),
    ('USB', '2 × USB (USB 3.0 + USB 2.0)'), ('Son', 'Bang & Olufsen'), ('Connectivité', 'Wi-Fi 6 · Bluetooth 5.4 · Ethernet · AirPlay 2 · HomeKit'),
    ('Luminosité HDR', 'De 5 000 à 6 000 nits selon la taille'), ('Dalle', 'CSOT Ultra WHVA 2.0')],
    sizes={'55': S('122,6 × 71,0 × 5,6', '122,6 × 76,0 × 27,0', '13,3', '14,5', '—'),
           '65': S('143,4 × 82,4 × 5,0', '143,4 × 86,0 × 36,8', '21,1', '23,1', '—'),
           '75': S('165,8 × 94,9 × 5,1', '165,8 × 98,6 × 36,8', '28,4', '30,4', '—'),
           '85': S('188,0 × 107,3 × 5,3', '188,0 × 111,2 × 37,9', '34,1', '36,6', '—'),
           '98': S('216,6 × 123,6 × 5,4', '216,6 × 127,2 × 42,0', '—', '—', '—')}))

V = lambda sd, ad, ps, pa: S(sd, ad, ps, pa, '200 × 200')
build(SRC, dict(slug='tcl-v6d', name='V6D', brand='TCL', tech='LED', techfull='LED', os='Google TV', hz='60 Hz natif', rows=[
    ('Fréquence', '60 Hz natif'), ('Plateforme', 'Google TV'), ('HDR', 'HDR10, HLG'), ('HDMI', '3 entrées HDMI · eARC'), ('USB', '1 × USB')],
    sizes={'50': V('111,1 × 64,4 × 7,0', '111,1 × 68,4 × 25,4', '7,21', '7,31'),
           '55': V('122,6 × 71,1 × 7,2', '122,6 × 75,0 × 25,5', '9,0', '9,2'),
           '65': V('144,6 × 83,3 × 7,3', '144,6 × 87,8 × 30,0', '12,2', '12,3')}))

build(SRC, dict(slug='tcl-p89l', name='P89L', brand='TCL', tech='QLED', techfull='QLED ; QD-Mini LED', os='Google TV', hz='144 Hz natif', rows=[
    ('Fréquence', '144 Hz natif · jusqu’à 288 Hz en Full HD (DLG) sur HDMI 1 et 2'), ('Plateforme', 'Google TV'),
    ('Processeur', 'AiPQ Pro · MediaTek MT9653'), ('HDR', 'Dolby Vision IQ, HDR10+, HDR10, HLG'),
    ('HDMI', '4 entrées HDMI 2.1 (4K 144 Hz, VRR, FreeSync Premium, ALLM, eARC)'), ('USB', '1 × USB 3.0'),
    ('Son', 'Onkyo 2.0 · 20 W (55″) · Onkyo 2.1 · 35 W (65″) · 40 W (75 et 85″) · Dolby Atmos, DTS:X'),
    ('Connectivité', 'Wi-Fi 5 · Bluetooth 5.4 · Ethernet · AirPlay 2 · Chromecast intégré'),
    ('Zones de gradation', 'Jusqu’à 112 (85″) · 512 (98″)'), ('Luminosité', '450 nits typique · pic de 1 000 nits (98″)')],
    sizes={'55': S('122,4 × 70,8 × 7,0', '122,4 × 77,0 × 29,2', '11,0', '11,3', '300 × 300'),
           '65': S('144,4 × 83,1 × 7,0', '144,4 × 89,3 × 29,5', '16,9', '17,2', '400 × 300'),
           '75': S('166,6 × 95,8 × 7,0', '166,6 × 102,8 × 34,3', '23,6', '24,0', '400 × 400'),
           '85': S('189,0 × 108,6 × 6,3', '189,0 × 115,2 × 37,2', '30,3', '31,0', '600 × 400'),
           '98': S('217,8 × 124,7 × 6,4', '217,8 × 128,5 × 42,0', '51,8', '52,8', '600 × 500')}))

build(SRC, dict(slug='tcl-rm9l', name='RM9L', brand='TCL', tech='RGB Mini LED', techfull='RGB Mini LED ; WHVA 2.0 Ultra', os='Google TV', hz='144 Hz natif', rows=[
    ('Fréquence', '144 Hz natif · VRR 48 à 144 Hz en 4K · jusqu’à 288 Hz en Full HD (DLG)'), ('Plateforme', 'Google TV'),
    ('Processeur', 'TSR AiPQ Processor · MediaTek MT9655+'), ('HDR', HDR),
    ('HDMI', '4 entrées HDMI 2.1 (4K 144 Hz, VRR, ALLM) · eARC'), ('USB', '2 × USB (USB 3.0 + USB 2.0)'),
    ('Son', 'Bang & Olufsen · Dolby Atmos, DTS:X'), ('Connectivité', 'Wi-Fi 6 · Bluetooth 5.4 · Ethernet · AirPlay 2 · HomeKit'),
    ('Zones de gradation', '8 736 (85″) · 11 520 (98″) · 16 848 (115″)'), ('Luminosité HDR', 'Jusqu’à 4 000 nits (85″) · 6 000 nits (98″) · 9 000 nits (115″)')],
    sizes={'85': S('188,0 × 107,5 × 3,5', '188,0 × 112,0 × 38,0', '50,4', '51,8', '600 × 400'),
           '98': S('216,8 × 123,0 × 3,5', '216,8 × 128,3 × 42,0', '63,7', '65,3', '600 × 400'),
           '115': S('256,6 × 147,1 × 5,7', '256,6 × 150,8 × 44,5', '98,3', '99,8', '1000 × 600')}))

C6 = lambda sd, ad, ps, pa, v: S(sd, ad, ps, pa, v)
build(SRC, dict(slug='tcl-c6k-pro', name='C6K Pro', brand='TCL', tech='QLED', techfull='QD-Mini LED ; QLED', os='Google TV', hz='144 Hz natif', rows=[
    ('Fréquence', '144 Hz natif · VRR 48 à 144 Hz en 4K · jusqu’à 240 Hz (55 et 65″) ou 288 Hz (75 et 85″) en Full HD (DLG)'), ('Plateforme', 'Google TV'),
    ('Processeur', 'AiPQ · MediaTek MT9653'), ('HDR', 'Dolby Vision IQ, HDR10+, HDR10, HLG · IMAX Enhanced'),
    ('HDMI', '4 entrées HDMI (4K 144 Hz, VRR, ALLM, eARC) · répartition HDMI 2.1 / 2.0 : —'), ('USB', '1 × USB 3.0 (2 ports selon la taille)'),
    ('Son', 'Onkyo 2.1 · 40 W · Dolby Atmos, DTS:X'), ('Connectivité', 'Wi-Fi 5 · Bluetooth 5.4 · Ethernet · AirPlay 2 · HomeKit'),
    ('Zones de gradation', '180 (55″) · 242 (65″) · 312 (75″) · 420 (85″)'), ('Luminosité HDR', 'Jusqu’à 1 000 nits'),
    ('Référence revendeur', 'C69K Pro')],
    sizes={'55': C6('122,8 × 71,0 × 5,6', '122,8 × 76,0 × 27,0', '12,8', '14,0', '300 × 300'),
           '65': C6('144,7 × 83,2 × 5,6', '144,7 × 86,9 × 36,9', '17,0', '18,9', '300 × 300'),
           '75': C6('167,0 × 96,0 × 5,7', '167,0 × 99,0 × 36,9', '23,0', '24,9', '300 × 300'),
           '85': C6('189,0 × 108,6 × 5,8', '189,0 × 112,6 × 37,9', '33,6', '36,1', '600 × 400')}))
