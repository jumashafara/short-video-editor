"""Captions, graphics and timing helpers. A video.py does: from kit import *; load(CAP); ...scenes...; build()

Caption lines: "<mode> words". Every spoken word needs a token, in order, so timing stays locked to the voice.
  modes  S = one line at the top   L = two big lines (use / to break)   P = pill under a graphic   X = no caption
  *word  khaki serif key word      _ = skip this spoken word            § = a space inside one token
Layers: B is behind (graphics), F is in front (captions, names). tb and tf are their timelines.
Times come from the voice: at('word', after=seconds) is the moment that word is said."""
import html,json,os,re,shutil
W=[];GR=[];B=[];F=[];tb=[];tf=[];CUE={}
DUR=json.load(open('keep.json'))['N']/60
n_=lambda x:re.sub(r'[^a-z0-9]','',x.lower())
wt=lambda x:x.get('text',x.get('word'))
def load(cap,transcript='tb/transcript.json'):
    d=json.load(open(transcript));W.extend(d if isinstance(d,list) else d['words']);i=0
    for l in cap.strip('\n').split('\n'):
        if not l.strip(): continue
        m,ws=l[0],[]
        assert m in 'SLPX' and l[1:2]==' ',f'bad caption line: {l!r}'
        for li,line in enumerate(l[2:].split('/')):
            for w in line.split():
                x=W[min(i,len(W)-1)];ws.append((w,li,x['start'],wt(x)));i+=1
        GR.append((m,ws))
    if i!=len(W):
        import difflib
        C=[n_(w) for _,ws in GR for w,*_ in ws];V=[n_(wt(x)) for x in W];print(f'{i} caption words, {len(W)} spoken words. Differences:')
        for o,a,b,c,d in difflib.SequenceMatcher(None,C,V,autojunk=False).get_opcodes():
            if o!='equal': print(f'  {W[min(c,len(W)-1)]["start"]:.2f}s: caption {C[a:b]} | voice {V[c:d]}')
        raise SystemExit('Fix CAP so there is one caption word per spoken word.')
    for m,ws in GR:
        for w,_,s,o in ws:
            if w!='_' and n_(w)!=n_(o): print(f'  check {s:.2f}s: heard "{o}", caption says "{w}"')
def at(word,after=0):
    for x in W:
        if n_(wt(x))==word and x['start']>=after: return x['start']
    raise SystemExit(f'nobody says "{word}" after {after}s')
def cue(kind,t): CUE.setdefault(kind,[]).append(round(max(0,t),3))      # pop thud boom tick chime sweep whoosh count
def off(tl,sel,b): tl.append(f'tl.to("{sel}",{{opacity:0,duration:.14}},{b:.3f});')
def fade(sel,a,b=None,y=18,d=.22,tl=None):
    tl=tb if tl is None else tl
    tl.append(f'tl.fromTo("{sel}",{{opacity:0,y:{y}}},{{opacity:1,y:0,duration:{d},ease:"power3.out"}},{max(0,a):.3f});')
    if b: off(tl,sel,b)
def pop(sel,a,b=None,s=.6,e='back.out(1.8)',d=.34):
    a=max(0,a);tb.append(f'tl.set("{sel}",{{opacity:0}},0);tl.fromTo("{sel}",{{scale:{s}}},{{scale:1,duration:{d},ease:"{e}"}},{a:.3f});tl.to("{sel}",{{opacity:1,duration:.06}},{a:.3f});')
    if b: off(tb,sel,b)
def blink(k,a,n): tb.append(f'tl.fromTo("#{k}",{{opacity:1}},{{opacity:.15,duration:.35,yoyo:true,repeat:{n},ease:"sine.inOut",immediateRender:false}},{a:.3f});')
def count(k,to,a,dur,fr=0,dec=0): tb.append(f'(()=>{{const o={{v:{fr}}},e=document.getElementById("{k}");tl.to(o,{{v:{to},duration:{dur},ease:"power2.out",onUpdate:()=>{{e.textContent=o.v.toFixed({dec})}}}},{a:.3f})}})();')
def big(k,text,a,b=None,y=330,size=230,key=False,slam=False):
    """One giant serif word or line. key = italic. slam = drops in hard, for the biggest moments."""
    B.append(f'<div class="big{" o" if key else ""}" id="{k}" style="top:{y}px;font-size:{size}px">{text}</div>')
    pop('#'+k,a,b,*((1.4,'power3.in',.14) if slam else (.7,)));cue('boom' if slam else 'thud',a+(.1 if slam else 0))
