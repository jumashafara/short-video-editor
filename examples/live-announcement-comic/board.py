"""Storyboard for the comic style. First: python3 comic.py frames 1 3.5,5.1,...  (gives f0.png and x0.png per panel). Needs face.png, a square photo."""
import subprocess
k=lambda s:f'<b class=k>{s}</b>'
def dots(c,g,glow): return f'<div class=top style="background:{g}"><div style="background:radial-gradient(circle,{c} 0 24%,transparent 26%) 0 0/34px 34px"></div><div style="background:radial-gradient(ellipse 760px 560px at 540px 560px,{glow} 40%,transparent)"></div></div>'
AQ=dots('#0a0b0e','#b3a87f','#b3a87f');NI=dots('#b3a87f','#0a0b0e','#0a0b0e');WH=dots('#b3a87f','#ecefe8','#ecefe8')
def fr(i,bg,x,tag=1): return bg+f'<div class=ln></div><div class=rm><img src=f{i}.png></div><div class=hd><img src=x{i}.png></div>{x}'+('<div class=tg>Juma</div>' if tag else '')
bl=lambda s,y=520,z=92,x=540:f'<div class=bl style="top:{y}px;left:{x}px;font-size:{z}px"><span>{s}</span></div>'
mini=lambda t,x,y,w,side:f'<div class="mn {side}" style="left:{x}px;top:{y}px;width:{w}px">{t}</div>'
bars=lambda *w:''.join(f'<i style="width:{a}px"></i>' for a in w)
moon='<svg style="left:760px;top:215px" width=190 height=190 viewBox="0 0 100 100"><path d="M62 8A44 44 0 1 0 92 66A36 36 0 0 1 62 8Z" fill="#ecefe8"/></svg>'
clock='<svg width=220 height=220 viewBox="0 0 100 100"><circle cx=50 cy=50 r=43 fill="#b3a87f" stroke="#0a0b0e" stroke-width=7 /><path d="M50 22V50H29" fill=none stroke="#0a0b0e" stroke-width=8 stroke-linecap=round stroke-linejoin=round /></svg>'
def tp(on):
    P=[('AI','36px,215px','0 0,100% 0,94% 100%,0 100%'),('Data science','548px,215px','6% 0,100% 0,100% 100%,0 100%'),('Software','36px,475px','0 0,94% 0,100% 100%,0 100%'),('Jobs','548px,475px','0 0,100% 0,100% 100%,6% 100%')]
    return ''.join(f'<div class="tp{" on" if t==on else ""}" style="left:{p.split(",")[0]};top:{p.split(",")[1]};clip-path:polygon({c})"><div style="clip-path:polygon({c})">{t}</div></div>' for t,p,c in P)
