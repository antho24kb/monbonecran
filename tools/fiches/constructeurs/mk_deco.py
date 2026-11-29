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
def S(**o): return o
model(name='DécoTV S5',slug='hisense-decotv-s5',tech=None,techfull='DLED · Quantum Dot Colour',sizeslabel='Tailles relevées',osn='VIDAA Smart OS',
 sizes={'32':S(res='Full HD · 1 920 × 1 080',hz='60 Hz',hdr='HDR10, HLG',hdmi='2 entrées HDMI 1.4 · ARC sur HDMI 2',usb='1 × USB 2.0',snd='2 × 8 W · Dolby Atmos (DTS Virtual:X)',conn='Wi-Fi (2,4 et 5 GHz) · pas de Bluetooth · 1 port Ethernet',
   dim='739 × 464 × 172 mm avec pied',poids='5,2 kg',lab='Full HD'),
 '43':S(res='4K UHD · 3 840 × 2 160',hz='60 Hz',hdr='HDR10, HDR10+ (décodage), HLG, Dolby Vision',hdmi='3 entrées HDMI 2.1 · ALLM, VRR 60 Hz · eARC sur HDMI 3',usb='1 × USB 2.0',snd='2 × 8 W · Dolby Atmos',conn='Wi-Fi 802.11 a/b/g/n/ac (2,4 et 5 GHz) · Bluetooth · AirPlay 2',
   dim='973 × 595 × 188 mm avec pied',poids='8 kg',lab='4K')})
def val(m,s,k):
    return s[k] if k in s else m.get(k)
def rows(m,z):
    order=sorted(m['sizes'],key=int)
    allsz=', '.join(order[:-1])+' et '+order[-1]+' pouces'
    def F(k):
        if z: return m['sizes'][z].get(k)
        vs={m['sizes'][q].get(k) for q in order}
        return vs.pop() if len(vs)==1 else 'Selon la taille'
    r=[('Technologie',m['techfull']),('Résolution',F('res')),(m['sizeslabel'] if z is None else 'Taille',allsz if z is None else z+' pouces'),('Fréquence',F('hz')),('Plateforme',m['osn'])]
    for lab,k in (('HDR','hdr'),('HDMI','hdmi'),('USB','usb'),('Son','snd'),('Connectivité','conn')): r.append((lab,F(k)))
    if z is None: r.append(('Dimensions et poids','Selon la taille : '+' · '.join(f'<a href="/fiches/{m["slug"]}/{q}/">{q}″</a>' for q in order)))
    else: r+= [('Dimensions',F('dim')),('Poids',F('poids'))]
    return '<tbody>'+''.join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k,v in r)+'</tbody>'
def build(m,z):
    s=open('/home/claude/work/tpl_sony_'+('main' if z is None else 'size')+'.html',encoding='utf-8').read()
    s=s.replace('BRAVIA 3 II',m['name']).replace('sony-bravia-3-ii',m['slug']).replace('TV LED 4K','TV '+(m['sizes'][z]['lab'] if z else 'Full HD et 4K')).replace('Google TV',m['osn']).replace('Sony','Hisense')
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
    s=s.replace('<p class="lvl"',f'<p><a class="cta" href="/fiches/{m["slug"]}/">Voir la fiche technique du Hisense {m["name"]}</a></p>\n<p class="lvl"',1)
    open(p,'w',encoding='utf-8').write(s)
