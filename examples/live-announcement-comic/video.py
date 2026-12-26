from comickit import *
CAP='''S Listen, I’ll be
S live *tonight
S and every *night
S for that *matter
S Talking about different/*topics in tech
X That is
X AI data science
X software development
X jobs etc.
S Come *join *me
S ask a *question
S or *listen§in to
S *views from
S different/*professionals
S that will be/on my *live
S The *time is
X 9 PM for one hour
X 9 to 10 PM Ugandan time
S Don’t *miss
S if you’re seeing
S a *red *circle
S around my *profile
S it means that
S I am *live
X Join'''
load(CAP)
T=lambda w,a=0:at(w,a)-.07        # scene changes land just before the word
night,talk,come,views,time,miss,seen,join=T('and'),T('talking'),T('come'),T('views'),T('the',15),T('dont'),T('if'),T('join',25)
for n,t in (('khaki',0),('night',night),('khaki',talk),('white',come),('khaki',views),('white',time),('night',miss),('khaki',seen),('night',join)): bg(n,t)
letters('LIVE!',0,night-.12,at('live'))          # the only comic letters in the video
moon(night,talk)
boxes([('AI',at('ai')),('Data science',at('data')),('Software<br>development',at('software')),('Jobs',at('jobs'))],come-.1)
q=at('question');side('l',q,views-.1,'?');side('r',q+.2,views-.1,'?')
p=T('that',13);side('l',at('views'),p);side('r',at('different',11),p)
n=at('9',18)-.06;big_time('9 PM','for one hour',at('9')-.05,at('for',17),n-.1,hour=9);big_time('9 to 10 PM','Ugandan time',n,at('ugandan'),miss-.1,size=164)
ring('face.png',seen,at('red'),join-.1)          # a square photo of the speaker
end_card('Join me <em>live</em>','9 to 10 PM','Every night','Ugandan time',join)
for t in (talk,come,time): cue('sweep',t)
name('Juma')
build(files=['face.png'])
