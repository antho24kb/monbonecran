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
OS='VIDAA Smart OS'
WIFI='Wi-Fi 802.11 a/b/g/n/ac (2,4 et 5 GHz) · Bluetooth'
U='1 × USB 2.0 · 1 × USB 3.0'
VRR='VRR {v} Hz'
model(name='UR8S',slug='hisense-ur8s',tech='RGB Mini LED',techfull='RGB Mini LED',sizeslabel='Tailles relevées',hz='180 Hz',cpu='Hi-View Engine RGB',
 hdr='HDR10, HDR10+, HDR10+ Adaptive, 4K HDR Immersive, HLG, Dolby Vision',hdmi='4 entrées HDMI 2.1 · entrée 4K 120 Hz · VRR 180 Hz · ALLM · eARC (HDMI 3)',usb=U,snd='2 × 10 W + 20 W + 2 × 5 W · 2.1.2 · Dolby Atmos',conn=WIFI,osn=OS,
 sizes={'55':S('1226x714x52','1226x744x263','15','18.2','400 × 400'),'65':S('1446x837x52','1446x867x290','21','25','400 × 300'),
 '75':S('1668x963x52','1668x997x310','30.2','34.5','400 × 400'),'85':S('1890x1088x52','1890x1120x360','37.7','43.8','600 × 400'),
 '100':S('2228x1280x59','2228x1317x480','57.8','59.2','800 × 400',hdr='HDR10, HDR10+, HDR10+ Adaptive, 4K HDR Immersive, HLG, Dolby Vision 2')})
model(name='UR9S',slug='hisense-ur9s',tech='RGB Mini LED',techfull='RGB Mini LED',sizeslabel='Tailles relevées',hz='170 à 180 Hz selon la taille',cpu='Hi-View Engine RGB',
 hdr='HDR10, HDR10+, HDR10+ Adaptive, 4K HDR Immersive, HLG, Dolby Vision 2',hdmi='3 entrées HDMI 2.1 · entrée 4K 120 Hz · VRR · ALLM · eARC (HDMI 3)',usb='1 × USB-C · 1 × USB 2.0 · 1 × USB 3.0',
 snd='2 × 15 W + 2 × 10 W + 20 W + 2 × 10 W · 4.1.2 · Dolby Atmos',conn='Wi-Fi 802.11 a/b/g/n/ac/ax (2,4, 5 et 6 GHz) · Bluetooth',osn=OS,
 sizes={'65':S('1448x838x45','1448x914x290','24.4','29.2','400 × 400',hz='170 Hz'),'75':S('1670x963x46','1670x991x340','34.5','40','600 × 400',hz='180 Hz'),
 '85':S('1894x1092x47','1894x1121x360','47.4','52','600 × 400',hz='180 Hz')})
model(name='U7S Pro',slug='hisense-u7s-pro',tech='ULED Mini LED',techfull='ULED Mini LED',sizeslabel='Tailles relevées',hz='165 Hz',cpu=None,
 hdr='HDR10, HDR10+, HDR10+ Adaptive, HLG, Dolby Vision 2',hdmi='4 entrées HDMI 2.1 · entrée 4K 120 Hz · VRR 165 Hz · ALLM · eARC (HDMI 3)',usb=U,snd='2 × 10 W + 20 W + 2 × 5 W · 2.1.2 · Dolby Atmos',conn=WIFI,osn=OS,
 sizes={'65':S('1446x837x52','1446x867x290','19.6','23.4','400 × 300'),'85':S('1890x1088x52','1890x1120x360','34.6','40.5','600 × 400'),
 '100':S('2229x1282x82','2229x1317x480','62','63.5','800 × 400',snd='2 × 15 W + 20 W + 2 × 5 W · 2.1.2 · Dolby Atmos')})
