"""Comic style, graphics side. A video.py does: from comickit import *; load(CAP); bg(...); ...; build()
Captions are the same as in kit.py (S = a speech bubble, / breaks a line, *word = italic serif, X = no bubble).
Helpers: bg letters boxes side big_time ring moon end_card, plus everything in kit.py. Colours: khaki #b3a87f, black #0a0b0e, wall white #ecefe8."""
import kit
from kit import *
LINE=[950,700];BG=[]
def bg(name,t): BG.append([name,round(max(0,t),3)])            # khaki | night | white, from second t
def bubbles():
    pb=-9
    for g,(m,ws) in enumerate(GR):
        if m=='X': continue
        a=0 if g==0 else max(0,ws[0][2]-.06);nx=GR[g+1][1][0][2]-.07 if g+1<len(GR) else DUR;b=min(nx,ws[-1][2]+1.0);h='';cur=0;ls={}
        for k,(w,li,s,_) in enumerate(ws):
            if w=='_': continue
            if li!=cur: h+='<br>';cur=li
            key=w[0]=='*';w=w.lstrip('*').replace('§',' ');ls[li]=ls.get(li,0)+len(w)+1
            h+=f'<span id="c{g}_{k}" class="{"k" if key else ""}">{html.escape(w)}</span> '
            if k: tf.append(f'tl.fromTo("#c{g}_{k}",{{opacity:0}},{{opacity:1,duration:.08}},{max(0,s-.05):.3f});')
        z=min(104,round(880/(max(ls.values())*.47)));F.append(f'<div class="cp" id="g{g}"><div class="bl" style="font-size:{z}px"><p>{h.strip()}</p></div></div>')
        tf.append(f'tl.set("#g{g}",{{opacity:1}},{a:.3f});tl.set("#g{g}",{{opacity:0}},{b:.3f});')
        if g: tf.append(f'tl.fromTo("#g{g}>div",{{scale:{.6 if a-pb>.3 else .93}}},{{scale:1,transformOrigin:"50% 110%",duration:.24,ease:"back.out(2)",immediateRender:false}},{a:.3f});')
        pb=b
kit.captions=bubbles
def letters(text,a,b,t=None,y=240,size=250):
    """Big comic letters. Once or twice in a whole video, never more. t = the moment they jump."""
    k=f'lt{len(B)}';B.append(f'<div class="lt" id="{k}" style="top:{y}px;font-size:{size}px"><b>{text}</b></div>')
    if a>0: pop('#'+k,a,b,.4)
    else: off(tb,'#'+k,b)
    t=a if t is None else t;tb.append(f'tl.fromTo("#{k} b",{{scale:1}},{{scale:1.14,duration:.1,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{t:.3f});');cue('thud',t)
def boxes(items,b):
    """Up to four slanted boxes: [(text, second), ...]. The one being said is khaki."""
    S=['0 0,100% 0,94% 100%,0 100%','6% 0,100% 0,100% 100%,0 100%','0 0,94% 0,100% 100%,0 100%','0 0,100% 0,100% 100%,6% 100%']
    for i,(x,a) in enumerate(items):
        B.append(f'<div class="tp" id="tp{i}" style="left:{(36,548)[i%2]}px;top:{210+i//2*248}px;clip-path:polygon({S[i]})"><div id="tq{i}" style="clip-path:polygon({S[i]})">{x}</div></div>');pop(f'#tp{i}',a-.04,b,.7,d=.26);cue('tick',a)
        if i+1<len(items): tb.append(f'tl.set("#tq{i}",{{backgroundColor:"#ecefe8"}},{items[i+1][1]:.3f});')
def side(where,a,b,text=None,y=225):
    """A small bubble from someone else, 'l' or 'r'. Without text it shows two lines, like a message."""
    k=f'mn{len(B)}';w=150 if text else 305;x=70 if where=='l' else 1010-w
    B.append(f'<div class="mn {where}" id="{k}" style="left:{x}px;top:{y}px;width:{w}px">{text or "<i style=width:210px></i><i style=width:150px></i>"}</div>');pop('#'+k,a-.04,b,.4);cue('pop',a)
CLOCK='<svg width=210 height=210 viewBox="0 0 100 100"><circle cx=50 cy=50 r=43 fill="#b3a87f" stroke="#0a0b0e" stroke-width=7 /><path d="M50 22V50L%s" fill=none stroke="#0a0b0e" stroke-width=8 stroke-linecap=round stroke-linejoin=round /></svg>'
def big_time(text,small,a,t2,b,hour=None,size=230):
    """The fact people must remember. small appears at t2. hour=9 adds a clock."""
    import math
    k=f'bt{len(B)}';r=math.radians((hour or 0)*30-90);c=CLOCK%f'{50+21*math.cos(r):.1f} {50+21*math.sin(r):.1f}' if hour else ''
    B.append(f'<div class="cp" id="{k}"><div class="bl big"><p>{c}<u style="font-size:{size}px">{text}<small id="{k}s">{small}</small></u></p></div></div>')
    pop('#'+k,a,b,.6);fade(f'#{k}s',t2-.05,None,14);cue('thud',a)
def ring(img,a,t,b):
    """Profile photo; the red LIVE ring closes around it at t. The only red in this style."""
    B.append(f'<div class="fc" id="fc"><div id="rg"></div><img src="{img}"></div>');pop('#fc',a,b,.5);tb.append(f'tl.set("#rg",{{opacity:0}},0);tl.fromTo("#rg",{{opacity:0,scale:1.1}},{{opacity:1,scale:1,duration:.3,ease:"power3.in",immediateRender:false}},{t-.2:.3f});');cue('pop',t+.08)
def moon(a,b):
    B.append('<svg id="mo" style="left:760px;top:215px" width=190 height=190 viewBox="0 0 100 100"><path d="M62 8A44 44 0 1 0 92 66A36 36 0 0 1 62 8Z" fill="#ecefe8"/></svg>')
    tb.append(f'tl.set("#mo",{{opacity:0}},0);tl.fromTo("#mo",{{opacity:0,y:170,rotation:-30}},{{opacity:1,y:0,rotation:0,duration:.6,ease:"power3.out",immediateRender:false}},{a:.3f});tl.set("#mo",{{opacity:0}},{b:.3f});')
def end_card(title,b1,b2,small,a):
    """title may hold <em>word</em>. Leave at least 2 s to read it: use "hold" in plan.json."""
    B.append(f'<div class="q" id="en">{title}<div><b>{b1}</b><b class="w">{b2}</b></div>'+(f'<small>{small}</small>' if small else '')+'</div>');pop('#en',a,None,.75);cue('chime',a+.1)
def name(who): F.append(f'<div class="tg" id="tag">{html.escape(who)}</div>')          # stays on for the whole video
def build(css='',files=()):
    if not BG: bg('khaki',0)
    json.dump({'line':LINE,'bg':sorted(BG,key=lambda x:x[1])},open('comic.json','w'));kit.build(open('comic.css').read()+css,files)
