"""Check a finished video. Usage: python3 check.py [cut.mp4]   Also writes sheet.png; look at it."""
import difflib,json,os,re,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
f=sys.argv[1] if len(sys.argv)>1 else 'cut.mp4';bad=[]
def ok(name,good,info=''): print('PASS' if good else 'FAIL',name,info);good or bad.append(name)
run=lambda *a:subprocess.run(a,capture_output=True,text=True)
N=json.load(open('keep.json'))['N']
s=json.loads(run('ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,sample_aspect_ratio,nb_frames','-of','json',f).stdout)['streams'][0]
ok('size 1080x1920',(s['width'],s['height'])==(1080,1920));ok('square pixels',s.get('sample_aspect_ratio')=='1:1',s.get('sample_aspect_ratio'));ok('length',int(s['nb_frames'])==N,f"{s['nb_frames']} of {N} frames")
e=run('ffmpeg','-nostdin','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-').stderr
I=float(re.findall(r'^ +I: +(-?[\d.]+)',e,re.M)[-1]);pk=float(re.findall(r'Peak: +(-?[\d.]+)',e)[-1])
ok('loudness near -16',-17.5<I<-14.5,f'{I} LUFS');ok('no clipping',pk<=-1,f'{pk} dB')
ok('decodes cleanly',not run('ffmpeg','-nostdin','-v','error','-i',f,'-f','null','-').stderr.strip())
def colour(f,vf=''):
    t=run('ffmpeg','-nostdin','-v','error','-i',f,'-vf',vf+'fps=1,signalstats,metadata=print:key=lavfi.signalstats.SATAVG:file=-','-an','-f','null','-').stdout
    v=[float(x) for x in re.findall(r'SATAVG=([\d.]+)',t)];return sum(v)/max(1,len(v))
from framing import plan
P=plan();C=P.get('crop');y=int(P.get('top') or 0)
raw=colour(f"r{P['clips'][0]['src']}.mp4",f'crop={C[0]}:{C[1]}:{C[2]}:{C[3]},' if C else '');fin=colour('seg/plain.mov' if os.path.exists('seg/plain.mov') else 'seg/base.mov',f'crop=1080:{1920-y}:0:{y},')
ok('colours kept',.6*raw<=fin<=1.6*raw,f'colour strength {fin:.1f}, original {raw:.1f}')
Z={'top 200':'1080:200:0:0','bottom 370':'1080:370:0:1550','right buttons':'150:750:930:800'}
def zone(a):
    n,z=a;t=run('ffmpeg','-nostdin','-v','error','-i',n+'.mov','-vf',f'fps=5,format=yuva444p,alphaextract,crop={Z[z]},signalstats,metadata=print:key=lavfi.signalstats.YMAX:file=-','-f','null','-').stdout
    v=[float(x) for x in re.findall(r'YMAX=([\d.]+)',t)];i=max(range(len(v)),key=v.__getitem__) if v else 0
    return n,z,(v[i] if v else -1),i/5
with ThreadPoolExecutor(3) as x:
    for n,z,v,t in x.map(zone,[(n,z) for n in('ovb','ovf') for z in Z]): ok(f'TikTok {z} empty ({n})',0<=v<=20,'' if 0<=v<=20 else f'something at {t:.1f}s (strength {v})')
r=run('bash','transcribe.sh',f,'tf')
if r.returncode: ok('transcribe the final',False,r.stdout[-300:])
else:
    d=json.load(open('tf/transcript.json'));d=d if isinstance(d,list) else d['words'];c=lambda w:re.sub(r'[^a-z0-9]','',w.lower())
    A=[c(x) for m,ws in json.load(open('groups.json')) for w in ws if w!='_' for x in w.replace('§',' ').split()];H=[c(y) for x in d for y in x.get('text',x.get('word')).split()]
    m=[o for o in difflib.SequenceMatcher(None,A,H,autojunk=False).get_opcodes() if o[0]!='equal']
    print('INFO',len(A),'caption words,',len(H),'heard in the final');[print('  caption',A[o[1]:o[2]],'| heard',H[o[3]:o[4]]) for o in m]
n=min(40,max(8,round(N/60)));run('ffmpeg','-nostdin','-v','error','-y','-i',f,'-vf',f'fps={n/(N/60):.5f},scale=240:-1,tile=8x{-(-n//8)}:padding=6','-frames:v','1','-update','1','sheet.png')
print('\n'+('NOT READY: '+', '.join(bad) if bad else 'All checks passed. Now look at sheet.png, and compare any word differences above.'));sys.exit(bool(bad))
