"""Comic thumbnail: khaki dots, the title in a speech bubble (huge DM Sans, DM Serif italic), the person cut out below.
  python3 thumb.py frame 1 14.0 f.png                 clip number, seconds: grab a photo from the original clip
  python3 thumb.py cut f.png cut.png                  cut the person out; also writes grid.png for tracing
  python3 thumb.py cut f.png cut.png mask.json        same, with hand-traced outlines (chair left in, shoulder missing)
  python3 thumb.py make cut.png "LINE 1" "line 2" left top width out.png [drawing.html]
  python3 thumb.py peach cut.png ...                  the earlier look, same order, only when asked
drawing.html: one small drawing that tells the point; HTML with its own <style>, placed with position:absolute.
mask.json: {"head":"M0 0H1080V..Z","body":"M0 1390..Z"} SVG paths in photo pixels. Where head is white the automatic
cutout is kept; everything inside body is always kept."""
import json,os,subprocess,sys
from framing import plan
a=sys.argv[1:];ff=lambda *x:subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*x],check=True)
if len(a)<3: raise SystemExit(__doc__)
if a[0]=='frame':
    c=plan().get('crop');s=f'e{a[1]}.mp4' if os.path.exists(f'e{a[1]}.mp4') else f'r{a[1]}.mp4'
    ff('-ss',a[2],'-i',s,'-vf',(f'crop={c[0]}:{c[1]}:{c[2]}:{c[3]},' if c else '')+'setsar=1','-frames:v','1','-update','1',a[3])
elif a[0]=='cut':
    f,o=a[1:3];m='auto_'+os.path.basename(f)
    if not os.path.exists(m) or os.path.getmtime(m)<os.path.getmtime(f): subprocess.run(['hyperframes','remove-background',f,'-o',m],check=True,stdout=subprocess.DEVNULL)
    w,h=map(int,subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height','-of','csv=p=0:s=x',f],capture_output=True,text=True).stdout.strip().split('x'))
    ff('-i',f,'-i',m,'-filter_complex',f'[0]eq=gamma=2.2,drawgrid=w=100:h=100:t=2:c=yellow@.6[a];color=c=0xb3a87f:s={w}x{h}[g];[g][1]overlay[b];[a][b]hstack','-frames:v','1','-update','1','grid.png')
    I=['-i',f,'-i',m];k='[1]format=rgba,alphaextract,format=gray,erosion,erosion,erosion[m];'
    if len(a)>3:
        J=json.load(open(a[3]))
        for n in('head','body'):
            open(n+'.html','w').write(f"<!doctype html><style>*{{margin:0}}body{{background:#000}}</style><svg width={w} height={h} style='display:block'><path fill='#fff' d='{J[n]}'/></svg>")
            subprocess.run(['bash','chrome.sh',n+'.html',n+'.png',str(w),str(h)],check=True);I+=['-i',n+'.png']
        k+='[2]format=gray,erosion[h];[m][h]blend=all_mode=darken[x];[3]format=gray,erosion,erosion[b];[x][b]blend=all_mode=lighten[m2];'
    else: k+='[m]null[m2];'
    ff(*I,'-filter_complex',k+'[m2]gblur=sigma=1.5[k];[0]format=rgb24,eq=gamma=1.15:contrast=1.03:saturation=1.05[c];[c][k]alphamerge','-frames:v','1','-update','1',o);print(o,'and grid.png (left: photo with a 100 px grid, right: automatic cutout)')
elif a[0] in('make','peach') and len(a) in(8,9):
    import html
    c,l1,l2,x,y,w,o=a[1:8];D=open(a[8]).read() if len(a)>8 else ''
    if a[0]=='peach': H=(f'''<!doctype html><meta charset=utf-8><link rel=stylesheet href=fonts/fonts.css><style>*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;color:#2b2a30;background:#ffb58a}}body>*{{position:absolute}}.l{{left:0;right:0;text-align:center;white-space:nowrap}}</style>
<div class=l id=a style="top:262px;font:1000 226px/1 'DM Sans';letter-spacing:-.03em"><span>{html.escape(l1)}</span></div>
<div class=l id=b style="font:italic 400 150px/1.1 'DM Serif Text';letter-spacing:-.025em"><span>{html.escape(l2)}</span></div>
<img src="{c}" style="left:{x}px;top:{y}px;width:{w}px;filter:drop-shadow(0 8px 30px rgba(90,30,0,.3))">
<script>document.fonts.ready.then(()=>{{for(const [i,w] of [['a',984],['b',970]]){{const e=document.getElementById(i),s=e.firstChild,f=parseFloat(getComputedStyle(e).fontSize);e.style.fontSize=Math.min(f*w/s.offsetWidth,i=='a'?300:190)+'px'}}const a=document.getElementById('a'),b=document.getElementById('b');b.style.top=(262+a.offsetHeight-6)+'px'}})</script>''')
    else: H=f'''<!doctype html><meta charset=utf-8><link rel=stylesheet href=fonts/fonts.css><style>*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;color:#0a0b0e;background:radial-gradient(circle,#0a0b0e 0 24%,transparent 26%) 0 0/40px 40px,#b3a87f}}body>*{{position:absolute}}
.gl{{inset:0;background:radial-gradient(ellipse 620px 760px at 540px 1080px,#b3a87f 45%,transparent)}}
.b{{left:36px;width:996px;top:250px;background:#ecefe8;border:12px solid #0a0b0e;border-radius:90px;box-shadow:18px 18px 0 #0a0b0e;text-align:center;white-space:nowrap;padding:16px 0 34px}}.b:after{{content:"";position:absolute;left:452px;bottom:-42px;width:66px;height:66px;background:#ecefe8;border-right:12px solid #0a0b0e;border-bottom:12px solid #0a0b0e;transform:rotate(45deg) skew(12deg,12deg)}}
.b div{{position:relative;z-index:2}}#a{{font:1000 150px/1.04 "DM Sans";letter-spacing:-.05em}}#b{{font:italic 400 100px/1.06 "DM Serif Text";letter-spacing:-.025em}}</style>
<div class=gl></div><img src="{c}" style="left:{x}px;top:{y}px;width:{w}px">{D}
<div class=b><div id=a><span>{html.escape(l1)}</span></div><div id=b><span>{html.escape(l2)}</span></div></div>
<script>document.fonts.ready.then(()=>{{for(const [i,w,m] of [['a',880,190],['b',860,124]]){{const e=document.getElementById(i),s=e.firstChild,f=parseFloat(getComputedStyle(e).fontSize);e.style.fontSize=Math.min(f*w/s.offsetWidth,m)+'px'}}}})</script>'''
    open('thumb.html','w').write(H)
    subprocess.run(['bash','chrome.sh','thumb.html','t_.png','1080','1920'],check=True);ff('-i','t_.png','-pix_fmt','rgb24','-frames:v','1','-update','1',o);os.remove('t_.png')
    ff('-i',o,'-filter_complex','split[a][b];[a]scale=720:-1[a];[b]crop=1080:1440:0:240,scale=150:-1,pad=170:1280:10:20:white[b];[a][b]hstack','-frames:v','1','-update','1','thumb_check.png');print(o,'and thumb_check.png (with the small profile-grid size)')
else: raise SystemExit(__doc__)
