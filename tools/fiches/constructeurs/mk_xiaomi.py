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

def S(sp,ap,ws,wa,vesa,**o): return dict(sp=sp,ap=ap,ws=ws,wa=wa,vesa=vesa,**o)
A55='Quad-core Cortex A55'; A73='Quad-core Cortex A73'
FT='Fire TV'; GT='Google TV'
SND10='2 × 10 W · Dolby Audio, DTS:X, DTS Virtual'
H3='3 × HDMI · eARC et ALLM sur HDMI 2'
CW='Double bande 2,4/5 GHz · Bluetooth 5.0'
HX='Dolby Vision, HDR10+, HLG, Filmmaker'
H21='3 × HDMI 2.1 · CEC, ALLM, VRR · eARC sur HDMI 2'
U32='2 × USB (1 × USB 2.0 + 1 × USB 3.0)'
W6='Wi-Fi 6 (double bande) · Bluetooth 5.2'
model(name='TV A Pro',slug='xiaomi-tv-a-pro-2026',tech='QLED',techfull='QLED',sizeslabel='Tailles relevées',hz='60 Hz',cpu=A55,mem='2 Go de RAM · 8 Go de stockage',
 hdr='HDR10+, HLG, Filmmaker',hdmi=H3,usb='1 × USB 2.0',snd=SND10,conn=CW,osn=GT,
 sizes={'43':S('957x563x72','957x599x211','5.9','6','100 × 200'),
 '50':S('1111x643x73','1111x700x280','7.3','7.4','100 × 200',hdr='HDR10, HLG, Filmmaker'),
 '55':S('1226x711x76','1226x770x312','9.1','9.2','200 × 300'),
 '65':S('1445x833x75','1445x900x391','12.7','13','300 × 300'),
 '75':S('1668x959x76','1668x1027x391','18.7','19.1','400 × 300')})
model(name='TV F Pro (Fire TV)',slug='xiaomi-tv-f-pro-2026-fire-tv',tech='QLED',techfull='QLED',sizeslabel='Tailles relevées',hz='60 Hz',cpu=A55,mem=None,
 hdr='HDR10+, HLG, Filmmaker',hdmi=H3,usb='1 × USB 2.0',snd=SND10,conn=CW,osn=FT,
 sizes={'50':S('1111x643x73','1111x700x280','7.3','7.4','100 × 200',hdr='HDR10, HLG, Filmmaker'),
 '55':S('1226x711x76','1226x770x312','9.1','9.2','200 × 300'),
 '65':S('1445x833x75','1445x900x391','12.7','13','300 × 300'),
 '75':S('1668x959x76','1668x1027x391','18.7','19.1','400 × 300')})
model(name='TV F (Fire TV)',slug='xiaomi-tv-f-2026-fire-tv',tech=None,techfull=None,sizeslabel='Tailles relevées',hz='60 Hz',cpu=A55,mem=None,
 hdr='HDR10, HLG, Filmmaker',hdmi=H3,usb='1 × USB 2.0',snd=SND10,conn=CW,osn=FT,
 sizes={'50':S('1111x643x73','1111x700x280','7.3','7.4','100 × 200'),
 '55':S('1226x711x76','1226x770x312','9.1','9.2','200 × 300'),
 '65':S('1445x833x75','1445x900x391','12.7','13','300 × 300')})
FXH='2 × HDMI 2.0 + 1 × HDMI 2.1 · CEC, ALLM · 4K 60 Hz'
model(name='TV FX Mini LED',slug='xiaomi-tv-fx-mini-led-2026',tech='QD-Mini LED',techfull='QD-Mini LED',sizeslabel='Tailles relevées',hz='60 Hz',cpu=A55,mem='2 Go de RAM · 32 Go de stockage',
 hdr='HDR10+, HLG, Filmmaker',hdmi=FXH,usb='1 × USB 2.0',snd='Stéréo',conn='Wi-Fi 5 (double bande) · Bluetooth 5.0',osn=FT,
 sizes={'43':S('957x560x66','957x609x197','7.1','7.2','200 × 200'),
 '55':S('1226x712x66','1226x775x274','11.4','11.5','200 × 300',hdmi=FXH+' · eARC sur HDMI 2'),
 '65':S('1445x833x66','1445x901x312','17','17.2','400 × 400',hdmi=FXH+' · eARC sur HDMI 2'),
 '75':S('1668x959x66','1668x1027x347','23.1','23.5','400 × 400',hdmi='2 × HDMI 2.0 + 1 × HDMI 2.1')})
