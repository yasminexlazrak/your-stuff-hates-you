import lib as d, math, sys, subprocess
from lib import *
A={o['id']:o for o in L}; ENV=D['env']; FL=1560
def mou(t): return ENV[min(len(ENV)-1,int(t*30))]
def face(c,x,y,gap,r,look,lid,m,mw=60,brow=0):
    for q in (-gap,gap): eye(c,x+q,y,r,look,lid)
    c.set_source_rgb(*O); c.set_line_width(r*.24); c.set_line_cap(1)
    if brow:
        for g in (-1,1): c.move_to(x+g*r*.6,y-r*1.75-brow*r*.3); c.line_to(x+g*(gap+r*.6),y-r*1.75+brow*r*.3); c.stroke()
    el(c,x,y+r*2.1,mw*(.5+m*.15),r*.13+m*r*.75); fs(c,'6a1428',max(5,r*.2))
def kitchen(c,glow=0):
    grad(c,'141a3c','27305e',0,FL); c.paint(); 
    for i in range(12):
        for j in range(9): rr(c,i*110-60,740+j*92,102,84,6); c.set_source_rgba(1,1,1,.035); c.fill()
    rr(c,40,740,250,300,12); fs(c,'0d1230',10); el(c,190,840,45,45); c.set_source_rgb(1,.95,.75); c.fill(); el(c,210,828,38,38); c.set_source_rgb(*hx('0d1230')); c.fill()
    rr(c,770,1230,400,330,8); fs(c,'39406e',9); rr(c,750,1200,420,42,8); fs(c,'565f96',9)
    rr(c,830,1080,150,120,16); fs(c,'8d95bd',8)
    c.rectangle(0,FL,W,H-FL); fs(c,'1b2148',8)
    for k in range(-3,9): c.move_to(540+(k-3)*150,FL); c.line_to(540+(k-3)*420,H); c.set_source_rgba(1,1,1,.06); c.set_line_width(5); c.stroke()
    if glow:
        g=C.RadialGradient(540,1200,80,540,1200,900); g.add_color_stop_rgba(0,1,.95,.7,.5*glow); g.add_color_stop_rgba(1,1,.95,.7,0); c.set_source(g); c.paint()
def clock(c,x,y,s,tx='3:00'): 
    rr(c,x-150*s,y-62*s,300*s,124*s,20*s); fs(c,'0a0d20',8); c.select_font_face('DejaVu Sans Mono',0,1); c.set_font_size(92*s); e=c.text_extents(tx); c.move_to(x-e[2]/2-e[0],y+33*s); c.set_source_rgb(*hx('ff4d4d')); c.show_text(tx)
def fridge(c,x,y,s,t,m=0,lid=.45,look=(0,0),brow=-1,lean=0):
    c.save(); c.translate(x,y); c.rotate(lean); c.scale(s,s)
    for q in (-150,150): c.rectangle(q-25,-20,50,30); fs(c,'20243f',8)
    rr(c,-215,-760,430,750,44); fs(c,'dfe9f5',11)
    c.save(); rr(c,-215,-760,430,750,44); c.clip(); c.rectangle(150,-760,80,760); c.set_source_rgba(.4,.5,.75,.25); c.fill(); c.restore()
    c.move_to(-215,-400); c.line_to(215,-400); c.set_source_rgb(*O); c.set_line_width(10); c.stroke()
    rr(c,-185,-560,22,120,10); fs(c,'8d95bd',7); rr(c,-185,-360,22,190,10); fs(c,'8d95bd',7)
    face(c,15,-610,68,46,look,lid,m,64,brow)
    c.save(); c.translate(70,-250); c.rotate(.06); c.rectangle(-70,-60,140,120); fs(c,'fff2a8',6); c.select_font_face('Poppins',0,1); c.set_font_size(30); c.set_source_rgb(*O); c.move_to(-50,-10); c.show_text('EAT'); c.move_to(-58,28); c.show_text('CLEAN'); c.restore()
    el(c,70,-312,13,13); fs(c,'ff5a5f',5); c.restore()
