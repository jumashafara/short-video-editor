# Soft ellipse over each eye, faded out while the eye is closed. Writes 160x90 grey frames.
import json,sys
o=json.load(open(sys.argv[1]));N=len(o);import os;W,H=int(os.environ.get('BW',640))//4,int(os.environ.get('BH',360))//4
o=[x if x else [0,0,0,0,0,0] for x in o]
def sm(v,r):return [sum(v[max(0,i-r):i+r+1])/len(v[max(0,i-r):i+r+1]) for i in range(len(v))]
c=list(zip(*o));X=[sm(list(c[0]),2),sm(list(c[3]),2)];Y=[sm(list(c[1]),2),sm(list(c[4]),2)]
w1=[min(min(1,max(0,(a-45)/25)),min(1,max(0,(b-45)/25))) for a,b in zip(c[2],c[5])]  # both eyes together
Wt=[sm(w1,6)]*2
A,B=17.5,6.0;out=bytearray()
for n in range(N):
    f=bytearray(W*H)
    for e in range(2):
        cx,cy,w=X[e][n],Y[e][n]+.5,Wt[e][n]
        if w<=.01:continue
        for y in range(int(cy-B-2),int(cy+B+3)):
            for x in range(int(cx-A-2),int(cx+A+3)):
                if 0<=x<W and 0<=y<H:
                    r=((x-cx)/A)**2+((y-cy)/B)**2;v=min(1,max(0,(1.25-r)/.5))*w
                    f[y*W+x]=max(f[y*W+x],round(255*v))
    out+=f
open(sys.argv[2],'wb').write(out)
