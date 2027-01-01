import sys; sys.path.insert(0,'../../engine')
from kit import *
def hand(c,x,y,s=1,grip=False):
    limb(c,[(1250,y-700*s),(x+230*s,y-330*s),(x+50*s,y-60*s)],'8a7be0',int(104*s)); el(c,x,y,104*s,84*s); fs(c,'ffd7b0',11)
    for q in (-62,-14,34): limb(c,[((x+q*s),y+34*s),(x+(q*(.7 if grip else 1)-16)*s,y+(88 if grip else 112)*s)],'ffd7b0',int(32*s))
def inside(c,t):
    grad(c,'2a3c78','16224a',0,H); c.paint()
    for q in (0,1000): c.rectangle(q,0,80,H); fs(c,'4f7fd9',11)
    c.rectangle(60,760,960,24); fs(c,'3f6cc4',8); c.rectangle(0,1690,W,300); fs(c,'3f6cc4',11)
def frame(c,t,name,u,du):
    k=u/du; m=mou(t); on=lambda i:A[i]['t0']-.05<=t<A[i]['t1']+.05
    if name=='arrive':
        q=t>=A['a2']['t0']-.05; cam(c,1+.07*k,600 if q else 480,1300); lockers(c); man(c,225,1760,1.25,t,'open' if not q else 'smile',(.7,0),pose='leash',lid=.05)
        bag(c,715,1562-(abs(sin(t*9))*26 if q else 0),.95,t,m if q else 0,0 if q else .25,(-.7,-.5) if t<A['a2']['t0']+.9 else (0,0),web=False,sad=False)
    elif name=='locker':
        lk=not on('b2'); cam(c,1+.06*k,540,1250); lockers(c,False)
        locker(c,505,1775,1.0,t,m if lk else 0,(0,.9) if t<A['b3']['t0']-.1 else (.9,.1),.55,-.6,inner=lambda c: bag(c,0,-45,1.0,t,0 if lk else m,.0,(0,-.9) if t<A['b3']['t0'] else (.9,0),web=False,sad=False))
    elif name=='many':
        cam(c,1.04+.08*k,540,1250); c.set_source_rgb(*hx('3f6cc4')); c.paint(); cl=('b079ff','2ec4a6','ffb703','ff7ac0','6fb7ff','ff8a5c')
        for i in range(6):
            x=285+(i%2)*510; y=1040+(i//2)*340; rr(c,x-240,y-315,480,318,14); fs(c,'1d2b57',12); sp=(i==2 and on('b4')) or (i==3 and on('b5')); minibag(c,x,y-6,1.22 if sp else 1.0,t+i*.4,cl[i],m if sp else .25+.25*sin(t*11+i*2),(sin(t*2+i)*.6,-.3))
    elif name=='old': cam(c,1.0+.14*k,540,1200); inside(c,t); bottle(c,540,1700,1.62,t,m,(sin(t*2.2)*.8,0),.55,-.7)
    elif name in('pair','reach','take'):
        cam(c,1+.05*k,540,1250); inside(c,t)
        if name=='pair': b=on('c2'); bag(c,385,1700,1.0,t,m if b else 0,0,(.9,-.2),web=False,sad=False); bottle(c,850,1700,1.38,t,0 if b else m,(-.9,.1) if t<A['c3']['t0']+1.0 else (0,0),.5,-.7)
        elif name=='reach': bag(c,385,1700-abs(sin(t*10))*20,1.0,t,m,0,(.5,-.9),web=False,sad=False); bottle(c,850,1700,1.38,t,0,(-.3,-.9),.3,-.4); hand(c,545-30*sin(t*3),1000+min(1,u/.5)*150,1.0)
        else:
            p=min(1,max(0,(u-.3)/max(.3,du-.3)))**1.6*270; g=min(1,u/.25); hx0,hy0=850-(1-g)*190,1010+(1-g)*90-p
            bag(c,385,1700,1.0,t,0,.5 if u>.45 else 0,(.9,-.7),web=False); bottle(c,850,1700-p,1.38,t,m,(0,-.3),0,0,web=u<.3); hand(c,hx0,hy0,1.0,True)
    elif name=='man':
        lockers(c,False); cam(c,1+.07*k,540,1250); man(c,540,2210,2.35,t,'open' if on('d1') else 'smile',(0,.55),lid=.02)
        for x in (-60,960): c.rectangle(x,-60,180,H+200); fs(c,'1d2b57',13)
        c.rectangle(-60,1790,W+120,300); fs(c,'1d2b57',13); el(c,0,0,1,1); c.new_path()
    elif name=='leave':
        d=min(1,max(0,(t-A['f1']['t1'])/.18)); cam(c,1+.03*k,540,1250); lockers(c,False)
        sh=sin(t*80)*9*math.exp(-max(0,t-A['f1']['t1']-.18)*9) if d>=1 else 0
        locker(c,690+sh,1700,.86,t,0,(-.9,.2),.5,-.7,door=d,inner=lambda c: bag(c,0,-45,1.0,t,0,0,(-.9,-.3),web=False,sad=False),peek=((-.9,0),0,0))
        man(c,195,1800,1.3,t,'open' if on('f1') else 'smile',(0,0),pose='leash',lid=.1); bottle(c,352,1600,.52,t,0,(0,0),0,0,web=False,rot=.12)
    elif name=='dark':
        z=on('g2') or t>A['g2']['t1']; cam(c,1.04+.07*k,540,1100); lockers(c,False); c.rectangle(-50,-50,W+100,H+100); c.set_source_rgba(.05,.06,.2,.62); c.fill()
        locker(c,540,1790,1.0,t,m if z else 0,(0,.9) if not z else (0,0),.55,-.7,door=1,peek=((0,0) if not z else (0,-.9),.15 if not z else .5,0))
run(frame,["POV: you're his gym bag","and he actually came back"],'ysh-gym-bag-day-two.mp4')