def cheese(c,x,y,s,t,m=0,look=(0,0),shake=0,open=False,lid=0):
    c.save(); c.translate(x+sin(t*60)*shake,y); c.rotate(sin(t*4)*.02); c.scale(s,s)
    if open:
        for i in range(16): 
            q=-120+i*16; c.move_to(q,-370); c.line_to(q+((i*29)%26-13),-425-((i*37)%50)); c.set_source_rgb(*O); c.set_line_width(20); c.set_line_cap(1); c.stroke_preserve(); c.set_source_rgb(*hx('ffb52e')); c.set_line_width(11); c.stroke()
    c.move_to(-150,-380); 
    for i in range(10): c.line_to(-150+(i+1)*27,-398 if i%2 else -380)
    c.line_to(150,-380); c.curve_to(185,-200,180,-60,150,0); c.line_to(-150,0); c.curve_to(-180,-60,-185,-200,-150,-380); c.close_path(); fs(c,'ffc53d',11)
    rr(c,-130,-95,260,68,14); fs(c,'e2453c',7); c.select_font_face('Poppins',0,1); c.set_font_size(48); e=c.text_extents('CHEESE'); c.move_to(-e[2]/2-3,-44); c.set_source_rgb(1,1,1); c.show_text('CHEESE')
    face(c,0,-250,55,42,look,lid,m,50,1); c.restore()
def left(c,x,y,s,t,m=0,look=(0,0),lid=.4,hat=False):
    c.save(); c.translate(x,y); c.scale(s,s)
    for i in range(3):
        p=(t*.5+i/3)%1; c.set_source_rgba(.45,.85,.3,1-p); c.set_line_width(12); c.set_line_cap(1); q=-90+i*90; c.move_to(q,-310-p*110); c.curve_to(q+30,-335-p*110,q-30,-360-p*110,q,-390-p*110); c.stroke()
    rr(c,-200,-255,400,255,34); fs(c,'a9d6e8',11); rr(c,-180,-110,360,92,20); fs(c,'7f9a3c',0)
    for i in range(7): el(c,-150+i*50,-105,30,20+((i*13)%14)); c.set_source_rgb(*hx('93b04a')); c.fill()
    rr(c,-222,-300,444,56,20); fs(c,'e8693c',10); rr(c,-222+60,-296,150,46,4); fs(c,'fff7d6',5); c.select_font_face('Poppins',0,1); c.set_font_size(34); c.set_source_rgb(*O); c.move_to(-132,-261); c.show_text('OCT 9')
    face(c,20,-172,62,38,look,lid,m,56,0); c.restore()
def inside(c,t):
    grad(c,'fdfdf2','cfe6f2',0,H); c.paint(); g=C.RadialGradient(540,650,50,540,650,900); g.add_color_stop_rgba(0,1,1,.8,.9); g.add_color_stop_rgba(1,1,1,.8,0); c.set_source(g); c.paint()
    for y in (735,1560): rr(c,-20,y,1120,34,8); fs(c,'9cc6dc',8)
    # bottles on the top shelf, drawer below
    for i,(x,cc,h) in enumerate(((120,'6fbf5a',250),(960,'e2453c',230))): rr(c,x-50,735-h,100,h,26); fs(c,cc,9); rr(c,x-24,735-h-62,48,66,8); fs(c,'ffffff',8)
    rr(c,60,1650,960,340,26); fs(c,'d9f0dc',10); c.set_source_rgba(1,1,1,.7); c.rectangle(100,1690,880,14); c.fill()
