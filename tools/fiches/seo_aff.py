import os,re,html,urllib.parse
import sys; R=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
TAG='monbonecranfr-21'
def rd(p): return open(os.path.join(R,p),encoding='utf-8').read()
def wr(p,s): open(os.path.join(R,p),'w',encoding='utf-8').write(s)
def esc(s): return html.escape(s,quote=True)
DIRECT={'Samsung S95H 55 pouces TV':'B0H83DJHF2','Sony BRAVIA 7 II 55 pouces TV':'B0H2JXW744','Samsung S85H 55 pouces TV':'B0H11G7S2Z','Samsung S85H 65 pouces TV':'B0H11W671R','Philips The One PQS9001 55 pouces TV':'B0H347B1NZ','Philips PQS8501 55 pouces TV':'B0H349PF2F','Philips PQS8501 65 pouces TV':'B0H342Q8L5','Samsung QN80H 55 pouces TV':'B0GKGL31MC','TCL C8L 55 pouces TV':'B0GTZS35X6','TCL C8L 65 pouces TV':'B0GTZLF677','Sony BRAVIA 6 55 pouces TV':'B0HD8TJTZH','Sony BRAVIA 6 65 pouces TV':'B0HD87B246','Hisense U7SE 55 pouces TV':'B0GKPVQ86Z','Hisense U7S Pro 65 pouces TV':'B0GT2HY84T','LG OLED evo C6 55 pouces TV':'B0H3M9CQC2','LG OLED evo C6 65 pouces TV':'B0H3MN2ZLX','Philips OLED811 55 pouces TV':'B0H346SZ5J'} # pages produit fournies par Antho
def amazon(q): return 'https://www.amazon.fr/dp/'+DIRECT[q]+'?tag='+TAG if q in DIRECT else 'https://www.amazon.fr/s?k='+urllib.parse.quote_plus(q)+'&amp;tag='+TAG
CSS='.buy{display:block;text-align:center;background:#ff9900;color:#111;text-decoration:none;border-radius:999px;padding:13px 18px;font-weight:800;margin:10px 0 6px}.aff{font-size:12px;color:var(--muted);margin:0}'
def buy_block(name,title_q,compact=False):
    a=amazon(title_q)
    return ('<section class="card" data-seo="aff"><h2>Voir le prix du %s</h2>'
      '<p>Comparez le prix actuel de ce téléviseur chez un marchand, avant d\'acheter.</p>'
      '<a class="buy" href="%s" target="_blank" rel="sponsored nofollow noopener noreferrer" data-shop="amazon" data-l="%s">Voir le prix sur Amazon</a>'
      '<p class="aff">Lien d\'affiliation (Partenaire Amazon) : nous sommes rémunérés sans surcoût pour vous. En tant que Partenaire Amazon, je réalise un bénéfice sur les achats remplissant les conditions requises.</p></section>')%(esc(name),a,esc(name))
def addcss(s):
    return s if '.buy{' in s else s.replace('</style></head>',CSS+'</style></head>',1)
def setmeta(p,title,desc):
    s=rd(p)
    s=re.sub(r'<title>[^<]*</title>','<title>%s</title>'%esc(title),s,1)
    s=re.sub(r'(<meta name="description" content=")[^"]*','\\g<1>'+esc(desc).replace('\\','\\\\'),s,1)
    s=re.sub(r'(<meta property="og:title" content=")[^"]*','\\g<1>'+esc(title).replace('\\','\\\\'),s,1)
    s=re.sub(r'(<meta property="og:description" content=")[^"]*','\\g<1>'+esc(desc).replace('\\','\\\\'),s,1)
    wr(p,s)
