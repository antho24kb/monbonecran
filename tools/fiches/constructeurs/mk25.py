import re,os,sys,json
R='/home/claude/release-bplus-v3'
def f(x):
    s=f'{x:,.1f}'.replace(',', ' ').replace('.',','); return s[:-2] if s.endswith(',0') else s
def dm(t): return ' × '.join(f(float(v)) for v in t.split('x'))
def make(sp):
    N=sp['name']; slug=sp['slug']; tech=sp['tech']; sizes=sp['sizes']; order=sorted(sizes,key=int)
    def rows(z):
        g=sp['rows']
        r=[('Technologie',sp['techfull']),('Résolution',sp.get('res','4K UHD · 3 840 × 2 160')),
           ('Tailles annoncées',(', '.join(order[:-1])+' et '+order[-1]+' pouces') if len(order)>1 and z is None else (order[0]+' pouces' if z is None else z+' pouces')),
           ('Fréquence',sp['hz'].get(z if z else 'main') or sp['hz']['*'])]+[(k,(v.get(z if z else 'main') or v['*']) if isinstance(v,dict) else v) for k,v in g]
        if z is None:
            if len(order)>1: r.append(('Dimensions, poids, VESA','Selon la taille : '+' · '.join(f'<a href="/fiches/{slug}/{q}/">{q}″</a>' for q in order)))
            else:
                a,b,w1,w2,v=sizes[order[0]]; r+=[('Dimensions',f'{dm(a)} mm avec pied · {dm(b)} mm sans pied'),('Poids',f'{f(float(w1))} kg avec pied · {f(float(w2))} kg sans pied'),('VESA',v+' mm')]
        else:
            a,b,w1,w2,v=sizes[z]; r+=[('Dimensions',f'{dm(a)} mm avec pied · {dm(b)} mm sans pied'),('Poids',f'{f(float(w1))} kg avec pied · {f(float(w2))} kg sans pied'),('VESA',v+' mm')]
        return '<tbody>'+''.join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k,v in r)+'</tbody>'
    def build(src,dst,z):
        s=open(f'{R}/{src}',encoding='utf-8').read()
        s=s.replace('QN80H',N).replace('qn80h',slug.split('samsung-')[1]) if False else s.replace('Samsung QN80H','Samsung '+N).replace('samsung-qn80h',slug).replace('QN80H',N)
        s=s.replace('Neo QLED 4K',tech+' 4K')
        s=re.sub(r'<tbody>.*?</tbody>',rows(z),s,flags=re.S); s=s.replace('2026',sp.get('year','2026'))
        if z is not None:
            s=s.replace('/65/',f'/{z}/').replace('65 pouces',f'{z} pouces').replace(N+' 65',N+' '+z)
        os.makedirs(os.path.dirname(f'{R}/{dst}'),exist_ok=True); open(f'{R}/{dst}','w',encoding='utf-8').write(s)
    build('fiches/samsung-qn80h/index.html',f'fiches/{slug}/index.html',None)
    if len(order)>1:
        for z in order: build('fiches/samsung-qn80h/65/index.html',f'fiches/{slug}/{z}/index.html',z)
    # sitemap
    sm=open(f'{R}/sitemap.xml',encoding='utf-8').read()
    a='<url><loc>https://monbonecran.fr/fiches/samsung-qn70h/</loc>'
    assert a in sm
    sm=sm.replace(a,f'<url><loc>https://monbonecran.fr/fiches/{slug}/</loc><changefreq>monthly</changefreq><priority>0.7</priority></url>'+a,1)
    b='  <url><loc>https://monbonecran.fr/fiches/samsung-qn70h/43/</loc></url>'
    assert b in sm
    if len(order)>1: sm=sm.replace(b,''.join(f'  <url><loc>https://monbonecran.fr/fiches/{slug}/{z}/</loc></url>\n' for z in order)+b,1)
    open(f'{R}/sitemap.xml','w',encoding='utf-8').write(sm)
    # carte outil
    s=open(f'{R}/index.html',encoding='utf-8').read()
    key=f'    "Samsung {N} {sp.get("year","2026")}": "/fiches/{slug}/",'
    anchor='    "Samsung QN70H 2026": "/fiches/samsung-qn70h/",'
    if key not in s:
        s=s.replace(anchor,key+'\n'+anchor,1); open(f'{R}/index.html','w',encoding='utf-8').write(s)
    # lien réglages
    p=f'{R}/reglages/{slug}/index.html'
    if os.path.isfile(p):
        s=open(p,encoding='utf-8').read()
        if f'/fiches/{slug}/' not in s and '<p class="lvl"' in s:
            s=s.replace('<p class="lvl"',f'<p><a class="cta" href="/fiches/{slug}/">Voir la fiche technique du Samsung {N}</a></p>\n<p class="lvl"',1); open(p,'w',encoding='utf-8').write(s)
        else: print('réglages: lien non ajouté (déjà présent ou pas de lvl)',slug)
    else: print('pas de page réglages',slug)
if __name__=='__main__': make(json.load(open(sys.argv[1])))
