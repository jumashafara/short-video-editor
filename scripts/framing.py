"""Shared picture layout. plan.json "crop" = [w,h,x,y] of the good picture (drops black bars),
"top" = y where that picture starts on the 1080x1920 canvas; the wall is extended above it."""
import json
def plan(): return json.load(open('plan.json'))
def chain(p,inp,out,r=60):
    """ffmpeg filter text that turns [inp] into a full 1080x1920 [out]."""
    c=p.get('crop');t=int(p.get('top') or 0)
    s=f"[{inp}]"+(f"crop={c[0]}:{c[1]}:{c[2]}:{c[3]}," if c else '')+"scale=1080:-2:flags=lanczos,setsar=1"
    if not t: return s+f",scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[{out}];"
    return (s+",format=yuv420p,split=3[x][y][z0];[z0]format=yuv420p,extractplanes=y[z];"      # keep the gray copy apart, or ffmpeg turns the whole picture gray
     f"[y]crop=1080:6:0:0,scale=1080:{t+60}:flags=bilinear,gblur=sigma=20,noise=alls=2:allf=u,format=rgba[wall];"
     "[z]geq=lum='clip(Y*255/60,0,255)'[soft];"      # 60 px soft join, so no seam shows
     "[x]format=rgba[xr];[xr][soft]alphamerge[pic];"
     f"color=c=black:s=1080x1920:r={r},format=rgba[bg];[bg][wall]overlay=0:0:shortest=1[t1];[t1][pic]overlay=0:{t}:shortest=1,format=yuv420p,setsar=1[{out}];")