model(name='U7SE',slug='hisense-u7se',tech='ULED Mini LED',techfull='ULED Mini LED',sizeslabel='Tailles annoncées',hz='144 Hz',cpu=None,
 hdr='HDR10, HDR10+, HDR10+ Adaptive, HLG, Dolby Vision IQ',hdmi='4 entrées HDMI 2.1 · entrée 4K 120 Hz · VRR 144 Hz (HDMI 3 et 4) · ALLM · eARC (HDMI 3)',usb=U,snd='2 × 10 W + 20 W · caisson de basses intégré · Dolby Atmos',conn=WIFI,osn=OS,
 sizes={'50':S('1110x648x59','1110x705x280','10.6','11.3','400 × 300'),'55':S('1226x715x59','1226x772x280','13.6','14.2','200 × 300'),
 '65':S('1445x837x59','1445x895x325','18.6','19.4','400 × 300'),'75':S('1668x963x58','1668x1024x325','26','27.5','500 × 400'),
 '85':S('1891x1087x66','1891x1150x370','28','34','600 × 400')})
model(name='E8S',slug='hisense-e8s',tech='ULED Mini LED',techfull='ULED Mini LED',sizeslabel='Tailles relevées',hz='144 Hz',cpu=None,
 hdr='HDR10, HDR10+, HDR10+ Adaptive, HLG, Dolby Vision IQ',hdmi='4 entrées HDMI 2.1 · VRR 144 Hz (HDMI 3 et 4) · ALLM · eARC (HDMI 3)',usb=U,snd='2 × 10 W + 20 W · caisson de basses intégré · Dolby Atmos',conn=WIFI,osn=OS,
 sizes={'55':S('1226x715x59','1226x772x280','13.5','14.1','200 × 300'),'65':S('1445x837x59','1445x895x325','18.3','19.1','400 × 300')})
model(name='E7S Pro',slug='hisense-e7s-pro',tech='Hi-QLED',techfull='Hi-QLED (rétroéclairage DLED)',sizeslabel='Tailles relevées',hz='144 Hz',cpu=None,
 hdr='HDR10, HDR10+, HDR10+ Adaptive, HLG, Dolby Vision IQ',hdmi='4 entrées HDMI 2.1 · entrée 4K 120 Hz · VRR 144 Hz (HDMI 3 et 4) · ALLM · eARC (HDMI 3)',usb=U,snd='2 × 10 W · Dolby Atmos',conn=WIFI,osn=OS,
 sizes={'50':S('1110x648x59','1110x688x247','10.1','10.3','400 × 300'),'55':S('1226x715x59','1226x756x298','12.2','12.4','200 × 300')})
model(name='E7S',slug='hisense-e7s',tech='Hi-QLED',techfull='Hi-QLED (rétroéclairage DLED)',sizeslabel='Tailles relevées',hz='60 Hz',cpu=None,
 hdr='HDR10, HDR10+, HLG, Dolby Vision IQ',hdmi='3 entrées HDMI 2.1 · VRR 60 Hz · ALLM · eARC (HDMI 3)',usb='2 ports USB 2.0',snd='2 × 10 W · Dolby Atmos',conn=WIFI,osn=OS,
 sizes={'43':S('963x562x79','963x612x238','5.9','6.1','200 × 300'),'55':S('1226x714x69','1226x750x298','9.3','9.5','200 × 400'),
 '65':S('1445x837x70','1445x874x298','12.6','12.8','400 × 200'),'85':S('1890x1087x75','1890x1135x430','26.9','27.8','500 × 400',snd='2 × 15 W · Dolby Atmos')})
model(name='A7S',slug='hisense-a7s',tech='Hi-QLED',techfull='Hi-QLED (rétroéclairage DLED)',sizeslabel='Tailles relevées',hz='60 Hz',cpu=None,
 hdr='HDR10, HDR10+, HLG, Dolby Vision IQ',hdmi='3 entrées HDMI 2.1 · VRR 60 Hz · ALLM · eARC (HDMI 3)',usb='2 ports USB 2.0',snd='2 × 10 W · Dolby Atmos',conn=WIFI,osn=OS,
 sizes={'55':S('1226x715x59','1226x772x280','13.5','14.1','200 × 300'),'65':S('1445x837x59','1445x895x325','18.3','19.1','400 × 300')})