model(name='TV S Mini LED',slug='xiaomi-tv-s-mini-led-2026',tech='QD-Mini LED',techfull='QD-Mini LED',sizeslabel='Tailles relevées',hz='60 Hz',cpu=A55,mem='2 Go de RAM · 32 Go de stockage',
 hdr='HDR10+, HLG, Filmmaker',hdmi='2 × HDMI 2.0 + 1 × HDMI 2.1 · CEC, ALLM',usb='1 × USB 2.0',snd='2 × 15 W',conn='Wi-Fi 5 (double bande) · Bluetooth 5.0',osn=GT,
 sizes={'55':S('1226x709x77','1226x769x312','11.6','11.7','300 × 300',hdmi='2 × HDMI 2.0 + 1 × HDMI 2.1 · CEC, ALLM · eARC sur HDMI 2'),
 '65':S('1445x832x81','1445x901x391','16','16.3','300 × 300'),
 '75':S('1667x959x83','1667x1026x391','22.7','23','400 × 300',hdmi='2 × HDMI 2.0 + 1 × HDMI 2.1 · CEC, ALLM · eARC sur HDMI 2'),
 '85':S('1890x1083x84','1890x1154x413','32.5','33.4','600 × 400',hz='144 Hz',cpu=A73,mem='3 Go de RAM · 32 Go de stockage',hdr=HX,hdmi=H21,usb=U32,snd='2 × 15 W · Dolby Atmos',conn=W6),
 '98':S('2179x1246x84','2179x1314x448','50','50.8','600 × 500',hz='144 Hz',cpu=A73,mem='3 Go de RAM · 32 Go de stockage',hdr='Dolby Vision, HDR10+, HLG, Filmmaker',hdmi=H21+' · HDMI 1 et 2 en 4K 144 Hz',usb=U32,snd='2 × 15 W · Dolby Atmos',conn=W6)})
SP=dict(hz='144 Hz',cpu=A73,mem='3 Go de RAM · 32 Go de stockage',hdr=HX,usb=U32,snd='2 × 15 W · Dolby Atmos',conn=W6)
model(name='TV S Pro Mini LED',slug='xiaomi-tv-s-pro-mini-led-2026',tech='QD-Mini LED',techfull='QD-Mini LED',sizeslabel='Tailles relevées',hdmi=H21,osn=GT,**SP,
 sizes={'55':S('1225x709x71','1225x780x330','12.9','13','300 × 300'),
 '65':S('1444x831x72','1444x902x330','18','18.3','300 × 300'),
 '75':S('1667x958x73','1667x1030x351','25.6','26.2','400 × 300',hdmi='3 × HDMI 2.1 · CEC, ALLM, VRR')})
def val(m,s,k):
    return s[k] if k in s else m.get(k)
def rows(m,z):
    order=sorted(m['sizes'],key=int)
    allsz=', '.join(order[:-1])+' et '+order[-1]+' pouces' if len(order)>1 else order[0]+' pouces'
    def F(k):
        if z: return val(m,m['sizes'][z],k)
        vs={val(m,m['sizes'][q],k) for q in order}
        return vs.pop() if len(vs)==1 else 'Selon la taille'
    r=[]
    if m['techfull']: r.append(('Technologie',m['techfull']))
    r+=[('Résolution','4K UHD · 3 840 × 2 160'),(m['sizeslabel'] if z is None else 'Taille',allsz if z is None else z+' pouces'),
        ('Fréquence',F('hz')),('Plateforme',m['osn']),('Processeur',F('cpu'))]
    if F('mem'): r.append(('Mémoire',F('mem')))
    r+=[('HDR',F('hdr')),('HDMI',F('hdmi')),('USB',F('usb')),('Son',F('snd')),('Connectivité',F('conn'))]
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
    s=s.replace('BRAVIA 3 II',m['name']).replace('sony-bravia-3-ii',m['slug']).replace('TV LED 4K','TV '+(m['tech']+' ' if m['tech'] else '')+'4K').replace('Google TV',m['osn']).replace('Sony','Xiaomi')
    s=re.sub(r'<tbody>.*?</tbody>',lambda _:rows(m,z),s,flags=re.S)
    if z is not None: s=s.replace('/65/',f'/{z}/').replace('65 pouces',f'{z} pouces')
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
    s=s.replace('<p class="lvl"',f'<p><a class="cta" href="/fiches/{m["slug"]}/">Voir la fiche technique du Xiaomi {m["name"]}</a></p>\n<p class="lvl"',1)
    open(p,'w',encoding='utf-8').write(s)
