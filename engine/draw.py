import cairocffi as C, json, math, sys, subprocess, os
from math import pi,sin,cos
W,H,F=1080,1920,30
D=json.load(open('t.json')); L=D['lines']; T=D['T']
scenes=[]
for i,o in enumerate(L):
    s=0 if i==0 else o['t0']-.04
    if scenes and scenes[-1][0]==o['scene']: continue
    scenes.append([o['scene'],s])
NF=round(T*F)
B=[round(s*F) for _,s in scenes]+[NF]
O=(.10,.09,.16)
def hx(h): return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
SKY={'day':('5cc8ff','c9f1ff'),'night':('1a1650','5a3a9a'),'morn':('ff9d6c','ffe2a8')}
def grad(c,a,b,y0,y1):
    g=C.LinearGradient(0,y0,0,y1); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); c.set_source(g)
def rr(c,x,y,w,h,r):
    r=min(r,w/2,h/2); c.new_sub_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path()
def fs(c,col,lw=8):
    c.set_source_rgb(*(hx(col))); c.fill_preserve() if lw else c.fill()
    if lw: c.set_source_rgb(*O); c.set_line_width(lw); c.stroke()
def el(c,x,y,rx,ry): c.save(); c.translate(x,y); c.scale(rx,ry); c.new_sub_path(); c.arc(0,0,1,0,2*pi); c.restore()
def limb(c,pts,col,w=34):
    c.set_line_cap(1); c.set_line_join(1)
    for ww,cc in ((w+14,O),(w,hx(col))):
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_line_width(ww); c.set_source_rgb(*cc); c.stroke()
GY=1430
def bg(c,mode,sx=0):
    a,b=SKY[mode]; grad(c,a,b,0,GY); c.paint()
    if mode=='night':
        for i in range(60):
            c.set_source_rgba(1,1,1,.35+.5*((i*37)%10)/10); el(c,(i*197)%W,(i*131)%900,3+i%3,3+i%3); c.fill()
        el(c,830,250,95,95); c.set_source_rgb(1,.96,.8); c.fill(); el(c,870,225,80,80); c.set_source_rgb(.14,.12,.36); c.fill()
    else:
        for i,(x,y) in enumerate(((200,240),(760,170),(1150,330))):
            x=(x-sx*.1)%1400-150; c.set_source_rgba(1,1,1,.85)
            for dx,r in ((0,50),(60,70),(130,48)): el(c,x+dx,y,r,r*.8); c.fill()
    cols=['ff8a70','ffd166','7bdcb5','b79cff','ff9ecb'] ; 
    if mode=='night': cols=['4b3580','5b3f86','3c4488','573a78','453a8a']
    n0=int(sx*.5//270)-1
    for k in range(n0,n0+7):
        x=k*270-sx*.5; h=380+((k*83)%5)*55; y=GY-h
        rr(c,x+8,y,250,h+20,14); fs(c,cols[k%5],7)
        c.move_to(x-10,y+6); c.line_to(x+133,y-110); c.line_to(x+276,y+6); c.close_path(); fs(c,'3a2c60' if mode=='night' else 'c2554d',7)
        for r in range(int(h//130)-1):
            for q in (45,150):
                rr(c,x+q,y+45+r*130,65,75,8); fs(c,'ffe27a' if mode=='night' and (k+r+q)%3 else ('2b2358' if mode=='night' else 'e8fbff'),6)
    g={'day':('7ed957','4fae3a'),'night':('2f4d6e','1d2f50'),'morn':('c8d060','8fa040')}[mode]
    grad(c,g[0],g[1],GY,H); c.rectangle(0,GY,W,H-GY); c.fill()
    c.rectangle(0,GY+90,W,230); c.set_source_rgb(*hx('3a3a55' if mode=='night' else '8a8fa3')); c.fill()
    for k in range(-1,8):
        x=k*200-(sx%200); rr(c,x,GY+195,110,18,9); c.set_source_rgba(1,1,1,.75); c.fill()
def eye(c,x,y,r,look=(0,0),lid=0):
    el(c,x,y,r,r*1.15); fs(c,'ffffff',6); el(c,x+look[0]*r*.4,y+look[1]*r*.4,r*.45,r*.5); c.set_source_rgb(*O); c.fill()
    if lid: c.save(); el(c,x,y,r+3,r*1.15+3); c.clip(); c.rectangle(x-r-5,y-r*1.3,2*r+10,r*1.3*lid*1.6); c.set_source_rgb(*O); c.fill(); c.restore()
def duck(c,x,y,s=1,t=0,band=False,flip=1,shock=False,talk=0):
    c.save(); c.translate(x,y); c.scale(s*flip,s)
    hop=abs(sin(t*11))*14; c.translate(0,-hop); a=sin(t*11)*16
    for q in (-22,20): limb(c,[(q,-30),(q+(a if q>0 else -a),-2+hop*.4),(q+(a if q>0 else -a)+18,-2+hop*.4)],'ff9f1c',9)
    c.move_to(-95,-120); c.curve_to(-100,-20,90,0,85,-75); c.curve_to(70,-125,-20,-75,-95,-120); c.close_path(); fs(c,'fff3b0',7)
    el(c,52,-135,48,46); fs(c,'fff3b0',7)
    c.move_to(35,-100); c.line_to(72,-100); c.line_to(72,-80); c.line_to(25,-78); c.close_path(); c.set_source_rgb(*hx('fff3b0')); c.fill()
    c.move_to(-50,-78); c.curve_to(-45,-35,15,-35,25,-72); fs(c,'ffe27a',6)
    rr(c,88,-138-6*talk,55,18,9); fs(c,'ff9f1c',6); rr(c,86,-122+12*talk,46,13,7); fs(c,'f08000',6)
    eye(c,62,-148,14,(.5,0))
    if band: c.save(); el(c,52,-135,50,48); c.clip(); c.rectangle(0,-180,120,20); c.set_source_rgb(*hx('ff3b5c')); c.fill(); c.restore(); limb(c,[(6,-166),(-26,-158+sin(t*16)*8)],'ff3b5c',8)
    c.restore()
def person(c,x,y,s=1,shirt='ff5a5f',skin='f2b98a',hair='4a2c1a',style=0,pose='stand',t=0,look=(0,0),mouth='flat',band=False,flip=1,extra=None,lid=0):
    c.save(); c.translate(x,y); c.scale(s*flip,s)
    ph=t*13
    if pose=='run':
        c.translate(0,-abs(sin(ph))*26); c.rotate(.10); A=sin(ph)
        for sg,cc in ((-1,'26305c'),(1,'35427c')):
            q=A*sg; kx=q*55+18; limb(c,[(0,-130),(kx,-75),(kx+(-55 if q<0 else -8),-10-(38 if q<0 else 0))],cc,38)
        q=-A; limb(c,[(0,-290),(q*60,-225),(q*60+55,-262)],shirt,32)
    else:
        for q in (-32,32): limb(c,[(q,-130),(q,-14),(q+14,-12)],'35427c',38)
        b=sin(t*4)*5
        if pose=='shrug':
            for q in (-1,1): limb(c,[(q*70,-275),(q*125,-215),(q*150,-290+b)],shirt,32)
        elif pose=='hold': pass
        elif pose=='flex':
            for q in (-1,1): limb(c,[(q*70,-275),(q*150,-265),(q*135,-360+b)],shirt,34)
        elif pose=='leash': limb(c,[(-70,-270),(-100,-170)],shirt,32); limb(c,[(70,-270),(120,-190)],shirt,32)
        else:
            for q in (-1,1): limb(c,[(q*70,-275),(q*100,-165+b)],shirt,32)
    rr(c,-78,-315,156,200,60); fs(c,shirt)
    if pose=='run': q=A; limb(c,[(0,-275),(q*70,-215),(q*70+60,-255)],shirt,34)
    hy=-420+sin(t*4)*3
    if style==1: el(c,0,hy-10,150,140); fs(c,hair)
    rr(c,-122,hy-115,244,230,95); fs(c,skin)
    c.save(); rr(c,-122,hy-115,244,230,95); c.clip()
    if style in (0,1,2): 
        c.move_to(-140,hy-40); c.curve_to(-60,hy-85,40,hy-20,140,hy-62); c.line_to(140,hy-140); c.line_to(-140,hy-140); c.close_path(); fs(c,hair,6)
    if band: c.rectangle(-140,hy-66,280,38); fs(c,'ff3b5c',7)
    c.restore()
    if band: limb(c,[(-118,hy-46),(-175,hy-30+sin(t*15)*12)],'ff3b5c',14)
    fx=26 if pose=='run' else 0
    for q in (-46,46): eye(c,q+fx,hy+8,27,look,lid)
    if style==4: 
        for q in (-46,46): el(c,q,hy+8,42,42); c.set_source_rgb(*O); c.set_line_width(8); c.stroke()
        c.move_to(-4,hy+8); c.line_to(4,hy+8); c.stroke()
    c.set_source_rgb(*O); c.set_line_width(9); c.set_line_cap(1)
    if mouth=='flat': c.move_to(-24+fx,hy+66); c.line_to(24+fx,hy+66); c.stroke()
    elif mouth=='open': el(c,fx,hy+68,24,8+20*abs(sin(t*17))); fs(c,'8a1f3a',7)
    elif mouth=='sad': c.new_sub_path(); c.arc(fx,hy+92,28,pi*1.15,pi*1.85); c.stroke()
    elif mouth=='smile': c.new_sub_path(); c.arc(fx,hy+45,32,.15*pi,.85*pi); c.stroke()
    if extra=='tophat': rr(c,-85,hy-260,170,160,10); fs(c,'2d2a4a'); rr(c,-135,hy-118,270,28,12); fs(c,'2d2a4a')
    if extra=='tears':
        for q in (-46,46):
            for k in range(3):
                p=(t*1.8+k/3)%1; el(c,q*(1+p*.9),hy+30+p*170,12,17); fs(c,'6fd3ff',5)
    c.restore()
def txt(c,s,x,y,size,col='ffffff',ow=26,rot=0,sc=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(sc,sc); c.select_font_face('Montserrat Black',0,0) if 0 else c.select_font_face('Poppins',0,1); c.set_font_size(size)
    e=c.text_extents(s); c.move_to(-e[2]/2-e[0],size*.35); c.text_path(s); c.set_line_join(1); c.set_line_width(ow); c.set_source_rgb(0.05,.04,.1); c.stroke_preserve(); c.set_source_rgb(*hx(col)); c.fill(); c.restore()
KID=dict(shirt='2f7bff',band=True,lid=.32)
TOWN=[('ff5a5f','f2b98a','4a2c1a',0),('ffb703','8d5a3a','1d1410',1),('b079ff','ffd7b0','c8472a',2),('2ec4a6','c98a5e','2a1a12',1)]
def huss(c,t,ls,back=False):
    for o in ls:
        n=3; d=(o['t1']-o['t0'])/n
        for k in range(n):
            u=t-(o['t0']+k*d)
            if 0<=u<.5+(o['t1']+.1-o['t0']-(k+1)*d if 0 else 0) and t<o['t1']+.2:
                p=1+.5*math.exp(-u*14); txt(c,'HUSS',[390,690,540][k],[400,560,730][k],190,['ffe14d','ff7ac0','6ff0ff'][k],34,[-.12,.1,-.04][k],p)
def caption(c,t):
    for o in L:
        if o['id'][0]=='h': continue
        if o['t0']-.03<=t<o['t1']+min(o['gap'],.12):
            w=o['text'].split(); wt=[len(x)+2+(3 if x[-1] in ',.?' else 0) for x in w]; S=sum(wt); a=o['t0']; at=[]
            for x in wt: at.append(a); a+=(o['t1']-o['t0'])*x/S
            groups=[]; cur=[]
            for i,x in enumerate(w):
                cur.append(i)
                if len(' '.join(w[j] for j in cur))>=11 or x[-1] in ',.?': groups.append(cur); cur=[]
            if cur: groups.append(cur)
            g=[q for q in groups if at[q[0]]<=t+.03][-1:] or [groups[0]]; g=g[0]
            c.select_font_face('Poppins',0,1); size=112
            ws=[w[i].upper().strip('.,') for i in g]; c.set_font_size(size); tw=[c.text_extents(x)[4] for x in ws]; tot=sum(tw)+30*(len(ws)-1)
            if tot>900: size*=900/tot; tw=[x*900/tot for x in tw]; tot=900
            x=W/2-tot/2; pop=1+.18*math.exp(-(t-at[g[0]])*18) if t>=at[g[0]] else 1
            c.save(); c.translate(W/2,600); c.scale(pop,pop); c.translate(-W/2,-600)
            act=[i for i in g if at[i]<=t+.03]; act=act[-1] if act else g[0]
            for i,s,wd in zip(g,ws,tw): txt(c,s,x+wd/2,600,size,'ffe14d' if i==act else 'ffffff',28); x+=wd+30*size/112
            c.restore()
def cam(c,z,cx=540,cy=1200): c.translate(cx,cy); c.scale(z,z); c.translate(-cx,-cy)
def frame(c,t,name,u,du):
    hs=[o for o in L if o['id'][0]=='h' and o['scene']==name]; k=u/du
    c.save(); shake=0
    for o in hs:
        d=(o['t1']-o['t0'])/3
        for j in range(3):
            v=t-o['t0']-j*d
            if 0<=v<.25: shake=math.exp(-v*14)*22
    if shake: c.translate(shake*sin(t*90),shake*cos(t*77)); cam(c,1.05)
    G=GY+110
    if name in('town','town2'):
        cam(c,1.06+.1*k if name=='town' else 1.45+.25*k,540,1250); bg(c,'day')
        for i,x in enumerate((130,345,755,960)):
            s,sk,h,st=TOWN[i]; person(c,x,G-50,.82,s,sk,h,st,'leash',t+i,mouth='smile'); duck(c,x+(20 if i<2 else -20),G+75+(i%2)*25,.95,t*.6+i*.4,flip=1 if i<2 else -1)
        person(c,540,G+60,1.05,t=t,look=(sin(t*3)*.9,0) if name=='town' else (0,0),mouth='flat',**KID)
    elif name=='teacher':
        cam(c,1.0+.08*k); c.set_source_rgb(*hx('ffe3b0')); c.paint(); rr(c,90,760,900,430,16); fs(c,'2f6b4f',16); txt(c,"2 + 2 = DUCK",620,840,84,'ffffff',0)
        c.rectangle(0,1500,W,500); fs(c,'c98d56'); person(c,400,1560,1.25,'8e5bd0','ffd7b0','8a8a9a',4,'leash',t,mouth='smile'); duck(c,770,1590,1.8,t*.7,flip=-1,talk=abs(sin(t*20)))
    elif name=='dentist':
        cam(c,1.0+.08*k); c.set_source_rgb(*hx('bdf0ea')); c.paint()
        for i in range(9): c.set_source_rgba(1,1,1,.6); c.rectangle(i*130,0,5,1500); c.fill(); c.rectangle(0,i*180,W,5); c.fill()
        c.rectangle(0,1500,W,500); fs(c,'7cc7c0'); rr(c,560,1390,420,80,36); fs(c,'ff8fa3'); rr(c,900,1130,95,330,40); fs(c,'ff8fa3'); rr(c,735,1470,70,110,8); fs(c,'9aa3b5')
        person(c,300,1580,1.25,'ffffff','8d5a3a','1d1410',0,'leash',t,look=(.8,.2),mouth='smile'); duck(c,740,1400,1.7,t*.3,flip=-1,talk=1)
        limb(c,[(445,1335),(590,1190)],'d7dde8',12)
    elif name=='duckduck':
        cam(c,1.0+.12*k); bg(c,'day'); duck(c,400,G+100,3.2,t*.5); duck(c,820,G+100,1.25,t*.8)
        limb(c,[(330,G-120),(560,G+30),(790,G-10)],'ff3b5c',6)
        if u>.75: duck(c,980,G+100,.5,t)
    elif name in('train','train2'):
        sp=1500 if name=='train2' else 1050; bg(c,'night',t*sp)
        if name=='train' and u<1.2:
            for i in range(2): x=880+i*230-u*900; person(c,x,G-50,.7,*TOWN[i][:3],TOWN[i][3],'leash',t,mouth='smile'); duck(c,x-110,G+30,.7,t*.5)
        for i in range(7): y=850+i*95; x=W-((t*2600+i*331)%1500); rr(c,x,y,230,7,3); c.set_source_rgba(1,1,1,.4); c.fill()
        person(c,500,G+100,1.35,pose='run',t=t*(1.25 if name=='train2' else 1),look=(.7,0),mouth='open' if any(o['t0']<=t<o['t1'] for o in hs) else 'flat',**KID)
        for i in range(4): p=(t*2+i/4)%1; el(c,420-p*260,G-430-p*110+i*28,10,14); fs(c,'8fe3ff',5)
    elif name=='marcus':
        d2=[o for o in L if o['id']=='d2'][0]; sec=t>=d2['t0']-.05; bg(c,'night') if 0 else None
        if sec: cam(c,1.3+.35*(t-d2['t0'])/1.5,690,1130)
        else: cam(c,1.12,380,1150)
        bg(c,'night'); person(c,300,G+60,1.15,'2ec46a','8d5a3a','1d1410',0,'stand' if sec else 'shrug',t,look=(.9,0),mouth='flat' if sec else 'open'); duck(c,130,G+130,1.1,t*.5)
        person(c,760,G+60,1.15,pose='flex' if sec else 'stand',t=t,look=(-.6,0) if not sec else (0,0),mouth='open' if sec else 'flat',**KID)
    elif name=='gone':
        cam(c,1.15-.12*k); bg(c,'morn')
        for i,x in enumerate((150,410,670,930)):
            s,sk,h,st=TOWN[i]; person(c,x,G,.95,s,sk,h,st,'leash',t+i,look=(.2,.9),mouth='sad')
            c.move_to(x+114,G-180); c.curve_to(x+130,G-60,x+60,G+40,x+110,G+70); c.set_source_rgb(*hx('ff3b5c')); c.set_line_width(9); c.stroke(); el(c,x+110,G+92,26,13); c.set_line_width(9); c.stroke()
    elif name=='mayor':
        c.set_source_rgb(*hx('3b2a4f')); c.paint(); rr(c,40,700,1000,960,50); fs(c,'1c1a2b',12); c.save(); rr(c,85,745,910,810,24); c.clip(); c.save(); cam(c,1.05+.12*k,540,1150); bg(c,'morn'); person(c,540,1700,1.35,'4a4a78','ffd7b0','9a9aa8',3,'stand',t,mouth='open',extra='tophat'); person(c,540,1700,1.35,'4a4a78','ffd7b0','9a9aa8',3,'stand',t,mouth='open',extra='tears'); c.restore()
        c.rectangle(85,1440,910,115); c.set_source_rgb(*hx('d91e3f')); c.fill(); c.restore(); txt(c,'BREAKING: NO DUCKS',540,1497,68,'ffffff',0); rr(c,120,780,150,60,10); fs(c,'ff2d4f',0); txt(c,'LIVE',195,810,42,'ffffff',0)
        for q in (330,750): rr(c,q-40,1660,80,60,8); fs(c,'1c1a2b')
    elif name=='behind':
        cam(c,1.15+.6*k*k,540,1100); bg(c,'morn'); person(c,540,G+100,1.35,t=t,look=(-1 if u>.7 else 0,0),mouth='flat',**KID)
    elif name=='reveal':
        bg(c,'morn',t*1300)
        for row in range(6):
            s=.75+row*.13; y=G-120+row*62
            for i in range(6): 
                x=(i*175+(row%2)*85)-160+min(0,(u-.35)*1400)+sin(t*5+i+row)*14
                if x<560-row*8 or row>4: duck(c,x,y,s,t+i*.13+row*.21,band=True,talk=abs(sin(t*20+i)))
        person(c,800,G+60,1.2,pose='run',t=t*1.25,look=(-.9,0),mouth='open',**KID)
    elif name=='final':
        g2=[o for o in L if o['id']=='g2'][0]['t0']; z=1.0 if t<g2-.05 else 1.35
        cam(c,z+.03*k,540,1150); bg(c,'morn')
        for row in range(3):
            for i in range(9): x=i*140-20+(row%2)*65; duck(c,x,G-130+row*55,.72+row*.08,t*.5+i*.3+row,band=True,flip=1 if x<540 else -1)
        person(c,540,G+90,1.25,pose='flex' if t>=g2-.05 else 'stand',t=t,mouth='smile' if t>=g2+.5 else 'flat',**KID)
        for i in range(8):
            x=i*155; duck(c,x,G+215+(i%2)*18,.95,t*.5+i*.4,band=True,flip=1 if x<540 else -1)
        duck(c,540,G+90-1.25*535,.62,t*.4,band=True)
    c.restore(); huss(c,t,hs); caption(c,t)
def paint(n):
    j=max(i for i in range(len(scenes)) if B[i]<=n); s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s)
    frame(c,n/F,scenes[j][0],(n-B[j])/F,(B[j+1]-B[j])/F); return s
def scene(j):
    f=f's{j:02d}.mp4'; p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {F} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 18 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 tmp_{f}',shell=True,stdin=subprocess.PIPE)
    for n in range(B[j],B[j+1]): p.stdin.write(bytes(paint(n).get_data()))
    p.stdin.close(); assert p.wait()==0; os.rename('tmp_'+f,f)
if __name__=='__main__':
    if sys.argv[1]=='test':
        from PIL import Image
        ims=[]
        for j in range(len(scenes)):
            n=int(B[j]+(B[j+1]-B[j])*.72); s=paint(n); ims.append(Image.frombuffer('RGB',(W,H),bytes(s.get_data()),'raw','BGRX',0,1).resize((432,768)))
        sh=Image.new('RGB',(432*7,768*2))
        for i,m in enumerate(ims): sh.paste(m,(i%7*432,i//7*768))
        sh.save('sheet.png'); print(len(ims),NF)
    else:
        from multiprocessing import Pool
        with Pool(os.cpu_count()) as p: p.map(scene,range(len(scenes)),1)
        open('l.txt','w').write(''.join(f"file s{j:02d}.mp4\n" for j in range(len(scenes))))
        subprocess.check_call('ffmpeg -y -v error -f concat -i l.txt -i audio.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart in-this-town-ducks.mp4',shell=True)
