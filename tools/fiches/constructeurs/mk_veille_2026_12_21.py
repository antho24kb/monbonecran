"""Veille nouveaux téléviseurs du 21 déc. 2026 : LG NanoCell NU80, NU85 et NU8E (2026). Fiches clonées depuis lg-qned8e-2026 (philips-oled811 porte désormais le gabarit des fiches de l'accueil : photo, « L'essentiel »).
Source officielle : « Toutes les caractéristiques » des pages produit lg.com/fr (catégorie nanocell), relevées le 21/12/2026.
Tailles relevées : NU80 43/50/55/85 (43/50NU800B6LC, 55/85NU800B6LA), NU85 55/75/85 (NU850B6LA), NU8E 43/50/65/75/85 (NU8E0B3LA).
Non relevées faute de caractéristiques publiées (liste vide ou sans dimensions) : NU80 65/75, NU85 43/50/65, NU8E 55.
Usage : python3 tools/fiches/constructeurs/mk_veille_2026_12_21.py  (depuis la racine du dépôt)
Ne pas importer d'ancien mk_veille_*.py (il réécrirait des pages déjà publiées)."""
import sys
sys.path.insert(0, 'tools/fiches/constructeurs')
from clone26 import build
SRC = dict(slug='lg-qned8e-2026', name='QNED8E', brand='LG', size='75', tech='QNED Mini LED', os='webOS 26')

ROWS = [('Fréquence', '60 Hz natif · VRR jusqu’à 60 Hz'), ('Rétroéclairage', 'Direct'),
        ('Plateforme', 'webOS 26'), ('Processeur', 'Alpha 7 AI 4K Gen9'), ('HDR', 'HDR10, HLG'),
        ('HDMI', '3 ports HDMI · eARC (HDMI 2) · ALLM'), ('USB', '1 × USB 2.0'), ('Son', '20 W · 2.0 canaux'),
        ('Connectivité', 'Wi-Fi 5 · Bluetooth 5.3 · Ethernet')]

def fiche(slug, name, sizes):
    build(SRC, dict(slug=slug, name=name, brand='LG', tech='LED NanoCell', techfull='LED NanoCell 4K', os='webOS 26',
                    hz='60 Hz natif', rows=ROWS, sizes=sizes))

fiche('lg-nanocell-nu80-2026', 'NanoCell NU80', {
    '43': ('957 × 560 × 67,8', '957 × 626 × 251', '5,6', '5,7', '200 × 200'),
    '50': ('1 110 × 646 × 67,8', '1 110 × 711 × 251', '7,1', '7,2', '200 × 200'),
    '55': ('1 226 × 709 × 73,7', '1 226 × 778 × 292', '8,8', '9', '200 × 100'),
    '85': ('1 890 × 1 081 × 80,4', '1 890 × 1 154 × 422', '26,1', '26,9', '500 × 400')})

fiche('lg-nanocell-nu85-2026', 'NanoCell NU85', {
    '55': ('1 228 × 715 × 70,8', '1 228 × 776 × 230', '9,5', '9,6', '300 × 200'),
    '75': ('1 669 × 963 × 72,1', '1 669 × 1 026 × 361', '22,1', '22,5', '300 × 300'),
    '85': ('1 890 × 1 088 × 72,4', '1 890 × 1 148 × 362', '29,6', '30,3', '400 × 400')})

fiche('lg-nanocell-nu8e-2026', 'NanoCell NU8E', {
    '43': ('959 × 563 × 70,8', '959 × 618 × 200', '6,4', '6,5', '300 × 200'),
    '50': ('1 112 × 649 × 70,8', '1 112 × 711 × 230', '8,2', '8,3', '300 × 200'),
    '65': ('1 447 × 838 × 70,8', '1 447 × 901 × 269', '13,9', '14,1', '300 × 200'),
    '75': ('1 669 × 963 × 72,1', '1 669 × 1 026 × 361', '22,1', '22,5', '300 × 300'),
    '85': ('1 890 × 1 088 × 72,4', '1 890 × 1 148 × 362', '29,6', '30,3', '400 × 400')})