model(name='A6S',slug='hisense-a6s',tech='LED',techfull='LED (rétroéclairage DLED)',sizeslabel='Tailles relevées',hz='60 Hz',cpu=None,
 hdr='HDR10, HDR10+ (décodé), HLG, Dolby Vision',hdmi='3 entrées HDMI 2.1 · VRR 60 Hz · ALLM · eARC (HDMI 3)',usb=U,snd='2 × 10 W · DTS Virtual:X',conn=WIFI,osn=OS,
 sizes={'43':S('963x562x79','963x606x221','5.9','6.1','200 × 300'),'50':S('1111x650x71','1111x703x274','8','8.2','200 × 400'),
 '55':S('1226x713x72','1226x768x274','9.3','9.5','200 × 400'),'65':S('1445x837x70','1445x896x300','12.6','12.8','400 × 200')})
model(name='CanvasTV S7',slug='hisense-canvastv-s7',tech='Canvas TV',techfull='Canvas TV (rétroéclairage DLED)',sizeslabel='Taille relevée',sizes_all='55 pouces',single=True,hz='144 Hz',cpu=None,
 hdr='HDR10, HDR10+, HDR10+ Adaptive, 4K HDR Immersive, HLG, Dolby Vision IQ',hdmi='4 entrées HDMI · VRR 144 Hz (HDMI 3 et 4) · ALLM · eARC (HDMI 3)',usb=U,snd='2 × 10 W + 2 × 8 W · DTS Virtual:X',conn=WIFI,osn=OS,
 sizes={'55':S('1231x719x30','1231x781x298','14.4','14.5','300 × 200')})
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
    r+=[('HDR',s.get('hdr') or m['hdr']),('HDMI',hdmi),('USB',m['usb']),('Son',s.get('snd') or m['snd']),('Connectivité',m['conn'])]
    if z is None:
        if m.get('single'):
            a=m['sizes'][order[0]]
            r.append(('Dimensions',f'{d(a["sp"])} mm sans pied · {d(a["ap"])} mm avec pied'));r.append(('Poids',f'{f(float(a["ws"]))} kg sans pied · {f(float(a["wa"]))} kg avec pied'));r.append(('VESA',a['vesa']+' mm'))
        else:
            r.append(('Dimensions, poids, VESA','Selon la taille : '+' · '.join(f'<a href="/fiches/{m["slug"]}/{q}/">{q}″</a>' for q in order)))
    else:
        r.append(('Dimensions',f'{d(s["sp"])} mm sans pied · {d(s["ap"])} mm avec pied'))
        r.append(('Poids',f'{f(float(s["ws"]))} kg sans pied · {f(float(s["wa"]))} kg avec pied'))
        r.append(('VESA',s['vesa']+' mm'))
    return '<tbody>'+''.join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k,v in r)+'</tbody>'
def build(m,z):
    s=open('/home/claude/work/tpl_sony_'+('main' if z is None else 'size')+'.html',encoding='utf-8').read()
    s=s.replace('BRAVIA 3 II',m['name']).replace('sony-bravia-3-ii',m['slug']).replace('TV LED 4K','TV '+m['tech']+' 4K').replace('Google TV','VIDAA').replace('Sony','Hisense')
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
s=re.sub(r'    "Hisense (116UXS|163MX|UR8S|UR9S|E8S) 2026": "/fiches/hisense/[a-z0-9-]+/",\n','',s)
names=[('116UXS','hisense-116uxs'),('163MX','hisense-163mx')]+[(m['name'],m['slug']) for m in M]
block=''.join(f'    "Hisense {n} 2026": "/fiches/{sl}/",\n' for n,sl in names)
anc='    "LG MRGB86 2026"'
assert anc in s; s=s.replace(anc,block+anc,1)
open(f'{R}/index.html','w',encoding='utf-8').write(s)
for m in M:
    p=f'{R}/reglages/{m["slug"]}/index.html'
    if not os.path.isfile(p): print('pas de réglages',m['slug']); continue
    s=open(p,encoding='utf-8').read()
    if f'/fiches/{m["slug"]}/' in s: print('déjà',m['slug']); continue
    assert '<p class="lvl"' in s,m['slug']
    s=s.replace('<p class="lvl"',f'<p><a class="cta" href="/fiches/{m["slug"]}/">Voir la fiche technique du Hisense {m["name"]}</a></p>\n<p class="lvl"',1)
    open(p,'w',encoding='utf-8').write(s)
