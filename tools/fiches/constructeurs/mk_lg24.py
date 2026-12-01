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
H4='4 entrées HDMI · 4K 120 Hz, eARC, VRR, QMS'
def o(name,slug,cpu,hz,snd,conn,usb,sizes):
    model(name=name,slug=slug,tech='OLED',techfull='OLED',sizeslabel='Tailles relevées',hz=hz,cpu=cpu,mem=None,hdr=HD,hdmi=H4,usb=usb,snd=snd,conn=conn,osn='webOS 24',sizes=sizes)
H100="100 Hz natif (VRR jusqu'à 144 Hz)"
o('OLED evo C4','lg-oled-evo-c4','α9 AI 4K Gen7',H100,'Dolby Atmos · AI Sound Pro (virtualisation 9.1.2)','Wi-Fi 5 · Bluetooth 5.1','3 × USB 2.0',
 {'48':S('1071x620x46.9','1071x675x230','14.9','16.8','300 × 200'),'55':S('1222x703x45.1','1222x757x230','14.1','16','300 × 200'),
  '65':S('1441x826x45.1','1441x880x230','16.6','18.5','300 × 200'),'77':S('1711x982x47.1','1711x1035x267','23.5','27.1','300 × 200'),
  '83':S('1851x1062x55.3','1851x1092x279','32.3','41.6','400 × 400')})
o('OLED evo G4','lg-oled-evo-g4','α11 AI 4K',H100,None,None,None,
 {'55':S('1222x703x27.2','1222x787x263','17.9','23.2','300 × 200'),'65':S('1441x826x24.3','1441x910x263','23.8','29.1','300 × 300',snd='60 W · 4.2 canaux · Dolby Atmos',conn='Wi-Fi 6 · Bluetooth 5.1',usb='3 × USB 2.0')})
o('OLED B4','lg-oled-b4','α8 AI 4K','100 Hz natif','20 W · 2.0 canaux · Dolby Atmos','Wi-Fi 5 · Bluetooth 5.1','2 × USB 2.0',
 {'55':S('1228x708x45.9','1228x772x235','14.3','14.5','300 × 200'),'65':S('1449x832x45.9','1449x896x235','17.1','17.3','300 × 200'),'77':S('1719x989x50.9','1719x1057x319','22.9','23.5','300 × 200')})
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
    s=s.replace('BRAVIA 3 II',m['name']).replace('sony-bravia-3-ii',m['slug']).replace('TV LED 4K','TV '+(m['tech']+' ' if m['tech'] else '')+'4K').replace('Google TV',m['osn']).replace('Sony','LG').replace('2026','2024')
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

p=f'{R}/index.html'; t=open(p,encoding='utf-8').read()
anc='    "LG MRGB86 2026": "/fiches/lg-mrgb86/",'
assert anc in t
t=t.replace(anc,''.join(f'    "LG {m["name"]} 2024": "/fiches/{m["slug"]}/",\n' for m in M)+anc,1)
open(p,'w',encoding='utf-8').write(t)
