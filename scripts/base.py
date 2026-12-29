"""plan.json -> keep.json + seg/base.mov: cuts, framing, speed, voice at -16 LUFS. Usage: python3 base.py [--cuts-only]
Uses e1.mp4 (after the eye fix) when it exists, otherwise r1.mp4."""
import json,os,re,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from framing import plan,chain
p=plan();SP=p.get('speed',1.05);assert 1<=SP<=1.05,'speed stays between 1 and 1.05'
q=lambda t:max(0,round(t*60)/60)
M={'order':[]};at=0
for c in p['clips']:
    s=c['speech'];out=[];a=s[0][0]-.08
    for x,y in zip(s,s[1:]):
        if len(x)==3: out.append((q(a),q(x[1])));a=y[0];continue      # "x" = hard cut (a removed "uh")
        if 0<=y[0]-x[1]<=.25: continue                                 # short pause: keep it natural
        out.append((q(a),q(x[1]+.1)));a=y[0]-.1                        # long pause -> about 0.2 s
    out.append((q(a),q(s[-1][1]+c.get('tail',.3))))
    n=round(sum(b-a for a,b in out)/SP*60)+round(c.get('hold',0)*60)   # hold = freeze the last frame, in seconds
    M[c['id']]={'src':c['src'],'keep':out,'n':n,'at':at/60};M['order'].append(c['id']);print(c['id'],'starts',round(at/60,2),'lasts',round(n/60,2));at+=n
M['N']=at;json.dump(M,open('keep.json','w'));print('total',round(at/60,2),'s')
if '--cuts-only' in sys.argv: sys.exit()
os.makedirs('seg',exist_ok=True)
def one(k):
    m=M[k];K=m['keep'];n=len(K);f=f"e{m['src']}.mp4"
    if not os.path.exists(f): f=f"r{m['src']}.mp4"
    lo=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-i',f,'-vn','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    g=-16-float(re.findall(r'^ +I: +(-?[\d.]+)',lo,re.M)[-1])
    v=''.join(f'[0:v]trim=start={a:.5f}:end={b:.5f},setpts=PTS-STARTPTS[v{i}];' for i,(a,b) in enumerate(K))
    s=''.join(f'[0:a]atrim=start={a:.5f}:end={b:.5f},asetpts=PTS-STARTPTS,afade=t=in:d=0.006,afade=t=out:st={b-a-.006:.5f}:d=0.006[a{i}];' for i,(a,b) in enumerate(K))
    j=''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[cv][ca];'
    j+=f'[cv]setpts=PTS/{SP},fps=60,tpad=stop_mode=clone:stop_duration=6[w0];'+chain(p,'w0','v')
    j+=f'[ca]atempo={SP},aresample=48000,aformat=sample_fmts=s16:channel_layouts=stereo,volume={g:.2f}dB,alimiter=limit=.8:level=0,apad,atrim=end={m["n"]/60:.6f}[a]'
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f,'-filter_complex',v+s+j,'-map','[v]','-map','[a]','-frames:v',str(m['n']),'-c:v','libx264','-preset','fast','-crf','12','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','pcm_s16le','-ar','48000',f'seg/c_{k}.mov'],capture_output=True,text=True)
    if r.returncode: raise SystemExit(f'{k}: {r.stderr[-800:]}')
with ThreadPoolExecutor(3) as x: list(x.map(one,M['order']))
open('seg/list.txt','w').write(''.join(f"file 'c_{k}.mov'\n" for k in M['order']))
subprocess.run('ffmpeg -nostdin -v error -y -f concat -i seg/list.txt -c copy seg/base.mov'.split(),check=True)
n=int(subprocess.run('ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 seg/base.mov'.split(),capture_output=True,text=True).stdout.strip().strip(','))
ad=float(subprocess.run('ffprobe -v error -select_streams a -show_entries stream=duration -of csv=p=0 seg/base.mov'.split(),capture_output=True,text=True).stdout.strip().strip(','))
if abs(ad-at/60)>.05: raise SystemExit(f'LIP SYNC: sound is {ad:.2f}s but picture is {at/60:.2f}s')
print('seg/base.mov',n,'frames','OK' if n==at else f'EXPECTED {at}')
