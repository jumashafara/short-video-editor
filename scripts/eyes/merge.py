# Per frame and per eye, keep whichever pass (forward or backward) found the eye with the higher score.
import json,sys
F=json.load(open(sys.argv[1]));R=json.load(open(sys.argv[2]));out=[]
for f,r in zip(F,R):
    if not f or not r: out.append(f or r);continue
    l=f[0:3] if f[2]>=r[2] else r[0:3]; rr=f[3:6] if f[5]>=r[5] else r[3:6]
    out.append(l+rr)
json.dump(out,open(sys.argv[3],'w'))
