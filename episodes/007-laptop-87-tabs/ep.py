import sys; sys.path.insert(0,'../../engine')
from kit import *
def glow(c,a=.35,x=540,y=1250,col='7fb0ff'):
    g=C.RadialGradient(x,y,60,x,y,760); r=hx(col); g.add_color_stop_rgba(0,*r,a); g.add_color_stop_rgba(1,*r,0); c.set_source(g); c.paint()
def inweb(c,t,dark=False):
    """inside the screen: rows and rows of other tabs"""
    grad(c,*(('07081a','14183a') if dark else ('2c4fae','6fa0ff')),0,H); c.paint()
    if dark: return
    for r in range(8):
        for i in range(-1,6):
            c.save(); c.translate(i*250+(r%2)*125+sin(t*.8+r)*14,640+r*165); tabshape(c,200,105); c.set_source_rgba(*hx(TC[(i*2+r)%6]),.42); c.fill_preserve(); c.set_source_rgba(.1,.09,.16,.35); c.set_line_width(6); c.stroke(); c.restore()
def notes(c,t,x,y):
    for i in range(4): p=(t*.7+i/4)%1; c.save(); c.translate(x+sin(p*7+i)*50,y-p*330); c.rotate(sin(p*6)*.3); tabicon(c,'note',1.3); c.restore()
def frame(c,t,name,u,du):
    k=u/du; m=mou(t); pp=lambda a,b=.18: min(1,max(0,(u-a)/b))
    if name=='hot': cam(c,1+.09*k,540,1250); desk(c); glow(c,.5,col='ff7a5c'); laptop(c,540,1590,1.05,t,m,(0,0) if k<.5 else (0,-.8),.35,-.6,tabs=24,hot=1,shake=1)
    elif name=='three': inweb(c,t); cam(c,1+.08*k,540,1250); tab(c,540,1480,1.88,t,m,(0,0),.4,web=True)
    elif name=='soup':
        spot(c,('7a3a2c','ffb36b'),540,1200); cam(c,1+.05*k,540,1250); tab(c,385,1500,1.3,t,m,(.9,.1),.5,-.7,web=True)
        j=1-pp(.75*du*.6,.2); c.save(); c.translate(850+j*500,1500); rr(c,-125,-320,250,320,24); fs(c,'c9ced8',11); c.rectangle(-125,-265,250,205); fs(c,'e2453c',10); el(c,0,-318,125,28); fs(c,'e9edf2',9); rr(c,-105,-205,210,84,12); fs(c,'fff7e6',8); txt(c,'SOUP',0,-162,64,'1a1729',0); c.restore()
    elif name=='shoes':
        cam(c,1+.04*k,540,1200); desk(c); glow(c); laptop(c,540,1690,.74,t,m,(0,-.9),.35,-.4,tabs=0)
        for i in range(9):
            z=pp(.1+i*.13,.14)
            if z: c.save(); c.translate(230+(i%3)*310,785+(i//3)*175); c.rotate(((i*37)%7-3)*.012); c.scale(z,z); rr(c,-140,-80,280,160,16); fs(c,'ffffff',9); rr(c,-140,-80,280,30,12); fs(c,TC[(i*2)%6],7); c.translate(0,22); tabicon(c,'shoe',1.15); c.restore()
    elif name in('music','music2'):
        inweb(c,t); cam(c,1+.05*k,540,1250); g=(sin(t*3)>0)*2-1; notes(c,t,820,960)
        for i,(x,y,ic) in enumerate(((275,1000,'mail'),(805,1000,'note'),(540,1235,'map'))): tab(c,x,y,1.1,t+i,0,(0,-.8) if i==1 else (g*.9*(1 if i else -1),.1),.1,(.8 if i==1 else -.6),col=TC[i+1],icon=ic,arms=False)
        tab(c,310,1510,1.2,t,m if name=='music' else 0,(.7,-.7),.3,-.6,web=True)
        if name=='music': tab(c,800,1510,1.1,t,0,(-.8,-.6),.2,col=TC[4],icon='shoe')
        else: laptop(c,815,1530,.52,t,m,(-.6,-.8),.45,tabs=0)
    elif name=='man': cam(c,1+.05*k,540,1250); desk(c); glow(c,.35,700); man(c,270,1870,1.6,t,'open' if t<A['e1']['t1'] else 'flat',(.8,.3)); table(c,1500); laptop(c,725,1610,.7,t,0,(-1,-.3),.55,-.8,tabs=18,hot=.8)
    elif name=='new': q=pp(.55,.2); cam(c,1+.09*k,540,1200); desk(c); glow(c,.45,col='ff7a5c'); laptop(c,540,1590,1.02,t,m,(0,-.9) if q else (0,0),.2 if q else .5,-.5,tabs=24,hot=1,pop=q*(1+.12*sin(t*9)),n='88' if q else '87')
    elif name=='update':
        cam(c,1.02,540,1250); desk(c); glow(c); man(c,230,1870,1.5,t,'open' if t<A['g1']['t1'] else 'smile',(.8,-.5)); table(c,1500); laptop(c,740,1610,.66,t,0,(0,-1),.0,.9,tabs=0,n='88',hot=.6)
        q=pp(.5,.5); popup(c,540,865,900,'UPDATE NOW?','PLEASE','TOMORROW',1 if q>=1 else 0); cursor(c,330+q*430,1065-q*120,1.1)
    elif name=='years':
        off=t>A['g2']['t1']+.05; v=t-A['g2']['t1']; cam(c,1+.12*k,540,1250); desk(c); (glow(c,.5,col='ff7a5c') if not off else None); laptop(c,540,1590,1.05,t,m,(0,0),.55,-.7,tabs=0 if off else 24,n='88',hot=0 if off else 1,off=off,shake=0 if off else 2)
        if off:
            for i in range(14): a=i*2.4; r=250+v*900; c.save(); c.translate(540+cos(a)*r,1050+sin(a)*r*.8+v*v*600); c.rotate(a+v*5); tabshape(c,118,78); fs(c,TC[i%6],8); c.restore()
            c.set_source_rgba(0,0,.05,.35); c.paint()
    elif name=='dark':
        inweb(c,t,True); glow(c,.35,540,1200,'ffe9a8'); cam(c,1+.05*k,540,1250)
        for i in range(30): c.set_source_rgba(1,1,1,.3+.3*sin(t*2+i)); el(c,(i*197)%W,600+(i*131)%900,4,4); c.fill()
        tab(c,540,1450-20*k+sin(t*2)*14,1.75,t,m,(sin(t*2)*.5,-.8),0,.7,halo=True)
    elif name=='restore':
        cam(c,1.02,540,1250); desk(c); man(c,230,1870,1.5,t,'open' if t<A['j1']['t1'] else 'smile',(.8,-.5)); table(c,1500); laptop(c,740,1610,.66,t,tabs=0,off=True)
        q=pp(.3,.5); popup(c,540,865,860,'88 TABS CLOSED','RESTORE ALL',None,1 if q>=1 else 0); cursor(c,800-q*230,1085-q*140,1.1)
    elif name=='end': cam(c,1.02+.16*k,540,1250); desk(c); glow(c,.5,col='ff7a5c'); laptop(c,540,1590,1.05,t,m,(0,0),.6,-.3,tabs=24,n='88',hot=1); 
run(frame,["POV: you're his laptop","and he has 87 tabs open"],'ysh-laptop-87-tabs.mp4')
