"""Veille nouveaux téléviseurs du 14 déc. 2026 : LG QNED7E et QNED8E (2026). Fiches clonées depuis philips-oled811.
Source officielle : « Toutes les caractéristiques » des pages produit lg.com/fr, relevées le 14/12/2026
(75/85QNED7EB3A, 75/85QNED8EB3A). Les pages 43/50/55/65QNED7EB3C ne publient pas encore de caractéristiques :
ces tailles ne sont pas relevées. « — » quand la valeur n'est pas publiée.
Usage : python3 tools/fiches/constructeurs/mk_veille_2026_12_14.py  (depuis la racine du dépôt)"""
import sys
sys.path.insert(0, 'tools/fiches/constructeurs')
from clone26 import build
SRC = dict(slug='philips-oled811', name='OLED811', brand='Philips', size='65', tech='OLED', os='Titan OS')

COMMUN = [('Plateforme', 'webOS 26'), ('Processeur', 'Alpha 7 AI 4K Gen9'), ('HDR', 'HDR10, HLG'),
          ('HDMI', '3 ports HDMI · eARC · ALLM'), ('USB', '1 × USB 2.0'), ('Son', '20 W · 2.0 canaux')]

build(SRC, dict(slug='lg-qned7e-2026', name='QNED7E', brand='LG', tech='QNED Mini LED', techfull='QNED Mini LED', os='webOS 26',
                hz='60 Hz natif', rows=[('Fréquence', '60 Hz natif · VRR jusqu’à 60 Hz')] + COMMUN +
                [('Connectivité', 'Wi-Fi 5 · Bluetooth 5.3')],
                sizes={'75': ('1 669 × 963 × 72,1', '1 669 × 1 026 × 361', '22,1', '22,5', '300 × 300'),
                       '85': ('1 890 × 1 088 × 72,4', '1 890 × 1 148 × 362', '29,6', '30,3', '400 × 400')}))

build(SRC, dict(slug='lg-qned8e-2026', name='QNED8E', brand='LG', tech='QNED Mini LED', techfull='QNED Mini LED (gamme QNED evo)', os='webOS 26',
                hz='60 Hz natif', rows=[('Fréquence', '60 Hz natif · VRR jusqu’à 60 Hz · Motion Booster 120')] + COMMUN +
                [('Connectivité', 'Wi-Fi 5 · Bluetooth 5.3 · Ethernet · sortie audio optique'),
                 ('Couleurs', 'Dynamic QNED Color Pro (volume de couleur 100 % certifié)')],
                sizes={'75': ('1 667 × 962 × 66,8', '1 667 × 1 059 (ou 1 011) × 390', '21,3', '23,7', '300 × 200'),
                       '85': ('1 889 × 1 087 × 67', '1 889 × 1 183 (ou 1 135) × 390', '27,9', '30,3', '400 × 400')}))
