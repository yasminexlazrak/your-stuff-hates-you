import sys; sys.path.insert(0,'../../engine')
from kit import *
MON=dict(dec='DEC',man='DEC',baub='DEC',feb='FEB',apr='APR',jul='JUL',needle='JUL',oct='OCT',oct2='OCT',man2='DEC',say='DEC',end='DEC')
def glow(c,col,a):
    g=C.RadialGradient(610,1250,60,610,1250,720); r=hx(col); g.add_color_stop_rgba(0,*r,a); g.add_color_stop_rgba(1,*r,0); c.set_source(g); c.paint()
def on(c,z,x,y,sy=1230): c.translate(540,sy); c.scale(z,z); c.translate(-x,-y)
def set_(c,name,u,day=0,cs=1.0,cy=860):
    lounge(c,day); new=name in('feb','apr','jul','oct','man2'); calendar(c,205,cy,cs,MON[name],max(0,1-u*2) if new else 0)
def sunny(c,t):
    rr(c,760,730,300,330,14); fs(c,'8fe0ff',12); el(c,910,860,62,62); fs(c,'ffd23f',7)
    for i in range(10): a=i*pi/5+t; c.move_to(910+80*cos(a),860+80*sin(a)); c.line_to(910+108*cos(a),860+108*sin(a)); c.set_source_rgb(*hx('ffd23f')); c.set_line_width(10); c.stroke()
def frame(c,t,name,u,du):
    k=u/du; m=mou(t); tr=lambda w='xmas',x=610,y=1700,s=1.0,**a: xtree(c,x,y,s,t,wear=w,**a)
    if name=='dec': cam(c,1+.09*k,610,1350); set_(c,name,u); glow(c,'ffd28a',.4); tr(m=m,look=(0,-.2) if k<.5 else (-.7,0),lid=.3)
    elif name=='man': cam(c,1+.03*k,540,1300); lounge(c); glow(c,'ffd28a',.4); xtree(c,750,1740,.8,t,0,(-.9,0),.35,-.6,blook=(-.9,-.3)); man(c,270,1860,1.6,t,'open' if t<A['b1']['t1'] else 'smile',(.5,-.1))
    elif name=='baub': on(c,2.3+.2*k,812,1590); lounge(c); glow(c,'ffd28a',.4); tr(lid=.3,look=(.7,.7),bm=m,blook=(0,-.1))
    elif name=='feb': cam(c,1+.07*k,610,1350); set_(c,name,u); glow(c,'ff7fae',.45); tr('hearts',m=m,look=(-.2,0),lid=.45,brow=-.6,blook=(-.8,-.6))
    elif name=='apr': cam(c,1+.06*k,400,900); set_(c,name,u,1); tr('bunny',look=(.2,-.9),lid=.5,brow=-.6,bm=m,blook=(-.3,-.9))
    elif name=='jul': cam(c,1+.07*k,560,1350); set_(c,name,u,1); sunny(c,t); tr('summer',m=m,look=(-.8,.3),lid=.5,brow=.5,bare=.25,blook=(-.9,0),x=580)
    elif name=='needle':
        cam(c,1.12+.08*k,560,760); lounge(c,1); tr('summer',x=580,m=m,look=(0,.9),lid=.2,brow=-1,bare=.35+.45*k,blook=(-.3,-.9))
        for i in range(26): p=(t*.8+((i*37)%100)/100)%1; x=250+((i*97)%640)+sin(t*4+i)*18; y=1180+p*600; limb(c,[(x,y),(x+20,y+16)],'3f9a5c',7)
    elif name in('oct','oct2'):
        grad(c,'2a1540','6a3a5a',0,FL); c.paint(); cam(c,(1.0 if name=='oct' else 1.12)+.06*k,*((400,900) if name=='oct' else (610,760))); set_(c,name,u); glow(c,'ff9a3c',.45)
        for x in (150,): 
            for q in (-60,60,0): el(c,x+q,1700,62,78); fs(c,'ff8c2e',9)
            limb(c,[(x,1622),(x+12,1590)],'4f8f64',16)
        tr('ghost',m=m if name=='oct2' else 0,look=(.8,.5) if name=='oct' else (0,0),lid=.5,brow=-.6,bm=m if name=='oct' else 0,blook=(-.6,-.9))
    elif name=='man2': cam(c,1+.03*k,540,1300); set_(c,name,u,0,1.0,845); glow(c,'ffd28a',.35); xtree(c,750,1740,.8,t,0,(-.9,.1),.1,.9,bare=.8,blook=(-.9,-.3),lean=.04); man(c,270,1860,1.6,t,'open' if t<A['i1']['t1'] else 'smile',(.6,-.2),pose='flex')
    elif name=='say': on(c,2.2+.15*k,812,1590); lounge(c); glow(c,'ffd28a',.4); tr(bare=.8,look=(0,0),lid=.2,bm=m,blook=(-.7,-.9))
    elif name=='end': cam(c,1.1+.2*k,610,740); lounge(c); glow(c,'ffd28a',.3); tr(bare=.8,m=m,look=(0,0),lid=.5,brow=-.3,blook=(-.8,-.8))
run(frame,["POV: you're his Christmas tree","and he'll do it this weekend"],'ysh-christmas-tree.mp4')
