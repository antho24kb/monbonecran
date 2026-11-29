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
W='Wi-Fi 5 · Bluetooth 5.3'
HD='Dolby Vision, HDR10, HLG'
H4='4 entrées HDMI · 4K 120 Hz, eARC, VRR, ALLM, QMS, QFT'
H3='3 entrées HDMI · 4K 120 Hz, eARC, VRR, ALLM, QMS, QFT'
HZ='120 Hz natif (144 Hz avec VRR)'
def rgb(name,slug,sizes,cpu='Alpha 8 AI 4K Gen3'):
    model(name=name,slug=slug,tech='Mini RGB',techfull='Mini RGB',sizeslabel='Tailles relevées',hz=HZ,cpu=cpu,mem=None,hdr=HD,hdmi=H4,usb='2 × USB 2.0',snd='20 W',conn=W,osn='webOS 26',sizes=sizes)
M4=dict(hdmi=H4,usb='2 × USB 2.0'); M3=dict(hdmi=H3,usb='1 × USB 2.0')
D50=('1123x652x29.7','1123x721x260','12.6','16.4','200 × 200')
D55=('1236x716x29.7','1236x786/746x260','15.1','18.9','300 × 300')
D65=('1456x846x49.9','1456x928/891x285','22.8','26.6','300 × 200')
D75=('1677x966x51.6','1677x1057/1009x352','32.5','40.8','300 × 200')
rgb('MRGB86','lg-mrgb86',{'50':S(*D50,**M4),'55':S(*D55,**M4),'65':S(*D65,**M3)})
rgb('MRGB87','lg-mrgb87',{'55':S(*D55,**M4),'65':S(*D65,**M3),'75':S(*D75,**M3)})
rgb('MRGB88','lg-mrgb88',{'65':S(*D65,**M3),'75':S(*D75,**M3)})
model(name='QNED87',slug='lg-qned87-2026',tech='QNED Mini LED',techfull='QNED Mini LED',sizeslabel='Tailles relevées',hz=HZ,cpu=None,mem=None,hdr=HD,hdmi=H4,usb='2 × USB 2.0',snd='20 W',conn=W,osn='webOS 26',
 sizes={'50':S('1123x652x29.7','1123x721x260','12.6','16.4','200 × 200'),
 '55':S('1236x716x29.7','1236x786/746x260','15.1','18.9','300 × 300'),
 '65':S('1456x840x29.7','1456x909/869x285','21.5','25.3','300 × 300'),
 '75':S('1677x965x30.9','1677x1042/994x370','32.8','41','400 × 300')})
N8=dict(hz=None,hdr=None,hdmi=None,usb=None,snd=None,conn=None)
model(name='QNED80',slug='lg-qned80-2026',tech='QNED Mini LED',techfull='QNED Mini LED',sizeslabel='Tailles relevées',hz=None,cpu='Alpha 7 AI 4K Gen9',mem=None,hdr=None,hdmi=None,usb=None,snd=None,conn=None,osn='webOS 26',
 sizes={'43':S('968x567x67.9','968x621x200','7.3','7.4','200 × 200'),
 '50':S('1122x654x67.9','1122x718x230','9.4','9.5','200 × 200'),
 '55':S('1236x718x67.9','1236x780x230','11.5','11.6','300 × 200',hz='50/60 Hz natif',hdr='HDR10, HLG',hdmi='3 entrées HDMI · eARC, ALLM',usb='1 × USB 2.0',snd='20 W',conn=W),
 '65':S('1455x841x67.9','1455x904x269','16.5','16.7','300 × 200'),
 '75':S('1667x962x66.8','1667x1026x361','21.2','21.6','300 × 200'),
 '85':S('1889x1087x67','1889x1149x362','27.9','28.6','400 × 400')})
def val(m,s,k):
    return s[k] if k in s else m.get(k)
