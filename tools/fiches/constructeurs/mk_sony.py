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
model('BRAVIA 3 II','sony-bravia-3-ii','LED','LCD LED (rétroéclairage direct LED)','120 Hz natif (Motionflow XR)','XR Processor','HDR10, HLG, Dolby Vision',
 '4 entrées HDMI 2.1 · 4K 120 Hz · eARC · VRR · ALLM · SBTM','2','Wi-Fi 6/6E · Bluetooth 5.3','20 W · 2 haut-parleurs full-range · Dolby Atmos',
 {'43':('95.8x62.7x24.6','95.8x56.4x6.9','9.5','9.1','30 × 30'),'50':('111.1x71.4x24.6','111.1x65.1x6.9','11.4','11.1','30 × 30'),
  '55':('122.5x78.0x26.2','122.5x71.7x7.0','14.2','13.9','30 × 30'),'65':('144.7x90.4x29.0','144.7x84.1x7.0','21.8','21.4','30 × 30'),
  '75':('167.0x103.0x34.9','167.0x96.7x7.2','33.0','31.8','40 × 40'),'85':('189.2x115.5x45.0','189.2x109.2x7.4','37.9','36.4','40 × 40'),
  '100':('223.0x134.7x49.4','223.0x128.4x7.5','54.6','53.0','60 × 40')},True)
model('BRAVIA 2 II','sony-bravia-2-ii','LED','LCD LED (rétroéclairage direct LED)','60 Hz natif (Motionflow XR)','Processeur 4K X1','HDR10, HLG',
 '4 entrées HDMI · eARC/ARC · ALLM','2','Wi-Fi 6/6E · Bluetooth 5.3','2 × 10 W · 2 haut-parleurs full-range · format Dolby Atmos pris en charge',
 {'43':('95.8x62.8x25.5','95.8x57.0x7.9','8','7.8','20 × 20'),'50':('111.1x71.4x25.5','111.1x65.5x8.0','10','9.8','20 × 20'),
  '55':('122.7x78.2x28.8','122.7x72.4x8.2','13.5','13.2','30 × 30'),'65':('144.7x90.4x32.7','144.7x84.6x8.3','20','19.7','30 × 30'),
  '75':('167.0x103.3x39.3','167.0x97.5x8.3','29','28','30 × 30')},True)
model('BRAVIA 6','sony-bravia-6','OLED','OLED','120 Hz',None,'HDR10, HLG, Dolby Vision',
 '4 entrées HDMI 2.1 · 4K 120 Hz · eARC · VRR · ALLM','2','Bluetooth 5.2','20 W · 4 haut-parleurs (2 large bande, 2 tweeters) · Dolby Atmos',
 {'48':('107.1x65.3x27.5',None,'13.1','12.5','30 × 20'),'55':('122.4x73.9x28.0',None,'14.3','13.7','30 × 20'),
  '65':('144.3x86.2x30.2',None,'18','17.3','40 × 20'),'77':('171.4x101.7x35.7',None,'25.9','25.1','40 × 30'),
  '83':('184.5x109.1x39.9',None,'27','25.9','40 × 40')},False)
model('BRAVIA 7 II','sony-bravia-7-ii','True RGB LED','LCD True RGB LED (local dimming)','120 Hz','XR Processor','HDR10, HLG, Dolby Vision',
 '4 entrées HDMI · 4K 120 Hz · eARC · VRR (HDMI 3 et 4) · ALLM · SBTM','2','Wi-Fi 6/6E · Bluetooth 5.3',
 {'*':'40 W · 4 haut-parleurs · Dolby Atmos','98':'65 W · 6 haut-parleurs (2 caissons de basses, 4 full-range) · Dolby Atmos'},
 {'50':('111.4x72.0x18.3',None,'19.3','15.7','20 × 20'),'55':('122.8x78.4x20.9',None,'21.4','18.4','30 × 30'),
  '65':('144.7x90.7x34.1',None,'30.7','26.6','30 × 30'),'75':('167.1x103.4x38.6',None,'42.1','36.6','30 × 30'),
  '85':('189.5x115.9x44.1',None,'53.6','45.9','40 × 40'),'98':('218.0x131.5x54.0',None,'67.2','62.2','60 × 40')},False)
