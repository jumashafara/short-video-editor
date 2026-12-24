"""Storyboard: real frames with the planned words and graphics drawn on, using the video's own styles.
still(n,src,t) makes a frame with the final framing; scene(...) adds a panel; make(title,sub) writes sb.png."""
import re,subprocess,os
from framing import plan,chain
P=[];Z='<div class="zn" style="left:0;right:0;top:0;height:200px">TikTok tabs and search</div><div class="zn" style="right:0;width:150px;top:800px;height:750px"><span style="transform:rotate(90deg);white-space:nowrap">Like, comment, share</span></div><div class="zn" style="left:0;right:0;bottom:0;height:370px">Your name and caption</div>'
def still(n,src,t):
    f=chain(plan(),'0:v','v').rstrip(';')
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(t),'-i',f'r{src}.mp4','-filter_complex',f,'-map','[v]','-frames:v','1','-update','1',f'w{n}.png'],check=True)
def cap(words,mode='S'):
    h=' '.join(f'<span class="{"k" if w[0]=="*" else ""}">{w.lstrip("*").replace("§"," ")}</span>' if w!='/' else '<br>' for w in words.split())
    return f'<div class="cap {mode}"><div class="fit">{h}</div></div>'
def big(text,y=330,size=230,orange=False): return f'<div class="big{" o" if orange else ""}" style="top:{y}px;font-size:{size}px">{text}</div>'
def scene(time,title,frame,graphics,why,note='',zones=False): P.append((time,title,frame,graphics+(Z if zones else ''),why,note))
def make(title,sub,cols=None):
    cols=cols or (4 if len(P)<=8 else 5 if len(P)<=15 else 7);rows=-(-len(P)//cols)
    css=re.sub(r'#root>\*','.v>*',open('style.css').read()).replace('html,body{background:transparent}','')
    o=''.join(f'<section><div class="box"><div class="v"><img src="w{n}.png">{g}</div></div><div class="m"><span>{t}</span><h2>{h}</h2></div><p>{w}</p>'+(f'<p class="nt">{x}</p>' if x else '')+'</section>' for t,h,n,g,w,x in P)
    w=128+cols*384+(cols-1)*40
    open('sb.html','w').write(f'''<!doctype html><meta charset=utf-8><link rel=stylesheet href=fonts/fonts.css><style>{css}
body{{background:#f4f2ec;color:#17171c;font-family:"DM Sans";width:{w}px;padding:64px}}body>h1{{font:400 84px/1 "DM Serif Text"}}.sub{{font-size:28px;color:#55545c;margin:20px 0 46px;line-height:1.45}}
main{{display:grid;grid-template-columns:repeat({cols},384px);gap:50px 40px}}.box{{width:384px;height:683px;overflow:hidden;border-radius:16px;background:#000}}.v{{width:1080px;height:1920px;position:relative;transform:scale(.35556);transform-origin:0 0;overflow:hidden}}.v>*{{position:absolute}}.v>img:first-child{{left:0;top:0;width:1080px}}.v *{{opacity:1!important}}
.zn{{background:rgba(226,81,11,.42);color:#fff;font-weight:800;font-size:44px;display:flex;align-items:center;justify-content:center;text-align:center}}
.m{{display:flex;gap:12px;align-items:baseline;margin-top:16px}}.m span{{font:500 23px "DM Mono";color:#e2510b}}section>.m h2{{font:400 32px "DM Serif Text"}}section>p{{font-size:21.5px;line-height:1.42;color:#55545c;margin-top:6px}}section>p.nt{{color:#b33c00;font-weight:600}}
</style><h1>{title}</h1><div class=sub>{sub}</div><main>{o}</main><script>document.fonts.ready.then(()=>document.querySelectorAll(".fit").forEach(e=>{{const w=e.offsetWidth;if(w>985)e.style.fontSize=(985/w)+"em"}}))</script>''')
    subprocess.run(['bash','chrome.sh','sb.html','sb.png',str(w),str(330+rows*900)],check=True);print('sb.png',len(P),'panels')