def src(k,t,a,b,y=675): B.append(f'<div class="src" id="s{k}" style="top:{y}px"><span>{t}</span></div>');fade(f'#s{k}',a,b,10)
def rank(n,title,a,t2,b):
    k=f'r{n}';B.append(f'<div class="rk" id="{k}"><b>{n}</b><h3 id="{k}h">{title}</h3></div>');pop('#'+k,a,b,.7);cue('thud',a)
    tb.append(f'tl.set("#{k}h",{{opacity:0}},0);');fade(f'#{k}h',t2-.08,None,26);cue('pop',t2-.05)
def name(who,a,b,k='tag'): F.append(f'<div class="tag" id="{k}">{html.escape(who)}</div>');fade('#'+k,a,b,14,tl=tf)
def captions():
    for g,(m,ws) in enumerate(GR):
        if m=='X': continue
        a=max(0,ws[0][2]-.06);nx=GR[g+1][1][0][2]-.07 if g+1<len(GR) else DUR;b=min(nx,ws[-1][2]+1.0);h='';cur=0
        for k,(w,li,s,_) in enumerate(ws):
            if w=='_': continue
            if li!=cur: h+='<br>';cur=li
            key=w[0]=='*';w=w.lstrip('*').replace('§',' ')
            h+=f'<span id="c{g}_{k}" class="{"k" if key else ""}">{html.escape(w)}</span> '
            if k: tf.append(f'tl.fromTo("#c{g}_{k}",{{opacity:.28}},{{opacity:1,duration:.1}},{max(0,s-.03):.3f});')
            if key: tf.append(f'tl.fromTo("#c{g}_{k}",{{scale:.8}},{{scale:1,duration:.3,ease:"back.out(2.2)"}},{max(0,s-.03):.3f});')
        F.append(f'<div class="cap {m}" id="g{g}"><div class="fit">{h.strip()}</div></div>')
        if g==0: tf.append(f'tl.set("#g0",{{opacity:1}},0);tl.set("#g0",{{opacity:0}},{b:.3f});')
        else: tf.append(f'tl.fromTo("#g{g}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.14,ease:"power2.out"}},{a:.3f});tl.set("#g{g}",{{opacity:0}},{b:.3f});')
def build(css='',files=()):
    """Write the two layers (ovb, ovf) and cues.json. files = images the graphics use."""
    captions();css=open('style.css').read()+css
    json.dump({**CUE,'DUR':DUR},open('cues.json','w'))
    json.dump([[m,[w for w,*_ in ws]] for m,ws in GR],open('groups.json','w'))
    ids=re.findall(r'\bid="([^"]+)"',''.join(B+F));dup={x for x in ids if ids.count(x)>1}
    if dup: raise SystemExit(f'same id used twice: {dup}')
    for n,H,TL in (('ovb',B,tb),('ovf',F,tf)):
        shutil.rmtree(n,ignore_errors=True);shutil.copytree('fonts',n);shutil.copy('gsap.min.js',n)
        for f in files: shutil.copy(f,n)
        nl='\n'
        open(n+'/index.html','w').write(f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="fonts.css"><style>{css}</style><script src="gsap.min.js"></script></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{DUR:.5f}" data-width="1080" data-height="1920">
{nl.join(H)}
</div><script>
const fit=()=>document.querySelectorAll(".fit").forEach(e=>{{e.style.fontSize="";const w=e.offsetWidth;if(w>985)e.style.fontSize=(985/w)+"em"}});fit();document.fonts.ready.then(fit);
const tl=gsap.timeline({{paused:true}});
{nl.join(TL)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;
</script></body></html>''')
    print('ok:',len(GR),'caption lines,',round(DUR,2),'s')
