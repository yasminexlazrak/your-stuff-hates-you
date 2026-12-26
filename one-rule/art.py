from sim import *
def make(w,h,cx,cy,rad,n):
    im=np.zeros((h,w,3),np.uint8); yy=np.linspace(0,1,h)[:,None,None]; bg=(np.array([14,12,34])*(1-yy)+np.array([40,16,62])*yy).astype(np.uint8)
    for k in range(72):
        if 8<=k<=12: continue
        a=2*pi*k/72; pts=[[int((cx+cos(q)*rad)*16),int((cy+sin(q)*rad)*16)] for q in np.linspace(a+.012,a+2*pi/72-.012,6)]; cv2.polylines(im,[np.array(pts,np.int32)],False,hue(k/72),int(rad*.1),cv2.LINE_AA,4)
    for i in range(16): q=i/15; x=cx-rad*.35+q*rad*.55; y=cy-rad*.45+q*q*rad*.75; c=hue(.02,.12+.7*q*q); cv2.circle(im,P(x,y),int(rad*(.08+.17*q)*16),c,-1,cv2.LINE_AA,4)
    cv2.circle(im,P(x,y),int(rad*.27*16),hue(.02),-1,cv2.LINE_AA,4); cv2.circle(im,P(x-rad*.09,y-rad*.1),int(rad*.07*16),(255,255,255),-1,cv2.LINE_AA,4); return im,bg
def glow(im,bg,s): g=cv2.GaussianBlur(im,(0,0),s); o=cv2.add(np.broadcast_to(bg,im.shape).astype(np.uint8).copy(),g); m=im.max(2)>30; o[m]=np.maximum(im[m],o[m]//4); return o
im,bg=make(800,800,400,400,300,0); cv2.imwrite('profile.png',glow(im,bg,22)[...,::-1])
im,bg=make(2560,1440,770,720,165,0); r=random.Random(5)
for i in range(46):
    x,y=r.uniform(40,2520),r.uniform(40,1400)
    if 500<x<2060 and 480<y<960: continue
    q=r.uniform(14,52); c=hue(r.random()); a=r.random()*6.28
    for j in range(9): cv2.circle(im,P(x-cos(a)*j*q*.5,y-sin(a)*j*q*.5),int(q*(1-j*.07)*16),tuple(int(v*(1-j/9)**2) for v in c),-1,cv2.LINE_AA,4) if j else None
    cv2.circle(im,P(x,y),int(q*16),c,-1,cv2.LINE_AA,4); cv2.circle(im,P(x-q*.3,y-q*.33),int(q*.22*16),(255,255,255),-1,cv2.LINE_AA,4)
o=glow(im,bg,18); s=C.ImageSurface(C.FORMAT_ARGB32,2560,1440); c=C.Context(s); c.select_font_face('Poppins',0,1)
for t,z,y in (('ONE STRANGE RULE',104,745),('One ball. A new rule every day.',50,835)): c.set_font_size(z); c.move_to(990,y); c.set_source_rgb(1,1,1); c.show_text(t); print(c.text_extents(t)[4]+990)
a=np.frombuffer(s.get_data(),np.uint8).reshape(1440,2560,4); al=a[...,3:].astype(np.uint16); o=(a[...,2::-1]+(o*(255-al)//255)).astype(np.uint8); cv2.imwrite('banner.png',o[...,::-1])
