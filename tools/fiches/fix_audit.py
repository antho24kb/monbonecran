# MIGRATION UNIQUE (déjà appliquée le 2026-11-29) : conservée pour mémoire, à NE PAS relancer (la reconstruction du hub /fiches/ n est pas idempotente).
import os,re,html,glob,collections,json
import sys; R=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
def rd(p): return open(os.path.join(R,p),encoding='utf-8').read()
def wr(p,s): open(os.path.join(R,p),'w',encoding='utf-8').write(s)
def esc(s): return html.escape(s,quote=True)
def h1(s):
    m=re.search(r'<h1>(.*?)</h1>',s,re.S); return html.unescape(re.sub(r'<[^>]+>','',m.group(1))).strip() if m else ''
log=collections.Counter()
# ---- inventaire
fich={}
for f in glob.glob(R+'/fiches/**/index.html',recursive=True):
    rel=os.path.relpath(f,R)
    if rel=='fiches/index.html': continue
    s=open(f,encoding='utf-8').read()
    fich['/'+rel[:-10]]=s
legacy={}
for u,s in fich.items():
    m=re.search(r'<link rel="canonical" href="https://monbonecran.fr([^"]*)"',s)
    if m and m.group(1)!=u: legacy[u]=m.group(1)
print('legacy',len(legacy))
# ---- 1) liens vers anciennes URL -> canoniques (tous fichiers sauf les pages legacy elles-mêmes)
legfiles={u[1:]+'index.html' for u in legacy}
for d,_,fs in os.walk(R):
    if '/.git' in d: continue
    for f in fs:
        if not f.endswith(('.html','.js','.txt','.md','.json','.xml')): continue
        p=os.path.join(d,f); rel=os.path.relpath(p,R)
        if rel in legfiles: continue
        try: s=open(p,encoding='utf-8').read()
        except: continue
        o=s
        for L,C in legacy.items():
            if L in s: s=s.replace(L,C); log['legacy_link_%s'%rel.split('/')[0]]+=1
        if s!=o: wr(rel,s)
# ---- 1b) hub /fiches/ : reconstruire les listes avec URL canoniques uniquement
mains={u:s for u,s in fich.items() if u not in legacy and 'pouces' not in h1(s) and h1(s).startswith('Fiche technique')}
sizes={u:s for u,s in fich.items() if 'pouces' in h1(s)}
BR={'samsung':'Samsung','lg':'LG','sony':'Sony','hisense':'Hisense','tcl':'TCL','philips':'Philips','panasonic':'Panasonic','xiaomi':'Xiaomi','thomson':'Thomson'}
groups=collections.defaultdict(list)
for u,s in mains.items():
    n=h1(s).replace('Fiche technique ','')
    groups[n.split()[0].lower()].append((n,u))
hub=rd('fiches/index.html')
for b,items in groups.items():
    items.sort()
    pat=re.compile(r'(<section class="card"><h2>Fiches techniques %s</h2><ul>)(.*?)(</ul></section>)'%re.escape(BR.get(b,b.title())),re.S)
    new=''.join('<li><a href="%s">%s</a></li>'%(u,esc(n)) for n,u in items)
    hub,k=pat.subn(lambda m:m.group(1)+new+m.group(3),hub)
    log['hub_brand_rebuilt']+=k
    if k==0: print('hub: marque absente',b)
wr('fiches/index.html',hub)
# ---- 1c) reglages -> fiche principale (CTA existante) quand la page de réglages existe et ne la lie pas
for u,s in mains.items():
    slug=u.strip('/').split('/')[-1]
    rp='reglages/%s/index.html'%slug
    if not os.path.exists(os.path.join(R,rp)): continue
    r=rd(rp)
    if 'href="%s"'%u in r: continue
    name=re.sub(r' 20\d\d$','',h1(s).replace('Fiche technique ',''))
    cta='<p><a class="cta" href="%s">Voir la fiche technique du %s</a></p>'%(u,esc(name))
    i=r.find('<p class="lvl"')
    if i<0: print('pas de lvl',rp); continue
    wr(rp,r[:i]+cta+r[i:]); log['reglages_cta_ajoutee']+=1
# ---- 1d) deux pages de réglages orphelines : liens dans la section statique de /regler-sa-tele/
rs=rd('regler-sa-tele/index.html')
if 'reglages/toshiba-qv3363dg/' not in rs.split('<script')[0] or True:
    add=('<h3>Thomson</h3><ul><li><a href="/reglages/thomson-mg7c15/">Réglages Thomson MG7C15</a></li><li><a href="/reglages/thomson-qg3s15/">Réglages Thomson QG3S15</a></li><li><a href="/reglages/thomson-qg5c14/">Réglages Thomson QG5C14</a> (QLED · gamme 2024)</li><li><a href="/reglages/thomson-ug5x15/">Réglages Thomson UG5X15</a></li></ul>'
         '<h3>Toshiba</h3><ul><li><a href="/reglages/toshiba-qv3363dg/">Réglages Toshiba QV3363DG</a> (QLED · gamme 2025)</li></ul>')
    anchor='<p>Pas encore de télé ? Commencez par <a href="/choisir-sa-tele/">choisir la bonne</a>.</p>'
    assert rs.count(anchor)==1
    if '<h3>Toshiba</h3>' not in rs:
        rs=rs.replace(anchor,add+anchor); wr('regler-sa-tele/index.html',rs); log['orphelins_reglages_lies']+=1
# ---- 2) liens entre tailles + fiche principale
by_main=collections.defaultdict(list)
for u in sizes:
    by_main['/'.join(u.rstrip('/').split('/')[:-1])+'/'].append(u)
def sz(u): return int(u.rstrip('/').split('/')[-1])
for m,lst in by_main.items():
    lst.sort(key=sz)
    if m not in mains: print('taille sans fiche principale canonique',m); continue
    mname=re.sub(r' 20\d\d$','',h1(mains[m]).replace('Fiche technique ',''))
    # fiche principale : ajouter la liste si elle ne lie pas toutes ses tailles
    mp=m[1:]+'index.html'; ms=rd(mp)
    if 'data-seo="sizes"' not in ms and not all(('href="%s"'%x) in ms for x in lst):
        sec='<section class="card" data-seo="sizes"><h2>Fiches par taille du %s</h2><ul>%s</ul></section>'%(esc(mname),''.join('<li><a href="%s">%d pouces</a></li>'%(x,sz(x)) for x in lst))
        i=ms.find('<section class="card" data-seo="aff">'); assert i>0,mp
        wr(mp,ms[:i]+sec+ms[i:]); log['main_liste_tailles']+=1
    for x in lst:
        p=x[1:]+'index.html'; s=rd(p)
        if 'data-seo="sizes"' in s: continue
        sib=[y for y in lst if y!=x]
        sec=('<section class="card" data-seo="sizes"><h2>Autres tailles du %s</h2><ul><li><a href="%s">Fiche principale · toutes les tailles</a></li>%s</ul></section>'
             %(esc(mname),m,''.join('<li><a href="%s">%d pouces</a></li>'%(y,sz(y)) for y in sib)))
        i=s.find('<section class="card" data-seo="aff">'); assert i>0,p
        wr(p,s[:i]+sec+s[i:]); log['taille_liens']+=1
print(dict(log))
