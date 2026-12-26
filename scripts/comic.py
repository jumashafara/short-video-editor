"""Comic style, picture side: dots above a slanted line, the real room below it, the head popping over the line.
  python3 comic.py frames 1 3.5,5.1      storyboard frames from clip 1: f0.png (room) and x0.png (cutout), ...
  python3 comic.py                       seg/base.mov -> comic seg/base.mov (needs comic.json, which video.py writes)
The untouched picture is kept as seg/plain.mov, and the head cutout is reused, so running it again after a change is quick.
base.py starts over: delete seg/plain.mov and seg/m*.mov after running it."""
import json,math,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from framing import plan,chain
run=lambda *a:subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*a],check=True)
def matte(i,o):
    subprocess.run(['hyperframes','remove-background',i,'-o',o],check=True,capture_output=True)
def count(f): return int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','))
if sys.argv[1:2]==['frames']:
    T=sys.argv[3].split(',');p=plan()
    for i,t in enumerate(T): run('-ss',t,'-i',f'r{sys.argv[2]}.mp4','-filter_complex','[0:v]null[w0];'+chain(p,'w0','v').rstrip(';'),'-map','[v]','-frames:v','1',f'f{i}.png')
    run('-framerate','25','-i','f%d.png','-c:v','libx264','-crf','4','-pix_fmt','yuv420p','fr.mp4');matte('fr.mp4','fr.mov')
    run('-i','fr.mov','-filter_complex','[0]format=rgba,split[c][k];[k]alphaextract,erosion,erosion,gblur=sigma=1.2[m];[c]format=rgb24[d];[d][m]alphamerge','-start_number','0','x%d.png');print(len(T),'frames');sys.exit()
J=json.load(open('comic.json'));L,R=J['line'];BG=J['bg'];COL={'khaki':('#b3a87f','#0a0b0e'),'night':('#0a0b0e','#b3a87f'),'white':('#ecefe8','#b3a87f')}
def page(n,body,bg):
    open(f'seg/{n}.html','w').write(f'<!doctype html><style>*{{margin:0}}body{{width:1080px;height:1920px;overflow:hidden;background:{bg}}}div{{position:absolute;inset:0}}</style>{body}');subprocess.run(['bash','chrome.sh',f'seg/{n}.html',f'seg/{n}.png','1080','1920'],check=True)
P=[(n,f'<div style="background:radial-gradient(circle,{d} 0 24%,transparent 26%) 0 0/34px 34px"></div><div style="background:radial-gradient(ellipse 760px 560px at 540px 560px,{'#6b6349 0%,#3a3629 45%' if n=='night' else g+' 40%'},transparent)"></div>',g) for n,(g,d) in COL.items()]
P+=[('room',f'<div style="background:#fff;clip-path:polygon(0 {L+20}px,100% {R+20}px,100% 100%,0 100%)"></div>','#000'),('line',f'<div style="background:#fff;clip-path:polygon(0 {L}px,100% {R}px,100% 100%,0 100%)"></div>','#000')]
if not os.path.exists('seg/plain.mov'): os.rename('seg/base.mov','seg/plain.mov')
N=json.load(open('keep.json'))['N'];C=[(round(N*i/3),round(N*(i+1)/3)) for i in range(3)]
def cut(i):
    a,b=C[i];m=f'seg/m{i}.mov'
    if os.path.exists(m) and count(m)==b-a: return
    run('-i','seg/plain.mov','-vf',f'trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,scale=540:960','-an','-c:v','libx264','-preset','veryfast','-crf','8',f'seg/m{i}.mp4');matte(f'seg/m{i}.mp4',m)
    if count(m)!=b-a: raise SystemExit(f'head cutout part {i}: {count(m)} frames, expected {b-a}')
def comp(i):
    a,b=C[i];o=a/60;lp=lambda n:['-loop','1','-framerate','60','-i',f'seg/{n}.png']
    on=lambda n:'+'.join(f'between(t+{o:.5f},{s-.004},{(BG[k+1][1] if k+1<len(BG) else 9999)-.005})' for k,(m,s) in enumerate(BG) if m==n) or '0'
    # the lut hardens the soft matte; format=gray on both sides keeps the mask full range (otherwise the head turns see-through)
    f=(f"[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,format=gbrp,split[r1][r2];[1:v]fps=60,format=yuva444p,alphaextract,erosion,scale=1080:1920:flags=lanczos,gblur=sigma=1.1,format=gray,lut=c0='clip((val-70)*1.7,0,255)'[k];[r1][k]alphamerge[hd];"
     f"[5:v]format=gray[rm];[r2][rm]alphamerge[room];[2:v]format=gbrp[b0];[b0][3:v]overlay=format=gbrp:enable='{on('night')}'[b1];[b1][4:v]overlay=format=gbrp:enable='{on('white')}'[b2];"
     "[6:v]format=gray[ln];color=0x0a0b0e:s=1080x1920:r=60,format=gbrp[bk];[bk][ln]alphamerge[lb];[b2][lb]overlay=format=gbrp[c0];[c0][hd]overlay=format=gbrp[c1];[c1][room]overlay=format=gbrp,setsar=1,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p")
    run('-i','seg/plain.mov','-i',f'seg/m{i}.mov',*lp('khaki'),*lp('night'),*lp('white'),*lp('room'),*lp('line'),'-filter_complex',f,'-an','-frames:v',str(b-a),'-r','60','-c:v','libx264','-preset','veryfast','-crf','12','-threads','4','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'seg/s{i}.mov')
with ThreadPoolExecutor(3) as e: list(e.map(lambda p:page(*p),P));list(e.map(cut,range(3)));list(e.map(comp,range(3)))
open('seg/s.txt','w').write(''.join(f"file 's{i}.mov'\n" for i in range(3)))
run('-f','concat','-i','seg/s.txt','-i','seg/plain.mov','-map','0:v','-map','1:a','-c','copy','seg/base.mov')
n=count('seg/base.mov');print('comic base:',n,'of',N,'frames');sys.exit(n!=N)
