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
# sizes: z -> dict(sp=sans pied, ap=avec pied, ws, wa, vesa, usb, snd)
def S(sp,ap,ws,wa,vesa,usb=None,snd=None): return dict(sp=sp,ap=ap,ws=ws,wa=wa,vesa=vesa,usb=usb,snd=snd)
model(name='OLED evo C6',slug='lg-oled-evo-c6',tech='OLED',techfull='OLED evo',sizeslabel='Tailles annoncées',sizes_all='42, 48, 55, 65, 77 et 83 pouces',
 hz='120 Hz natif (VRR jusqu\'à 165 Hz)',cpu='Alpha 11 AI 4K Gen3 (double moteur IA)',hdr='Dolby Vision, HDR10, HLG',
 hdmi='4 entrées HDMI · 4K 120 Hz · eARC · VRR · ALLM · QMS · QFT',usb=None,snd=None,conn='Wi-Fi 6E · Bluetooth 5.3',osn='webOS 26',
 sizes={'42':S('932x540x41.1','932x577x170','9.8','10.1','300 × 200'),
  '48':S('1071x620x46.9','1071x675x230','14.9','16.7','300 × 200',usb='3 ports USB 2.0 (non confirmé)' if False else None,snd='40 W · 2.2 canaux'),
  '55':S('1222x703x45.1','1222x757x230','14.1','15.9','300 × 200',snd='40 W · 2.2 canaux'),
  '65':S('1441x826x45.1','1441x880x230','16.6','18.4','300 × 200',usb='2 ports USB 2.0',snd='40 W · 2.2 canaux · Dolby Atmos'),
  '77':S('1711x982x47.1','1711x1035x267','23.5','27.0','300 × 200',snd='40 W · 2.2 canaux'),
  '83':S('1842x1055x52.9','1842x1096/1144x297','28.3','33.0','400 × 400',snd='40 W · 2.2 canaux')})
model(name='OLED evo G6',slug='lg-oled-evo-g6',tech='OLED',techfull='OLED evo',sizeslabel='Tailles annoncées',sizes_all='48, 55, 65, 77, 83 et 97 pouces',
 hz='120 Hz natif (VRR jusqu\'à 165 Hz ; 120 Hz maximum pour le 97 pouces)',cpu='Alpha 11 AI 4K Gen3 (double moteur IA)',hdr='Dolby Vision, HDR10, HLG',
 hdmi='4 entrées HDMI · 4K 120 Hz · eARC (HDMI 2) · VRR · ALLM · QMS · QFT',usb=None,snd=None,conn='Wi-Fi 6E · Bluetooth 5.3',osn='webOS 26',
 sizes={'55':S('1222x703x27.2','1222x742/787x263','16.8','22.1','300 × 200',usb='3 ports USB 2.0',snd='60 W · 4.2 canaux'),
  '65':S('1441x826x24.3','1441x865/910x263','22.0','27.3','300 × 300',usb='3 ports USB 2.0',snd='60 W · 4.2 canaux · Dolby Atmos')},only=['55','65'])
model(name='OLED B6',slug='lg-oled-b6',tech='OLED',techfull='OLED',sizeslabel='Tailles annoncées',sizes_all=None,
 hz='120 Hz natif (VRR jusqu\'à 120 Hz)',cpu='Alpha 8 AI 4K Gen3',hdr='Dolby Vision, HDR10, HLG',
 hdmi='4 entrées HDMI · 4K 120 Hz · eARC · VRR · ALLM · QMS · QFT',usb='1 port USB 2.0',snd='20 W · 2.0 canaux',conn='Wi-Fi 5 · Bluetooth 5.3',osn='webOS 26',
 sizes={'48':S('1070x620x45.9','1070x688x218','11.5','11.7','300 × 200'),'55':S('1228x708x45.9','1228x776x218','14.3','14.5','300 × 200'),
  '65':S('1449x832x45.9','1449x900x218','17.1','17.3','300 × 200',snd='20 W · 2.0 canaux · Dolby Atmos'),
  '77':S('1719x989x50.9','1719x1057x268','22.9','23.3','300 × 200'),'83':S('1842x1055x52.9','1842x1084/1144x300','26.7','27.7','400 × 400')})
