import re,os
R='/home/claude/release-bplus-v3'
def f(x):
    s=f'{x:,.1f}'.replace(',', ' ').replace('.',','); return s[:-2] if s.endswith(',0') else s
def d(t):  # "1441x826x45.1" -> "1 441 × 826 × 45,1"
    out=[]
    for v in t.split('x'):
        if '/' in v: out.append('/'.join(f(float(q)) if float(q)<1000 else f'{int(float(q)):,}'.replace(',',' ') for q in v.split('/')))
        else:
            x=float(v); out.append(f'{int(x):,}'.replace(',',' ') if x==int(x) else str(x).replace('.',','))
    return ' × '.join(out)
M=[]
def model(**k): M.append(k)
def S(sp,ap,ws,wa,vesa,**o): return dict(sp=sp,ap=ap,ws=ws,wa=wa,vesa=vesa,**o)
WIFI='Wi-Fi 802.11ax (2×2, double bande) · Bluetooth 5.4'
WIFI7='Wi-Fi 802.11ac (2×2, double bande) · Bluetooth 5.2'
H21='4 entrées HDMI 2.1 (48 Gbps, jusqu\'à 4K 165 Hz) · VRR sur toutes les entrées · eARC sur HDMI 3'
HD='HDR10, HDR10+, HDR10+ Adaptive, HLG, Dolby Vision IQ'
WF='Wi-Fi 802.11 a/b/g/n/ac (2,4 · 5 GHz) · Bluetooth'
model(name='U8N',slug='hisense-u8n',tech='Mini LED',techfull='Mini LED',sizeslabel='Tailles relevées',hz='144 Hz',cpu=None,
 hdr='4K HDR Immersive, HDR10+ Adaptive, HDR10+, HDR10, HLG, Dolby Vision IQ',hdmi='4 ports HDMI 2.1 (ALLM) · VRR 144 Hz et eARC sur HDMI 3, VRR 144 Hz sur HDMI 4',usb='1 × USB 2.0 · 1 × USB 3.0',snd='2 × 15 W + 20 W + 2 × 5 W',conn=WF,osn='VIDAA Smart OS',extra=[],
 sizes={'65':S('1449x843x57','1449x916x290','25.1','30.7','600 × 400'),
 '75':S('1671x968x56','1671x1044x340','34.9','41.3','600 × 400')})
model(name='U6N',slug='hisense-u6n',tech='Mini LED',techfull='Mini LED',sizeslabel='Tailles relevées',hz='60 Hz',cpu=None,
 hdr='4K HDR Immersive, HDR10+ Adaptive, HDR10+, HDR10, HLG, Dolby Vision IQ',hdmi='3 ports HDMI 2.1 (ALLM, VRR 60 Hz) · eARC sur HDMI 3',usb='2 × USB 2.0',snd='2 × 10 W',conn=WF,osn='VIDAA Smart OS',extra=[],
 sizes={'50':S('1117x647x77','1117x703x270','10.5','11','300 × 200'),
 '55':S('1232x711x76','1232x778x313','12.6','13.1','400 × 200'),
 '65':S('1451x836x75','1451x901x313','18.6','19.3','400 × 300')})
def rows(m,z):
    order=sorted(m['sizes'],key=int)
    allsz=m.get('sizes_all') or (', '.join(order[:-1])+' et '+order[-1]+' pouces')
    s=m['sizes'][z] if z else {}
    r=[('Technologie',m['techfull']),('Résolution',(s.get('res') if z else None) or m.get('res','4K UHD · 3 840 × 2 160')),
       (m['sizeslabel'] if z is None else 'Taille',allsz if z is None else z+' pouces'),('Fréquence',s.get('hz') or m['hz'])]
    r.append(('Plateforme',m['osn']))
    if m['cpu']: r.append(('Processeur',m['cpu']))
    hdmi=(s.get('hdmi') if z else None) or m['hdmi']
    if z and s.get('hz') and 'VRR' in hdmi and m['slug']=='hisense-ur9s': hdmi=hdmi.replace('VRR','VRR '+s['hz'])
    r+=[('HDR',s.get('hdr') or m['hdr']),('HDMI',hdmi),('USB',m['usb']),('Son',s.get('snd') or m['snd']),('Connectivité',m['conn'])]+m.get('extra',[])
    if z is None:
        if m.get('single'):
            a=m['sizes'][order[0]]
            r.append(('Dimensions',f'{d(a["sp"])} mm sans pied · {d(a["ap"])} mm avec pied'));r.append(('Poids',f'{f(float(a["ws"]))} kg sans pied · {f(float(a["wa"]))} kg avec pied'))
            if a['vesa']: r.append(('VESA',a['vesa']+' mm'))
        else:
            r.append(('Dimensions, poids, VESA','Selon la taille : '+' · '.join(f'<a href="/fiches/{m["slug"]}/{q}/">{q}″</a>' for q in order)))
    else:
        r.append(('Dimensions',f'{d(s["sp"])} mm sans pied · {d(s["ap"])} mm avec pied'))
        r.append(('Poids',f'{f(float(s["ws"]))} kg sans pied · {f(float(s["wa"]))} kg avec pied'))
        if s['vesa']: r.append(('VESA',s['vesa']+' mm'))
    return '<tbody>'+''.join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k,v in r)+'</tbody>'
