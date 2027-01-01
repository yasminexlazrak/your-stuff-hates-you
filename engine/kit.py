"""Shared cast, sets and render loop for Your Stuff Hates You. Run from inside an episode folder."""
import sys, os, math, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import draw as d
from draw import *
A={o['id']:o for o in L}; ENV=D['env']; FL=1450; KFL=1560
def mou(t): return ENV[min(len(ENV)-1,int(t*30))]
def eyes(c,gap,r,look,lid):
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
    c.save(); c.translate(-15,-185); eyes(c,66,42,look,lid); c.restore()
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
    c.save(); c.translate(0,-255); eyes(c,42,36,look,0)
    if hope:
        for q in (-42,42): el(c,q+10,-12,10,11); c.set_source_rgb(1,1,1); c.fill()
    c.restore()
    c.set_source_rgb(*O); c.set_line_width(9); c.set_line_cap(1)
    for g in (-1,1): c.move_to(g*20,-322); c.line_to(g*64,-308); c.stroke()
    el(c,0,-180,20+m*8,6+m*30); fs(c,'8a1f3a',8); c.restore()
def phone(c,x,y,s,t,m=0,look=(0,0),lid=.5,mode='face',rot=0,cable=True,pct='3%',dead=False):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if cable: c.move_to(0,0); c.curve_to(0,90,220,40,420,120); c.set_source_rgb(*O); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(1,1,1); c.set_line_width(12); c.stroke()
    rr(c,-150,-560,300,560,48); fs(c,'23253a',10); rr(c,-128,-535,256,510,32); grad(c,*(('0c0c14','15151f') if dead else ('7b5cff','35c9ff')),-535,-20); c.fill()
    c.save(); rr(c,-128,-535,256,510,32); c.clip()
    if mode=='selfie':
        grad(c,'ff9de2','ffe08a',-535,-20); c.paint(); person(c,0,70,1.05,'3ddc97','ffd7b0','c8472a',2,'flex',t,mouth='smile')
        for g in (-1,1): c.save(); c.translate(g*48,-500); c.rotate(g*.25); el(c,0,0,17,44); fs(c,'fff',6) if 0 else fs(c,'ffffff',6); c.restore()
        for i in range(12):
            z=(sin(t*8+i*1.7)+1)*9; q,w=-110+(i*83)%220,-510+(i*131)%470; c.move_to(q,w-z); c.line_to(q+z*.3,w); c.line_to(q,w+z); c.line_to(q-z*.3,w); c.close_path(); c.set_source_rgb(1,1,1); c.fill()
        c.restore()
    elif mode=='off': c.restore()
    else:
        c.restore(); rr(c,50,-512,56,26,6); c.set_source_rgb(1,1,1); c.set_line_width(5); c.stroke(); c.rectangle(55,-507,9,16); c.set_source_rgb(*hx('ff3355')); c.fill()
        c.select_font_face('Poppins',0,1); c.set_font_size(26); c.set_source_rgb(1,1,1); c.move_to(42-c.text_extents(pct)[4],-490); c.show_text(pct)
        c.save(); c.translate(0,-330); eyes(c,56,44,look,lid)
        c.set_source_rgba(.1,.05,.3,.45); c.set_line_width(8)
        for q in (-56,56): c.new_sub_path(); c.arc(q,22,46,.2*pi,.8*pi); c.stroke()
        c.restore(); el(c,0,-205,34+m*10,6+m*38); fs(c,'5a1040',8)
    c.set_source_rgba(1,1,1,.7); c.set_line_width(4); c.move_to(128,-120); c.line_to(80,-90); c.line_to(95,-60); c.line_to(50,-25); c.move_to(80,-90); c.line_to(40,-100); c.stroke(); c.restore()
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
def face(c,x,y,gap,r,look,lid,m,mw=60,brow=0):
    for q in (-gap,gap): eye(c,x+q,y,r,look,lid)
    c.set_source_rgb(*O); c.set_line_width(r*.24); c.set_line_cap(1)
    if brow:
        for g in (-1,1): c.move_to(x+g*r*.6,y-r*1.75-brow*r*.3); c.line_to(x+g*(gap+r*.6),y-r*1.75+brow*r*.3); c.stroke()
    el(c,x,y+r*2.1,mw*(.5+m*.15),r*.13+m*r*.75); fs(c,'6a1428',max(5,r*.2))
def kitchen(c,glow=0):
    grad(c,'141a3c','27305e',0,KFL); c.paint(); 
    for i in range(12):
        for j in range(9): rr(c,i*110-60,740+j*92,102,84,6); c.set_source_rgba(1,1,1,.035); c.fill()
    rr(c,40,740,250,300,12); fs(c,'0d1230',10); el(c,190,840,45,45); c.set_source_rgb(1,.95,.75); c.fill(); el(c,210,828,38,38); c.set_source_rgb(*hx('0d1230')); c.fill()
    rr(c,770,1230,400,330,8); fs(c,'39406e',9); rr(c,750,1200,420,42,8); fs(c,'565f96',9)
    rr(c,830,1080,150,120,16); fs(c,'8d95bd',8)
    c.rectangle(0,KFL,W,H-KFL); fs(c,'1b2148',8)
    for k in range(-3,9): c.move_to(540+(k-3)*150,KFL); c.line_to(540+(k-3)*420,H); c.set_source_rgba(1,1,1,.06); c.set_line_width(5); c.stroke()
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
def room(c,day=0,bed=True):
    a,b=(('141a3c','2b3468') if not day else ('8fd3ff','ffe9b8')); grad(c,a,b,0,FL); c.paint()
    for i in range(9): c.set_source_rgba(1,1,1,.04); c.rectangle(i*240,0,120,FL); c.fill()
    rr(c,640,640,340,330,14); fs(c,'bfeaff' if day else '0d1230',12); el(c,850,760,55,55); c.set_source_rgb(*hx('ffd23f' if day else 'fff2c0')); c.fill()
    if not day: el(c,875,745,46,46); c.set_source_rgb(*hx('0d1230')); c.fill()
    for q in (620,960): c.move_to(q,615); c.curve_to(q-10,760,q+30,900,q-5,1030); c.line_to(q+65,1030); c.line_to(q+65,615); c.close_path(); fs(c,'b8506a' if day else '5b3a66',9)
    c.rectangle(0,FL,W,H-FL); fs(c,'b98457' if day else '3a2c48',8)
