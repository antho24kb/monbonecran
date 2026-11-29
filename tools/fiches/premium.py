import os,re,glob
import sys; R=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
CSS='''<style>
:root{--bg:#0a0a10;--panel:#13131c;--panel2:#191925;--ink:#f3efe6;--muted:#a49fb3;--gold:#d9b46c;--gold2:#f2d8a0;--line:rgba(217,180,108,.22);--accent:#d9b46c}
*{box-sizing:border-box}html{background:var(--bg)}
body{margin:0;color:var(--ink);background:radial-gradient(900px 520px at 0 -10%,rgba(217,180,108,.14),transparent 62%),radial-gradient(700px 500px at 110% 0,rgba(110,80,200,.16),transparent 60%),var(--bg);font:16.5px/1.6 Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
main{max-width:760px;margin:auto;padding:22px 18px 64px}
a{color:var(--gold2)}
nav{font-size:13px;letter-spacing:.02em;margin-bottom:26px;color:var(--muted)}nav a{color:var(--muted);text-decoration:none}nav a:hover{color:var(--gold2)}
h1{font:800 clamp(30px,7.4vw,46px)/1.08 Manrope,-apple-system,sans-serif;margin:0 0 14px;letter-spacing:-.02em;background:linear-gradient(180deg,#fff,#e9dcc0);-webkit-background-clip:text;background-clip:text;color:transparent}
h1::before{content:"FICHE TECHNIQUE";display:block;font:700 11px/1 Manrope,sans-serif;letter-spacing:.22em;color:var(--gold);-webkit-text-fill-color:var(--gold);margin-bottom:12px}
h2{font:800 20px/1.2 Manrope,-apple-system,sans-serif;margin:0 0 14px;color:var(--gold2);letter-spacing:-.01em}
.lead{color:var(--muted);font-size:17.5px;margin:0 0 6px}
.card{background:linear-gradient(180deg,var(--panel2),var(--panel));border:1px solid var(--line);border-radius:20px;padding:20px 18px;margin:22px 0;box-shadow:0 18px 40px rgba(0,0,0,.45),inset 0 1px 0 rgba(255,255,255,.04)}
table{border-collapse:collapse;width:100%}th,td{text-align:left;padding:13px 6px;border-bottom:1px solid rgba(255,255,255,.07);vertical-align:top}tr:last-child th,tr:last-child td{border-bottom:0}
th{width:38%;color:var(--gold);font-weight:600;font-size:14px;letter-spacing:.02em}td{color:var(--ink)}
.source,.note{color:var(--muted);font-size:13px}
.card ul{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:1fr 1fr;gap:8px}.card li a{display:block;padding:11px 12px;border:1px solid var(--line);border-radius:12px;color:var(--ink);text-decoration:none;font-size:14.5px;background:rgba(255,255,255,.02)}.card li a:hover{border-color:var(--gold);color:var(--gold2)}
.buy{display:block;text-align:center;background:linear-gradient(135deg,#f2d8a0,#d9b46c 55%,#b98d3f);color:#17120a;text-decoration:none;border-radius:14px;padding:15px 18px;font:800 16px Manrope,sans-serif;margin:14px 0 8px;box-shadow:0 10px 26px rgba(217,180,108,.28)}
.aff{font-size:12px;color:var(--muted);margin:0}
[data-seo=aff]{border-color:rgba(217,180,108,.45)}
.links{display:grid;gap:10px;margin:22px 0}
.lk,.btn{display:flex;align-items:center;justify-content:space-between;gap:12px;background:var(--panel);border:1px solid var(--line);color:var(--ink);text-decoration:none;border-radius:14px;padding:14px 16px;font-weight:700;font-size:15.5px;margin:0}
.lk i{font-style:normal;color:var(--gold);font-size:22px;line-height:1}
.lk:hover,.btn:hover{border-color:var(--gold);background:var(--panel2)}
.links .lk:first-child{border-color:rgba(217,180,108,.5)}
@media(max-width:380px){.card ul{grid-template-columns:1fr}}
</style>'''
LAB={'/fiches/':'Toutes les fiches techniques TV','/comparateur/':'Comparer des TV'}
n=0
for f in glob.glob(R+'/fiches/**/index.html',recursive=True):
    s=open(f,encoding='utf-8',errors='replace').read()
    if '<style>' not in s: continue
    if 'premium-v1' in s: continue
    s=re.sub(r'<style>.*?</style>',lambda m:CSS.replace('<style>','<style>/*premium-v1*/',1),s,1,flags=re.S)
    s=s.replace('<meta name="viewport"','<meta name="theme-color" content="#0a0a10"><meta name="viewport"',1) if 'theme-color' not in s else s
    # regroup button links
    body_i=s.find('<h1>')
    head,body=s[:body_i],s[body_i:]
    btns=re.findall(r'<a class="btn" href="([^"]+)">([^<]+)</a>',body)
    if btns:
        body=re.sub(r'<p>(?:<a class="btn" href="[^"]+">[^<]+</a>\s*)+</p>','',body)
        order=[];seen=set()
        for u,t in btns:
            if u not in seen: seen.add(u);order.append((u,t))
        pri=lambda x:(0 if x[0].startswith('/reglages/') else 1 if x[0]=='/fiches/' else 2 if x[0]=='/comparateur/' else 3)
        order.sort(key=pri)
        grp='<div class="links">'+''.join('<a class="lk" href="%s"><span>%s</span><i>›</i></a>'%(u,t) for u,t in order)+'</div>'
        # source note before buy card
        m=re.search(r'<p class="source">.*?</p>',body)
        src=''
        if m: src=m.group(0); body=body.replace(src,'',1)
        k=body.find('<section class="card" data-seo="aff">')
        if k>0:
            e=body.find('</section>',k)+len('</section>')
            body=body[:e]+grp+src+body[e:]
        else:
            k=body.find('<p class="note">Mon Bon')
            if k<0: k=body.rfind('</main>')
            body=body[:k]+src+grp+body[k:]
    open(f,'w',encoding='utf-8').write(head+body); n+=1
print(n)
