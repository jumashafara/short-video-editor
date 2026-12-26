from kit import *
CAP='''P Listen, I’ll be
P *live *tonight,
P and *every *night
P for that matter.
S Talking about
S different *topics in tech.
S That is *AI,
S *data *science,
S software development,
S *jobs, etc.
S Come *join me,
S ask a *question,
S or *listen in to
S views from different
X professionals
S that will be
S on my *live.
S The time is
S *9 *PM
S for one hour,
S *9 *to *10 *PM
S Ugandan time.
S Don’t miss.
S If you’re seeing
S a *red *circle
S around my profile,
S it means that
S I am *live.
X Join'''
load(CAP)

B.append('<div class="lv" id="lv"><i id="lvd"></i>LIVE</div>');e=at('talking')-.1
tb.append('tl.set("#lv",{opacity:1},0);tl.fromTo("#lv",{scale:1.25},{scale:1,duration:.3,ease:"back.out(2)"},0);');cue('pop',.02)
blink('lvd',.3,5);off(tb,'#lv',e)
t=at('tonight');v=at('every')
B.append('<div class="big" id="tn" style="transform-origin:50% 0;top:330px;font-size:230px">Tonight.</div><div class="big o" id="ev" style="top:420px;font-size:145px">+ every night</div>')
pop("#tn",.35,e,.7);cue("thud",.4)
tb.append(f'tl.to("#tn",{{y:-20,scale:.48,duration:.22,ease:"power3.inOut"}},{v-.2:.3f});');pop('#ev',v-.02,e,1.35,'power3.in',.14);cue('boom',v+.1)
e=at('come')-.1;B.append('<div class="ch">'+''.join(f'<span id="t{k}">{x}</span>' for k,x in enumerate(('AI','Data science','Software','Jobs')))+'</div>')
T=[at('ai'),at('data'),at('software'),at('jobs')]
for k,t in enumerate(T):
    pop(f'#t{k}',t-.05,e);cue('pop',t-.05);tb.append(f'tl.set("#t{k}",{{backgroundColor:"#0a0b0e",color:"#b3a87f"}},{t-.05:.3f});')
    if k<3: tb.append(f'tl.to("#t{k}",{{backgroundColor:"#ecefe8",color:"#0a0b0e",duration:.15}},{T[k+1]-.05:.3f});')
a=at('ask');e=at('or')-.02+.6
B.append('<div class="bb" id="b1">How do I get into tech?</div><div class="bb r" id="b2">Ask me live</div>')
pop('#b1',a,e);cue('pop',a);pop('#b2',a+.6,e);cue('tick',a+.6)
t=at('professionals');e=at('the',15.2)-.1
B.append('<div class="big o" id="pr" style="top:340px;font-size:172px">professionals</div>');fade('#pr',t-.06,e,50);cue('thud',t)
t=at('9');u=at('9',18);e=at('dont')-.1
B.append('<div class="big" id="n1" style="top:300px;font-size:270px">9 PM</div><div class="big" id="n2" style="top:310px;font-size:240px">9–10 PM</div><div class="ug" id="n3" style="top:568px"><span>Uganda time · every night</span></div>')
pop('#n1',t-.05,u-.05,1.4,'power3.in',.14);cue('boom',t+.08);pop('#n2',u-.03,e,.8);cue('thud',u);t=at('ugandan');fade('#n3',t-.05,e);cue('chime',t)
t=at('red');e=at('join',25)-.08
B.append('<div class="pf" id="pf"><img src="face.png"><u id="rg"></u><b id="pl">LIVE</b></div>');fade('#pf',at('if'),e,30);cue('pop',at('if'))
tb.append(f'tl.set(["#rg","#pl"],{{opacity:0}},0);');pop('#rg',t,None,1.5,'power3.out',.25);cue('thud',t+.05)
tb.append(f'tl.fromTo("#rg",{{scale:1}},{{scale:1.07,duration:.4,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{t+.4:.3f});');u=at('live',24);pop('#pl',u-.05,None,.4);cue('chime',u)
t=at('join',25)
B.append('<div class="lv" id="lw"><i id="lwd"></i>LIVE</div><div class="big" id="jn" style="top:325px;font-size:210px">Join me.</div><div class="ug" id="jt" style="top:562px"><span>9 PM · every night</span></div>')
pop('#lw',t-.05);blink('lwd',t+.3,3);pop('#jn',t-.02,None,.75);cue('boom',t+.05);fade('#jt',t+.25);cue('tick',t+.3)
name('Juma',.6,4.4)

build(files=["face.png"])   # a square photo of the speaker
