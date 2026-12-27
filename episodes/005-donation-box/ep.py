import sys; sys.path.insert(0,'../../engine')
from kit import *
WHO={o['id']:o['id'].split('_')[1] for o in L}
def now(t): # line being spoken, or the last one
    p=L[0]
    for o in L:
        if o['t0']-.04<=t: p=o
    return p
def actor(c,k,x,y,s,t,m,look,o):
    lid=o.get('lid')
    if k=='bag': bag(c,x,y,s,t,m,.3 if lid is None else lid,look,sad=o.get('sad',True))
    elif k=='sock': sock(c,x,y,s,t,m,look)
    elif k=='phone': phone(c,x,y,s,t,m,look,.4 if lid is None else lid,cable=o.get('cable',False),pct=o.get('pct','64%'))
    elif k=='box': box(c,x,y,s,t,m,look,lid or 0,brow=o.get('brow',0))
    elif k=='olda': box(c,x,y,s,t,m,look,.5,label='2024',old=True)
    elif k=='oldb': box(c,x,y,s,t,m,look,.4,label='2025',old=True)
    elif k=='fridge': fridge(c,x,y,s,t,m,.4,look,-1)
    elif k=='cheese': cheese(c,x,y,s,t,m,look)
    elif k=='left': left(c,x,y,s,t,m,look,.3)
    elif k=='alarm': alarm(c,x,y,s,t,o.get('tx','2:00'),m,look,lid or 0,o.get('brow',0),dent=o.get('dent',0))
    elif k=='man': man(c,x,y,s,t,'open' if m>.12 else 'flat',look)
HT=dict(bag=235,sock=250,phone=320,box=215,olda=215,oldb=215,fridge=600,cheese=230,left=170,alarm=245,man=400)
def kday(c):
    kitchen(c); c.set_source_rgba(1,.86,.62,.62); c.paint(); rr(c,40,740,250,300,12); fs(c,'9adfff',10); el(c,190,850,45,45); c.set_source_rgb(*hx('ffd23f')); c.fill()
def inbox(c):
    grad(c,'6b4522','3d2612',0,H); c.paint()
    for i in range(14): c.set_source_rgba(0,0,0,.06); c.rectangle(i*90,0,42,H); c.fill()
    g=C.LinearGradient(0,640,0,1500); g.add_color_stop_rgba(0,1,.9,.6,.35); g.add_color_stop_rgba(1,1,.9,.6,0); c.move_to(470,0); c.line_to(610,0); c.line_to(900,1650); c.line_to(180,1650); c.close_path(); c.set_source(g); c.fill()
    c.rectangle(0,1620,W,300); fs(c,'2e1c0d',8)
def dim(c): closet(c,.08); c.set_source_rgba(.03,.02,.1,.45); c.paint()
KC=[('fridge',215,1650,1.05,{}),('bag',560,1740,.62,{}),('sock',800,1750,.62,{}),('phone',975,1750,.5,{}),('alarm',955,1202,.6,{})]
ST=dict(
 clos=(closet,[('bag',270,1640,.82,{}),('sock',640,1650,.95,{}),('phone',905,1650,.78,{})]),
 drop=(closet,[('bag',210,1600,.62,{}),('sock',470,1640,.78,{}),('box',790,1700,.98,{})]),
 kit=(kitchen,KC), kit2=(kday,[('fridge',480,1650,1.12,{})]),
 floor=(lambda c:room(c,1),[('sock',430,1720,1.5,{})]),
 hall=(hall,[('bag',560,1700,.95,{'sad':False}),('phone',155,1700,.62,{})]),
 noon=(lambda c:room(c,1),[('box',540,1760,1.55,{})]),
 alone=(lambda c:(room(c,1),table(c)),[('phone',540,1425,1.2,{})]),
 think=(lambda c:(room(c,1),table(c)),[('phone',540,1425,1.3,{'lid':.15})]),
 dark=(inbox,[('bag',240,1700,.78,{}),('sock',580,1720,.95,{}),('alarm',875,1710,.82,{'dent':.45,'tx':'12:09','lid':.2})]),
 worry=(hall,[('box',600,1740,1.25,{'brow':1}),('phone',160,1700,.62,{})]),
 shove=(dim,[('box',540,1740,1.35,{'brow':1})]),
 old=(dim,[('olda',210,1560,.8,{}),('oldb',860,1560,.8,{}),('box',540,1790,.92,{'brow':.8})]),
 old2=(dim,[('bag',330,1700,.95,{}),('sock',790,1710,1.15,{})]),
 last=(dim,[('olda',540,1720,1.6,{})]))
