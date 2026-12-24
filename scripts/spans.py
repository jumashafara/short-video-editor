"""Find where people speak and draft plan.json. Usage: python3 spans.py [noise_dB=-34]
Then edit plan.json: delete bad takes, reorder clips, cut "uh"s, set framing."""
import glob,json,os,re,subprocess,sys
noise=sys.argv[1] if len(sys.argv)>1 else '-34'
clips=[]
for i in range(1,1+len(glob.glob('r*.mp4'))):
    f=f'r{i}.mp4'
    o=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-i',f,'-vn','-af',f'silencedetect=n={noise}dB:d=0.2','-f','null','-'],capture_output=True,text=True).stderr
    h,m,s=re.search(r'Duration: (\d+):(\d+):([\d.]+)',o).groups();D=int(h)*3600+int(m)*60+float(s)
    ev=[(float(b),a) for a,b in re.findall(r'silence_(start|end): (-?[\d.]+)',o)]
    sp=[];a=0
    for t,k in ev:
        if k=='start':
            if a is not None and t-a>.12: sp.append([round(a,2),round(t,2)])
            a=None
        else: a=t
    if a is not None and D-a>.12: sp.append([round(a,2),round(D,2)])
    clips.append({'id':f'c{i}','src':i,'tail':.3,'speech':sp});print(f,round(D,2),'s',sp)
if os.path.exists('plan.json'): print('plan.json already exists, left alone')
else: json.dump({'speed':1.05,'crop':None,'top':0,'clips':clips},open('plan.json','w'),indent=1);print('wrote plan.json')
