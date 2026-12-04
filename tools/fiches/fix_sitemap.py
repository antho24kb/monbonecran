import os,re,subprocess,collections,json,glob
import sys; R=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
out=subprocess.run(['git','log','--no-renames','--name-status','--format=C\t%cs\t%s','main'],cwd=R,capture_output=True,text=True).stdout
commits=[];cur=None
for l in out.splitlines():
    if l.startswith('C\t'): x=l.split('\t',2); cur=[x[1],[],x[2] if len(x)>2 else '']; commits.append(cur)
    elif l.strip(): st,p=l.split('\t',1); cur[1].append((st,p))
ent=collections.defaultdict(list)
# lots de plus de 150 fichiers ignorés (retouches de forme), sauf ceux qui ajoutent du contenu visible (CONTENU)
CONTENU=('Maillage interne',)
for d,files,subj in commits:
    n=0 if subj.startswith(CONTENU) else len(files)
    for st,p in files: ent[p].append((d,st=='A',n))
def lastmod(path):
    e=ent.get(path,[])
    c=[d for d,add,n in e if add or n<=150]
    return max(c) if c else None
TODAY='2026-11-29'
over=set()
for f in glob.glob(R+'/fiches/*/*/index.html'):
    rel=os.path.relpath(f,R)
    if re.search(r'/\d+/index\.html$',rel): over.add('/'+rel[:-10])
over|={'/fiches/','/regler-sa-tele/','/fiches/tcl-x11l/'}
sm=open(R+'/sitemap.xml',encoding='utf-8').read()
miss=[];changed=0;n=0
def fix(m):
    global changed,n
    blk=m.group(0); loc=re.search(r'<loc>https://monbonecran.fr([^<]*)</loc>',blk).group(1); n+=1
    path=(loc[1:]+'index.html') if loc.endswith('/') else loc[1:]
    d=TODAY if loc in over else lastmod(path)
    if loc=='/': d=lastmod('index.html')
    if not d: miss.append(loc); return blk
    new=re.sub(r'<lastmod>[^<]*</lastmod>','',blk)
    new=new.replace('</loc>','</loc><lastmod>%s</lastmod>'%d,1)
    if new!=blk: changed+=1
    return new
sm2=re.sub(r'<url>.*?</url>',fix,sm,flags=re.S)
open(R+'/sitemap.xml','w',encoding='utf-8').write(sm2)
print('urls',n,'modifiées',changed,'sans date',miss[:5])
print(collections.Counter(re.findall(r'<lastmod>([^<]*)',sm2)).most_common(12))
