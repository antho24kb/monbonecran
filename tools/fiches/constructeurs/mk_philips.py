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
model(name='OLED811',slug='philips-oled811',tech='OLED',techfull='OLED',sizeslabel='Tailles relevées',hz='120 Hz natif · VRR jusqu\'à 165 Hz',cpu='P5 AI Perfect Picture Engine',
 hdr='HDR10, HDR10+ compatible, HLG, Dolby Vision 2 Max',hdmi=H21.replace("(48 Gbps, jusqu'à 4K 165 Hz)", "(jusqu'à 4K 165 Hz, 48 Gbit/s sur HDMI 1 et 2)"),usb='2 × USB',snd='70 W RMS',conn=WIFI,osn='Titan OS',extra=[('Ambilight','3 côtés')],
 sizes={'48':S('1069x612x51','1069x685x239','13.55','16.27','300 × 300',snd='70 W RMS (4 × 10 W + 30 W)'),
 '55':S('1225x701x40','1225x774x239','14.9','17.59','300 × 300',snd='70 W RMS (4 × 10 W + 2 × 15 W)'),
 '65':S('1444x824x40','1444x896x287','20.09','23.32','300 × 300',snd='70 W RMS (4 × 10 W + 2 × 15 W)'),
 '77':S('1714x978x40','1714x1048x368','27.37','28.1','400 × 300',snd='70 W RMS (4 × 10 W + 2 × 15 W)')})
model(name='OLED911',slug='philips-oled911',tech='OLED+',techfull='OLED+ (Tandem WOLED)',sizeslabel='Tailles relevées',hz='120 Hz natif · VRR jusqu\'à 165 Hz',cpu='P5 AI Perfect Picture Engine',
 hdr='Dolby Vision 2 Max, HDR10+ compatible, HLG, HDR10',hdmi=H21,usb='2 × USB',snd='81 W RMS (6 × 8,5 W + 30 W) · Bowers & Wilkins',conn=WIFI,osn='Titan OS',extra=[('Ambilight','4 côtés')],
 sizes={'55':S('1225x742x45','1225x764x254','16.2','16.45','300 × 300'),
 '65':S('1443x865x45','1443x888x296','21.38','21.65','300 × 300'),
 '77':S('1714x1019x40','1714x1043x355','28.55','29.02','400 × 300')})
model(name='OLED761',slug='philips-oled761',tech='OLED',techfull='OLED',sizeslabel='Tailles relevées',hz='120 Hz natif',cpu='P5 AI Perfect Picture Engine',
 hdr='HDR10+ Adaptive, Dolby Vision, HLG, HGIG',hdmi='4 entrées HDMI · VRR, ALLM · FreeSync Premium · G-Sync compatible · eARC sur HDMI 2',usb='2 × USB',snd='20 W RMS (2 × 10 W)',conn=WIFI7,osn='Titan OS',extra=[('Ambilight','3 côtés')],
 sizes={'55':S('1228x702x58','1228x771x278','17.02','17.46','300 × 300'),
 '65':S('1449x826x58','1449x894x311','22.76','23.29','300 × 300'),
 '77':S('1714x978x40','1714x1048x368','27','27.8','400 × 300')})
def rows(m,z):
    order=sorted(m['sizes'],key=int)
    allsz=m.get('sizes_all') or (', '.join(order[:-1])+' et '+order[-1]+' pouces')
    s=m['sizes'][z] if z else {}
    r=[('Technologie',m['techfull']),('Résolution','4K UHD · 3 840 × 2 160'),
       (m['sizeslabel'] if z is None else 'Taille',allsz if z is None else z+' pouces'),('Fréquence',s.get('hz') or m['hz'])]
    r.append(('Plateforme',m['osn']))
    if m['cpu']: r.append(('Processeur',m['cpu']))
    hdmi=m['hdmi']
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
    s=s.replace('BRAVIA 3 II',m['name']).replace('sony-bravia-3-ii',m['slug']).replace('TV LED 4K','TV '+m['tech']+' 4K').replace('Google TV','Titan OS').replace('Sony','Philips')
    s=re.sub(r'<tbody>.*?</tbody>',lambda _:rows(m,z),s,flags=re.S)
    if z is not None: s=s.replace('/65/',f'/{z}/').replace('65 pouces',f'{z} pouces')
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
    old=f'    "Philips {m["name"]} 2026": "/fiches/philips/{m["name"].lower()}/",'
    assert old in s,m['name']
    s=s.replace(old,f'    "Philips {m["name"]} 2026": "/fiches/{m["slug"]}/",',1)
open(f'{R}/index.html','w',encoding='utf-8').write(s)
for m in M:
    p=f'{R}/reglages/{m["slug"]}/index.html'
    if not os.path.isfile(p): print('pas de réglages',m['slug']); continue
    s=open(p,encoding='utf-8').read()
    if f'/fiches/{m["slug"]}/' in s: print('déjà',m['slug']); continue
    assert '<p class="lvl"' in s,m['slug']
    s=s.replace('<p class="lvl"',f'<p><a class="cta" href="/fiches/{m["slug"]}/">Voir la fiche technique du Philips {m["name"]}</a></p>\n<p class="lvl"',1)
    open(p,'w',encoding='utf-8').write(s)