def table(c,y=1420): rr(c,-60,y,1200,60,14); fs(c,'8a5c3c',10); rr(c,0,y+60,1080,560,8); fs(c,'6f4830',10); rr(c,120,y+130,840,200,16); fs(c,'8a5c3c',9); el(c,540,y+230,30,30); fs(c,'e9d9a0',8)
def alarm(c,x,y,s,t,tx,m=0,look=(0,0),lid=0,brow=0,ring=False,dent=0):
    c.save(); c.translate(x+(sin(t*95)*14 if ring else 0),y); c.rotate(sin(t*80)*.05 if ring else 0); c.scale(s*(1+dent*.12),s*(1-dent*.3))
    for g in (-1,1): limb(c,[(g*110,-40),(g*150,0)],'c9462f',26)
    for g in (-1,1): c.save(); c.translate(g*125,-385); c.rotate(g*.5); c.new_sub_path(); c.arc(0,0,78,pi,0); c.close_path(); fs(c,'ffd23f',10); c.restore()
    rr(c,-14,-440,28,60,8); fs(c,'8d95bd',8); el(c,0,-215,205,200); fs(c,'e8553a',11); el(c,0,-215,165,160); fs(c,'fff7e6',9)
    face(c,0,-265,58,42,look,lid,m,60,brow)
    rr(c,-88,-128,176,62,12); fs(c,'0a0d20',7); c.select_font_face('DejaVu Sans Mono',0,1); c.set_font_size(50); e=c.text_extents(tx); c.move_to(-e[2]/2-e[0],-79); c.set_source_rgb(*hx('ff4d4d')); c.show_text(tx); c.restore()
    if ring:
        for i in range(8):
            a=-pi+i*pi/7; r=300*s+30*sin(t*40+i); c.move_to(x+cos(a)*r,y-230*s+sin(a)*r); c.line_to(x+cos(a)*(r+70),y-230*s+sin(a)*(r+70)); c.set_source_rgb(*hx('ffe14d')); c.set_line_width(14); c.set_line_cap(1); c.stroke()
def slam(c,x,y,p):
    y0=y-900*(1-p); limb(c,[(1200,y0-420),(980,y0-160),(x+20,y0)],'8a7be0',92); el(c,x,y0,120,62); fs(c,'ffd7b0',11)
    for q in (-70,-25,20): limb(c,[(x+q,y0+20),(x+q-20,y0+52)],'ffd7b0',30)
def charger(c,x,y,s,t,m=0,look=(0,0),lid=0,brow=0,end=None):
    """wall charger in its outlet, (x,y) = bottom of the plug. end=(dx,dy) is where the cable tip points."""
    c.save(); c.translate(x,y); c.scale(s,s); ex,ey=end or (-190+sin(t*2)*16,300)
    rr(c,-150,-330,300,380,26); fs(c,'f1eee4',9); el(c,0,-305,9,9); fs(c,'b9b4a6',4)
    def cable():
        c.move_to(0,-10); c.curve_to(10,230,ex+150,ey+130,ex,ey)
    for w,k in ((30,'1a1729'),(16,'ffffff')): cable(); c.set_source_rgb(*hx(k)); c.set_line_width(w); c.set_line_cap(1); c.stroke()
    c.save(); c.translate(ex,ey); rr(c,-22,-62,44,72,10); fs(c,'ffffff',7); rr(c,-13,-90,26,30,5); fs(c,'c9ced8',6); c.restore()
    rr(c,-112,-270,224,265,40); fs(c,'fdfdfd',10); rr(c,-20,-30,40,26,6); fs(c,'8d95bd',6)
    face(c,0,-180,50,38,look,lid,m,52,brow); c.restore()
def lounge(c,day=0):
    grad(c,*(('f6c9a0','ffe8c4') if day else ('241c4a','4a356e')),0,FL); c.paint()
    for i in range(10): c.set_source_rgba(1,1,1,.035); c.rectangle(i*220,0,60,FL); c.fill()
    rr(c,70,740,270,210,10); fs(c,'e9d9a0',10); grad(c,'5cc8ff','ffe2a8',760,930); c.rectangle(92,762,226,166); c.fill(); c.move_to(92,928); c.line_to(170,830); c.line_to(235,928); c.close_path(); fs(c,'4f8f64',5)
    c.rectangle(0,FL,W,H-FL); fs(c,'5a3b34' if not day else 'b98457',8)