S=' | Mon Bon Écran'
META={
 'reglages/samsung/':('Réglage TV Samsung : meilleurs réglages image et fiches',
   "Meilleur réglage image d'une TV Samsung (OLED, Neo QLED, QLED) : modes cinéma, jeu vidéo et sport, réglages par modèle de 2023 à 2026 (S95H, S92H, S90D…)."),
 'reglages/lg/':('Réglage TV LG OLED et QNED : meilleurs réglages image',
   "Meilleur réglage image d'une TV LG (OLED evo C6, G6, B6, QNED) : modes cinéma, jeu vidéo et sport, réglages par modèle de 2023 à 2026 et fiches techniques."),
 'reglages/tcl/':('Réglage TV TCL : meilleurs réglages image Mini LED',
   "Meilleur réglage image d'une TV TCL (C89L, C8L, C7L, X11L…) : modes cinéma, jeu vidéo et sport, réglages par modèle de 2023 à 2026 et fiches techniques."),
 'regler-sa-tele/':('Meilleur réglage image TV : Samsung, LG, TCL, Hisense, Sony',
   "Meilleur réglage image TV : choisissez votre modèle et obtenez des valeurs de départ (cinéma, jeu, sport) avec un niveau de fiabilité pour chaque réglage."),
 'comparateur/':('Comparatif TV : comparez 2 ou 3 téléviseurs côte à côte',
   "Comparatif de téléviseurs : mettez 2 ou 3 TV face à face (OLED, Mini LED, QLED) : note sur 10, fréquence, HDMI 2.1, son, points forts et faibles."),
 'choisir-sa-tele/':('Quelle TV choisir en 2026 ? Guide d\'achat en 4 questions',
   "Quelle TV acheter en 2026 ? Répondez à 4 questions (budget, taille, jeu vidéo PS5/Xbox, technologie) et obtenez un top 3 noté sur 10, avec les prix à comparer."),
 'classements-par-budget/':('Meilleure TV 2026 par budget : top 3 qualité-prix'+S,
   "Meilleure TV qualité-prix 2026 pour chaque budget, de moins de 500 € à plus de 2 500 € : top 3, notes sur 10, technologie conseillée et points forts."),
 'guide-des-technologies/':('OLED, QLED, Mini LED ou LED : quelle TV acheter ?'+S,
   "OLED, QLED, Mini LED ou LED : quelle technologie de TV choisir ? Avantages, limites et budget habituel pour acheter selon votre pièce et vos usages."),
}
for k,(t,d) in META.items(): setmeta(k+'index.html',t,d)

# collect fiches
def h1(s):
    m=re.search(r'<h1>(.*?)</h1>',s,re.S); return html.unescape(m.group(1)).replace(S,'').strip() if m else ''
mains={}; allf=[]
for d,_,fs in os.walk(os.path.join(R,'fiches')):
    if 'index.html' not in fs: continue
    rel=os.path.relpath(os.path.join(d,'index.html'),R)
    if rel=='fiches/index.html': continue
    s=rd(rel); t=h1(s)
    if not t.startswith('Fiche technique'): continue
    allf.append((rel,t))
    if 'pouces' not in t: mains[rel]=t
BR={'hisense':'Hisense','lg':'LG','panasonic':'Panasonic','philips':'Philips','samsung':'Samsung','sony':'Sony','tcl':'TCL','xiaomi':'Xiaomi','thomson':'Thomson'}
def brand_of(t):
    w=t.replace('Fiche technique ','').split()[0].lower()
    return w
groups={}
seen=set()
for rel,t in sorted(mains.items(),key=lambda x:x[1]):
    name=t.replace('Fiche technique ','')
    if name in seen: continue
    seen.add(name)
    groups.setdefault(brand_of(t),[]).append(('/'+rel.replace('index.html',''),name))
print({k:len(v) for k,v in groups.items()})

# hub
def cards(brands):
    out=''
    for b in brands:
        if b not in groups: continue
        out+='<section class="card"><h2>Fiches techniques %s</h2><ul>%s</ul></section>'%(BR.get(b,b.title()),''.join('<li><a href="%s">%s</a></li>'%(u,esc(n)) for u,n in groups[b]))
    return out
head=rd('fiches/hisense-a7q/index.html')
hs=head[:head.find('<body>')]
hs=re.sub(r'<title>[^<]*</title>','<title>Fiches techniques TV : Samsung, LG, Sony, Hisense, Philips</title>',hs,1)
DESC="Fiches techniques TV 2023-2026 : Samsung, LG, Sony, Hisense, Philips, Panasonic, TCL, Xiaomi. Technologie, HDMI 2.1, HDR, dimensions et VESA par taille."
hs=re.sub(r'(<meta name="description" content=")[^"]*','\\g<1>'+DESC,hs,1)
hs=re.sub(r'(<meta property="og:description" content=")[^"]*','\\g<1>'+DESC,hs,1)
hs=re.sub(r'(<meta property="og:title" content=")[^"]*','\\g<1>Fiches techniques TV : toutes les marques'+S,hs,1)
hs=hs.replace('/fiches/hisense-a7q/','/fiches/')
hs=re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>','',hs,flags=re.S)
hs=hs.replace('og:type" content="article"','og:type" content="website"')
hs=addcss(hs)
order=['samsung','lg','sony','hisense','tcl','philips','panasonic','xiaomi']
hub=(hs+'<body><main><nav><a href="/">Accueil</a> › Fiches techniques</nav><h1>Fiches techniques TV par marque</h1>'
 '<p class="lead">Caractéristiques vérifiées des téléviseurs Samsung, LG, Sony, Hisense, TCL, Philips, Panasonic et Xiaomi : technologie, HDMI, HDR, dimensions et VESA, taille par taille.</p>'
 +cards(order)+
 '<p><a class="btn" href="/comparateur/">Comparer 2 ou 3 TV</a></p><p><a class="btn" href="/choisir-sa-tele/">Quelle TV choisir ?</a></p><p><a class="btn" href="/classements-par-budget/">Meilleure TV par budget</a></p>'
 '<p class="note">Mon Bon Écran est un site indépendant. Les informations sont données à titre informatif et doivent être vérifiées sur la fiche exacte du fabricant ou du marchand.</p></main><script src="/mbe-analytics.js" defer></script></body></html>')