model(name='QNED93',slug='lg-qned93-gamme-qned90',tech='QNED Mini LED',techfull='QNED Mini LED (Precision Dimming Pro)',sizeslabel='Tailles annoncées',sizes_all=None,
 hz='120 Hz natif (VRR jusqu\'à 144 Hz)',cpu='Alpha 8 AI 4K Gen2',hdr='Dolby Vision, HDR10, HLG',
 hdmi='4 entrées HDMI · 4K 120 Hz · eARC (HDMI 3) · VRR · ALLM · QMS · QFT',usb='2 ports USB 2.0',snd='40 W · 2.2 canaux',conn='Wi-Fi 5 · Bluetooth 5.3',osn=None,
 sizes={'55':S('1226x709x57.9','1226x776x325','12.5','13.7','300 × 300'),'65':S('1445x830x58.5','1445x896x340','17.6','19.2','400 × 300',snd='40 W · 2.2 canaux · Dolby Atmos'),
  '75':S('1667x955x58.8','1667x1021x402','23.9','26.2','400 × 300'),'85':S('1890x1081x59.9','1890x1146x460','33.0','36.0','600 × 400')})
model(name='QNED86',slug='lg-qned86-2026',tech='QNED Mini LED',techfull='QNED Mini LED (Precision Dimming)',sizeslabel='Tailles annoncées',sizes_all=None,
 hz='120 Hz natif (VRR jusqu\'à 144 Hz ; Motion Booster 288)',cpu='Alpha 8 AI 4K Gen3',hdr='Dolby Vision, HDR10, HLG',
 hdmi='4 entrées HDMI · 4K 120 Hz · eARC (HDMI 2) · VRR · ALLM',usb='2 ports USB 2.0',snd='20 W · 2.0 canaux',conn='Wi-Fi 5 · Bluetooth 5.3',osn='webOS 26',
 sizes={'50':S('1123x652x29.7','1123x721x260','12.6','16.4','200 × 200'),'55':S('1236x716x29.7','1236x786/746x260','15.1','18.9','300 × 300'),
  '65':S('1456x840x29.7','1456x909/869x285','21.5','25.3','300 × 300'),'75':S('1677x965x30.9','1677x1042/994x370','32.8','41.0','400 × 300'),
  '86':S('1928x1108x30.9','1928x1190/1142x370','49.5','57.7','600 × 400')})
model(name='QNED82',slug='lg-qned82-2026',tech='QNED Mini LED',techfull='QNED Mini LED',sizeslabel='Tailles relevées',sizes_all=None,
 hz='120 Hz natif (VRR jusqu\'à 144 Hz ; Motion Booster 288)',cpu='Alpha 8 AI 4K Gen3',hdr='HDR10, HLG',
 hdmi='3 entrées HDMI · 4K 120 Hz · eARC · VRR · ALLM · QMS · QFT',usb='1 port USB 2.0',snd='20 W · 2.0 canaux',conn='Wi-Fi 5 · Bluetooth 5.3',osn='webOS 26',
 sizes={'55':S('1236x718x67.9','1236x780x230','11.5','11.6','300 × 200'),'65':S('1455x841x67.9','1455x904x269','16.5','16.7','300 × 200')})
model(name='QNED70',slug='lg-qned70',tech='QNED Mini LED',techfull='QNED Mini LED',sizeslabel='Tailles relevées',sizes_all=None,
 hz='60 Hz natif',cpu='Alpha 7 AI 4K Gen9',hdr='HDR10, HLG',
 hdmi='3 entrées HDMI · eARC · ALLM · VRR (jusqu\'à 60 Hz)',usb='1 port USB 2.0',snd='20 W · 2.0 canaux',conn='Wi-Fi 5 · Bluetooth 5.3',osn='webOS 26',
 sizes={'43':S('959x563x70.8','959x607x188','6.4','6.5','300 × 200'),'50':S('1112x649x70.8','1112x705x235','8.2','8.3','300 × 200'),
  '55':S('1228x715x70.8','1228x770x235','9.5','9.6','300 × 200'),'65':S('1447x838x70.8','1447x899x255','13.9','14.1','300 × 200')})
model(name='MRGB96',slug='lg-mrgb96',tech='Micro RGB',techfull='Micro RGB (Micro Dimming Ultra)',sizeslabel='Tailles relevées',sizes_all=None,
 hz='120 Hz natif (VRR jusqu\'à 165 Hz ; Motion Booster 330)',cpu='Alpha 11 AI 4K Gen3 (double moteur IA)',hdr='Dolby Vision, HDR10, HLG',
 hdmi='4 entrées HDMI · 4K 120 Hz · eARC (HDMI 2) · VRR · ALLM',usb='2 ports USB 2.0',snd='40 W · 2.2 canaux · Dolby Atmos',conn='Wi-Fi 6E · Bluetooth 5.3',osn='webOS 26',
 sizes={'86':S('1925x1105x46.1','1925x1174x370','56.1','64.3','600 × 400'),'100':S('2230x1277x49.9','2230x1372/1324x434','67.3','77.0','600 × 400')})
