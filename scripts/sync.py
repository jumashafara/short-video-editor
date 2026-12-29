"""Lip sync check: finds each clip's own sound in the finished video. Usage: python3 sync.py cut.mp4"""
import array,json,math,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
K=json.load(open('keep.json'));SP=json.load(open('plan.json')).get('speed',1.05)
def env(args,af='anull'):
    x=array.array('f',subprocess.run(['ffmpeg','-nostdin','-v','error',*args,'-vn','-af',af,'-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout)
    return [math.log(math.sqrt(sum(v*v for v in x[i:i+80])/80)+1e-3) for i in range(0,len(x)-79,80)]
def norm(w): m=sum(w)/len(w);s=math.sqrt(sum((v-m)**2 for v in w)/len(w))+1e-6;return [(v-m)/s for v in w]
def one(a):
    c,at,s,b,src,E=a;e=norm(env(['-ss',str(s),'-t',str(b-s),'-i',f'r{src}.mp4'],f'atempo={SP}'));r=[]
    for k in range(-450,451):
        i=round(at*100)+k
        if i>=0 and i+len(e)<=len(E): r.append((sum(x*y for x,y in zip(norm(E[i:i+len(e)]),e))/len(e),k/100))
    return c,at,*max(r)
if __name__=='__main__':
    E=env(['-i',sys.argv[1]]);J=[]
    for c in K['order']:
        m=K[c];at=m['at']
        for s,b in m['keep']:
            J.append((c,at,s,b,m['src'],E))
            at+=(b-s)/SP
    with ProcessPoolExecutor(4) as x: R=list(x.map(one,J))
    for c,at,q,o in R: print('PASS' if abs(o)<=.04 else 'FAIL',f'lip sync {c} at {at:.2f}s: {o*1000:+.0f} ms (match {q:.2f})')
    sys.exit(any(abs(r[3])>.04 for r in R))