wr('fiches/index.html',hub)
# sitemap
sm=rd('sitemap.xml')
if 'monbonecran.fr/fiches/</loc>' not in sm:
    sm=sm.replace('<url><loc>https://monbonecran.fr/comparateur/</loc>','<url><loc>https://monbonecran.fr/fiches/</loc><lastmod>2026-11-27</lastmod></url>\n<url><loc>https://monbonecran.fr/comparateur/</loc>',1)
    wr('sitemap.xml',sm)

# brand pages: fiches section
for b,p in (('samsung','reglages/samsung/index.html'),('lg','reglages/lg/index.html'),('tcl','reglages/tcl/index.html')):
    s=rd(p)
    if 'data-seo="fiches"' in s: continue
    sec='<section class="card" data-seo="fiches"><h2>Fiches techniques %s</h2><p>Caractéristiques vérifiées, par taille d\'écran : technologie, HDMI, HDR, dimensions, VESA.</p><ul>%s</ul><p><a href="/fiches/">Toutes les fiches techniques TV</a> · <a href="/comparateur/">Comparer des TV</a> · <a href="/choisir-sa-tele/">Quelle TV choisir ?</a></p></section>'%(BR[b],''.join('<li><a href="%s">%s</a></li>'%(u,esc(n)) for u,n in groups.get(b,[])))
    i=s.find('<section class="card"><h2>Votre TV')
    assert i>0,p
    wr(p,s[:i]+sec+s[i:])

# hub pages cross link
LINK='<section class="card" data-seo="fiches-hub"><h2>Fiches techniques des TV</h2><p>Technologie, HDMI 2.1, HDR, dimensions et VESA, taille par taille : <a href="/fiches/">toutes les fiches techniques TV</a>.</p></section>'
for p in ('regler-sa-tele','comparateur','choisir-sa-tele','classements-par-budget','guide-des-technologies'):
    f=p+'/index.html'; s=rd(f)
    if 'data-seo="fiches-hub"' in s: continue
    i=s.rfind('</main>')
    if i<0: print('NO MAIN',f); continue
    wr(f,s[:i]+LINK+s[i:])

# affiliate on fiches
n=0;miss=[]
for rel,t in allf:
    s=rd(rel)
    if 'data-seo="aff"' in s: continue
    name=t.replace('Fiche technique ','')
    name=re.sub(r' 20\d\d$','',name)
    s=re.sub(r'<h1>(.*?) \| Mon Bon Écran</h1>',r'<h1>\1</h1>',s,1)
    blk=buy_block(name,name+' TV')+'<p><a class="btn" href="/fiches/">Toutes les fiches techniques TV</a> <a class="btn" href="/comparateur/">Comparer des TV</a></p>'
    for anchor in ('<p class="source">','<p><a class="btn"','<p class="note">Mon Bon'):
        i=s.find(anchor)
        if i>0: s=s[:i]+blk+s[i:]; break
    else: miss.append(rel); continue
    s=addcss(s)
    if 'mbe-analytics.js' not in s: s=s.replace('</body>','<script src="/mbe-analytics.js" defer></script></body>',1)
    wr(rel,s); n+=1
print('fiches aff',n,'miss',miss)
# affiliate on reglages models
n=0;miss=[]
for d in sorted(os.listdir(os.path.join(R,'reglages'))):
    rel='reglages/%s/index.html'%d
    if d in ('samsung','lg','tcl') or not os.path.exists(os.path.join(R,rel)): continue
    s=rd(rel)
    if 'data-seo="aff"' in s: continue
    m=re.search(r'<h1>Réglages (.*?)(?: ?:.*)?</h1>',s)
    if not m: miss.append(rel); continue
    name=html.unescape(m.group(1)).strip()
    blk=buy_block(name,name+' TV')
    m2=re.search(r'<p class="lvl".*?</p>',s,re.S)
    if not m2: miss.append(rel); continue
    s=s[:m2.end()]+blk+s[m2.end():]
    s=addcss(s)
    wr(rel,s); n+=1
print('reglages aff',n,'miss',miss)