model(name='OLED evo W6',slug='lg-oled-evo-w6',tech='OLED',techfull='OLED evo (Wallpaper, True Wireless)',sizeslabel='Taille relevée',sizes_all='77 pouces',single=True,
 hz='120 Hz natif (VRR jusqu\'à 165 Hz)',cpu='Alpha 11 AI 4K Gen3 (double moteur IA)',hdr='Dolby Vision, HDR10, HLG',
 hdmi='4 entrées HDMI · 4K 120 Hz · eARC (HDMI 3) · VRR · ALLM · QMS · QFT',usb='2 ports USB 2.0',snd='60 W · 4.2 canaux · Dolby Atmos',conn='Wi-Fi 6E · Bluetooth 5.3 · transmission sans fil (Zero Connect Box)',osn='webOS 26',
 sizes={'77':dict(sp='1713x988x9.95',ap=None,ws='20.2',wa=None,vesa=None,usb=None,snd=None)})
def rows(m,z):
    order=sorted(m['sizes'],key=int)
    allsz=m['sizes_all'] or (', '.join(order[:-1])+' et '+order[-1]+' pouces')
    r=[('Technologie',m['techfull']),('Résolution','4K UHD · 3 840 × 2 160'),
       (m['sizeslabel'] if z is None else 'Taille',allsz if z is None else z+' pouces'),('Fréquence',m['hz'])]
    if m['osn']: r.append(('Plateforme',m['osn']))
    r+=[('Processeur',m['cpu']),('HDR',m['hdr']),('HDMI',m['hdmi'])]
    if z is None:
        if m['usb']: r.append(('USB',m['usb']))
        if m['snd']: r.append(('Son',m['snd']))
    else:
        s=m['sizes'][z]
        u=s['usb'] or m['usb']; sn=s['snd'] or m['snd']
        if u: r.append(('USB',u))
        if sn: r.append(('Son',sn))
    r.append(('Connectivité',m['conn']))
    if z is None:
        if m.get('single'):
            s=m['sizes'][order[0]]
            r.append(('Dimensions',d(s['sp'])+' mm sans pied'));r.append(('Poids',f(float(s['ws']))+' kg sans pied'))
        else:
            pz=[q for q in order if q in (m.get('only') or order)]
            r.append(('Dimensions, poids, VESA','Selon la taille : '+' · '.join(f'<a href="/fiches/{m["slug"]}/{q}/">{q}″</a>' for q in pz)))
    else:
        s=m['sizes'][z]
        r.append(('Dimensions',f'{d(s["sp"])} mm sans pied · {d(s["ap"])} mm avec pied'))
        r.append(('Poids',f'{f(float(s["ws"]))} kg sans pied · {f(float(s["wa"]))} kg avec pied'))
        r.append(('VESA',s['vesa']+' mm'))
    return '<tbody>'+''.join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k,v in r)+'</tbody>'
def build(m,z):
    s=open('/home/claude/work/tpl_sony_'+('main' if z is None else 'size')+'.html',encoding='utf-8').read()
    s=s.replace('BRAVIA 3 II',m['name']).replace('sony-bravia-3-ii',m['slug']).replace('TV LED 4K','TV '+m['tech']+' 4K').replace('Google TV','webOS').replace('Sony','LG')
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
s=re.sub(r'    "LG (MRGB86|MRGB87|MRGB88|QNED70|OLED B6|OLED evo W6) 2026": "/fiches/lg/[a-z0-9-]+/",\n','',s)
keys={'lg-mrgb86':'MRGB86','lg-mrgb87':'MRGB87','lg-mrgb88':'MRGB88'}
names=[('MRGB86','lg-mrgb86'),('MRGB87','lg-mrgb87'),('MRGB88','lg-mrgb88')]+[(('QNED93 (gamme QNED90)' if m['name']=='QNED93' else m['name']),m['slug']) for m in M]
block=''.join(f'    "LG {n} 2026": "/fiches/{sl}/",\n' for n,sl in names)
anc='    "Panasonic S40C 2026"'
assert anc in s; s=s.replace(anc,block+anc,1)
open(f'{R}/index.html','w',encoding='utf-8').write(s)
for m in M:
    p=f'{R}/reglages/{m["slug"]}/index.html'
    s=open(p,encoding='utf-8').read()
    if f'/fiches/{m["slug"]}/' in s: print('déjà',m['slug']); continue
    assert '<p class="lvl"' in s,m['slug']
    s=s.replace('<p class="lvl"',f'<p><a class="cta" href="/fiches/{m["slug"]}/">Voir la fiche technique du LG {m["name"]}</a></p>\n<p class="lvl"',1)
    open(p,'w',encoding='utf-8').write(s)
