"""cues.json -> sfx.wav. Quiet effects under the voice, no music. Sounds come from the media-use skill
(Pixabay licence, paid work allowed); if that skill is missing, simple made-up sounds are used."""
import json,math,random,struct,subprocess,wave,os
random.seed(11);R=48000
C=json.load(open('cues.json'));N=int(C['DUR']*R);mix=[0.0]*N
D=os.path.expanduser('~/.claude/skills/media-use/audio/assets/sfx/')
def load(f):
    if not os.path.exists(D+f): print('missing',f,'- using a made-up sound');return synth(f)
    b=subprocess.run(['ffmpeg','-nostdin','-v','error','-i',D+f,'-ac','1','-ar',str(R),'-f','s16le','-'],capture_output=True).stdout
    s=[x/32768 for x in struct.unpack(f'<{len(b)//2}h',b)];p=max(map(abs,s))
    k=next(i for i,x in enumerate(s) if abs(x)>p*.12);s=s[max(0,k-60):]
    return [x/p for x in s]
def synth(f):
    d,hz,k={'pop':(.09,520,45),'click':(.03,1900,160),'chime':(1.2,1320,4),'whoosh':(.35,0,9),'impact':(.9,55,5)}[f.split('.')[0].split('-')[0]]
    return [(math.sin(2*math.pi*hz*i/R) if hz else random.uniform(-1,1))*min(1,i/R/(.004 if hz else .15))*math.exp(-i/R*k) for i in range(int(d*R))]
def put(s,t,peak,cut=None,fade=.05):
    k=int(t*R);n=len(s) if not cut else min(len(s),int(cut*R));f=int(fade*R);p=max(map(abs,s[:n]));g=peak/p
    for i in range(n):
        if 0<=k+i<N: mix[k+i]+=s[i]*g*min(1,(n-i)/f)
def bp(x,f,q):
    w=2*math.pi*f/R;al=math.sin(w)/(2*q);b0=al;a0=1+al;a1=-2*math.cos(w);a2=1-al;o=[];x1=x2=y1=y2=0
    for v in x:
        y=(b0*v-b0*x2-a1*y1-a2*y2)/a0;x2=x1;x1=v;y2=y1;y1=y;o.append(y)
    return o
def thud(d=.32,f=92):
    ph=0;o=[]
    for i in range(int(d*R)):
        t=i/R;ph+=2*math.pi*(f*(1+.9*math.exp(-t*38)))/R;o.append(math.sin(ph)*math.exp(-t*13)*min(1,t/.002))
    c=bp([random.uniform(-1,1) for _ in range(int(.03*R))],900,1)
    for i,v in enumerate(c): o[i]+=.9*v*math.exp(-i/R*120)
    return o
S={'thud':(thud(),.20,None,.05),'pop':(load('pop.mp3'),.15,None,.05),'tick':(load('click-soft.mp3'),.24,None,.05),
   'chime':(load('chime.mp3'),.10,1.6,.6),'sweep':(load('whoosh-short.mp3'),.10,None,.05),'whoosh':(load('whoosh-short.mp3'),.12,None,.05),'count':(load('click-soft.mp3'),.09,None,.05),'boom':(load('impact-bass-1.mp3'),.24,1.2,.5)}
n=0
for k,(s,p,cut,fd) in S.items():
    for t in C.get(k,[]): put(s,t,p,cut,fd);n+=1
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,v))*32767)) for v in mix));w.close()
print(n,'effects;',{k:len(v) for k,v in C.items() if k!='DUR'})
