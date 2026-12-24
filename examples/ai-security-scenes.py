# Scene code from the "Trust AI?" video (2:00): lists, a terminal, dots out of 100, a number counting up, a line graph, a vote.
# Reference only: the words and times belong to that video. Copy an idea, then retime it with at().
# 1 trust -> slow down
a=at('trust');z=at('slow');e=at('this',6)-.1
B.append('<div class="big" id="ta" style="top:330px;font-size:235px">Trust AI.<s id="tas" class="strike"></s></div><div class="big o" id="sd" style="top:405px;font-size:185px">Slow down.</div>')
pop('#ta',a-.05,e,.7);cue('thud',a)
tb.append(f'tl.set("#tas",{{scaleX:0}},0);tl.to("#tas",{{scaleX:1,duration:.2,ease:"power2.out"}},{z-.42:.3f});tl.to("#ta",{{y:-120,scale:.5,color:"rgba(23,23,28,.55)",duration:.24,ease:"power3.inOut"}},{z-.18:.3f});');cue('sweep',z-.42)
pop('#sd',z,e,1.4,'power3.in',.14);cue('boom',z+.1)
# 2 new worry
a=at('how',9.8);e=at('are',16.6)-.1
B.append('<div class="pl"><span id="q1">Is AI good enough?<s id="q1s"></s></span><span id="q2" class="o">Are we safe from it?</span></div>')
pop('#q1',a,e);cue('pop',a);t=at('proven');tb.append(f'tl.set("#q1s",{{scaleX:0}},0);tl.to("#q1s",{{scaleX:1,duration:.25}},{t:.3f});tl.to("#q1",{{opacity:.55,duration:.2}},{t+.2:.3f});');cue('tick',t)
t=at('new',15);pop('#q2',t,e);cue('thud',t)
t=[at('are',16.6),at('we',16.6),at('safe',16.6)];e=at('now',18.7)-.12
B.append('<div class="big" id="sf" style="top:310px;font-size:185px">'+' '.join(f'<span id="sf{k}" class="{"o" if k==2 else ""}">{x}</span>' for k,x in enumerate(('Are','we','safe?')))+'</div>')
for k,x in enumerate(t): fade(f'#sf{k}',x-.06,None,60)
off(tb,'#sf',e);cue('thud',t[2])
# 3 who
a=at('anthropic');b=at('open',21.5);e=at('are',24.2)-.08
B.append('<div class="co"><div id="co1"><b>Anthropic</b><span>makes Claude</span></div><div id="co2"><b>OpenAI</b><span>makes ChatGPT</span></div></div>')
pop('#co1',a-.05,e);pop('#co2',b-.05,e);cue('pop',a-.05);cue('pop',b-.05)
name('Juma',19.2,24.3)
a=at('slowing');e=at('and',30)-.08
B.append('<div class="hl" id="hl"><span>December 2026</span><b>Anthropic delays a new AI model and asks for rules</b></div>');fade('#hl',a,e,40,.3);cue('whoosh',a);src('hl','Reported 1 Dec 2026',a+.3,e,625)
a=at('three',33);e=at('reason',35.7)-.1
B.append('<div class="four">'+''.join(f'<b id="n{k}">{k}</b>' for k in(1,2,3))+'</div>')
for k in (1,2,3): pop(f'#n{k}',a+(k-1)*.3,e,.4);cue('tick',a+(k-1)*.3)
# 4 reason 1
rank(1,'AI can deceive humans',at('reason',35.8)-.06,at('can',37),at('you',38.4)-.08)
a=at('given',43)-.05;e=at('people',49.5)+.02
B.append('<div class="tm" id="t1"><p id="t1a"><u>goal:</u> do something good</p><p id="t1b"><u>method:</u> <i>lying</i></p><p id="t1c"><u>method:</u> <i>blackmail</i></p></div>');fade('#t1',a,e,30);cue('pop',a)
for k,t in (('a',at('good',43.9)),('b',at('lying')),('c',at('blackmailing'))): tb.append(f'tl.fromTo("#t1{k}",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:.35,ease:"none"}},{t-.05:.3f});');cue('tick',t);cue('tick',t+.15)
a=e+.02;e=at('but',51.9)-.08
B.append('<div class="gr" id="gd"><h4>blackmail in <em>96 of 100</em> tests</h4><div>'+''.join(f'<i class="{"d" if k<96 else ""}"></i>' for k in range(100))+'</div></div>')
fade('#gd',a,e,20,.15);tb.append(f'tl.to("#gd .d",{{backgroundColor:"#e2510b",duration:.08,stagger:.008}},{a+.12:.3f});');cue('sweep',a+.1);src('gd','Anthropic simulation, 2025: Claude Opus 4',a,e,600)
a=at('bank');b=at('government');e=at('what',57)-.08
B.append('<div class="ac"><div id="a1">Bank<em id="a1e">Access granted</em></div><div id="a2">Government data<em id="a2e">Access granted</em></div></div>')
for k,t in (('a1',a),('a2',b)): pop('#'+k,t-.08,e);tb.append(f'tl.set("#{k}e",{{opacity:0}},0);');pop(f'#{k}e',t+.28,None,.4);cue('pop',t-.05);cue('tick',t+.3)
cue('boom',at('happen'))
# 5 reason 2
rank(2,'AI makes hacking easy',at('reason',58)-.06,at('ai',59.5),at('people',62)-.08)
cue('thud',at('attack',65))
a=at('you',66.8)-.05;e=at('reason',68.8)-.08
B.append('<div class="big o" id="bn" style="top:320px;font-size:180px">$<u id="bnc">0.0</u> billion</div><div class="big" id="bs" style="top:505px;font-size:72px">stolen by hackers</div>')
fade('#bn',a,e,30);count('bnc',6.3,a+.05,.8,0,1);cue('sweep',a+.05);fade('#bs',a+.35,e);cue('boom',a+.85);src('bn','They used its internal AI tool (Binance report, Nov 2026)',a+.6,e,610)
# 6 reason 3
rank(3,'AI is building better AI',at('reason',68.8)-.06,at('becoming'),at('and',74.5)-.08)
cue('thud',at('selfimprovement'))
a=at('now',77.5)-.1;e=at('ai',83.5)-.1
B.append('<div class="tm" id="t2"><p><u>while</u> True:</p><p>&nbsp;&nbsp;ai = ai.<i>build_better_ai</i>()</p><p><u># version</u> <b id="vn">1</b></p></div>');fade('#t2',a,e,30);cue('pop',a)
for v,t in ((2,at('better',80)),(3,at('better',81.3)),(4,at('better',82.7))): tb.append(f'tl.set("#vn",{{textContent:"{v}"}},{t:.3f});tl.fromTo("#vn",{{scale:1.5}},{{scale:1,duration:.25,immediateRender:false}},{t:.3f});');cue('tick',t)
tb.append(f'(()=>{{const o={{v:4}},e=document.getElementById("vn");tl.to(o,{{v:999,duration:.55,ease:"power3.in",onUpdate:()=>{{if(o.v>4.5)e.textContent=Math.round(o.v)}}}},{e-.6:.3f})}})();')
a=e+.05;t=at('grow');e=at('now',88)-.1
B.append('<div class="gv" id="gv"><svg viewBox="0 0 900 320"><path d="M20 308H880" class="ax"/><path pathLength="1000" d="M20 292C300 280 600 268 870 250" class="hu" id="hu"/><path pathLength="1000" d="M20 292C450 288 640 250 740 22" class="ail" id="ail"/><text x="800" y="225" id="tx1">us</text><text x="565" y="80" class="t2" id="tx2">AI</text></svg></div>')
fade('#gv',a,e,20);tb.append(f'tl.set(["#hu","#ail"],{{strokeDasharray:"1000 1100"}},0);tl.fromTo("#hu",{{strokeDashoffset:1020}},{{strokeDashoffset:0,duration:2.4,ease:"none"}},{t:.3f});tl.fromTo("#ail",{{strokeDashoffset:1020}},{{strokeDashoffset:0,duration:2.4,ease:"power2.in"}},{t:.3f});tl.fromTo(["#tx1","#tx2"],{{opacity:0}},{{opacity:1,duration:.2}},{t+2.3:.3f});');cue('whoosh',t+1.9)
# 7 Uganda
a=at('united');b=at('uganda');e=at('but',97.5)-.1
B.append('<div class="pl"><span id="u1">Built in the United States</span><em id="u2">↓</em><span id="u3" class="o">Used in Uganda</span></div>')
pop('#u1',a-.05,e);cue('pop',a-.05);t=at('everyone');fade('#u2',t,e,-24);cue('tick',t);pop('#u3',b-.08,e);cue('thud',b-.05)
# 8 poll
e=at('otherwise')-.1
B.append('<div class="po"><span id="p1">Keep going</span><span id="p2">Slow down</span><span id="p3">Stop completely</span></div>')
for k,t in ((1,at('continue')),(2,at('slowed')),(3,at('stopped'))): pop(f'#p{k}',t-.05,e);cue('pop',t-.05)
# 9 program
a=at('make',111)-.05
B.append('<div class="dt" id="dt"><div class="url">dataidea.org</div><h3 id="d1">12-week program</h3><p id="d2">Data science and AI</p><div class="st" id="d3">Starts in January</div></div>');fade('#dt',a,None,30);cue('pop',a)
t=at('program',114);fade('#d1',t-.1);fade('#d2',t+.15);cue('tick',t);t=at('january');tb.append('tl.set("#d3",{opacity:0},0);');pop('#d3',t-.05);cue('chime',t)
t=at('twelve');B.append('<div class="fo" id="fo">Follow</div>');pop('#fo',t+.25,None,.4,'back.out(2.4)');cue('pop',t+.25)

