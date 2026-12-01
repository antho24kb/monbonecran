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
WIFI5='Wi-Fi 802.11ax (2×2, double bande) · Bluetooth 5.2'
WIFIAC='Wi-Fi 802.11ac (2×2, double bande) · Bluetooth 5.2'
H25='4 entrées HDMI (HDMI 1 et 2 en HDMI 2.1, 48 Gbps, jusqu\'à 4K 144 Hz · HDMI 3 et 4 en HDMI 2.0) · eARC sur HDMI 2'
HQ='4 entrées HDMI · HDMI 2.1 · eARC sur HDMI 2 · ALLM · HDMI VRR · AMD FreeSync Premium'
model(name='OLED950',slug='philips-oled950',tech='OLED+',techfull='OLED+ (OLED META 3 couches)',sizeslabel='Tailles relevées',hz='120 Hz natif · VRR jusqu\'à 144 Hz',cpu='P5 AI Dual Picture Engine',
 hdr='Dolby Vision, HDR10, HDR10+ Adaptive, HLG',hdmi=H25,usb='2 × USB',snd='70 W RMS (4 × 10 W + 30 W)',conn=WIFI5,osn='Google TV',extra=[('Ambilight','4 côtés')],
 sizes={'65':S('1444x831x65','1444x843x290','23.7','24.02','300 × 300'),
 '77':S('1712x991x67','1712x1011x310','33.8','34.25','400 × 300')})
model(name='MLED910',slug='philips-mled910',tech='QD Mini LED',techfull='QD Mini-LED (panneau QLED LCD)',sizeslabel='Tailles relevées',hz='120 Hz natif · VRR 144 Hz',cpu='P5 Perfect Picture Engine',
 hdr='HDR10+ compatible, Dolby Vision, HLG',hdmi=HQ,usb='2 × USB',snd='40 W RMS (4 × 10 W)',conn=WIFIAC,osn='Titan OS',extra=[('Ambilight','3 côtés')],
 sizes={'55':S('1226x719x65','1226x778x280','11.54','11.94','300 × 200'),
 '65':S('1446x841x66','1446x901x322','15.94','16.41','300 × 300'),
 '75':S('1668x966x66','1668x1025x354','23','23.61','300 × 300'),
 '85':S('1894x1099x96','1894x1160x393','44.93','45.88','600 × 400')})
model(name='The One PUS9000',slug='philips-the-one-pus9000',tech='QLED',techfull='QLED',sizeslabel='Tailles relevées',hz='144 Hz natif · VRR 144 Hz',cpu='P5 Perfect Picture Engine',
 hdr='Dolby Vision, HDR10+ compatible, HLG',hdmi=HQ,usb='2 × USB',snd='40 W RMS (4 × 10 W) sur le 55 et le 65″ · 50 W RMS sur le 75 et le 85″',conn=WIFIAC,osn='Titan OS',extra=[('Ambilight','3 côtés')],
 sizes={'55':S('1231x721x82','1231x780x257','15.12','17.62','200 × 300',snd='40 W RMS'),
 '65':S('1451x844x84','1451x905x285','23.86','26.09','300 × 300',snd='40 W RMS (4 × 10 W)'),
 '75':S('1670x972x85','1670x992x332','29.48','30','300 × 300',snd='50 W RMS'),
 '85':S('1894x1097x96.2','1894x1136x380','54','56','600 × 400',snd='50 W RMS')})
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
    s=re.sub(r'<tbody>.*?</tbody>',lambda _:rows(m,z),s,flags=re.S); s=s.replace('2026','2025')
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
    anc='    "Philips OLED811 2026": "/fiches/philips-oled811/",'
    assert anc in s
    s=s.replace(anc,f'    "Philips {m["name"]} 2025": "/fiches/{m["slug"]}/",\n'+anc,1)
open(f'{R}/index.html','w',encoding='utf-8').write(s)
for m in M:
    p=f'{R}/reglages/{m["slug"]}/index.html'
    if not os.path.isfile(p): print('pas de réglages',m['slug']); continue
    s=open(p,encoding='utf-8').read()
    if f'/fiches/{m["slug"]}/' in s: print('déjà',m['slug']); continue
    assert '<p class="lvl"' in s,m['slug']
    s=s.replace('<p class="lvl"',f'<p><a class="cta" href="/fiches/{m["slug"]}/">Voir la fiche technique du Philips {m["name"]}</a></p>\n<p class="lvl"',1)
    open(p,'w',encoding='utf-8').write(s)