model('BRAVIA 9 II','sony-bravia-9-ii','True RGB LED','LCD True RGB','120 Hz','XR Processor','HDR10, HLG, Dolby Vision',
 '4 entrées HDMI · 4K 120 Hz · eARC · VRR (HDMI 3 et 4) · ALLM · SBTM','2','Wi-Fi 6/6E · Bluetooth 5.3',
 {'*':'80 W · 8 haut-parleurs (2 woofers, 2 full-range, 2 tweeters, 2 beam tweeters) · Dolby Atmos','115':'85 W · 12 haut-parleurs (2 caissons de basses, 8 full-range, 2 tweeters) · Dolby Atmos'},
 {'65':('144.5x90.6x34.1',None,'30.6','26.6','30 × 30'),'75':('166.9x103.3x38.6',None,'43.5','38.1','30 × 30'),
  '85':('189.2x115.8x44.1',None,'55.8','48.2','40 × 40'),'115':('256.5x153.5x54.0',None,'111.8','106.8','100 × 70')},False)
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
        r.append(('Dimensions',(f'{mm(a)} mm avec pied · {mm(b)} mm sans pied') if b else f'{mm(a)} mm avec pied'))
        r+=[('Poids',f'{kg(w1)} kg avec pied · {kg(w2)} kg sans pied'),('VESA',' × '.join(str(int(t)*10) for t in v.split(' × '))+' mm')]
    return '<tbody>'+''.join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k,v in r)+'</tbody>'
def build(m,z):
    s=open('/home/claude/work/tpl_sony_'+('main' if z is None else 'size')+'.html',encoding='utf-8').read()
    s=s.replace('BRAVIA 3 II',m['name']).replace('sony-bravia-3-ii',m['slug']).replace('TV LED 4K','TV '+m['tech']+' 4K')
    s=re.sub(r'<tbody>.*?</tbody>',lambda _:rows(m,z),s,flags=re.S)
    if z is not None: s=s.replace('/65/',f'/{z}/').replace('65 pouces',f'{z} pouces')
    p=f'{R}/fiches/{m["slug"]}/'+('' if z is None else z+'/')+'index.html'
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf-8').write(s)
for m in M:
    build(m,None)
    for z in m['sizes']: build(m,z)
# sitemap
sm=open(f'{R}/sitemap.xml',encoding='utf-8').read()
sm=re.sub(r'  <url><loc>https://monbonecran.fr/fiches/sony-bravia-3-ii/\d+/</loc></url>\n','',sm)
lines=''.join(f'  <url><loc>https://monbonecran.fr/fiches/{m["slug"]}/{z}/</loc></url>\n' for m in M for z in sorted(m['sizes'],key=int))
a='  <url><loc>https://monbonecran.fr/fiches/samsung-qn70h/43/</loc></url>'
assert a in sm; sm=sm.replace(a,lines+a,1)
b='<url><loc>https://monbonecran.fr/fiches/sony-bravia-3-ii/</loc><changefreq>monthly</changefreq><priority>0.7</priority></url>'
assert b in sm
new=''.join(f'<url><loc>https://monbonecran.fr/fiches/{m["slug"]}/</loc><changefreq>monthly</changefreq><priority>0.7</priority></url>' for m in M if m['slug']!='sony-bravia-3-ii')
sm=sm.replace(b,b+new,1); open(f'{R}/sitemap.xml','w',encoding='utf-8').write(sm)
# carte outil
s=open(f'{R}/index.html',encoding='utf-8').read()
anc='    "Sony Bravia 3 II 2026": "/fiches/sony-bravia-3-ii/",'
assert anc in s
add=''.join(f'    "Sony {m["name"].title().replace("Ii","II")} 2026": "/fiches/{m["slug"]}/",\n' for m in M if m['slug']!='sony-bravia-3-ii')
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