ST['in']=(None,[('left',330,1562,1.15,{}),('cheese',805,1562,1.2,{})])
LAB={'intro':'SUNDAY','kit':'2:00 A.M.','ring':'7:00 A.M.','noon':'12:00 P.M.','six':'6:47 P.M.'}
def label(c,s,u):
    if u<2.6: a=min(1,u*4,(2.6-u)*4); c.push_group(); c.select_font_face('Poppins',0,1); rr(c,540-210,1795,420,105,30); fs(c,'ffe14d',9); txt(c,s,540,1848,66,'1a1729',0); c.pop_group_to_source(); c.paint_with_alpha(a)
def shot(c,z,x,y,y0=1180):
    x=min(max(x,540/z),1080-540/z); y=min(max(y,y0/z),1920-(1920-y0)/z); c.translate(540,y0); c.scale(z,z); c.translate(-x,-y)
def hold(c,x,y,s,hx_,hy): # both arms reach the thing he carries
    for g in (-1,1): limb(c,[(x+g*70*s,y-275*s),(x+g*125*s,(y-275*s+hy)/2+30),(hx_+g*hold.w,hy)],'8a7be0',34*s); el(c,hx_+g*hold.w,hy,24*s,20*s); fs(c,'ffd7b0',8)
hold.w=110
seen=set()
def frame(c,t,name,u,du):
    num,rest=name.split('.',1); st,_,close=rest.partition('.'); k=u/du; m=mou(t); o=now(t); who=WHO[o['id']]; q=u if True else 0
    talk=m if t<=o['t1']+.05 else 0; first=[s[0] for s in d.scenes if s[0].split('.')[1]==st][0]==name
    if st in ST:
        setf,cast=ST[st]; pos={a[0]:a for a in cast}; c.save()
        if close:
            _,ax,ay,as_,_o=pos[close]; shot(c,{'fridge':1.35,'bag':1.75,'sock':1.6,'phone':1.75,'box':1.4,'alarm':1.7}.get(close,1.45)+.06*k,ax,ay-HT[close]*as_)
        else: cam(c,1+.05*k,540,1300)
        inside(c,t) if setf is None else setf(c)
        if st=='hall': c.save(); rr(c,40,1700,230,40,10); fs(c,'8a5c3c',9); rr(c,60,1740,190,200,8); fs(c,'6f4830',9); c.restore()
        if st=='worry': rr(c,40,1700,230,40,10); fs(c,'8a5c3c',9); rr(c,60,1740,190,200,8); fs(c,'6f4830',9)
        sx=pos[who][1] if who in pos else 540
        for a,x,y,s,op in cast:
            if st=='kit' and close in('bag','sock','phone') and a in('alarm','fridge'): continue
            if a==who and len(cast)>1: others=[b[1] for b in cast if b[0]!=a]; look=((.45 if sum(others)/len(others)>x else -.45)*(1 if sin(t*1.3)>-.5 else 0),0)
            elif a==who: look=(sin(t*2.2)*.5,0 if st!='shove' else -.2)
            else: look=(max(-.9,min(.9,(sx-x)/260)),0)
            if st=='drop' and a=='box' and first: v=min(1,(u+.0)/.2); y-=(1-v)**1*1100
            if st=='shove': x+=700*max(0,1-u/.35)**2
            if st=='drop' and first and a!='box' and .2<u<.6: y-=60*sin((u-.2)/.4*pi)
            actor(c,a,x,y,s,t+x*.01,talk if a==who else 0,look,op)
        c.restore()
    elif st=='intro':
        c.save(); cam(c,1+.07*k,540,1250); room(c,1); box(c,820,1790,.95,t,awake=False); man(c,350,1830,1.6,t,'open' if talk>.1 else 'smile',(.5,.2),pose='flex',lid=.3); c.restore()
    elif st=='ring':
        room(c,1); table(c); v=t-o['t1']; hit=v>.02
        alarm(c,540,1425,1.75,t,'7:00',0 if hit else max(.5,talk),(0,-.6) if v>-.25 else (0,0),0,1 if v>-.25 else -1,not hit,dent=1 if hit else 0)
        if v>-.12: slam(c,540,1425-1.75*(300 if hit else 420),min(1,(v+.12)/.14))
    elif st=='bedman':
        cam(c,1+.05*k,540,1250); room(c,1); rr(c,-60,1330,300,560,40); fs(c,'8f6a4a',11); rr(c,60,1330,340,190,60); fs(c,'ffffff',10)
        c.save(); c.translate(420,1830); c.rotate(-.12); man(c,0,0,1.6,t,'open' if talk>.1 else 'flat',(0,.3),lid=.75); c.restore(); rr(c,-60,1560,1240,460,70); fs(c,'3f6fb5',12)
        for i in range(6): el(c,80+i*190,1690+(i%2)*110,26,26); c.set_source_rgba(1,1,1,.35); c.fill()
    elif st in('proud','famous'):
        spot(c,('ffb13d','fff0c2') if st=='proud' else ('ff7ac0','ffd9ec')); cam(c,1+.1*k,540,1250)
        for i in range(12): p=(t*.6+i*.083)%1; el(c,(i*197)%W,1700-p*1000,12,12); c.set_source_rgb(1,1,1); c.fill()
        if st=='proud': alarm(c,540,1560,1.75,t,'7:00',talk,(0,-.5),0,1,dent=.5)
        else: sock(c,520,1650,1.95,t,talk,(0,-.5),True)
    elif st=='found': cam(c,1+.05*k,540,1250); room(c,1); sock(c,300,1790,.95,t,0,(.8,-.7),True); man(c,700,1840,1.65,t,'open' if talk>.1 else 'flat',(-.7,.8),lid=.4)
    elif st=='wipe':
        cam(c,1.02,540,1250); room(c,1); g=who=='man'
        phone(c,470,1700,1.45,t,talk if who=='phone' else 0,(.3,.2) if who!='phone' else (0,0),.65,cable=False,pct='58%')
        x=590+sin(t*9)*120; y=1590+cos(t*9)*50; limb(c,[(1250,y-250),(x+120,y-190),(x+20,y-200)],'8a7be0',80); sock(c,x,y,.72,t,talk if who=='sock' else 0,(0,-.4),True); el(c,x+5,y-345,72,40); fs(c,'ffd7b0',10)
    elif st=='sniff':
        cam(c,1.02,540,1300); inside(c,t); v=min(1,u*1.2); sn=sin(t*18)*8 if t<o['t0'] or who=='left' else 0; back=max(0,t-o['t0']-.7)*500 if who=='man' else 0
        left(c,300,1562,1.15,t,talk if who=='left' else 0,(.7,-.3),.1); person(c,1250-v*440+back,2330+sn,2.1,'8a7be0','ffd7b0','c8472a',2,'stand',t,mouth='open' if who=='man' and talk>.1 else 'flat',look=(-.8,.1),lid=.4)
    elif st=='trip':
        room; hall(c); f=min(1,u/.22); c.save(); c.translate(400,1700); bag(c,-160,60,.8,t,0,0,(.6,-.6),sad=False); c.restore()
        c.save(); c.translate(370-60*(1-f),1720); c.rotate(1.25*f); person(c,0,0,1.5,'8a7be0','ffd7b0','c8472a',2,'flex',t,mouth='open',look=(0,0),lid=0); c.restore()
        for i in range(5): a=t*4+i*1.256; txt(c,'*',890+cos(a)*130,1240+sin(a)*45,110,'ffe14d',14)
    elif st in('pickbag','picksock','pickalarm'):
        cam(c,1+.04*k,540,1300); room(c,1); v=max(0,min(1,(t-o['t1']-.0)/.15)); x,y=360,1840; mx,my=590+v*220,1500-120*sin(v*pi)
        box(c,830,1820,1.05,t,back=True); man(c,x,y,1.6,t,'open' if talk>.1 else 'flat',(.7,.4),pose='hold',lid=.45)
        if v<1:
            if st=='pickbag': bag(c,mx,my+40,.62,t,0,0,(-.6,-.6),web=False)
            elif st=='picksock': sock(c,mx,my+80,.72,t,0,(-.7,-.6))
            else: alarm(c,mx,my+80,.75,t,'12:03',0,(-.7,-.6),0,1,dent=.4)
        limb(c,[(x-110,y-440),(x-170,y-300),(x-60,y-250)],'8a7be0',54); limb(c,[(x+112,y-440),(x+150,y-330),(mx-90,my-60)],'8a7be0',54); el(c,mx-85,my-62,40,32); fs(c,'ffd7b0',9)
        box(c,830,1820,1.05,t,0,(-.5,-.4),0,front='only')
    elif st in('inbag','insock','inalarm'):
        cam(c,1.02+.08*k,540,1250); room(c,1); box(c,540,1830,1.75,t,back=True); y=1345
        if st=='inbag': bag(c,540,y-10,1.25,t,talk,.45,(0,.2),web=False)
        else:
            bag(c,350,y,.72,t,0,.5,(.5,0),web=False)
            if st=='inalarm': sock(c,540,y,.8,t,0,(.7,0)); alarm(c,760,y+10,1.0,t,'12:03',talk,(0,0),0,1,dent=.4)
            else: sock(c,690,y+20,1.2,t,talk,(0,-.2))
        box(c,540,1830,1.75,t,0,(0,-.8),0,front='only')
    elif st=='carry':
        cam(c,1.02,540,1250); hall(c); b=abs(sin(t*7))*16; man(c,540,1880-b,1.7,t,'open' if who=='man' and talk>.1 else 'flat',(0,.5),pose='hold',lid=.4)
        box(c,540,1740-b,.95,t,back=True); sock(c,470,1500-b,.42,t,0,(0,-.6)); alarm(c,620,1490-b,.45,t,'12:15',0,(0,-.6),0,1,dent=.4); box(c,540,1740-b,.95,t,talk if who=='box' else 0,(0,-.2),front='only'); hold.w=205; hold(c,540,1880-b,1.7,540,1650-b)
    elif st=='buzz':
        room(c,1); table(c); x=540+sin(t*95)*9*(sin(t*6)>-.3); phone(c,x-120,1425,1.25,t,talk,(.6,0),0,cable=False,pct='51%')
        v=min(1,max(.02,(u-.15)*6)); c.save(); c.translate(800,960); c.scale(v,v); rr(c,-215,-110,430,220,40); fs(c,'ffffff',10); c.move_to(-60,-55); c.line_to(-60,20); c.line_to(5,-18); c.close_path(); fs(c,'ff3b5c',8); txt(c,'1',60,-18,90,'ff3b5c',0); txt(c,'new video',0,66,52,'1a1729',0); c.restore()
    elif st=='down':
        cam(c,1+.05*k,540,1250); hall(c); box(c,830,1800-max(0,1-u*3)*200,.95,t,0,(-.7,-.5),brow=1); x,y=370,1860; man(c,x,y,1.65,t,'open' if talk>.1 else 'smile',(.45,.7),pose='hold',lid=.3)
        limb(c,[(x-115,y-450),(x-190,y-300),(x+40,y-265)],'8a7be0',54); limb(c,[(x+115,y-450),(x+240,y-310),(x+160,y-265)],'8a7be0',54); phone(c,x+100,y-160,.5,t,0,(0,-.8),.2,cable=False,pct='50%'); el(c,x+48,y-250,38,30); fs(c,'ffd7b0',9)
    elif st in('six','sofa'):
        if st=='six': cam(c,1+.05*k,540,1250); kitchen(c); fridge(c,480,1650,1.12,t,talk,.55,(.8,0),1)
        else:
            cam(c,1+.05*k,540,1300); lounge(c); c.save(); man(c,430,1880,1.5,t,'open' if talk>.1 else 'flat',(.3,.6),pose='hold',lid=.7); c.restore()
            rr(c,-70,1640,1010,300,60); fs(c,'2f8f83',12); rr(c,870,1480,170,480,60); fs(c,'2a7f74',12)
            limb(c,[(300,1540),(300,1640),(470,1650)],'8a7be0',54); c.save(); phone(c,560,1720,.5,t,0,(-.3,-.6),.65,cable=False,pct='9%',rot=-.1); c.restore(); el(c,500,1645,40,32); fs(c,'ffd7b0',9)
            g=C.RadialGradient(480,1400,40,480,1400,420); g.add_color_stop_rgba(0,.5,.85,1,.28); g.add_color_stop_rgba(1,.5,.85,1,0); c.set_source(g); c.paint()
    elif st=='end':
        cam(c,1+.05*k,540,1250); closet(c,.45); box(c,170,1650,.62,t,0,(.8,-.6),.5,label='2024',old=True); box(c,910,1650,.62,t,0,(-.8,-.6),.4,label='2025',old=True); man(c,540,1810,1.55,t,'open' if talk>.1 else 'smile',(sin(t*2)*.8,.4),pose='shrug',lid=.35); box(c,790,1860,.66,t,0,(-.6,-.9),brow=1)
    c.identity_matrix()
    if st in LAB and first: label(c,LAB[st],u)
if __name__=='__main__': run(frame,["POV: you're his stuff and","he bought a donation box"],'ysh-donation-box-tall.mp4')