def couch(c,x=430,y=1720,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    rr(c,-430,-520,860,420,70); fs(c,'2f8f83',12); c.move_to(0,-510); c.line_to(0,-200); c.set_source_rgba(0,0,0,.25); c.set_line_width(8); c.stroke()
    rr(c,-400,-230,800,150,40); fs(c,'3aa899',11)
    for g in (-1,1): rr(c,g*430-70,-360,140,360,60); fs(c,'2a7f74',12)
    rr(c,-380,-90,760,90,20); fs(c,'2a7f74',11); c.restore()
def box(c,x,y,s,t,m=0,look=(0,0),lid=0,label='DONATE',old=False,awake=True,back=False,front=True,brow=0):
    """donation box. back=True draws only the inside, front only the front, so things can sit in it."""
    c.save(); c.translate(x,y); c.scale(s,s); a,b=('a8834f','7a5c36') if old else ('dda667','b57d42')
    if back or front!='only':
        c.move_to(-210,-300); c.line_to(-150,-370); c.line_to(150,-370); c.line_to(210,-300); c.close_path(); fs(c,'5b3a1c',9)
    if not back:
        for g in (-1,1): c.move_to(g*210,-300); c.line_to(g*150,-370); c.line_to(g*255,-425+(60 if old else 0)+sin(t*3)*4); c.line_to(g*315,-345+(60 if old else 0)); c.close_path(); fs(c,b,9)
        rr(c,-210,-300,420,300,8); fs(c,a,11); c.rectangle(-28,-300,56,60); c.set_source_rgba(1,1,1,.28); c.fill()
        c.select_font_face('Poppins',0,1); c.set_font_size(58 if len(label)<8 else 44); e=c.text_extents(label); c.move_to(-e[2]/2-e[0],-24); c.set_source_rgb(*O); c.show_text(label)
        if awake: face(c,0,-215,66,40,look,lid,m,62,brow)
        if old:
            c.set_source_rgba(1,1,1,.7); c.set_line_width(4)
            for q in (.1,.5,.9,1.3): c.move_to(-206,-296); c.line_to(-206+130*cos(q),-296+110*sin(q)); c.stroke()
            for r in (.45,.75,1):
                p=[(-206+130*r*cos(q),-296+110*r*sin(q)) for q in (.1,.5,.9,1.3)]; c.move_to(*p[0]); [c.line_to(*z) for z in p[1:]]; c.stroke()
    c.restore()
def hall(c):
    grad(c,'bfe3d0','e9f5dd',0,FL); c.paint()
    for i in range(12): c.set_source_rgba(1,1,1,.18); c.rectangle(i*110,0,40,FL); c.fill()
    rr(c,300,690,480,770,14); fs(c,'f7f1e3',11); rr(c,335,725,410,735,8); fs(c,'c8553d',10)
    for y,h in ((775,240),(1070,320)): rr(c,385,y,310,h,10); fs(c,'b0462f',8)
    el(c,705,1130,20,20); fs(c,'ffd23f',7)
    rr(c,60,840,190,26,10); fs(c,'8f6a4a',8)
    for q in (95,155,215): rr(c,q-8,860,16,46,6); fs(c,'c9c9d6',5)
    c.rectangle(0,FL,W,H-FL); fs(c,'c79a6b',8); rr(c,270,1475,540,75,16); fs(c,'6b7a8f',8)
def calendar(c,x,y,s,m,flip=0):
    """wall calendar, (x,y) = its middle. flip 1..0 lifts the old page off."""
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-125,-130,250,270,12); fs(c,'fffaf0',9); c.rectangle(-125,-130,250,78); fs(c,'e2453c',8)
    for q in (-70,70): rr(c,q-8,-155,16,45,8); fs(c,'c9ced8',5)
    c.set_source_rgba(.1,.09,.16,.22)
    for i in range(12): c.rectangle(-100+(i%4)*54,72-(i//4)*0+(i//4)*20,36,10); c.fill()
    txt(c,m,0,8,92,'1a1729',0); c.restore()
    if flip>0: c.save(); c.translate(x+flip*0+(1-flip)*260,y-(1-flip)*-420); c.rotate((1-flip)*1.6); c.scale(s,s); rr(c,-120,-50,240,185,8); fs(c,'fffaf0',7); c.restore()
def xtree(c,x,y,s,t,m=0,look=(0,0),lid=.4,brow=0,wear='xmas',bare=0,bm=0,blook=(0,0),blid=0,lean=0):
    """Christmas tree with a face plus Bauble, the ornament hanging on its right. (x,y) = floor. wear: xmas, hearts, bunny, summer, ghost. bare 0..1 = lost needles. m/bm = mouths."""
    c.save(); c.translate(x,y); c.rotate(lean+sin(t*2)*.008); c.scale(s,s)
    for g in (-1,1): limb(c,[(0,-60),(g*130,-8)],'8d95bd',26)
    rr(c,-34,-210,68,190,10); fs(c,'8a5c3c',10); G=[(int(47+bare*110),int(158-bare*30),int(94-bare*30)),(int(58+bare*110),int(178-bare*36),int(106-bare*30))]
    for j,(top,bot,w) in enumerate(((-560,-185,335),(-745,-385,270),(-900,-600,185))):
        n=7-j; c.move_to(0,top); c.curve_to(w*.25,top+(bot-top)*.55,w*.7,bot-60,w,bot-14)
        for i in range(n): a=w-(2*w/n)*(i+.5); b=w-(2*w/n)*(i+1); c.line_to(a,bot+30+((i*29)%3)*8); c.line_to(b,bot-(14 if i==n-1 else 6))
        c.curve_to(-w*.7,bot-60,-w*.25,top+(bot-top)*.55,0,top); c.close_path(); fs(c,'%02x%02x%02x'%G[j%2],11)
        if bare:
            for i in range(int(bare*7)): q=(-.6+((i*37)%100)/80)*w; limb(c,[(q*.75,bot-30-((i*53)%90)),(q*.75+26,bot-52-((i*53)%90))],'8a5c3c',7)
    if wear!='ghost':
        for i,(q,v) in enumerate(((-235,-232),(-120,-205),(10,-215),(130,-205),(-175,-440),(172,-440),(-70,-650),(60,-655),(0,-780),(-45,-725))):
            on=wear=='xmas' and int(t*2.5+i)%2
            if wear=='hearts': c.save(); c.translate(q,v); k=.9+.12*sin(t*5+i); c.scale(k,k); c.move_to(0,26); c.curve_to(-52,-8,-26,-44,0,-16); c.curve_to(26,-44,52,-8,0,26); c.close_path(); fs(c,['ff5a8a','ff9ec4'][i%2],6); c.restore()
            elif wear=='bunny': el(c,q,v,20,27); fs(c,['ffd1ec','c9f1ff','fff2a8','d6c9ff'][i%4],6)
            elif wear!='bare':
                if on: el(c,q,v,34,34); c.set_source_rgba(1,.95,.6,.35); c.fill()
                el(c,q,v,17,17); fs(c,['ff5a5f','ffd23f','5cc8ff','ff9ecb'][i%4] if on or wear!='xmas' else '6b5a7a',6)
    if wear!='bunny':
        c.save(); c.translate(0,-915); c.rotate(sin(t*2)*.06+(.5 if bare else 0)); 
        for i in range(10): a=-pi/2+i*pi/5; r=68 if i%2==0 else 30; (c.line_to if i else c.move_to)(r*cos(a),r*sin(a))
        c.close_path(); fs(c,'ffd23f',9); c.restore()
    else:
        for g in (-1,1): c.save(); c.translate(g*48,-865); c.rotate(g*(.2+.05*sin(t*4))); el(c,0,-70,34,100); fs(c,'fff4fa',9); el(c,0,-66,15,68); c.set_source_rgb(*hx('ffb3d1')); c.fill(); c.restore()
        rr(c,-95,-820,190,26,13); fs(c,'ffb3d1',8)
    if wear=='ghost':
        c.move_to(-345,-120); c.curve_to(-300,-500,-170,-960,0,-960); c.curve_to(170,-960,300,-500,345,-120)
        for i in range(6): c.curve_to(345-i*115-20,-70,345-i*115-95,-70,345-(i+1)*115,-125)
        c.close_path(); fs(c,'f6f4ff',12); c.set_source_rgba(.4,.4,.65,.22); c.set_line_width(10)
        for q in (-190,-60,90,205): c.move_to(q*.45,-560); c.curve_to(q*.7,-400,q,-300,q*1.1,-150); c.stroke()
    if wear=='summer':
        c.move_to(-300,-330); c.line_to(-165,-400); c.line_to(-120,-370); c.line_to(-150,-120); c.line_to(-330,-105); c.close_path(); fs(c,'ff8a5c',10); limb(c,[(-300,-165),(-160,-178)],'fff2d8',14); limb(c,[(-288,-275),(-150,-300)],'fff2d8',14)
        for i in range(3): p=(t*1.3+i/3)%1; el(c,-300+i*70,-150+p*140,9,14); fs(c,'6fd3ff',5)
    face(c,0,-470,66,46,look,lid,m,64,brow)
    c.save(); c.translate(250,-200); c.rotate(sin(t*2.6)*.1); c.move_to(0,-22); c.line_to(0,72); c.set_source_rgb(*O); c.set_line_width(8); c.stroke(); rr(c,-20,58,40,26,6); fs(c,'e9d9a0',7)
    el(c,0,148,76,76); fs(c,'e2453c',10); c.save(); el(c,0,148,72,72); c.clip(); c.rectangle(-90,186,180,16); c.set_source_rgb(*hx('ffd23f')); c.fill(); el(c,-34,100,20,11); c.set_source_rgba(1,1,1,.55); c.fill(); c.restore()
    face(c,0,132,28,23,blook,blid,bm,32); c.restore(); c.restore()
def tabicon(c,k,s=1):
    """tiny picture for a tab: soup, shoe, note, mail, map"""
    c.save(); c.scale(s,s)
    if k=='soup':
        for q in (-16,8): c.move_to(q,-30); c.curve_to(q-14,-44,q+16,-54,q,-70); c.set_source_rgb(*hx('8d95bd')); c.set_line_width(7); c.set_line_cap(1); c.stroke()
        c.new_sub_path(); c.arc(0,-14,42,0,pi); c.close_path(); fs(c,'e2453c',7); el(c,0,-14,42,11); fs(c,'ffb347',6)
    elif k=='shoe':
        c.move_to(-60,-40); c.line_to(-14,-40); c.curve_to(0,-14,34,-10,60,2); c.curve_to(72,12,70,24,66,30); c.line_to(-62,30); c.close_path(); fs(c,'5cc8ff',7); rr(c,-68,22,140,20,9); fs(c,'ffffff',6)
        for i in range(3): limb(c,[(-8+i*15,-24+i*7),(-20+i*15,-8+i*7)],'ffffff',5)
    elif k=='note':
        c.set_source_rgb(*O); c.set_line_width(9); c.move_to(-14,22); c.line_to(-14,-36); c.line_to(26,-46); c.line_to(26,12); c.stroke(); el(c,-25,24,15,11); c.fill(); el(c,15,14,15,11); c.fill()
    elif k=='mail': rr(c,-38,-26,76,52,8); fs(c,'ffffff',7); c.move_to(-36,-22); c.line_to(0,6); c.line_to(36,-22); c.set_source_rgb(*O); c.set_line_width(7); c.stroke()
    else: el(c,0,0,30,30); fs(c,'ffd23f',7)
    c.restore()
def tabshape(c,w,h):
    c.move_to(-w/2-22,0); c.curve_to(-w/2,-4,-w/2,-h*.6,-w/2+8,-h+20); c.curve_to(-w/2+14,-h,-w/2+30,-h,-w/2+40,-h); c.line_to(w/2-40,-h); c.curve_to(w/2-30,-h,w/2-14,-h,w/2-8,-h+20); c.curve_to(w/2,-h*.6,w/2,-4,w/2+22,0); c.close_path()
def tab(c,x,y,s,t,m=0,look=(0,0),lid=.2,brow=0,col='fff7e6',icon='soup',web=False,halo=False,arms=True,rot=0):
    """one browser tab with a face, (x,y) = bottom middle"""
    c.save(); c.translate(x,y); c.rotate(rot+sin(t*2+x)*.015); c.scale(s,s)
    if arms:
        for g in (-1,1): limb(c,[(g*60,-10),(g*62,46),(g*82,50)],col,16); limb(c,[(g*185,-90),(g*232,-50+sin(t*5+g)*8)],col,16)
    tabshape(c,380,230); fs(c,col,11)
    c.save(); c.translate(-118,-88); tabicon(c,icon,1.0); c.restore()
    for g in (-1,1): c.move_to(152-13,-190-13*g); c.line_to(152+13,-190+13*g); c.set_source_rgb(*hx('8d95bd')); c.set_line_width(8); c.stroke()
    face(c,35,-140,48,36,look,lid,m,50,brow)
    if web:
        c.set_source_rgba(.45,.45,.6,.75); c.set_line_width(4)
        for a in (0,.5,1.05,1.57): c.move_to(-180,-222); c.line_to(-180+95*cos(a),-222+95*sin(a)); c.stroke()
        for r in (35,62,88): c.new_sub_path(); c.arc(-180,-222,r,0,1.57); c.stroke()
    if halo: el(c,0,-290+sin(t*3)*8,95,22); c.set_source_rgb(*O); c.set_line_width(26); c.stroke(); el(c,0,-290+sin(t*3)*8,95,22); c.set_source_rgb(*hx('ffe14d')); c.set_line_width(14); c.stroke()
    c.restore()
TC=('fff7e6','ffd1ec','c9f1ff','fff2a8','d6c9ff','c8f0c0')
def laptop(c,x,y,s,t,m=0,look=(0,0),lid=.4,brow=0,tabs=12,n='87',hot=0,off=False,pop=0,shake=0):
    """laptop with a face on its screen and tabs bursting out of the top. (x,y) = front edge on the desk. n = tab counter, hot 0..1 = red and steaming, pop 0..1 = a new tab growing on top."""
    c.save(); c.translate(x+sin(t*70)*shake*6,y); c.scale(s,s)
    if hot:
        for i in range(6): p=(t*.9+i/6)%1; q=(-1 if i%2 else 1)*(360+40*p); el(c,q,-90-p*330,24+34*p,20+28*p); c.set_source_rgba(1,1,1,.5*(1-p)*hot); c.fill()
    for r in (2,1,0):
        k=tabs//3+(1 if r==1 else 0)
        for i in range(k if tabs else 0):
            q=(i-(k-1)/2)*(600/max(1,k)); c.save(); c.translate(q,-600-r*52); c.rotate((q/600)*.35*r+sin(t*3+i*2+r)*.02*(1+r)); tabshape(c,118,78); fs(c,TC[(i*2+r)%6],8); rr(c,-32,-46,44,12,6); c.set_source_rgba(.1,.09,.16,.3); c.fill(); c.restore()
    if pop: c.save(); c.translate(0,-690); c.scale(pop,pop); tabshape(c,230,130); fs(c,'ff8a5c',10); txt(c,'NEW',0,-45,58,'ffffff',12); c.restore()
    rr(c,-345,-610,690,480,34); fs(c,'8d95bd',12)
    rr(c,-312,-578,624,408,18); fs(c,'10132a' if off else '3f6fd8',9)
    if not off:
        if hot: rr(c,-308,-574,616,400,16); c.set_source_rgba(1,.25,.15,.45*hot); c.fill()
        c.save(); c.translate(236,-526); rr(c,-62,-34,124,68,30); fs(c,'ff4d4d',8); txt(c,n,0,2,52,'ffffff',0); c.restore()
        face(c,0,-400,92,62,look,lid,m,86,brow)
        if hot:
            for i in range(2): p=(t*.8+i/2)%1; el(c,(-215,205)[i],-440+p*190,13,20); fs(c,'8fe0ff',6)
    c.move_to(-345,-130); c.line_to(345,-130); c.line_to(430,-24); c.line_to(-430,-24); c.close_path(); fs(c,'c9ced8',12); rr(c,-436,-34,872,38,16); fs(c,'8d95bd',11)
    for r in range(3):
        for i in range(11): w=300+r*26; rr(c,-w+i*(2*w/11)+5,-116+r*22,2*w/11-10,14,4); c.set_source_rgb(*hx('3a3f5c')); c.fill()
    c.restore()
def desk(c,night=True):
    """his desk at night: wall, lamp, mug, table"""
    grad(c,'1d2a4d','3b4f80',0,FL); c.paint()
    for i in range(6): c.set_source_rgba(1,1,1,.035); c.rectangle(i*200,0,90,FL); c.fill()
    rr(c,90,700,250,150,8); fs(c,'8a5c3c',9)
    for i,q in enumerate((108,146,196,232,270)): h=(110,128,96,120,104)[i]; rr(c,q,842-h,32,h,4); fs(c,('ff8a70','ffd166','7bdcb5','b79cff','ff9ecb')[i],6)
    table(c,1500)
def popup(c,x,y,w,ls,yes,no=None,sel=0):
    """a pop-up window. sel 1 lights the last button."""
    rr(c,x-w/2+10,y-150+12,w,300,24); c.set_source_rgba(0,0,0,.3); c.fill(); rr(c,x-w/2,y-150,w,300,24); fs(c,'ffffff',11); c.rectangle(x-w/2+5,y-104,w-10,8); c.set_source_rgb(*O); c.fill()
    for i in range(3): el(c,x-w/2+36+i*34,y-127,10,10); c.set_source_rgb(*hx(('ff5a5f','ffd23f','7ed957')[i])); c.fill()
    txt(c,ls,x,y-42,60,'1a1729',0); B_=[yes,no] if no else [yes]
    for i,b in enumerate(B_):
        q=x+(i-(len(B_)-1)/2)*w*.47; on=sel and i==len(B_)-1; rr(c,q-w*.21,y+30,w*.42,86,20); fs(c,'4f8f64' if on else 'dfe5ea',9); txt(c,b,q,y+75,42,'ffffff' if on else '1a1729',0)
def cursor(c,x,y,s=1): c.save(); c.translate(x,y); c.scale(s,s); c.move_to(0,0); [c.line_to(*p) for p in ((0,92),(22,72),(40,108),(58,99),(42,65),(70,62))]; c.close_path(); fs(c,'ffffff',9); c.restore()
def spare(c):
    """spare room by day: snowy window, goals poster, wood floor"""
    grad(c,'8ed1c0','d6f2e2',0,FL); c.paint()
    for i in range(7): c.set_source_rgba(1,1,1,.14); c.rectangle(i*170,0,70,FL); c.fill()
    rr(c,60,740,250,300,12); fs(c,'9ecbff',12); c.rectangle(72,960,226,70); c.set_source_rgb(1,1,1); c.fill(); c.move_to(185,745); c.line_to(185,1035); c.set_source_rgb(*O); c.set_line_width(8); c.stroke()
    for i in range(9): el(c,85+(i*61)%200,770+(i*47)%170,6,6); c.set_source_rgb(1,1,1); c.fill()
    c.save(); c.translate(905,860); c.rotate(.04); rr(c,-110,-130,220,260,8); fs(c,'fff7e6',9); txt(c,'GOALS',0,-85,50,'e2453c',0)
    for i in range(3): rr(c,-85,-45+i*52,32,32,5); fs(c,'ffffff',6); rr(c,-38,-36+i*52,115-i*18,14,7); c.set_source_rgb(*hx('b9b4a6')); c.fill()
    c.restore(); c.rectangle(0,FL,W,H-FL); fs(c,'c08a5a',8)
    for i in range(3): c.rectangle(0,FL+110+i*130,W,6); c.set_source_rgba(0,0,0,.13); c.fill()
def shirt(c,x,y,s,t,col='ff8a5c',m=0,look=(0,0),lid=.2,brow=0,alive=True,wind=0):
    """a shirt on a hanger, (x,y) = the hook. wind 0..1 blows it sideways."""
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(sin(t*2.2+x)*.04-wind*(.28+.1*sin(t*15+x)))
    c.new_sub_path(); c.arc(0,0,24,-pi*1.05,pi*.5); c.line_to(0,56); c.set_source_rgb(*O); c.set_line_width(18); c.set_line_cap(1); c.stroke_preserve(); c.set_source_rgb(*hx('c9ced8')); c.set_line_width(8); c.stroke()
    w=wind*(34+22*sin(t*17+x))
    c.move_to(-50,52); c.line_to(-125,82); c.line_to(-205,205); c.line_to(-135,245); c.line_to(-115,205); c.line_to(-118-w,430); c.curve_to(-50-w,455+w*.4,50-w,410-w*.4,118-w,430); c.line_to(115,205); c.line_to(135,245); c.line_to(205,205); c.line_to(125,82); c.line_to(50,52); c.curve_to(28,92,-28,92,-50,52); c.close_path(); fs(c,col,11)
    if alive: face(c,0,190,46,36,look,lid,m,60,brow)
    else: rr(c,24,140,52,58,8); c.set_source_rgba(0,0,0,.18); c.fill()
    c.restore()
def towel(c,x,y,w,h,col,t=0):
    q=sin(t*2+x)*5; c.move_to(x,y-12); c.line_to(x+w,y-12); c.line_to(x+w+q,y+h); c.line_to(x+q,y+h); c.close_path(); fs(c,col,9); c.rectangle(x+5,y+h-54,w-8,16); c.set_source_rgba(1,1,1,.6); c.fill()
def treadmill(c,x,y,s,t,m=0,look=(0,0),lid=.4,brow=0,disp='0.2 MI',load=1,belt=0,fan=0,web=True):
    """treadmill seen from the front, face on the console. (x,y) = near end of the belt. load 0..1 = laundry on it, belt/fan = running."""
    c.save(); c.translate(x,y); c.scale(s,s); b=sin(t*3)*4
    c.move_to(-235,-190); c.line_to(235,-190); c.line_to(345,0); c.line_to(-345,0); c.close_path(); fs(c,'8d95bd',12)
    c.move_to(-175,-184); c.line_to(175,-184); c.line_to(258,-6); c.line_to(-258,-6); c.close_path(); fs(c,'2b2d42',8)
    c.save(); c.move_to(-175,-184); c.line_to(175,-184); c.line_to(258,-6); c.line_to(-258,-6); c.close_path(); c.clip()
    for i in range(5): p=((t*belt*1.6+i/5)%1)**1.5; c.rectangle(-270,-184+p*180,540,5+p*9); c.set_source_rgba(1,1,1,.16); c.fill()
    c.restore(); rr(c,-352,-14,704,50,18); fs(c,'5b6078',11)
    for g in (-1,1): limb(c,[(g*268,-120),(g*268,-650)],'5b6078',40)
    limb(c,[(-268,-560),(268,-560)],'c9ced8',22)
    if load>.3: towel(c,-228,-560,150,250,'6fb7ff',t); towel(c,-62,-560,128,300,'ffd166',t); towel(c,84,-560,146,225,'ff9ecb',t)
    for g in (-1,1): limb(c,[(g*250,-650),(g*430,-690)],'2b2d42',38)
    c.translate(0,b); rr(c,-325,-1050,650,410,60); fs(c,'e9edf2',13); rr(c,-285,-1015,570,250,34); fs(c,'17304a',10)
    face(c,0,-925,96,56,look,lid,m,84,brow)
    rr(c,-285,-745,330,78,16); fs(c,'0a0d20',8); c.select_font_face('DejaVu Sans Mono',0,1); c.set_font_size(58); e=c.text_extents(disp); c.move_to(-120-e[2]/2-e[0],-685); c.set_source_rgb(*hx('6dffb0')); c.show_text(disp)
    el(c,118,-706,38,38); fs(c,'35c46a',8); el(c,225,-706,46,46); fs(c,'5b6078',8)
    c.save(); c.translate(225,-706); c.rotate(t*fan*22)
    for i in range(4): c.rotate(pi/2); el(c,0,-20,10,19); c.set_source_rgb(*hx('dfe5ea')); c.fill()
    c.restore()
    if web and load:
        c.set_source_rgba(.1,.09,.16,.45); c.set_line_width(4); a=(.1,.45,.8,1.2)
        for q in a: c.move_to(-318,-1040); c.line_to(-318+150*cos(q),-1040+130*sin(q)); c.stroke()
        for r in (.45,.75,1):
            for i,q in enumerate(a): (c.line_to if i else c.move_to)(-318+150*r*cos(q),-1040+130*r*sin(q))
            c.stroke()
    c.restore()
def lockers(c,bench=True):
    """gym locker room: tiles, a row of shut lockers, bench, floor"""
    grad(c,'bfe6f2','e8f8fb',0,FL); c.paint()
    c.set_source_rgba(1,1,1,.55)
    for i in range(10): c.rectangle(i*120,0,6,FL); c.fill()
    for i in range(13): c.rectangle(0,i*120,W,6); c.fill()
    for i in range(6):
        x=-30+i*190; rr(c,x,760,182,700,10); fs(c,('4f7fd9','5b8be6')[i%2],9)
        for j in range(4): rr(c,x+42,800+j*26,98,11,5); c.set_source_rgb(*hx('2c4f99')); c.fill()
        rr(c,x+140,1090,20,74,8); fs(c,'dfe5ea',6)
    c.rectangle(0,FL,W,H-FL); fs(c,'8f9bb0',8)
    for i in range(3): c.rectangle(0,FL+120+i*130,W,6); c.set_source_rgba(0,0,0,.12); c.fill()
    if bench:
        for q in (470,930): rr(c,q,1600,44,170,8); fs(c,'5b6078',9)
        rr(c,400,1555,640,62,16); fs(c,'c98d56',10)
def locker(c,x,y,s,t,m=0,look=(0,0),lid=.5,brow=-.5,door=0,inner=None,peek=None):
    """talking gym locker, (x,y) = bottom middle. Face on the top panel. inner(c) draws what is inside. door 0 open..1 shut; peek=(look,lid,m) eyes behind the vents."""
    c.save(); c.translate(x,y); c.scale(s,s)
    rr(c,-370,-1070,740,1080,26); fs(c,'4f7fd9',13)
    rr(c,-335,-1040,670,310,20); fs(c,'6b9af0',9); face(c,0,-925,92,54,look,lid,m,84,brow)
    rr(c,232,-1020,84,58,10); fs(c,'fff7e6',6); txt(c,'14',274,-991,42,'1a1729',0)
    c.save(); rr(c,-330,-700,660,665,12); fs(c,'1d2b57',11); rr(c,-330,-700,660,665,12); c.clip()
    c.rectangle(-330,-640,660,16); c.set_source_rgb(*hx('34488a')); c.fill()
    if inner: inner(c)
    c.restore()
    if door<1:
        w=150*(1-door); c.move_to(335,-705); c.line_to(335+w,-740); c.line_to(335+w,5); c.line_to(335,-30); c.close_path(); fs(c,'3f6cc4',11)
    if door>0:
        w=660*door; rr(c,330-w,-700,w,665,12); fs(c,'5b8be6',11)
        if door>=1:
            if peek:
                rr(c,-210,-610,420,210,20); fs(c,'10183a',9); c.save(); c.translate(0,-505); eyes(c,82,56,peek[0],peek[1]); c.restore()
                for i in range(4): rr(c,-214,-604+i*56,428,20,8); fs(c,'5b8be6',6)
            rr(c,-292,-360,34,120,12); fs(c,'dfe5ea',8)
    c.restore()
def minibag(c,x,y,s,t,col,m=0,look=(0,0),lid=0):
    """smaller gym bag in any color, (x,y) = bottom middle"""
    c.save(); c.translate(x,y-abs(sin(t*7+x))*10); c.scale(s,s)
    c.move_to(-90,-170); c.curve_to(-80,-290,80,-290,90,-170); c.set_line_width(28); c.set_source_rgb(*O); c.stroke_preserve(); c.set_line_width(14); c.set_source_rgb(*hx('20243f')); c.stroke()
    rr(c,-180,-195,360,195,64); fs(c,col,10); face(c,0,-125,52,36,look,lid,m,80); c.restore()
def bottle(c,x,y,s,t,m=0,look=(0,0),lid=.5,brow=-.6,web=True,rot=0):
    """sports water bottle, (x,y) = bottom middle. web = forgotten for a year."""
    c.save(); c.translate(x,y); c.rotate(rot+sin(t*2.5)*.015); c.scale(s,s)
    rr(c,-38,-520,76,70,18); fs(c,'fff7e6',9); rr(c,-82,-462,164,76,18); fs(c,'ff8a5c',10)
    rr(c,-118,-400,236,400,56); fs(c,'7be0c0',11); c.save(); rr(c,-118,-400,236,400,56); c.clip(); c.rectangle(-120,-120,240,130); c.set_source_rgb(*hx('35b996')); c.fill(); c.restore()
    rr(c,-118,-400,236,400,56); c.set_source_rgb(*O); c.set_line_width(11); c.stroke()
    for i in range(3): rr(c,62,-96+i*26,40,8,4); c.set_source_rgba(1,1,1,.7); c.fill()
    face(c,0,-285,50,40,look,lid,m,64,brow)
    if web:
        c.set_source_rgba(1,1,1,.8); c.set_line_width(4); a=(.25,.7,1.15,1.5)
        for q in a: c.move_to(-112,-470); c.line_to(-112+150*cos(q),-470+150*sin(q)); c.stroke()
        for r in (.45,.75,1):
            for i,q in enumerate(a): (c.line_to if i else c.move_to)(-112+150*r*cos(q),-470+150*r*sin(q))
            c.stroke()
        for i in range(7): el(c,-70+i*25,-466+(i%2)*6,9,6); c.set_source_rgba(.85,.85,.88,.9); c.fill()
    c.restore()
def pov(ls):
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H); c=C.Context(s); c.select_font_face('Poppins',0,1); c.set_font_size(60); ws=[c.text_extents(l)[4] for l in ls]; sz=60*min(1,930/max(ws)); c.set_font_size(sz); lh=sz*1.62; y=235
    for i,l in enumerate(ls): w=c.text_extents(l)[4]; rr(c,W/2-w/2-30,y+i*lh,w+60,lh+(6 if i<len(ls)-1 else 0),24); c.set_source_rgb(1,1,1); c.fill()
    for i,l in enumerate(ls): w=c.text_extents(l)[4]; c.move_to(W/2-w/2,y+i*lh+lh*.5+sz*.35); c.set_source_rgb(.04,.04,.07); c.show_text(l)
    return s

def run(frame, pov_lines, out):
    """python3 ep.py test  -> sheet.png (one still per scene);  python3 ep.py all -> out"""
    P=pov(pov_lines)
    def fr(c,t,name,u,du):
        c.save(); frame(c,t,name,u,du); c.restore(); caption(c,t); c.set_source_surface(P,0,0); c.paint()
    d.frame=fr; n=len(d.scenes)
    if sys.argv[1:]==['test']:
        from PIL import Image
        cols=5; pts=[int(B[j]+(B[j+1]-B[j])*q) for j in range(n) for q in (.3,.85)]; sh=Image.new('RGB',(cols*360,((len(pts)+cols-1)//cols)*640))
        for i,x in enumerate(pts): s=paint(x); sh.paste(Image.frombuffer('RGB',(W,H),bytes(s.get_data()),'raw','BGRX',0,1).resize((360,640)),(i%cols*360,i//cols*640))
        sh.save('sheet.png'); print([s[0] for s in d.scenes])
    else:
        from multiprocessing import Pool
        with Pool(os.cpu_count()) as p: p.map(d.scene,range(n),1)
        open('l.txt','w').write(''.join(f"file s{j:02d}.mp4\n" for j in range(n)))
        subprocess.check_call(f'ffmpeg -y -v error -f concat -i l.txt -i audio.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -movflags +faststart {out}',shell=True)
