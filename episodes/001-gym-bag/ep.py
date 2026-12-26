import lib as d, math, sys, os, subprocess, random
from lib import *
A={o['id']:o for o in L}; ENV=D['env']
def mou(t): return ENV[min(len(ENV)-1,int(t*30))]
def face(c,gap,r,look,lid,col='ffffff'):
    for q in (-gap,gap): eye(c,q,0,r,look,lid)
def bag(c,x,y,s,t,m=0,lid=.45,look=(0,0),web=True,food=False,rot=0,sad=True):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    b=1+.015*sin(t*4)+m*.03; c.scale(1/b,b)
    c.move_to(-170,-250); c.curve_to(-150,-470,150,-470,170,-250); c.set_line_width(44); c.set_source_rgb(*O); c.stroke_preserve(); c.set_line_width(28); c.set_source_rgb(*hx('20243f')); c.stroke()
    if food:
        for i in range(9):
            q=-215+i*54; h=-300-((i*47)%60); c.move_to(q-45,-235); c.line_to(q+(i%3-1)*14,h-55); c.line_to(q+48,-235); c.close_path(); fs(c,['ffc53d','ffb020','ffd76a'][i%3],7)
        for i in range(5): el(c,-170+i*85,-292+(i%2)*22,20,14); fs(c,['e8402a','5fae3b'][i%2],5)
        c.move_to(-230,-262); c.curve_to(-120,-215,-60,-300,30,-245); c.curve_to(120,-210,160,-300,240,-250); c.set_source_rgb(*hx('ffe27a')); c.set_line_width(20); c.stroke()
    rr(c,-290,-265,580,265,95); fs(c,'e2453c',10)
    c.save(); rr(c,-290,-265,580,265,95); c.clip()
    for q in (-290,215): c.rectangle(q,-270,75,280); fs(c,'20243f',8)
    c.rectangle(-215,-32,430,40); c.set_source_rgba(0,0,0,.18); c.fill(); c.restore()
    rr(c,70,-72,120,50,10); fs(c,'ffffff',6); c.select_font_face('Poppins',0,1); c.set_font_size(38); c.move_to(86,-33); c.set_source_rgb(*O); c.show_text('GYM')
    c.save(); c.translate(-15,-185); face(c,66,42,look,lid); c.restore()
    if sad and lid:
        c.set_source_rgb(*O); c.set_line_width(12); c.set_line_cap(1)
        for g in (-1,1): c.move_to(-15+g*30,-252); c.line_to(-15+g*105,-236); c.stroke()
    # zipper mouth
    h=8+m*62; c.move_to(-125,-102); c.curve_to(-60,-112-h*.2,30,-112-h*.2,95,-102); c.curve_to(40,-100+h,-70,-100+h,-125,-102); c.close_path(); fs(c,'5a1020',9)
    c.set_source_rgb(*hx('e9d9a0')); 
    for i in range(8): c.rectangle(-112+i*26,-112,13,12); c.fill()
    rr(c,92,-113,40,20,8); fs(c,'e9d9a0',5)
    if web:
        c.set_source_rgba(1,1,1,.75); c.set_line_width(4)
        for a in (.1,.45,.8,1.2): c.move_to(-280,-262); c.line_to(-280+190*cos(a),-262+150*sin(a)); c.stroke()
        for r in (.4,.7,1):
            p=[(-280+190*r*cos(a),-262+150*r*sin(a)) for a in (.1,.45,.8,1.2)]; c.move_to(*p[0]); [c.line_to(*z) for z in p[1:]]; c.stroke()
        yy=-150+sin(t*2)*25; c.move_to(255,-262); c.line_to(255,yy-140); c.stroke() if 0 else c.new_path()
    c.restore()
def sock(c,x,y,s,t,m=0,look=(0,0),hope=False):
    c.save(); c.translate(x,y+sin(t*9)*3); c.scale(s,s); c.rotate(sin(t*5)*.03)
    def shape():
        c.new_path(); c.move_to(-85,-400); c.line_to(85,-400); c.line_to(85,-150); c.curve_to(95,-110,215,-120,215,-55); c.curve_to(215,5,160,0,60,0); c.curve_to(-60,0,-85,-40,-85,-120); c.close_path()
    shape(); fs(c,'f4f1e6',10); c.save(); shape(); c.clip()
    for y0,cc in ((-400,'3fa7ff'),(-350,'ff6b6b')): c.rectangle(-120,y0,260,32); c.set_source_rgb(*hx(cc)); c.fill()
    el(c,215,-45,70,75); fs(c,'3fa7ff',8); el(c,-85,-10,75,70); fs(c,'3fa7ff',8); c.restore(); shape(); c.set_source_rgb(*O); c.set_line_width(10); c.stroke()
    rr(c,-98,-425,196,45,20); fs(c,'f4f1e6',9)
    c.save(); c.translate(0,-255); face(c,42,36,look,0)
    if hope:
        for q in (-42,42): el(c,q+10,-12,10,11); c.set_source_rgb(1,1,1); c.fill()
    c.restore()
    c.set_source_rgb(*O); c.set_line_width(9); c.set_line_cap(1)
    for g in (-1,1): c.move_to(g*20,-322); c.line_to(g*64,-308); c.stroke()
    el(c,0,-180,20+m*8,6+m*30); fs(c,'8a1f3a',8); c.restore()
