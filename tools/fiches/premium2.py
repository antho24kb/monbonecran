import os,re,glob
import sys; R=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
CSS='''<style>/*premium-v2*/
:root{--bg:#faf7f1;--panel:#ffffff;--ink:#1d1a24;--muted:#6f6a78;--gold:#9a7424;--gold2:#7d5d17;--line:rgba(154,116,36,.28);--accent:#9a7424}
*{box-sizing:border-box}html{background:var(--bg)}
body{margin:0;color:var(--ink);background:radial-gradient(900px 520px at 0 -10%,rgba(217,180,108,.28),transparent 62%),radial-gradient(700px 500px at 110% 0,rgba(150,120,220,.12),transparent 60%),var(--bg);font:16.5px/1.6 Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
main{max-width:760px;margin:auto;padding:22px 18px 64px}
a{color:var(--gold2)}
nav{font-size:13px;letter-spacing:.02em;margin-bottom:26px;color:var(--muted)}nav a{color:var(--muted);text-decoration:none}nav a:hover{color:var(--gold2)}
h1{font:800 clamp(30px,7.4vw,46px)/1.08 Manrope,-apple-system,sans-serif;margin:0 0 14px;letter-spacing:-.02em;color:#17131f}
h1::before{content:"MON BON ÉCRAN · TV";display:block;font:700 11px/1 Manrope,sans-serif;letter-spacing:.22em;color:var(--gold);margin-bottom:12px}
h2{font:800 20px/1.2 Manrope,-apple-system,sans-serif;margin:0 0 14px;color:#17131f;letter-spacing:-.01em}
.lead{color:var(--muted);font-size:17.5px;margin:0 0 6px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:20px 18px;margin:22px 0;box-shadow:0 14px 34px rgba(90,65,20,.09),inset 0 1px 0 #fff}
table{border-collapse:collapse;width:100%}th,td{text-align:left;padding:13px 6px;border-bottom:1px solid rgba(60,40,10,.09);vertical-align:top}tr:last-child th,tr:last-child td{border-bottom:0}
th{width:38%;color:var(--gold);font-weight:700;font-size:14px;letter-spacing:.02em}td{color:var(--ink)}
.source,.note{color:var(--muted);font-size:13px}
.card ul{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:1fr 1fr;gap:8px}.card li a{display:block;padding:11px 12px;border:1px solid var(--line);border-radius:12px;color:var(--ink);text-decoration:none;font-size:14.5px;background:#fffdf9}.card li a:hover{border-color:var(--gold);color:var(--gold2)}
.buy{display:block;text-align:center;background:linear-gradient(135deg,#f2d8a0,#d9b46c 55%,#b98d3f);color:#17120a;text-decoration:none;border-radius:14px;padding:15px 18px;font:800 16px Manrope,sans-serif;margin:14px 0 8px;box-shadow:0 10px 24px rgba(185,141,63,.32)}
.aff{font-size:12px;color:var(--muted);margin:0}
[data-seo=aff]{border-color:rgba(154,116,36,.55)}
.links{display:grid;gap:10px;margin:22px 0}
.lk,.btn{display:flex;align-items:center;justify-content:space-between;gap:12px;background:#fff;border:1px solid var(--line);color:var(--ink);text-decoration:none;border-radius:14px;padding:14px 16px;font-weight:700;font-size:15.5px;margin:0;box-shadow:0 6px 16px rgba(90,65,20,.06)}
.lk i{font-style:normal;color:var(--gold);font-size:22px;line-height:1}
.lk:hover,.btn:hover{border-color:var(--gold);background:#fffdf9}
.links .lk:first-child{border-color:rgba(154,116,36,.55)}
@media(max-width:380px){.card ul{grid-template-columns:1fr}}
</style>'''
n=0
for f in glob.glob(R+'/fiches/**/index.html',recursive=True):
    s=open(f,encoding='utf-8').read()
    if 'premium-v1' not in s: continue
    s=re.sub(r'<style>/\*premium-v1\*/.*?</style>',lambda m:CSS,s,1,flags=re.S)
    s=s.replace('content="#0a0a10"','content="#faf7f1"')
    open(f,'w',encoding='utf-8').write(s); n+=1
print(n)
