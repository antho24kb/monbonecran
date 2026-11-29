import re,os
R='/home/claude/release-bplus-v3'
def f(x):
    s=f'{x:,.1f}'.replace(',', ' ').replace('.',','); return s[:-2] if s.endswith(',0') else s
def mm(t): return ' × '.join(str(round(float(v)*10)) for v in t.split('x'))
def kg(x): return f(float(x))
COMMON=dict(res='4K UHD · 3 840 × 2 160')
M=[]
def model(name,slug,tech,techfull,hz,cpu,hdr,hdmi,usb,conn,sound,sizes,reg):
    M.append(dict(name=name,slug=slug,tech=tech,techfull=techfull,hz=hz,cpu=cpu,hdr=hdr,hdmi=hdmi,usb=usb,conn=conn,sound=sound,sizes=sizes,reg=reg))
# sizes: size -> (dims_with_stand cm, weight_with, weight_without, vesa)
model('BRAVIA 7','sony-bravia-7','Mini LED','LCD Mini LED (local dimming)','120 Hz','XR Processor','HDR10, HLG, Dolby Vision',
 '4 entrées HDMI · 4K 120 Hz · eARC · VRR (HDMI 3 et 4) · ALLM · SBTM','2','Wi-Fi 6/6E · Bluetooth 5.3','4 × 10 W · 2 full-range (bass reflex) + 2 tweeters · Dolby Atmos',
 {'65':('144.5x85.6x34.5','144.5x83.2x5.7','28.3','27.1','30 × 30'),'75':('166.8x98.4x40.5','166.8x96.0x5.7','40.1','38.3','30 × 30'),
  '85':('189.1x111.1x47.4','189.1x108.7x5.7','50.7','48.6','40 × 40')},True)
model('BRAVIA 9','sony-bravia-9','Mini LED','LCD Mini LED (local dimming)','120 Hz','XR Processor','HDR10, HLG, Dolby Vision',
 '4 entrées HDMI · 4K 120 Hz · eARC · VRR (HDMI 3 et 4) · ALLM','2','Wi-Fi 6/6E · Bluetooth 5.3','6 × 10 W + 2 × 5 W · 8 haut-parleurs (2 tweeters, 2 médiums, 2 caissons de basses, 2 tweeters à faisceau) · Dolby Atmos',
 {'65':(None,'144.3x83.5x4.8','34.8','32.4','30 × 30'),'75':('166.7x97.2x39.7','166.7x96.0x4.8','45','42.3','30 × 30'),
  '85':('188.8x109.7x45.7','188.8x108.5x4.9','55.7','52.4','40 × 40')},True)
def pick(v,z):
    if isinstance(v,dict): return v.get(z if z else 'main') or v['*']
    return v
def rows(m,z):
    order=sorted(m['sizes'],key=int)
    r=[('Technologie',m['techfull']),('Résolution','4K UHD · 3 840 × 2 160'),
       ('Tailles annoncées',', '.join(order[:-1])+' et '+order[-1]+' pouces' if z is None else z+' pouces'),
       ('Fréquence',m['hz']),('Plateforme','Google TV')]
    if m['cpu']: r.append(('Processeur',m['cpu']))
    r+=[('HDR',m['hdr']),('HDMI',m['hdmi']),('USB',m['usb'])]
    snd=m['sound']
    if isinstance(snd,dict):
        if z is None:
            alt=[k for k in snd if k!='*']
            base=[q for q in order if q not in alt]
            snd=' · '.join([f'{snd["*"].split(" · ")[0]} ({base[0]} à {base[-1]} pouces)']+[f'{snd[k].split(" · ")[0]} ({k} pouces)' for k in alt])
        else: snd=pick(snd,z)
    r+=[('Son',snd),('Connectivité',m['conn'])]
    if z is None:
        r.append(('Dimensions, poids, VESA','Selon la taille : '+' · '.join(f'<a href="/fiches/{m["slug"]}/{q}/">{q}″</a>' for q in order)))
    else:
        a,b,w1,w2,v=m['sizes'][z]
        r.append(('Dimensions',(f'{mm(a)} mm avec pied · {mm(b)} mm sans pied') if (a and b) else (f'{mm(b)} mm sans pied' if b else f'{mm(a)} mm avec pied')))
        r+=[('Poids',f'{kg(w1)} kg avec pied · {kg(w2)} kg sans pied'),('VESA',' × '.join(str(int(t)*10) for t in v.split(' × '))+' mm')]
    return '<tbody>'+''.join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k,v in r)+'</tbody>'
def build(m,z):
    s=open('/home/claude/work/tpl_sony_'+('main' if z is None else 'size')+'.html',encoding='utf-8').read()
    s=s.replace('BRAVIA 3 II',m['name']).replace('sony-bravia-3-ii',m['slug']).replace('TV LED 4K','TV '+m['tech']+' 4K')
    s=re.sub(r'<tbody>.*?</tbody>',lambda _:rows(m,z),s,flags=re.S); s=s.replace('2026','2025')
    if z is not None: s=s.replace('/65/',f'/{z}/').replace('65 pouces',f'{z} pouces')
    p=f'{R}/fiches/{m["slug"]}/'+('' if z is None else z+'/')+'index.html'
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf-8').write(s)
for m in M:
    build(m,None)
    for z in m['sizes']: build(m,z)
# sitemap
sm=open(f'{R}/sitemap.xml',encoding='utf-8').read()
lines=''.join(f'  <url><loc>https://monbonecran.fr/fiches/{m["slug"]}/{z}/</loc></url>\n' for m in M for z in sorted(m['sizes'],key=int))
a='  <url><loc>https://monbonecran.fr/fiches/samsung-qn70h/43/</loc></url>'
assert a in sm; sm=sm.replace(a,lines+a,1)
b='<url><loc>https://monbonecran.fr/fiches/sony-bravia-3-ii/</loc><changefreq>monthly</changefreq><priority>0.7</priority></url>'
assert b in sm
new=''.join(f'<url><loc>https://monbonecran.fr/fiches/{m["slug"]}/</loc><changefreq>monthly</changefreq><priority>0.7</priority></url>' for m in M)
sm=sm.replace(b,b+new,1); open(f'{R}/sitemap.xml','w',encoding='utf-8').write(sm)
# carte outil
s=open(f'{R}/index.html',encoding='utf-8').read()
anc='    "Sony Bravia 3 II 2026": "/fiches/sony-bravia-3-ii/",'
assert anc in s
add=''.join(f'    "Sony {m["name"].title().replace("Ii","II")} 2025": "/fiches/{m["slug"]}/",\n' for m in M)
s=s.replace(anc,add+anc,1)
open(f'{R}/index.html','w',encoding='utf-8').write(s)
# liens réglages
for m in M:
    p=f'{R}/reglages/{m["slug"]}/index.html'
    s=open(p,encoding='utf-8').read()
    if f'/fiches/{m["slug"]}/' in s: print('déjà',m['slug']); continue
    assert '<p class="lvl"' in s
    s=s.replace('<p class="lvl"',f'<p><a class="cta" href="/fiches/{m["slug"]}/">Voir la fiche technique du Sony {m["name"].title().replace("Ii","II")}</a></p>\n<p class="lvl"',1)
    open(p,'w',encoding='utf-8').write(s)