def phone(c,x,y,s,t,m=0,look=(0,0),lid=.5,mode='face',rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.move_to(0,0); c.curve_to(0,90,220,40,420,120); c.set_source_rgb(*O); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(1,1,1); c.set_line_width(12); c.stroke()
    rr(c,-150,-560,300,560,48); fs(c,'23253a',10); rr(c,-128,-535,256,510,32); grad(c,'7b5cff','35c9ff',-535,-20); c.fill()
    c.save(); rr(c,-128,-535,256,510,32); c.clip()
    if mode=='selfie':
        grad(c,'ff9de2','ffe08a',-535,-20); c.paint(); person(c,0,70,1.05,'3ddc97','ffd7b0','c8472a',2,'flex',t,mouth='smile')
        for g in (-1,1): c.save(); c.translate(g*48,-500); c.rotate(g*.25); el(c,0,0,17,44); fs(c,'fff',6) if 0 else fs(c,'ffffff',6); c.restore()
        for i in range(12):
            z=(sin(t*8+i*1.7)+1)*9; q,w=-110+(i*83)%220,-510+(i*131)%470; c.move_to(q,w-z); c.line_to(q+z*.3,w); c.line_to(q,w+z); c.line_to(q-z*.3,w); c.close_path(); c.set_source_rgb(1,1,1); c.fill()
        c.restore()
    else:
        c.restore(); rr(c,50,-512,56,26,6); c.set_source_rgb(1,1,1); c.set_line_width(5); c.stroke(); c.rectangle(55,-507,9,16); c.set_source_rgb(*hx('ff3355')); c.fill()
        c.select_font_face('Poppins',0,1); c.set_font_size(26); c.set_source_rgb(1,1,1); c.move_to(2,-490); c.show_text('3%')
        c.save(); c.translate(0,-330); face(c,56,44,look,lid)
        c.set_source_rgba(.1,.05,.3,.45); c.set_line_width(8)
        for q in (-56,56): c.new_sub_path(); c.arc(q,22,46,.2*pi,.8*pi); c.stroke()
        c.restore(); el(c,0,-205,34+m*10,6+m*38); fs(c,'5a1040',8)
    c.set_source_rgba(1,1,1,.7); c.set_line_width(4); c.move_to(128,-120); c.line_to(80,-90); c.line_to(95,-60); c.line_to(50,-25); c.move_to(80,-90); c.line_to(40,-100); c.stroke(); c.restore()
FL=1450
def closet(c,light=.25,t=0):
    grad(c,'2b2147','4a3568',0,FL); c.paint()
    for i in range(14): c.set_source_rgba(1,1,1,.03); c.rectangle(i*160,0,80,FL); c.fill()
    rr(c,-50,95,1200,30,12); fs(c,'8f6a4a',8)
    for i,cc in enumerate(('3f6fb5','b5503f','4f8f64','8a5fb0','c79a3d','45638f')):
        x=70+i*190; sw=sin(t*1.5+i)*6; c.move_to(x,110); c.curve_to(x,70,x+30,70,x+25,95); c.set_source_rgb(*hx('c9c9d6')); c.set_line_width(7); c.stroke()
        c.move_to(x-20,135); c.line_to(x+20,135); c.line_to(x+100+sw,190); c.line_to(x+85+sw,270); c.line_to(x+62+sw,255); c.line_to(x+62+sw,455+(i%3)*30); c.line_to(x-62+sw,455+(i%3)*30); c.line_to(x-62+sw,255); c.line_to(x-85+sw,270); c.line_to(x-100+sw,190); c.close_path(); fs(c,cc,8)
    grad(c,'8a5c3c','4c2f25',FL,H); c.rectangle(0,FL,W,H-FL); c.fill()
    c.set_source_rgba(0,0,0,.25); c.set_line_width(6)
    for k in range(5): c.move_to(0,FL+k*95); c.line_to(W,FL+k*95); c.stroke()
    g=C.LinearGradient(1080,0,300,0); g.add_color_stop_rgba(0,1,.85,.5,light); g.add_color_stop_rgba(1,1,.85,.5,0); c.set_source(g); c.paint()
def spot(c,col,x=540,y=1150):
    grad(c,col[0],col[1],0,H); c.paint()
    for i in range(16):
        a=i*pi/8; c.move_to(x,y); c.line_to(x+2200*cos(a),y+2200*sin(a)); c.line_to(x+2200*cos(a+.2),y+2200*sin(a+.2)); c.close_path(); c.set_source_rgba(1,1,1,.07); c.fill()
def gym(c):
    grad(c,'ffd9a0','ffb36b',0,FL); c.paint(); rr(c,60,740,960,480,20); fs(c,'a8e4ff',12); c.set_source_rgba(1,1,1,.4); c.move_to(200,1210); c.line_to(420,750); c.line_to(520,750); c.line_to(300,1210); c.close_path(); c.fill()
    c.rectangle(0,FL,W,H-FL); fs(c,'5b6078',8)
    rr(c,90,1355,320,30,10); fs(c,'8a8fa8'); 
    for q in (90,130,340,380): rr(c,q,1290,30,160,10); fs(c,'2b2d42')
def frame(c,t,name,u,du):
    k=u/du; m=mou(t); c.save()
    if name=='hook':
        cam(c,1+.05*k,540,1250); closet(c,.25+.4*min(1,u*3),t)
        wake=t>A['a1']['t1']-.1; lid=0 if wake else .62; lk=(.9,-.5) if wake else (0,0); j=0 if not wake else -26*math.exp(-(t-A['a1']['t1']+.1)*9)
        phone(c,200,1560+j,.9,t,0,lk,lid); bag(c,530,1600+j,.9,t,0,lid,lk,sad=not wake); sock(c,870,1590+j,.8,t,0,lk)
        if t<A['a1']['t1']+.15:
            p=min(1,u*6+.3); c.save(); c.translate(560,840); c.scale(p,p); c.move_to(260,60); c.line_to(560,190); c.line_to(330,-20); c.close_path(); fs(c,'ffffff',10); rr(c,-440,-130,880,230,80); fs(c,'ffffff',10); c.move_to(265,55); c.line_to(400,95); c.line_to(325,-10); c.close_path(); c.set_source_rgb(1,1,1); c.fill()
            c.select_font_face('Poppins',0,1); c.set_font_size(82); s='NEW YEAR, NEW ME!'; e=c.text_extents(s); c.set_source_rgb(*O); c.move_to(-e[2]/2,14); c.show_text(s); c.restore()
    elif name in('sock1','sock2'):
        if name=='sock1': cam(c,1+.07*k,540,1200); closet(c,.35,t); sock(c,480,1640,2.0,t,m,(sin(t*9)*.9,0))
        else: spot(c,('ffb8e0','fff0c0')); cam(c,1+.12*k,540,1200); sock(c,480,1640,2.0,t*.5,m if t<A['f1']['t1'] else 0,(0,-.7),True)
    elif name=='bag1': cam(c,1+.1*k,540,1300); closet(c,.3,t); bag(c,540,1600,1.65,t,m,.5)
    elif name=='phone1': cam(c,1+.07*k,540,1200); closet(c,.3,t); phone(c,500,1690,1.62,t,m,(.3,.2))
    elif name=='phone2':
        sw=t>A['e1']['t0']+.35; cam(c,1+.07*k,540,1200); closet(c,.3,t); phone(c,500,1690,1.62,t,m,mode='selfie',rot=sin(t*3)*.02)
    elif name=='gym':
        once=t>=A['c2']['t0']-.06; cam(c,1.55 if once else 1+.06*k,440,1420); gym(c)
        rr(c,745,790,220,240,14); fs(c,'ffffff',9); c.rectangle(749,794,212,62); c.set_source_rgb(*hx('e2453c')); c.fill(); txt(c,'JAN',855,826,46,'ffffff',0); txt(c,'1',855,945,130,'20243f',0)
        x=700+(1-min(1,u*1.6))*500; person(c,x,1640,1.2,'3ddc97','ffd7b0','c8472a',2,'flex' if u*1.6>1 else 'stand',t,mouth='smile'); bag(c,360,1700,.85,t,m,0 if not once else .5,(.6,-.4),web=False,sad=once)
    elif name=='selfie':
        cam(c,1+.06*k,540,1200); gym(c); person(c,520,1720,1.7,'3ddc97','ffd7b0','c8472a',2,'flex',t,mouth='smile',look=(.8,-.6)); c.save(); c.translate(845,1010); c.rotate(.2); rr(c,-60,-110,120,220,20); fs(c,'23253a',9); c.restore(); bag(c,210,1790,.6,t,m,.4,web=False)
        v=t-A['d1']['t1']+.25
        if 0<=v<.3: c.restore(); c.save(); c.set_source_rgba(1,1,1,1-v/.3); c.paint()
    elif name=='smoothie':
        spot(c,('9be7a0','e8ffd0')); cam(c,1+.08*k,540,1200); person(c,400,1720,1.6,'3ddc97','ffd7b0','c8472a',2,'stand',t,mouth='smile',look=(.9,0))
        c.save(); c.translate(800,1500); c.rotate(sin(t*6)*.05); c.move_to(40,-330); c.line_to(95,-520); c.set_source_rgb(*O); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(*hx('ff5a5f')); c.set_line_width(18); c.stroke()
        c.move_to(-130,-330); c.line_to(130,-330); c.line_to(95,60); c.line_to(-95,60); c.close_path(); fs(c,'ff8fc7',11); el(c,0,-335,140,55); fs(c,'ffffff',11); el(c,-30,-385,30,30); fs(c,'e2453c',8); c.restore(); txt(c,'$14',800,1440,110,'ffffff',22,-.08); bag(c,215,1800,.55,t,m,.5,web=False)
    elif name=='lift':
        r=max(0,min(1,(u-du*.35)/(du*.5))); r=r*r*(3-2*r); closet(c,.35+.5*k,t)
        cam(c,1+.08*k,540,1200); y=1620-r*170; bag(c,540,y,1.35,t,m,max(0,.45-k),(0,-.8*min(1,k*2)),sad=k<.3)
        limb(c,[(980,300),(850,700+90*(1-r)),(600,y-555+240*(1-r)*0)],'3ddc97',70); el(c,585,y-520,62,55); fs(c,'ffd7b0',10)
    elif name=='fly':
        spot(c,('35b6ff','fff2a8')); cam(c,1+.05*sin(t*7),540,1200)
        for i in range(34):
            q=(i*i*97+i*389)%W; w=(i*i*211+i*577+t*900)%H; c.save(); c.translate(q,w); c.rotate(t*6+i); c.rectangle(-14,-9,28,18); c.set_source_rgb(*hx(('ff5a5f','ffe14d','3ddc97','b079ff')[i%4])); c.fill(); c.restore()
        bag(c,540,1500-abs(sin(t*8))*110,1.5,t,m,0,(0,-.3),web=False,rot=sin(t*8)*.12)
    elif name in('nachos','end'):
        grad(c,'3a2d5c','5c4580',0,FL); c.paint(); c.rectangle(0,FL,W,H-FL); fs(c,'6e4a3a',8)
        if name=='nachos': cam(c,1.35-.35*min(1,u*1.3) if u<.8 else 1.0,430,1560)
        rr(c,120,745,330,270,16); fs(c,'171b3d',12); 
        for i,(q,w,cc) in enumerate(((210,830,'ffe14d'),(350,880,'ff7ac0'),(270,940,'6ff0ff'))):
            p=((t*1.1+i*.33)%1); 
            for a in range(10): c.set_source_rgba(*hx(cc),1-p); el(c,q+cos(a*pi/5)*p*62,w+sin(a*pi/5)*p*62,6,6); c.fill()
        rr(c,330,1190,800,330,60); fs(c,'3f7d8c',11); person(c,790,1590,1.35,'3ddc97','ffd7b0','c8472a',2,'stand',t,mouth='open' if name=='nachos' else 'smile',look=(-.9,-.3)); rr(c,300,1420,830,190,50); fs(c,'4f96a6',11)
        c.save(); c.translate(790,1330); limb(c,[(-70,10),(-190,60),(-260,150)],'3ddc97',44); c.restore()
        if name=='nachos': bag(c,370,1720,1.08,t,m,.55,(0,.1),web=False,food=True)
        else:
            bag(c,330,1735,.9,t,0,.6,(.5,0),web=False,food=True); phone(c,815,1790,1.05,t,m,(-.6,.1))
    c.restore()
    if name!='hook': caption(c,t)
d.frame=frame
if __name__=='__main__':
    from PIL import Image
    n=len(d.scenes)
    if sys.argv[1]=='test':
        fr=[int(B[j]+(B[j+1]-B[j])*f) for j in range(n) for f in ((.4,.9) if d.scenes[j][0] in('hook','gym') else (.6,))]
        sh=Image.new('RGB',(360*8,640*2))
        for i,x in enumerate(fr): s=paint(x); sh.paste(Image.frombuffer('RGB',(W,H),bytes(s.get_data()),'raw','BGRX',0,1).resize((360,640)),(i%8*360,i//8*640))
        sh.save('sheet.png'); print(len(fr))
    else:
        from multiprocessing import Pool
        with Pool(2) as p: p.map(d.scene,range(n),1)
        open('l.txt','w').write(''.join(f"file s{j:02d}.mp4\n" for j in range(n)))
        subprocess.check_call('ffmpeg -y -v error -f concat -i l.txt -i audio.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -movflags +faststart your-stuff-hates-you-gym-bag.mp4',shell=True)