def build(m,z):
    s=open('/home/claude/work/tpl_sony_'+('main' if z is None else 'size')+'.html',encoding='utf-8').read()
    s=s.replace('BRAVIA 3 II',m['name']).replace('sony-bravia-3-ii',m['slug']).replace('TV LED 4K',m.get('titledesc') or 'TV '+m['tech']+' 4K').replace('Google TV','VIDAA').replace('Sony','Hisense')
    s=re.sub(r'<tbody>.*?</tbody>',lambda _:rows(m,z),s,flags=re.S); s=s.replace('2026','2024')
    if z is not None: s=s.replace('/65/',f'/{z}/').replace('65 pouces',f'{z} pouces')
    if not os.path.isfile(f'{R}/reglages/{m["slug"]}/index.html'): s=re.sub(r'<p><a class="btn" href="/reglages/[^"]*">Voir les réglages du modèle</a></p>','',s)
    p=f'{R}/fiches/{m["slug"]}/'+('' if z is None else z+'/')+'index.html'
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf-8').write(s)
for m in M:
    build(m,None)
    if not m.get('single'):
        for z in (m.get('only') or m['sizes']): build(m,z)
sm=open(f'{R}/sitemap.xml',encoding='utf-8').read()
lines=''.join(f'  <url><loc>https://monbonecran.fr/fiches/{m["slug"]}/{z}/</loc></url>\n' for m in M if not m.get('single') for z in sorted(m.get('only') or m['sizes'],key=int))
a='  <url><loc>https://monbonecran.fr/fiches/samsung-qn70h/43/</loc></url>'
assert a in sm; sm=sm.replace(a,lines+a,1)
b='<url><loc>https://monbonecran.fr/fiches/sony-bravia-3-ii/</loc>'
assert b in sm
new=''.join(f'<url><loc>https://monbonecran.fr/fiches/{m["slug"]}/</loc><changefreq>monthly</changefreq><priority>0.7</priority></url>' for m in M if f'/fiches/{m["slug"]}/</loc>' not in sm)
sm=sm.replace(b,new+b,1); open(f'{R}/sitemap.xml','w',encoding='utf-8').write(sm)
# carte outil
s=open(f'{R}/index.html',encoding='utf-8').read()
for m in M:
    anc='    "Hisense UR8S 2026": "/fiches/hisense-ur8s/",'
    assert anc in s
    s=s.replace(anc,f'    "Hisense {m["name"]} 2024": "/fiches/{m["slug"]}/",\n'+anc,1)
open(f'{R}/index.html','w',encoding='utf-8').write(s)
for m in M:
    p=f'{R}/reglages/{m["slug"]}/index.html'
    if not os.path.isfile(p): print('pas de réglages',m['slug']); continue
    s=open(p,encoding='utf-8').read()
    if f'/fiches/{m["slug"]}/' in s: print('déjà',m['slug']); continue
    assert '<p class="lvl"' in s,m['slug']
    s=s.replace('<p class="lvl"',f'<p><a class="cta" href="/fiches/{m["slug"]}/">Voir la fiche technique du Hisense {m["name"]}</a></p>\n<p class="lvl"',1)
    open(p,'w',encoding='utf-8').write(s)
