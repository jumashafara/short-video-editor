P(){ echo "<!doctype html><style>*{margin:0}body{background:$2;width:1080px;height:$3px;overflow:hidden}div{width:100%;height:100%;$4}</style><div>$5</div>" > $1.html; bash chrome.sh $1.html $1.png 1080 $3; }
P me '#000' 960 'background:#fff;clip-path:polygon(0 0,100% 0,100% 80%,0 98%)' &
P mj '#000' 1120 'background:#fff;clip-path:polygon(0 14.5%,100% 0,100% 100%,0 100%)' &
P dots '#b3a87f' 960 'position:relative;background:radial-gradient(circle,#0a0b0e 0 24%,transparent 26%) 0 0/34px 34px' '<p style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 55%,#b3a87f 35%,rgba(179,168,127,0) 95%)"></p>' &
wait