C=[
(fr(0,AQ,'<div class=lt>LIVE!</div>'+bl('I’ll be live '+k('tonight'),556,84)),'1. Opening','The only comic letters in the video. They land on the word “live”.'),
(fr(1,NI,moon+bl('and every '+k('night'),520,100,470)),'2. Every night','The dots turn to night and a moon comes up.'),
(fr(2,AQ,tp('Jobs')),'3. The topics','Four comic boxes. Each appears as you say it.'),
(fr(3,WH,bl('Come '+k('join me'),510,104,450)+mini('?',800,225,170,'r')+mini('?',90,265,150,'l')),'4. Join me','Question bubbles pop in from the sides when you say “ask a question”.'),
(fr(4,AQ,mini(bars(210,150),60,225,300,'l')+mini(bars(170,230),690,215,310,'r')+bl('different<br>'+k('professionals'),430,100)),'5. Different views','Other people’s bubbles appear around yours.'),
(fr(5,WH,f'<div class="bl big" style="top:240px;left:540px"><span>{clock}<u>9 PM<small>for one hour</small></u></span></div>'),'6. The time','The biggest thing on screen, because it’s what people must remember.'),
(fr(6,AQ,'<div class=fc><img src=face.png></div>'+bl('a '+k('red circle'),560,92)),'7. The red circle','The one place with red, since you’re talking about a red circle.'),
(fr(7,NI,f'<div class=q>Join me {k("live")}<div><b>9 to 10 PM</b><b class=w>Every night</b></div><small>Ugandan time</small></div>'),'8. The end','Time and place in one card, so nobody has to rewatch.')]
CSS='''*{box-sizing:border-box;margin:0}body{background:#fff;font-family:"DM Sans";color:#0a0b0e;padding:60px}h1{font:1000 76px/1 "DM Sans";letter-spacing:-.03em}.sub{font-size:31px;line-height:1.4;color:#55545c;margin:16px 0 40px}.g{display:grid;gap:40px 30px;grid-template-columns:repeat(4,432px)}.bx{width:432px;height:768px;overflow:hidden;border-radius:18px;box-shadow:0 0 0 2px #ddd}.c{font-size:27px;line-height:1.36;color:#55545c;margin-top:14px}.c b{display:block;color:#0a0b0e;font-weight:900;font-size:31px}
.v{width:1080px;height:1920px;position:relative;transform:scale(.4);transform-origin:0 0;overflow:hidden;background:#0a0b0e}.v>*{position:absolute}.top{inset:0;clip-path:polygon(0 0,100% 0,100% 700px,0 950px)}.top div{position:absolute;inset:0}
.ln{inset:0;background:#0a0b0e;clip-path:polygon(0 950px,100% 700px,100% 720px,0 970px)}.rm,.hd{inset:0}.rm{clip-path:polygon(0 970px,100% 720px,100% 100%,0 100%)}.hd{clip-path:polygon(0 0,100% 0,100% 722px,0 972px)}.rm img,.hd img{position:absolute;left:0;top:0;width:1080px}
.k{font:italic 400 1.14em/.98 "DM Serif Text";letter-spacing:-.02em}
.bl{background:#ecefe8;border:10px solid #0a0b0e;border-radius:70px;font-weight:900;letter-spacing:-.035em;line-height:1.1;padding:22px 48px 34px;text-align:center;white-space:nowrap;transform:translateX(-50%);box-shadow:13px 13px 0 #0a0b0e;isolation:isolate}.bl>span{position:relative;z-index:2;display:block}.bl:after{content:"";position:absolute;left:calc(50% - 20px);bottom:-46px;width:68px;height:68px;background:#ecefe8;border-right:10px solid #0a0b0e;border-bottom:10px solid #0a0b0e;transform:rotate(45deg) skew(12deg,12deg)}
.big{padding:44px 56px 56px}.big span{display:flex!important;gap:44px;align-items:center;text-align:left}.big u{text-decoration:none;font-size:230px;line-height:.9;font-weight:1000}.big small{display:block;font:italic 400 82px/1 "DM Serif Text";letter-spacing:-.02em;margin-top:22px}
.lt{left:0;right:0;top:212px;text-align:center;font:1000 290px/1 "DM Sans";letter-spacing:.01em;color:#ecefe8;-webkit-text-stroke:44px #0a0b0e;paint-order:stroke fill;transform:rotate(-5deg)}
.tg{left:36px;top:1450px;background:#0a0b0e;color:#ecefe8;font-weight:800;font-size:44px;border-radius:18px;padding:9px 22px 14px}
.tp{width:496px;height:244px;background:#0a0b0e}.tp div{position:absolute;inset:10px;background:#ecefe8;display:flex;align-items:center;justify-content:center;font-size:70px;font-weight:900;letter-spacing:-.035em}.tp.on div{background:#b3a87f}
.mn{background:#ecefe8;border:9px solid #0a0b0e;border-radius:50px;padding:20px 26px 26px;font:1000 120px/1 "DM Sans";text-align:center}.mn i{display:block;position:relative;z-index:2;height:22px;border-radius:20px;background:#0a0b0e;margin-top:16px;max-width:100%}.mn:after{content:"";position:absolute;bottom:-32px;width:46px;height:46px;background:#ecefe8;border-right:9px solid #0a0b0e;border-bottom:9px solid #0a0b0e;transform:rotate(45deg) skew(12deg,12deg)}.mn.l:after{left:34px}.mn.r:after{right:34px}
.fc{left:395px;top:212px;width:290px;height:290px;border-radius:50%;border:16px solid #e0142b;background:#ecefe8;padding:12px}.fc img{width:100%;height:100%;object-fit:cover;border-radius:50%}
.q{left:110px;width:860px;top:225px;background:#ecefe8;border:10px solid #b3a87f;border-radius:70px;padding:30px 20px 38px;text-align:center;font-size:122px;font-weight:1000;letter-spacing:-.045em;line-height:1.05}.q div{display:flex;gap:22px;justify-content:center;margin-top:26px}.q div b{background:#0a0b0e;color:#ecefe8;border-radius:60px;font-size:56px;padding:16px 40px 23px;letter-spacing:-.01em}.q div .w{background:#b3a87f;color:#0a0b0e}.q small{display:block;font:italic 400 62px/1 "DM Serif Text";letter-spacing:-.01em;margin-top:26px}'''
g=''.join(f'<div><div class=bx><div class=v>{f}</div></div><div class=c><b>{a}</b>{b}</div></div>' for f,a,b in C)
open('sb.html','w').write(f'<!doctype html><meta charset=utf-8><link rel=stylesheet href=fonts/fonts.css><style>{CSS}</style><h1>Live announcement: comic style</h1><div class=sub>27 seconds. Same cuts and voice as the one you posted. Comic letters appear only once.</div><div class=g>{g}</div>')
subprocess.run(['bash','chrome.sh','sb.html','sb.png','1938','2180'],check=True)
