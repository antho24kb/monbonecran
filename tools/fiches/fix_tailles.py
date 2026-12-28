#!/usr/bin/env python3
"""Fiches principales : tableau « Dimensions, poids et VESA par taille » (23/12/2026).

Lit les pages /fiches/<modèle>/<taille>/ et résume, dans la fiche principale, les dimensions avec pied,
le poids avec pied et la norme VESA de chaque taille. Aucune valeur calculée ni devinée : « — » si la page de la
taille ne la donne pas. Placé après « Caractéristiques principales », entre <!-- tailles:debut --> et
<!-- tailles:fin -->, remplacé à chaque passage. Idempotent. Usage : python3 tools/fiches/fix_tailles.py
"""
import glob, html, os, re

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
txt = lambda s: html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s))).strip()
lire = lambda p: open(os.path.join(R, p), encoding='utf-8', newline='').read()
STYLE = '<style>#tailles .tw{overflow-x:auto}#tailles th,#tailles td{width:auto;padding:11px 6px 11px 0;font-size:15px}#tailles thead th{font-size:13px;vertical-align:bottom}#tailles tbody th{white-space:nowrap;font-size:15px}#tailles tbody a{display:inline-block;padding:6px 0;margin:-6px 0}</style>'


def lignes(s):
    return {txt(a): txt(b) for a, b in re.findall(r'<tr[^>]*>\s*<t[hd][^>]*>(.*?)</t[hd]>\s*<td[^>]*>(.*?)</td>\s*</tr>', s, re.S)}


def avec_pied(v, unite):
    """Partie « avec pied » d'une valeur du type « … sans pied · … avec pied », sans l'unité."""
    for x in (v or '').split(' · '):
        if x.endswith('avec pied'):
            x = x[:-len('avec pied')].strip()
            return x[:-len(unite)].strip() if x.endswith(unite) else x
    return ''


def main():
    n = pages = vides = 0
    for f in sorted(glob.glob(R + '/fiches/*/index.html')):
        m = f.split(os.sep)[-2]
        z = sorted((d for d in os.listdir(os.path.dirname(f)) if d.isdigit() and os.path.isfile(os.path.join(os.path.dirname(f), d, 'index.html'))), key=int)
        s = o = lire('fiches/%s/index.html' % m)
        s = re.sub(r'<!-- tailles:debut -->.*?<!-- tailles:fin -->', '', s, flags=re.S)
        if z and '<h2>Caractéristiques principales</h2>' in s:
            L = []; ok = False; pied2 = False; mur = False
            for t in z:
                r = lignes(lire('fiches/%s/%s/index.html' % (m, t)))
                d = avec_pied(r.get('Dimensions'), 'mm'); p = avec_pied(r.get('Poids'), 'kg'); v = r.get('VESA', ''); v = v[:-2].strip() if v.endswith('mm') else ''
                ok = ok or bool(d or p or v); mur = mur or bool(v); pied2 = pied2 or '/' in d or ' ou ' in d; vides += (not d) + (not p) + (not v)
                L.append('<tr><th scope="row"><a href="/fiches/%s/%s/">%s″</a></th><td>%s</td><td>%s</td><td>%s</td></tr>' % (m, t, t, re.sub(r'(?<=\d) (?=\d{3})', '&nbsp;', html.escape(d)).replace(' × ', ' ×&nbsp;') or '—', html.escape(p) + '&nbsp;kg' if p else '—', html.escape(v).replace(' × ', '&nbsp;×&nbsp;') or '—'))
            if ok:
                b = ('<!-- tailles:debut -->' + STYLE + '<section class="card" id="tailles"><h2>Dimensions, poids et VESA par taille</h2><div class="tw"><table><thead><tr><th scope="col">Taille</th><th scope="col">Dimensions (mm)</th><th scope="col">Poids</th><th scope="col">VESA (mm)</th></tr></thead><tbody>'
                     + ''.join(L) + '</tbody></table></div><p class="note">Largeur × hauteur × profondeur, avec le pied.' + (' Deux hauteurs : le pied se règle.' if pied2 else '') + (' «\u00a0—\u00a0»\u00a0: valeur non précisée.' if any('—' in x for x in L) else '')
                     + ' Pour un meuble, comparez la largeur.' + (' Pour un mur, votre support doit accepter la norme VESA indiquée.' if mur else '') + '</p></section><!-- tailles:fin -->')
                i = s.index('</section>', s.index('<h2>Caractéristiques principales</h2>')) + len('</section>')
                s = s[:i] + b + s[i:]; pages += 1
        if s != o: open(f, 'w', encoding='utf-8', newline='').write(s); n += 1
    print('fiches avec tableau', pages, '| modifiées', n, '| cases vides', vides)


if __name__ == '__main__':
    main()