def man(c,x,y,s,t,mouth='flat',look=(0,0),pose='stand',lid=.5): person(c,x,y,s,'8a7be0','ffd7b0','c8472a',2,pose,t,mouth=mouth,look=look,lid=lid)
def frame(c,t,name,u,du):
    k=u/du; m=mou(t); c.save()
    if name=='back':
        cam(c,1+.09*k,540,1250); kitchen(c); clock(c,905,1000,.85); fridge(c,470,1640,1.12,t,m,.2,(.9,.1),-1)
        x=1240-min(1,u*1.3)*210; c.save(); man(c,x,1720,1.2,t,'flat',(-.9,0)); c.restore()
    elif name=='cheese1': cam(c,1+.07*k,540,1300); inside(c,t); cheese(c,540,1562,1.7,t,m,(sin(t*7)*.9,-.2),1.5)
    elif name=='count':
        cam(c,1+.06*k,540,1250); kitchen(c); fridge(c,540,1700,1.35,t,m,.52,(0,0),1)
        if t>A['b2']['t0']+.75:
            v=min(1,(t-A['b2']['t0']-.75)*7); c.save(); c.translate(128,1130); c.scale(v*.85,v*.85); c.set_line_cap(1)
            for i in range(4): 
                c.move_to(-75+i*50,-70); c.line_to(-85+i*50,70); c.set_source_rgb(*O); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(*hx('ff5a5f')); c.set_line_width(18); c.stroke()
            c.restore()
    elif name=='left1': cam(c,1+.07*k,540,1300); inside(c,t); cheese(c,945,1562,.9,t,0,(-.9,.2)); left(c,450,1562,1.75,t,m,(.1,-.6),.15)
    elif name=='hand':
        inside(c,t); cam(c,1+.15*k,540,1300); grab=t>A['d1']['t1']; r=min(1,k*1.15)
        y=1562-(max(0,t-A['d1']['t1'])/.45)**2*700 if grab else 1562
        left(c,190,1562,.95,t,0,(.8,-.4),0); cheese(c,560,y,1.5,t,m if not grab else 1,(.2,-.9),5)
        hy=y-600+(1-r)*-650 if not grab else y-600; limb(c,[(900,-100),(860,hy-260),(600,hy)],'8a7be0',90); el(c,585,hy+25,80,70); fs(c,'ffd7b0',11)
        for q in (-50,0,50): limb(c,[(585+q,hy+50),(585+q*1.2,hy+110)],'ffd7b0',30)
    elif name=='eat':
        c.save(); cam(c,1+.1*k,540,1200); kitchen(c,1); fridge(c,250,1690,1.02,t,m,.5,(.9,0),1); man(c,750,1740,1.45,t,'open',(0,-.2),lid=.62); cheese(c,750,1610,.62,t,0,(0,-.9),2,True)
        for i in range(12): p=(t*1.3+i/12)%1; q=750+((i*61)%150-75); c.save(); c.translate(q,1270+p*430); c.rotate(i+p*5); rr(c,-20,-5,40,10,5); fs(c,'ffb52e',4); c.restore()
        c.restore()
    elif name=='bye': cam(c,1+.1*k,540,1300); inside(c,t); left(c,540,1562,1.85,t,m,(0,-.8),.35); 
    elif name=='leave':
        cam(c,1.02,540,1250); kitchen(c); clock(c,905,1000,.85,'3:07'); fridge(c,400,1660,1.18,t,m,.55 if t<A['g1']['t1'] else 0,(.9,.05),-1); man(c,800+u*230,1730,1.2,t,'smile',(.9,0),lid=.6)
    elif name=='again':
        cam(c,1.25+.25*k,470,950); kitchen(c); fridge(c,470,1640,1.12,t,m,0,(.95,.1),-1); clock(c,905,1000,.85,'3:08'); man(c,1130-min(1,u*2)*200,1720,1.2,t,'flat',(-.9,0),lid=.6)
    c.restore(); caption(c,t); c.set_source_surface(POV,0,0); c.paint()
d.frame=frame
def pov(ls):
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H); c=C.Context(s); c.select_font_face('Poppins',0,1); c.set_font_size(60); ws=[c.text_extents(l)[4] for l in ls]; sz=60*min(1,930/max(ws)); c.set_font_size(sz); lh=sz*1.62; y=235
    for i,l in enumerate(ls): w=c.text_extents(l)[4]; rr(c,W/2-w/2-30,y+i*lh,w+60,lh+(6 if i<len(ls)-1 else 0),24); c.set_source_rgb(1,1,1); c.fill()
    for i,l in enumerate(ls): w=c.text_extents(l)[4]; c.move_to(W/2-w/2,y+i*lh+lh*.5+sz*.35); c.set_source_rgb(.04,.04,.07); c.show_text(l)
    return s
POV=pov(["POV: you're the fridge","and it's 3 a.m."])
if __name__=='__main__':
    from PIL import Image
    n=len(d.scenes)
    if sys.argv[1]=='test':
        fr=[int(B[j]+(B[j+1]-B[j])*f) for j in range(n) for f in ((.4,.96) if d.scenes[j][0]=='hand' else (.65,))]
        sh=Image.new('RGB',(432*5,768*2))
        for i,x in enumerate(fr): s=paint(x); sh.paste(Image.frombuffer('RGB',(W,H),bytes(s.get_data()),'raw','BGRX',0,1).resize((432,768)),(i%5*432,i//5*768))
        sh.save('sheet.png')
    else:
        from multiprocessing import Pool
        with Pool(2) as p: p.map(d.scene,range(n),1)
        open('l.txt','w').write(''.join(f"file s{j:02d}.mp4\n" for j in range(n)))
        subprocess.check_call('ffmpeg -y -v error -f concat -i l.txt -i audio.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -movflags +faststart your-stuff-hates-you-fridge.mp4',shell=True)
