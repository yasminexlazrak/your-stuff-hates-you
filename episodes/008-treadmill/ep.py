import sys; sys.path.insert(0,'../../engine')
from kit import *
def rail(c,x,y,s,t,wind=0,n=(1,1)):
    """dead shirts on both handles"""
    if n[0]: shirt(c,x-405*s,y-690*s,s*.95,t,'b79cff',alive=False,wind=wind)
    if n[1]: shirt(c,x+405*s,y-690*s,s*.95,t+1,'7bdcb5',alive=False,wind=wind)
def truck(c,x,y,s,t):
    c.save(); c.translate(x,y+sin(t*30)*4); c.scale(s,s)
    rr(c,-430,-520,580,440,24); fs(c,'fff7e6',13); c.rectangle(-424,-190,568,46); c.set_source_rgb(*hx('ff8a5c')); c.fill(); txt(c,'DELIVERY',-140,-430,92,'e2453c',0)
    c.move_to(150,-390); c.line_to(300,-390); c.line_to(385,-230); c.line_to(420,-220); c.line_to(420,-80); c.line_to(150,-80); c.close_path(); fs(c,'ff8a5c',13)
    c.move_to(190,-350); c.line_to(282,-350); c.line_to(340,-235); c.line_to(190,-235); c.close_path(); fs(c,'bfeaff',9)
    for q in (-270,270):
        el(c,q,-60,82,82); fs(c,'2b2d42',12); el(c,q,-60,36,36); fs(c,'c9ced8',8)
        for i in range(3): a=t*14+i*2.1; el(c,q+cos(a)*20,-60+sin(a)*20,6,6); c.set_source_rgb(*O); c.fill()
    c.restore()
def frame(c,t,name,u,du):
    k=u/du; m=mou(t); pp=lambda a,b=.18: min(1,max(0,(u-a)/b)); on=lambda i:t<A[i]['t1']+.05
    if name=='home': cam(c,1+.09*k,540,1250); spare(c); treadmill(c,540,1690,.86,t,m,(0,0) if t<A['a2']['t0']-.05 else (0,.9),.35 if t<A['a2']['t0']-.05 else .55,-.6); rail(c,540,1690,.86,t)
    elif name=='shirt':
        q=A['b2']['t0']-.05<t<A['b2']['t1']+.08; cam(c,1+.05*k,540,1250); spare(c)
        treadmill(c,345,1905,1.08,t,m if q else 0,(.9,.1),.45,-.7 if q else -.3); shirt(c,782,1160,1.12,t,'ff8a5c',0 if q else m,(-.8,-.2),.1 if on('b1') else .4,.5)
    elif name=='miles':
        spot(c,('134a4a','58c9a8'),540,1200); cam(c,1+.07*k,540,1250); treadmill(c,540,2230,1.42,t,m,(0,0),.5,-.6,load=0)
    elif name=='ship':
        bg(c,'day',t*700); truck(c,480+40*k,1640,1.08,t)
        c.save(); c.translate(345+40*k,1500+sin(t*30)*4); rr(c,-190,-215,380,165,30); fs(c,'17304a',10); face(c,0,-152,60,38,(.6,0),.5,m,60,-.6); c.restore()
        for i in range(5): y=1150+i*90; x=1100-((t*2200+i*331)%1500); rr(c,x,y,200,7,3); c.set_source_rgba(1,1,1,.6); c.fill()
    elif name=='man': cam(c,1+.05*k,540,1250); spare(c); treadmill(c,745,1690,.72,t,0,(-1,-.1),.05,.5); rail(c,745,1690,.72,t,n=(0,1)); man(c,262,1790,1.32,t,'open' if on('e1') else 'smile',(.8,-.1),pose='flex',lid=.1)
    elif name=='clear':
        cam(c,1+.08*k,540,1250); spare(c); treadmill(c,540,1710,.95,t,m,(sin(t*5)*.8,-.3),0,.8,load=0,web=False)
        for i,cc in enumerate(('6fb7ff','ffd166','ff9ecb','b79cff','7bdcb5')):
            v=u-.12-i*.3
            if v<0: 
                c.save(); c.translate(540,1710); c.scale(.95,.95)
                if i<3: towel(c,(-228,-62,84)[i],-560,(150,128,146)[i],(250,300,225)[i],cc,t)
                c.restore()
                if i>2: rail(c,540,1710,.95,t,n=(i==3,i==4))
            elif v<1: c.save(); g=-1 if i%2 else 1; c.translate(540+g*(120+v*900),1250-v*700+v*v*900); c.rotate(g*v*6); towel(c,-70,-110,140,220,cc); c.restore()
    elif name=='start':
        cam(c,1.0+.06*k,540,1250); spare(c); q=pp(0,.16); s=1.55; treadmill(c,470,2310,s,t,m,(.6,1) if u<.35 else (0,0),0,1,disp='GO!',load=0,belt=1,web=False)
        bx,by=470+118*s,2310-706*s; j=0 if u<.5 else pp(.5,.25)*500
        limb(c,[(1200,by+420+j),(bx+190,by+230+j),(bx+60,by+90+j)],'8a7be0',90); el(c,bx+45,by+78+j,78,70); fs(c,'ffd7b0',11); limb(c,[(bx+30,by+60+j),(bx,by+8+j)],'ffd7b0',40)
        if u<.5:
            for i in range(8): a=i*pi/4; r=70+u*120; c.move_to(bx+cos(a)*r,by+sin(a)*r); c.line_to(bx+cos(a)*(r+40),by+sin(a)*(r+40)); c.set_source_rgb(*hx('ffe14d')); c.set_line_width(12); c.set_line_cap(1); c.stroke()
    elif name=='fan':
        cam(c,1+.05*k,540,1250); spare(c); late=t>A['k1']['t1']; treadmill(c,745,1690,.72,t,0,(-.6,.5) if not late else (0,0),.1 if not late else .6,.6 if not late else -.8,disp='FAN',load=1,fan=1,web=False); rail(c,745,1690,.72,t,wind=.8); man(c,215,1790,1.35,t,'open' if on('k1') else 'smile',(.9,-.1),pose='hold'); limb(c,[(122,1430),(88,1505),(84,1570)],'8a7be0',42)
        limb(c,[(290,1430),(385,1330),(430,1215)],'8a7be0',42); el(c,432,1200,27,27); fs(c,'ffd7b0',9)
    elif name=='dry':
        z=t>A['j1']['t0']-.05; cam(c,(1.0 if not z else 1.05)+.06*k,540,1250); spare(c); treadmill(c,360,1905,1.08,t,0,(.7,0) if not z else (0,0),.45 if not z else .62,-.8,disp='FAN',fan=1,web=False); shirt(c,797,1160,1.12,t,'ff8a5c',m,(-.8,-.2),.15,.5,wind=.55)
        for i in range(7): p=(t*1.5+i/7)%1; x=1000-p*900; y=1100+i*90; c.move_to(x,y); c.curve_to(x+50,y-26,x+90,y+26,x+150,y); c.set_source_rgba(1,1,1,.75*sin(pi*p)); c.set_line_width(9); c.stroke()
run(frame,["POV: you're his treadmill","and he thinks you're a closet"],'ysh-treadmill-closet.mp4')
