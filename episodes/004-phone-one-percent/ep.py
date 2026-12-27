import sys; sys.path.insert(0,'../../engine')
from kit import *
P=lambda c,x,y,s,t,m,look,lid=.5,**k: phone(c,x,y,s,t,m,look,lid,cable=False,**k)
def seat(c,wide=True): lounge(c); couch(c,430,1760)
def lamp(c):
    g=C.RadialGradient(960,980,30,960,980,520); g.add_color_stop_rgba(0,1,.85,.5,.35); g.add_color_stop_rgba(1,1,.85,.5,0); c.set_source(g); c.paint()
def hand(c,x,y): limb(c,[(1250,y-420),(1010,y-190),(x+30,y)],'8a7be0',90); el(c,x,y+10,92,66); fs(c,'ffd7b0',11)
def scroll(c,x,y,ls,k):
    c.save(); c.translate(x,y); c.rotate(.05); rr(c,-190,-190,380,380,12); fs(c,'fff3cf',10)
    for g in (-190,190): rr(c,-215,g-26,430,52,26); fs(c,'e9d9a0',9)
    txt(c,'MY WILL',0,-115,54,'1a1729',0)
    for i,l in enumerate(ls):
        if k>i*.25: txt(c,l,0,-35+i*66,44,'c0392b' if i==len(ls)-1 else '1a1729',0)
    c.restore()
def frame(c,t,name,u,du):
    k=u/du; m=mou(t)
    if name=='one': cam(c,1+.1*k,430,1350); seat(c); lamp(c); charger(c,945,1330,.72,t,0,(-.9,.2)); P(c,430,1570,1.35,t,m,(0,-.6),.45,pct='1%',rot=-.04)
    elif name=='chg': cam(c,1+.07*k,540,1200); lounge(c); lamp(c); charger(c,560,1420,1.75,t,m,(-.6,.2),.1,-.6,end=(-170+sin(t*6)*25,150)); 
    elif name in('will','will2'):
        spot(c,('1c1440','5b3a86'),330,1200); cam(c,1+.07*k,540,1250); rr(c,60,1600,960,400,30); fs(c,'2f8f83',12)
        P(c,300,1620,1.35,t,m,(.5,-.5),.4,pct='1%'); scroll(c,790,1240,('laptop:','87 tabs') if name=='will' else ('mom:','11 missed','calls'),k*1.5)
    elif name=='coming':
        cam(c,1.02,540,1250); lounge(c); lamp(c); man(c,250+min(1,u*1.2)*130,1840,1.45,t,'flat',(.8,.2)); charger(c,860,1400,1.15,t,m,(-.9,0),0,.8,end=(-150+sin(t*14)*30,-60+cos(t*14)*24))
    elif name=='man':
        cam(c,1+.06*k,540,1250); lounge(c); lamp(c); charger(c,945,1330,.72,t,0,(-.9,.3),0,.9); x,y=440,1880
        man(c,x,y,1.75,t,'open' if t<A['e1']['t1'] else 'smile',(.5,.6),pose='hold',lid=.45)
        limb(c,[(x-120,y-480),(x-200,y-330),(x+60,y-290)],'8a7be0',56); limb(c,[(x+120,y-480),(x+260,y-330),(x+190,y-290)],'8a7be0',56); P(c,x+130,y-180,.62,t,0,(-.4,-.9),0,pct='1%',rot=.1); el(c,x+75,y-275,44,34); fs(c,'ffd7b0',9)
    elif name=='bright':
        c.set_source_rgb(*hx('2a2050')); c.paint(); 
        for i in range(18):
            a=i*pi/9+t*.5; c.move_to(540,1180); c.line_to(540+1800*cos(a),1180+1800*sin(a)); c.line_to(540+1800*cos(a+.17),1180+1800*sin(a+.17)); c.close_path(); c.set_source_rgba(1,1,.75,.35*min(1,u*4)); c.fill()
        g=C.RadialGradient(540,1180,100,540,1180,800); g.add_color_stop_rgba(0,1,1,.9,.95); g.add_color_stop_rgba(1,1,1,.9,0); c.set_source(g); c.paint()
        cam(c,1+.1*k,540,1200); P(c,540,1650,1.55,t,m,(sin(t*30)*.15,sin(t*23)*.15),0,pct='1%'); el(c,540,0,1,1); c.new_path()
        c.set_source_rgba(1,1,.85,.25); rr(c,340,820,400,790,50); c.fill()
    elif name=='video':
        cam(c,1.03,540,1250); lounge(c); lamp(c)
        c.save(); man(c,340,1960,1.35,t,'smile',(.7,.5),pose='hold',lid=.5); c.restore(); rr(c,-60,1690,820,400,60); fs(c,'3aa899',12)
        c.save(); c.translate(560,1590); c.rotate(-.05); rr(c,-190,-120,380,240,30); fs(c,'23253a',10); c.save(); rr(c,-168,-98,336,196,14); c.clip(); c.set_source_rgb(*hx('8d95a0')); c.paint(); c.rectangle(-168,-98,60+k*200,196); c.set_source_rgb(*hx('dfe5ea')); c.fill(); q=-108+k*200
        limb(c,[(150,60),(q,0)],'ffd23f',12); 
        for i in range(8): p=(t*3+i/8)%1; el(c,q-p*50,-10+(i%4-1.5)*40*p,9,9); c.set_source_rgb(*hx('6fd3ff')); c.fill()
        c.restore(); c.restore(); limb(c,[(200,1660),(330,1700),(390,1620)],'8a7be0',50); el(c,392,1612,42,34); fs(c,'ffd7b0',9)
        charger(c,880,1230,.95,t,m,(-.8,.7),.35,-.8,end=(110+sin(t*2)*10,190))
    elif name=='die':
        dead=t>A['g1']['t1']+.03; v=max(0,t-A['g1']['t1']); cam(c,1+.1*k,430,1300); seat(c); P(c,430,1590,1.45,t,m,(0,-.7),.6 if not dead else 0,pct='1%',rot=.04+min(1,v*4)*.12)
        c.set_source_rgba(0,0,.04,.15+.35*min(1,v*4)); c.paint()
        if dead: P(c,430,1590,1.45,t,0,(0,0),0,dead=True,mode='off',rot=.16)
    elif name in('back','pull'):
        cam(c,1+.07*k,540,1250); lounge(c); lamp(c); couch(c,300,1820); s=1.15; px,py=360,1600; gone=name=='pull' and u>.75
        jump=math.exp(-u*6)*40 if name=='back' else 0
        tip=((px-850)/1.05,(py+70-1350)/1.05); pull=min(1,max(0,u-.75)*3) if name=='pull' else 0
        charger(c,850,1350,1.05,t,m if name=='back' else 0,(-.8,.3),0,.7,end=(tip[0]+pull*170,tip[1]+pull*70))
        P(c,px,py-jump,s,t,m if name=='pull' else 0,(.6,-.2) if name=='back' else (.9,.6),0 if name=='back' else .1,pct='2%')
        if name=='pull': hand(c,px+60+pull*170,1700+(1-min(1,u*3))*-500+pull*50)
    elif name=='loop': cam(c,1.05+.12*k,430,1350); seat(c); lamp(c); charger(c,905,1330,.68,t,0,(-.9,.2),.3,-.8); P(c,430,1570,1.35,t,m,(0,-.6),.45,pct='2%',rot=-.04)
run(frame,["POV: you're his phone","and you're at 1%"],'ysh-phone-one-percent.mp4')
