import sys; sys.path.insert(0,'../../engine')
from kit import *
def ringing(c,t,u,du,name,tx,x=540):
    o=[q for q in L if q['scene']==name][0]; room(c,0 if name=='ring1' else .0); table(c); v=t-o['t1']; hit=v>0.02
    alarm(c,x,1425,1.75,t,tx,0 if hit else max(.6,mou(t)),(0,-.6) if v>-.25 else (0,0),0,1 if v>-.25 else -1,not hit,dent=1 if hit else 0)
    if v>-.12: slam(c,x,1425-1.75*(300 if hit else 420),min(1,(v+.12)/.14))
def frame(c,t,name,u,du):
    k=u/du; m=mou(t)
    if name=='ready': cam(c,1+.09*k,540,1200); room(c); table(c); phone(c,900,1425,.72,t,0,(-.8,0),.55); alarm(c,440,1425,1.6,t,'6:59',m,(sin(t*5)*.4,0),0,1)
    elif name in('phone','phone2'): cam(c,1+.06*k,540,1200); room(c); table(c); alarm(c,170,1425,.95,t,'6:59' if name=='phone' else '7:00',0,(.9,-.2),0 if name=='phone' else .2,1,dent=0 if name=='phone' else .4); phone(c,660,1425,1.35,t,m,(-.3,.1) if k<.6 else (0,0),.55)
    elif name=='proud':
        spot(c,('ffd27a','fff3cf')); cam(c,1+.12*k,540,1200); 
        for i in range(10): p=(t*.6+i*.1)%1; q=(i*197)%W; txt(c,'*',q,1500-p*900,120,'ffffff',0)
        alarm(c,540,1480,1.7,t,'6:59',m,(0,-.6),0,1)
    elif name=='ring1': ringing(c,t,u,du,name,'7:00')
    elif name=='ring2': ringing(c,t,u,du,name,'7:09')
    elif name=='ring3': ringing(c,t,u,du,name,'7:18')
    elif name=='hurt': cam(c,1+.15*k,540,1150); room(c); table(c); alarm(c,540,1425,1.85,t,'7:00',m,(0,0),.1,1.3,dent=.5)
    elif name=='quit': cam(c,1.02+.06*k,540,1200); room(c); table(c); phone(c,930,1425,.7,t,0,(-.9,0),.5); alarm(c,440,1425,1.65,t,'7:19',m,(-.9,.1),.45,-1,dent=.45)
    elif name=='late':
        cam(c,1.1-.06*min(1,u*3),540,1250); room(c,1); j=abs(sin(t*9))*22; man(c,470,1830-j,1.75,t,'open',(sin(t*14)*.9,0),pose='flex',lid=0)
        rr(c,760,1560,420,50,12); fs(c,'8a5c3c',9); rr(c,800,1610,400,400,8); fs(c,'6f4830',9); alarm(c,925,1562,.72,t,'8:47',0,(-.9,-.4),.5,-1,dent=.4)
    elif name=='rage':
        cam(c,1+.5*min(1,u/1.6)**2,540,1130); room(c,1); table(c); alarm(c,540,1425,1.85,t,'8:47',m,(0,0),.42,-1.2,dent=.35)
        c.set_source_rgba(1,.1,.05,.28*min(1,u/1.2)); c.paint()
run(frame,["POV: you're his alarm","and it's 6:59 a.m."],'your-stuff-hates-you-alarm-clock.mp4')
