"""Comic thumbnail example. Beside it: person.png (cutout, 1080 wide), chrome.sh, fonts/fonts.css. Makes t.png and check.png (big and profile size)."""
import subprocess
A,W,B='#b3a87f','#ecefe8','#0a0b0e'
dot=lambda c,g:f"background:radial-gradient(circle,{c} 0 24%,transparent 26%) 0 0/40px 40px,{g}"
open('t.html','w').write(f'''<!doctype html><meta charset=utf-8><link rel=stylesheet href=fonts/fonts.css><style>*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;color:{B};{dot(B,A)}}}body>*{{position:absolute}}
.gl{{inset:0;background:radial-gradient(ellipse 620px 760px at 540px 1080px,{A} 45%,transparent)}}
.b{{left:36px;width:996px;top:250px;background:{W};border:12px solid {B};border-radius:90px;box-shadow:18px 18px 0 {B};text-align:center;white-space:nowrap;padding:16px 0 34px}}.b:after{{content:"";position:absolute;left:452px;bottom:-42px;width:66px;height:66px;background:{W};border-right:12px solid {B};border-bottom:12px solid {B};transform:rotate(45deg) skew(12deg,12deg)}}
.b div{{position:relative;z-index:2}}.l1{{font:1000 146px/1.04 "DM Sans";letter-spacing:-.05em}}.l2{{font:italic 400 98px/1 "DM Serif Text";letter-spacing:-.025em}}
.w{{left:150px;top:1418px;width:780px;border:12px solid {B};border-radius:44px;background:{W};box-shadow:16px 16px 0 {B};overflow:hidden;transform:rotate(-2.5deg)}}
.bar{{height:36px;background:{B};display:flex;gap:16px;align-items:center;padding-left:26px}}.bar i{{width:16px;height:16px;border-radius:50%;background:{A}}}
.c{{font:500 60px/1 "DM Mono";letter-spacing:-.03em;padding:18px 34px 14px;white-space:nowrap}}
.ld{{margin:0 34px 22px;height:66px;border:9px solid {B};border-radius:40px;overflow:hidden;background:#cfcbb4}}.ld b{{display:block;height:100%;width:24%;background:linear-gradient(#000 0 16.67%,#fcdc04 0 33.33%,#d90000 0 50%,#000 0 66.67%,#fcdc04 0 83.33%,#d90000 0);border-right:9px solid {B}}}</style>
<div class=gl></div><img src=person.png style="left:0;top:286px;width:1080px">
<div class=w><div class=bar><i></i><i></i><i></i></div><div class=c>build_for("Uganda")</div><div class=ld><b></b></div></div>
<div class=b><div class=l1>WHY SO HARD</div><div class=l2>to build for Ugandans?</div></div>''')
subprocess.run(['bash','chrome.sh','t.html','t.png','1080','1920'],check=True)
subprocess.run('ffmpeg -nostdin -v error -y -i t.png -filter_complex "[0]split[a][b];[a]scale=720:-1[c];[b]crop=1080:1440:0:240,scale=200:-1,pad=240:1280:20:40:white[d];[c][d]hstack" -frames:v 1 check.png',shell=True,check=True)
