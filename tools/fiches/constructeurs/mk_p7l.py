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
model(name='P7L',slug='tcl-p7l',tech='QLED',techfull='QLED (rétroéclairage DLED)',sizeslabel='Tailles relevées',hz='60 Hz',cpu='AiPQ Pro',mem=None,
 hdr='HDR10+, Dolby Vision, HLG',hdmi='1 × HDMI 2.1 · 2 × HDMI 2.0',usb='1 × USB 3.0',snd='2 × 10 W',conn='Wi-Fi 5 · Bluetooth 5.4',osn='Google TV',
 sizes={'43':S('957x558x72','957x603x185','5.5','5.6','200 × 200'),
 '50':S('1111x644x70','1111x684x254','7.2','7.3','200 × 200'),
 '55':S('1226x711x72','1226x750x255','9','9.2','200 × 200')})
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
    s=s.replace('BRAVIA 3 II',m['name']).replace('sony-bravia-3-ii',m['slug']).replace('TV LED 4K','TV '+(m['tech']+' ' if m['tech'] else '')+'4K').replace('Google TV',m['osn']).replace('Sony','TCL')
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
    s=s.replace('<p class="lvl"',f'<p><a class="cta" href="/fiches/{m["slug"]}/">Voir la fiche technique du TCL {m["name"]}</a></p>\n<p class="lvl"',1)
    open(p,'w',encoding='utf-8').write(s)
