# Two people recorded as a split screen (704x1280, guest on top, host below): the guest is cut out on khaki dots, the host stays in the room.
# An example to adapt, not a ready tool. python3 base.py <clip folder> <raw video>; needs cuts.py (SP) and <clip folder>/keep.json, dots.png, me.png, mj.png (panels.sh)
import sys,json,subprocess,os
from concurrent.futures import ThreadPoolExecutor
n=sys.argv[1];SPD=1.05
from cuts import SP
K=json.load(open(n+'/keep.json'));O=K['O'];S=SP[n][1];RAW=sys.argv[2]
run=lambda *a:subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*a],check=True)
jobs=[];t=0
for (w,P),(_,_,ez,jz) in zip(K['S'],S):
    for a,b in P: t1=t+(b-a)/SPD;jobs.append([len(jobs),O+a,b-a,round(t1*60)-round(t*60),ez,jz]);t=t1
def ext(j):
    f=f'{n}/x{j[0]:02}.mp4';run('-ss',f'{j[1]:.3f}','-t',f'{j[2]+.3:.3f}','-i',RAW,'-vf','fps=25','-an','-c:v','libx264','-preset','veryfast','-crf','6','-threads','3',f)
    return int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','))
with ThreadPoolExecutor(3) as e: F=list(e.map(ext,jobs))
h=len(jobs)//2;ch=[range(0,h),range(h,len(jobs))]
def matte(c):
    r=ch[c];open(f'{n}/m{c}.txt','w').write(''.join(f"file 'x{i:02}.mp4'\n" for i in r))
    run('-f','concat','-i',f'{n}/m{c}.txt','-vf','crop=704:640:0:0','-an','-c:v','libx264','-preset','veryfast','-crf','8',f'{n}/m{c}.mp4')
    subprocess.run(['hyperframes','remove-background',f'{n}/m{c}.mp4','-o',f'{n}/m{c}.mov'],check=True,capture_output=True)
    k=int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'{n}/m{c}.mov'],capture_output=True,text=True).stdout.strip().strip(','))
    print('matte',c,'frames',k,'expected',sum(F[i] for i in r))
with ThreadPoolExecutor(2) as e: list(e.map(matte,(0,1)))
def half(pre,w,h_,W,HH,z,N):
    if z=='slow': return pre+f",scale={w}:{h_}:flags=lanczos,fps=60,crop={W}:{HH}:{(w-W)//2}:0,scale={W*3}:{HH*3},zoompan=z='1+.12*on/{N}':x='iw/2-iw/zoom/2':y='(ih-ih/zoom)*.5':d=1:s={W}x{HH}:fps=60"
    a,b=2*round(w*z/2),2*round(h_*z/2);return pre+f',scale={a}:{b}:flags=lanczos,crop={W}:{HH}:{(a-W)//2}:{int((b-h_)*.35)},fps=60'
def seg(j):
    i,ss,d,N,ez,jz=j;c=0 if i<h else 1;s=sum(F[k] for k in ch[c] if k<i);U='unsharp=5:5:.35:3:3:0'
    T=f'setpts=(PTS-STARTPTS)/{SPD}'
    fc=(f"[0:v]{T},split[a][b];[1:v]trim=start_frame={s}:end_frame={s+F[i]},{T},format=yuva444p,alphaextract,erosion,gblur=sigma=.8[k];"
     +half('[a]crop=704:640:0:0,'+U,1080,982,1080,960,ez,N)+',format=gbrp[ec];'+half('[k]null',1080,982,1080,960,ez,N)+',format=gray[ek];[ec][ek]alphamerge[e];'
     +"[2:v]fps=60,format=gbrp[dt];[dt][e]overlay=format=gbrp:shortest=1,format=gbrp[ep];[3:v]fps=60,format=gray[me];[ep][me]alphamerge[ee];"
     +half('[b]crop=704:640:0:640,'+U,1232,1120,1080,1120,jz,N)+',format=gbrp[jc];[4:v]fps=60,format=gray[mj];[jc][mj]alphamerge[jj];'
     +"color=0x0a0b0e:s=1080x1920:r=60,format=gbrp[bk];[bk][ee]overlay=0:0:format=gbrp[p];[p][jj]overlay=0:800:format=gbrp,setsar=1,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p")
    lp=lambda f:('-loop','1','-framerate','60','-i',f)
    run('-i',f'{n}/x{i:02}.mp4','-i',f'{n}/m{c}.mov',*lp('dots.png'),*lp('me.png'),*lp('mj.png'),'-filter_complex',fc,'-an','-frames:v',str(N),'-c:v','libx264','-preset','veryfast','-crf','12','-threads','3','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'{n}/g{i:02}.mov')
with ThreadPoolExecutor(3) as e: list(e.map(seg,jobs))
open(n+'/l.txt','w').write(''.join(f"file 'g{j[0]:02}.mov'\n" for j in jobs))
run('-f','concat','-i',n+'/l.txt','-c','copy',n+'/base.mov')
print('want',sum(j[3] for j in jobs),'got',subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',n+'/base.mov'],capture_output=True,text=True).stdout)
