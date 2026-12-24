# Finds both irises in every frame of a quarter-size grey eye band (band.gray, 160x90).
# An iris = dark disc with bright white on both sides; the right eye is searched next to the left one.
import json,sys
import os;W,H=int(os.environ.get('BW',640))//4,int(os.environ.get('BH',360))//4;FS=W*H
d=open(sys.argv[1],'rb').read();N=len(d)//FS
REV=os.environ.get('REV')=='1'
if REV: d=b''.join(d[(N-1-i)*FS:(N-i)*FS] for i in range(N))
def integ(f):
    I=[0]*((W+1)*(H+1))
    for y in range(H):
        row=0;b=y*W;o=(y+1)*(W+1);p=y*(W+1)
        for x in range(W):
            row+=f[b+x];I[o+x+1]=I[p+x+1]+row
    return I
def box(I,x0,y0,x1,y1):
    return (I[y1*(W+1)+x1]-I[y0*(W+1)+x1]-I[y1*(W+1)+x0]+I[y0*(W+1)+x0])/((x1-x0)*(y1-y0))
def score(I,x,y,strict=True):
    if not(11<=x<W-11 and 3<=y<H-3):return -999
    c=box(I,x-2,y-2,x+3,y+3);l=box(I,x-10,y-1,x-5,y+2);r=box(I,x+6,y-1,x+11,y+2)
    return min(l,r)-c if strict else .6*min(l,r)+.4*(l+r)/2-c
def best(I,cx,cy,rx,ry,strict):
    b=(-999,cx,cy)
    for y in range(cy-ry,cy+ry+1):
        for x in range(cx-rx,cx+rx+1):
            v=score(I,x,y,strict)
            if v>b[0]:b=(v,x,y)
    return b
def acquire(I):   # whole-band search for the best pair of eyes
    top=None
    for y in range(4,H-4,2):
        for x in range(12,W-80,2):
            sl=score(I,x,y)
            if sl<40:continue
            r=best(I,x+70,y+4,10,12,False)
            if top is None or sl+r[0]>top[0]:top=(sl+r[0],x,y,r[1],r[2])
    return top
OFF=(70,5);P=None;lost=0;out=[]
for n in range(N):
    I=integ(d[n*FS:(n+1)*FS])
    if P is None or lost>8:
        a=acquire(I)
        if a and a[0]>100:P=[[a[1],a[2]],[a[3],a[4]]];lost=0
    if P is None:out.append(None);continue
    l=best(I,P[0][0],P[0][1],8,6,True)
    if l[0]>45:P[0]=[l[1],l[2]];lost=0
    else:lost+=1
    r=best(I,P[0][0]+OFF[0],P[0][1]+OFF[1],12,13,False)
    P[1]=[r[1],r[2]] if r[0]>45 else [P[0][0]+OFF[0],P[0][1]+OFF[1]]
    out.append([P[0][0],P[0][1],round(l[0],1),P[1][0],P[1][1],round(r[0],1)])
if REV: out=out[::-1]
json.dump(out,open(sys.argv[2],'w'))
print(N,'frames; no eyes found in',sum(o is None for o in out),'; re-found',sum(1 for i in range(1,N) if out[i] and out[i-1] and abs(out[i][0]-out[i-1][0])>8))
