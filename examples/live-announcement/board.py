from sbkit import *
for n,t in enumerate((2.6,4.5,14,20.4,32.3),1): still(n,1,t)
lv='<div class="lv"><i></i>LIVE</div>'
scene('0:00','Live tonight',1,lv+big('Tonight.')+cap('*live *tonight,','P'),'A red LIVE badge blinks on in the first second, so people know what this is at once.')
scene('0:05','The topics',2,cap('different *topics in tech')+'<div class="ch"><span>AI</span><span>Data science</span><span>Software</span><span>Jobs</span></div>','One tile lands on each topic you name.')
scene('0:10','Ask a question',3,cap('ask a *question,')+'<div class="bb">How do I get into tech?</div><div class="bb r">Ask me live</div>','A question bubble pops up, then the answer.','The question is an example I wrote. Change it if you like.')
scene('0:17','The time',4,cap('*9 *to *10 *PM')+big('9–10 PM',310,240)+'<div class="ug" style="top:568px"><span>Uganda time · every night</span></div>','The biggest moment. The time stays up for the whole sentence.')
scene('check','TikTok check',5,big('Join me.',325,210),'The orange areas are roughly what TikTok covers.','Guide only, not in the video.',zones=True)
make('live-announcement storyboard','About 0:27, one take in its own order. Pauses trimmed, 5% faster, original colours.')