def rows(m,z):
    order=sorted(m['sizes'],key=int)
    allsz=', '.join(order[:-1])+' et '+order[-1]+' pouces' if len(order)>1 else order[0]+' pouces'
    def F(k):
        if z: return val(m,m['sizes'][z],k)
        vs={val(m,m['sizes'][q],k) for q in order}
        if vs=={None}: return None
        return vs.pop() if len(vs)==1 else 'Selon la taille'
    r=[]
    if m['techfull']: r.append(('Technologie',m['techfull']))
    r+=[('Résolution','4K UHD · 3 840 × 2 160'),(m['sizeslabel'] if z is None else 'Taille',allsz if z is None else z+' pouces'),
        ('Plateforme',m['osn'])]
    for lab,k in (('Fréquence','hz'),('Processeur','cpu')):
        if F(k): r.append((lab,F(k)))
    if F('mem'): r.append(('Mémoire',F('mem')))
    for lab,k in (('HDR','hdr'),('HDMI','hdmi'),('USB','usb'),('Son','snd'),('Connectivité','conn')):
        if F(k): r.append((lab,F(k)))
    if z is None:
        r.append(('Dimensions, poids, VESA','Selon la taille : '+' · '.join(f'<a href="/fiches/{m["slug"]}/{q}/">{q}″</a>' for q in order)))
    else:
        s=m['sizes'][z]
        r.append(('Dimensions',f'{d(s["sp"])} mm sans pied · {d(s["ap"])} mm avec pied'))
        r.append(('Poids',f'{f(float(s["ws"]))} kg sans pied · {f(float(s["wa"]))} kg avec pied'))
        r.append(('VESA',s['vesa']+' mm'))
    return '<tbody>'+''.join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k,v in r)+'</tbody>'
def build(m,z):
    s=open('/home/claude/work/tpl_sony_'+('main' if z is None else 'size')+'.html',encoding='utf-8').read()
    s=s.replace('BRAVIA 3 II',m['name']).replace('sony-bravia-3-ii',m['slug']).replace('TV LED 4K','TV '+(m['tech']+' ' if m['tech'] else '')+'4K').replace('Google TV',m['osn']).replace('Sony','LG')
    s=re.sub(r'<tbody>.*?</tbody>',lambda _:rows(m,z),s,flags=re.S)
    if z is not None: s=s.replace('/65/',f'/{z}/').replace('65 pouces',f'{z} pouces')
    if not os.path.isdir(f'{R}/reglages/{m["slug"]}'): s=re.sub(r'<p><a class="btn" href="/reglages/[^"]*">Voir les réglages du modèle</a></p>','',s)
    p=f'{R}/fiches/{m["slug"]}/'+('' if z is None else z+'/')+'index.html'
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf-8').write(s)
for m in M:
    build(m,None)
    if not m.get('single'):
        for z in (m.get('only') or m['sizes']): build(m,z)
sm=open(f'{R}/sitemap.xml',encoding='utf-8').read()
lines=''.join(f'  <url><loc>https://monbonecran.fr/fiches/{m["slug"]}/{z}/</loc></url>\n' for m in M if not m.get('single') for z in sorted(m.get('only') or m['sizes'],key=int) if f'/fiches/{m["slug"]}/{z}/</loc>' not in sm)
a='  <url><loc>https://monbonecran.fr/fiches/samsung-qn70h/43/</loc></url>'
assert a in sm; sm=sm.replace(a,lines+a,1)
b='<url><loc>https://monbonecran.fr/fiches/sony-bravia-3-ii/</loc>'
assert b in sm
new=''.join(f'<url><loc>https://monbonecran.fr/fiches/{m["slug"]}/</loc><changefreq>monthly</changefreq><priority>0.7</priority></url>' for m in M if f'/fiches/{m["slug"]}/</loc>' not in sm)
sm=sm.replace(b,new+b,1); open(f'{R}/sitemap.xml','w',encoding='utf-8').write(sm)
for m in M:
    p=f'{R}/reglages/{m["slug"]}/index.html'
    if not os.path.isfile(p): print('pas de réglages',m['slug']); continue
    s=open(p,encoding='utf-8').read()
    if f'/fiches/{m["slug"]}/' in s: print('déjà',m['slug']); continue
    assert '<p class="lvl"' in s,m['slug']
    s=s.replace('<p class="lvl"',f'<p><a class="cta" href="/fiches/{m["slug"]}/">Voir la fiche technique du LG {m["name"]}</a></p>\n<p class="lvl"',1)
    open(p,'w',encoding='utf-8').write(s)
