import os,re,html,glob,json
import sys; R=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
S=' | Mon Bon Écran'
def esc(s): return html.escape(s,quote=True)
def rows(s):
    return {re.sub(r'<[^>]+>','',a).strip():html.unescape(re.sub(r'<[^>]+>','',b).strip()) for a,b in re.findall(r'<tr><th[^>]*>(.*?)</th><td[^>]*>(.*?)</td></tr>',s,re.S)}
def ok(v): return bool(v) and v not in('—','-')
def first(v): return v.split(' · ')[0].strip()
report=[];n=0
for f in sorted(glob.glob(R+'/fiches/*/*/index.html')):
    rel=os.path.relpath(f,R)
    if not re.search(r'/\d+/index\.html$',rel): continue
    s=open(f,encoding='utf-8').read()
    if 'data-meta="size-v2"' in s: continue
    r=rows(s)
    ns=re.sub(r'<[^>]+>','',re.search(r'<h1>(.*?)</h1>',s,re.S).group(1)).replace('Fiche technique ','').strip()   # ex. Hisense A7Q 55 pouces
    m=re.search(r'\((20\d\d)\)',re.search(r'<meta name="description" content="([^"]*)"',s).group(1))
    year=m.group(1) if m else ''
    tech=first(r['Technologie']) if ok(r.get('Technologie','')) else ''
    res=first(r['Résolution']) if ok(r.get('Résolution','')) else ''
    freq=first(r['Fréquence']) if ok(r.get('Fréquence','')) else ''
    dims=r.get('Dimensions',''); dims1=first(dims) if ok(dims) else ''
    poids=r.get('Poids',''); poids1=first(poids) if ok(poids) else ''
    vesa=r.get('VESA','') if ok(r.get('VESA','')) else ''
    # titre
    if dims1 and vesa: t='%s : fiche technique, dimensions et VESA'%ns
    elif dims1: t='%s : fiche technique, dimensions et poids'%ns
    else: t='%s : fiche technique et caractéristiques'%ns
    title=t+S
    if len(title)>72: title=t
    # description : uniquement des valeurs lues dans le tableau de la page
    head='%s%s'%(ns,' (%s)'%year if year else '')
    parts=[]
    if tech or res: parts.append(', '.join(x for x in (tech,res) if x))
    dim_txt=[]
    if dims1: dim_txt.append('dimensions %s'%dims1)
    if poids1: dim_txt.append('poids %s'%poids1)
    if vesa: dim_txt.append('VESA %s'%vesa)
    def build(drop):
        p=[]
        if 'tf' not in drop and (tech or res): p.append(', '.join(x for x in (tech,res) if x))
        if 'fr' not in drop and freq: p.append(freq)
        d=[]
        if dims1: d.append('dimensions %s'%dims1)
        if 'po' not in drop and poids1: d.append('poids %s'%poids1)
        if vesa: d.append('VESA %s'%vesa)
        out='Fiche technique du %s'%head
        if p: out+=' : '+', '.join(p)
        if d: out+=('. ' if p else ' : ')+', '.join(d).capitalize() if not p else '. '+', '.join(d)[0].upper()+', '.join(d)[1:]
        return out+'.'
    desc=build(())
    for drop in (('fr',),('fr','po'),('fr','po','tf')):
        if len(desc)<=165: break
        desc=build(drop)
    # résumé visible (lead) : mêmes données, phrase complète
    bits=[]
    if tech or res: bits.append('%s : %s.'%(head,', '.join(x for x in (tech,res,freq) if x)))
    d=[]
    if ok(dims): d.append('dimensions %s'%dims)
    if ok(poids): d.append('poids %s'%poids)
    if vesa: d.append('fixation murale VESA %s'%vesa)
    if d: bits.append(('Pour cette taille : %s.'%'; '.join(d)).replace('Pour cette taille : d','Pour cette taille : d'))
    lead=' '.join(bits) if bits else None
    # application
    o=s
    s=re.sub(r'<title>[^<]*</title>','<title>%s</title>'%esc(title),s,1)
    s=re.sub(r'(<meta name="description" content=")[^"]*','\\g<1>'+esc(desc).replace('\\','\\\\'),s,1)
    s=re.sub(r'(<meta property="og:title" content=")[^"]*','\\g<1>'+esc(title).replace('\\','\\\\'),s,1)
    s=re.sub(r'(<meta property="og:description" content=")[^"]*','\\g<1>'+esc(desc).replace('\\','\\\\'),s,1)
    def ld(m):
        j=json.loads(m.group(1)); j['headline']=title; j['description']=desc
        return '<script type="application/ld+json">'+json.dumps(j,ensure_ascii=False,separators=(',',':'))+'</script>'
    s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',ld,s,1,flags=re.S)
    if lead: s=re.sub(r'<p class="lead">.*?</p>','<p class="lead">%s</p>'%esc(lead),s,1)
    s=s.replace('<head>','<head><!-- data-meta="size-v2" -->',1) if False else s
    s=s.replace('<meta name="theme-color"','<meta data-meta="size-v2" name="theme-color"',1)
    open(f,'w',encoding='utf-8').write(s); n+=1
    report.append((rel,title,desc,lead))
print(n)
json.dump(report,open('/tmp/claude-0/-home-claude/e64fed84-31fd-5808-b285-0863b1d583f9/scratchpad/size_report.json','w'),ensure_ascii=False,indent=0)
for r in report[:3]+report[150:152]+report[-2:]: print('\n',r[0],'\nT:',r[1],'(%d)'%len(r[1]),'\nD:',r[2],'(%d)'%len(r[2]),'\nL:',r[3])
