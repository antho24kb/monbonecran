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
WIFI='Wi-Fi 2,4 et 5 GHz (802.11 a/b/g/n/ac/ax) · Bluetooth 5.4'
U='1 × USB 2.0 · 1 × USB 3.0'
model(name='C6L',slug='tcl-c6l',tech='QD-Mini LED',techfull='QD-Mini LED',sizeslabel='Tailles relevées',hz='144 Hz natif (VRR 48 à 288 Hz)',cpu='AiPQ Pro',
 hdr='HDR10+, HLG, Dolby Vision',hdmi='4 entrées HDMI 2.1 · VRR · DLG 288 Hz',usb=U,snd='2 × 10 W',conn=WIFI,osn='Google TV',
 sizes={'55':S('1228x710x39.9','1228x758x295','12.1','12.5',None),'65':S('1446x833x39.9','1446x883x295','17.7','18.1',None),
 '75':S('1668x959x39.9','1668x1010x350','24.6','25.6',None),'85':S('1892x1085x41.9','1892x1134x350','32.5','33.5',None)})
model(name='C7L',slug='tcl-c7l',tech='Mini LED',techfull='Mini LED',sizeslabel='Tailles relevées',hz='144 Hz (VRR 48 à 288 Hz)',cpu='TSR AiPQ',
 hdr='HDR10+, Dolby Vision',hdmi='4 entrées HDMI · HDMI 1 et 2 : VRR 144 Hz · HDMI 3 et 4 : VRR 60 Hz · sortie eARC',usb=U,snd='60 W',conn='Wi-Fi 5 · Bluetooth 5.4',osn='Google TV',
 sizes={'55':S('1226x710x56','1226x760x270','13.3','14.5','300 × 300'),'65':S('1444x832x56','1444x869x369','18.9','20.8','300 × 300'),
 '75':S('1666x960x57','1666x995x367','24.6','26.6','300 × 300')})
model(name='C8L',slug='tcl-c8l',tech='SQD-Mini LED',techfull='SQD-Mini LED (Super QLED)',sizeslabel='Tailles annoncées',sizes_all='55, 65, 75, 85 et 98 pouces',hz='144 Hz natif (jusqu\'à 288 Hz avec une source HDMI 288 Hz)',cpu='TSR AiPQ',
 hdr='HDR10+, Dolby Vision (Dolby Vision 2.0 annoncé par mise à jour)',hdmi='4 entrées HDMI 2.1 · VRR Game Accelerator',usb=U,snd='200 W · Bang & Olufsen',conn=WIFI,osn='Google TV',
 sizes={'65':S('1434x824x50','1434x860x368','21.1','23.1','300 × 300'),'75':S('1658x949x51','1658x986x368','28.4','30.4','400 × 400'),
 '85':S('1880x1073x53','1880x1112x379','38.9','41.6','600 × 500'),'98':S('2166x1236x54','2166x1272x420','57.5','58.5','600 × 500')})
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
    s=s.replace('BRAVIA 3 II',m['name']).replace('sony-bravia-3-ii',m['slug']).replace('TV LED 4K','TV '+m['tech']+' 4K').replace('Google TV','VIDAA').replace('Sony','TCL')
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
s=re.sub(r'    "TCL X11L 2026": "/fiches/tcl/x11l/",\n','',s)
names=[('X11L','tcl-x11l')]+[(m['name'],m['slug']) for m in M]
block=''.join(f'    "TCL {n} 2026": "/fiches/{sl}/",\n' for n,sl in names)
anc='    "Hisense 116UXS 2026"'
assert anc in s; s=s.replace(anc,block+anc,1)
open(f'{R}/index.html','w',encoding='utf-8').write(s)
for m in M:
    p=f'{R}/reglages/{m["slug"]}/index.html'
    if not os.path.isfile(p): print('pas de réglages',m['slug']); continue
    s=open(p,encoding='utf-8').read()
    if f'/fiches/{m["slug"]}/' in s: print('déjà',m['slug']); continue
    assert '<p class="lvl"' in s,m['slug']
    s=s.replace('<p class="lvl"',f'<p><a class="cta" href="/fiches/{m["slug"]}/">Voir la fiche technique du TCL {m["name"]}</a></p>\n<p class="lvl"',1)
    open(p,'w',encoding='utf-8').write(s)
