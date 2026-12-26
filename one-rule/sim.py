"""One Rule: bouncing ball simulations. python3 sim.py MODE SEED OUT.mp4 | python3 sim.py scan MODE | python3 sim.py test MODE SEED
Each mode is a function that steps its own physics, logs sound events and draws one frame. Add new rules as new modes."""
import sys, math, random, subprocess, colorsys, numpy as np, cv2, soundfile as sf, os
import cairocffi as C
from math import pi, sin, cos, hypot, atan2
W,H,F,SUB=1080,1920,30,8; CX,CY,R=540,1010,455; DT=1/(F*SUB); SR=44100
def hue(h,v=1,s=.75): r,g,b=colorsys.hsv_to_rgb(h%1,s,v); return (int(r*255),int(g*255),int(b*255))
class World:
    def __init__(s,seed): s.r=random.Random(seed); s.t=0; s.ev=[]; s.parts=[]; s.done=None; s.n=0
    def hit(s,k,p=0.,v=1.): s.ev.append((s.t,k,p,v))
    def burst(s,x,y,col,n=8,sp=420):
        for _ in range(n): a=s.r.random()*2*pi; q=sp*(.3+s.r.random()); s.parts.append([x,y,cos(a)*q,sin(a)*q,1.,col])
    def pstep(s,dt):
        for p in s.parts: p[0]+=p[2]*dt; p[1]+=p[3]*dt; p[3]+=900*dt; p[4]-=dt*1.7
        s.parts=[p for p in s.parts if p[4]>0]
def reflect(b,nx,ny):
    d=b[2]*nx+b[3]*ny
    if d>0: b[2]-=2*d*nx; b[3]-=2*d*ny
def P(x,y): return (int(round(x*16)),int(round(y*16)))
def disc(im,x,y,r,col): cv2.circle(im,P(x,y),int(r*16),col,-1,cv2.LINE_AA,4)
def arc(im,r,a0,a1,col,w): cv2.polylines(im,[np.array([[int((CX+cos(a)*r)*16),int((CY+sin(a)*r)*16)] for a in np.linspace(a0,a1,max(3,int((a1-a0)*40)))],np.int32)],False,col,w,cv2.LINE_AA,4)
class Split(World):
    rule=["Every time a ball escapes,","2 more appear"]; G=650; N=72
    def __init__(s,seed): super().__init__(seed); s.seg=[1]*s.N; s.b=[]; s.out=[]; s.add(.35); s.esc=0; s.fl={}
    def add(s,h=None):
        a=s.r.random()*2*pi; v=820+s.r.random()*260; s.b.append([CX+s.r.uniform(-30,30),CY-120,cos(a)*v,sin(a)*v,20,s.r.random()])
    def step(s):
        s.t+=DT; new=0
        for b in s.b:
            b[3]+=s.G*DT; b[0]+=b[2]*DT; b[1]+=b[3]*DT; dx,dy=b[0]-CX,b[1]-CY; q=hypot(dx,dy)
            if q>R-b[4]:
                a=atan2(dy,dx)%(2*pi); hw=b[4]*.55/R; ks={int(((a+z)%(2*pi))/(2*pi)*s.N)%s.N for z in (-hw,0,hw)}; live=[k for k in ks if s.seg[k]]
                if live and q<R+8:
                    if b[2]*dx+b[3]*dy>0:
                        reflect(b,dx/q,dy/q); k=int(a/(2*pi)*s.N)%s.N; k=k if s.seg[k] else live[0]; s.seg[k]=0; s.fl[k]=1.; s.burst(CX+dx/q*R,CY+dy/q*R,hue(k/s.N),5); s.hit('note',1-sum(s.seg)/s.N,1)
                    b[0]=CX+dx/q*(R-b[4]); b[1]=CY+dy/q*(R-b[4])
                elif q>R+b[4]: s.esc+=1; b.append(1); s.hit('pop',1-sum(s.seg)/s.N,.7); new+=2
        s.out+=[b for b in s.b if len(b)>6]; s.b=[b for b in s.b if len(b)==6]
        for _ in range(new):
            if len(s.b)<160: s.add()
        for b in s.out: b[3]+=s.G*DT; b[0]+=b[2]*DT; b[1]+=b[3]*DT
        s.out=[b for b in s.out if b[1]<H+80]
        if sum(s.seg)==0 and not s.done: s.done=s.t; s.hit('end')
    def draw(s,im,tr):
        for b in s.b+s.out: disc(tr,b[0],b[1],b[4]*.8,hue(b[5],.75)); 
        for k in range(s.N):
            a=2*pi*k/s.N
            if s.seg[k]: arc(im,R+7,a+.007,a+2*pi/s.N-.007,hue(k/s.N),14)
        for b in s.b+s.out: disc(im,b[0],b[1],b[4],hue(b[5])); disc(im,b[0]-5,b[1]-6,5,(255,255,255))
    def stat(s): return f"{len(s.b)+s.esc}",'ball so far' if len(s.b)+s.esc==1 else 'balls so far'
    def final(s): return f"1 ball became {len(s.b)+s.esc}"
class Grow(World):
    rule=["Every bounce,","the ball gets bigger"]; G=500
    def __init__(s,seed): super().__init__(seed); s.b=[CX+s.r.uniform(-80,80),CY-200,s.r.choice([-1,1])*s.r.uniform(260,420),0,15]; s.h=0; s.rings=[]
    def step(s):
        s.t+=DT; b=s.b
        if s.done: return
        b[3]+=s.G*DT; b[0]+=b[2]*DT; b[1]+=b[3]*DT; dx,dy=b[0]-CX,b[1]-CY; q=hypot(dx,dy) or 1e-6
        if q>R-b[4] and b[2]*dx+b[3]*dy>0:
            reflect(b,dx/q,dy/q); s.n+=1; b[4]*=1.042; b[4]+=.6; v=hypot(b[2],b[3]); z=max(560,v)/v; b[2]*=z; b[3]*=z; s.h+=.021
            s.rings.append((CX+dx/q*(R-b[4]),CY+dy/q*(R-b[4]),b[4],s.h)); s.burst(CX+dx/q*R,CY+dy/q*R,hue(s.h),6); s.hit('note',min(1,(b[4]/R)**.6),1)
            b[0]=CX+dx/q*max(0,R-b[4]); b[1]=CY+dy/q*max(0,R-b[4])
            if b[4]>R-16: s.done=s.t; b[0],b[1],b[4]=CX,CY,R-2; s.hit('end')
    def draw(s,im,tr):
        cv2.circle(im,P(CX,CY),int((R+7)*16),(255,255,255),12,cv2.LINE_AA,4)
        for i,(x,y,r,h) in enumerate(s.rings[-26:]): k=(i+1)/26 if len(s.rings)>=26 else (i+1)/len(s.rings); cv2.circle(im,P(x,y),int(r*16),hue(h,.18+.6*k*k),3,cv2.LINE_AA,4)
        x,y,_,_,r=s.b; disc(im,x,y,r,hue(s.h)); disc(im,x-r*.3,y-r*.33,r*.2,(255,255,255)); disc(tr,x,y,min(r,60)*.8,hue(s.h,.5))
    def stat(s): return f"{s.n}",'bounces'
    def final(s): return f"It took {s.n} bounces"
class Turf(World):
    rule=["Red vs Blue","Who owns the wall at 0?"]; G=0; N=72; T=26
    COL=[(255,74,92),(64,150,255)]
    def __init__(s,seed):
        super().__init__(seed); s.seg=[-1]*s.N; s.b=[]; s.last=-1
        for i in (0,1): a=s.r.random()*2*pi; s.b.append([CX+(-1)**i*130,CY,cos(a)*760,sin(a)*760,30,i])
    def score(s): return [s.seg.count(0),s.seg.count(1)]
    def step(s):
        s.t+=DT
        if s.done: return
        left=s.T-s.t
        if left<=0: s.done=s.t; s.hit('end'); return
        if left<5 and int(left)!=s.last: s.last=int(left); s.hit('tick')
        sp=760+s.t*22
        for b in s.b:
            v=hypot(b[2],b[3]); b[2]*=sp/v; b[3]*=sp/v; b[0]+=b[2]*DT; b[1]+=b[3]*DT; dx,dy=b[0]-CX,b[1]-CY; q=hypot(dx,dy)
            if q>R-b[4] and b[2]*dx+b[3]*dy>0:
                reflect(b,dx/q,dy/q); a=s.r.uniform(-.22,.22); b[2],b[3]=b[2]*cos(a)-b[3]*sin(a),b[2]*sin(a)+b[3]*cos(a)
                k=int((atan2(dy,dx)%(2*pi))/(2*pi)*s.N)
                for z in range(-2,3): s.seg[(k+z)%s.N]=b[5]
                s.burst(CX+dx/q*R,CY+dy/q*R,s.COL[b[5]],7); s.hit('duo',b[5],1); b[0]=CX+dx/q*(R-b[4]); b[1]=CY+dy/q*(R-b[4])
        a,b=s.b; dx,dy=b[0]-a[0],b[1]-a[1]; q=hypot(dx,dy)
        if q<a[4]+b[4]:
            nx,ny=dx/q,dy/q; p=(a[2]-b[2])*nx+(a[3]-b[3])*ny
            if p>0: a[2]-=p*nx; a[3]-=p*ny; b[2]+=p*nx; b[3]+=p*ny; s.burst((a[0]+b[0])/2,(a[1]+b[1])/2,(255,255,255),14); s.hit('clash')
    def draw(s,im,tr):
        for k in range(s.N): a=2*pi*k/s.N; c=s.seg[k]; arc(im,R+10,a+.01,a+2*pi/s.N-.01,s.COL[c] if c>=0 else (70,72,96),22)
        for b in s.b: disc(tr,b[0],b[1],b[4]*.9,tuple(int(v*.7) for v in s.COL[b[5]])); disc(im,b[0],b[1],b[4],s.COL[b[5]]); disc(im,b[0]-9,b[1]-10,8,(255,255,255))
        x=s.score(); tot=max(1,sum(x)); m=int(140+800*(x[0]/tot if sum(x) else .5)); cv2.rectangle(im,(140,1590),(m,1630),s.COL[0],-1); cv2.rectangle(im,(m,1590),(940,1630),s.COL[1],-1)
    def stat(s): return f"{max(0,math.ceil(s.T-s.t))}",'seconds left'
    def final(s): a,b=s.score(); return "A perfect tie!" if a==b else ("RED wins " if a>b else "BLUE wins ")+f"{max(a,b)} to {min(a,b)}"
class Rings(World):
    rule=["Every ring it breaks","makes it faster"]; G=300; K=14
    def __init__(s,seed): super().__init__(seed); s.b=[CX,CY-20,s.r.uniform(-200,200),-200,17]; s.br=0; s.sm=0.; s.ph=[s.r.random()*2*pi for _ in range(s.K)]; s.sp=460
    def rad(s,k): return 150+(R-150)/7*(k-s.sm)
    def ang(s,k): return s.ph[k]+s.t*(.9+.09*k)*(-1)**k
    def step(s):
        s.t+=DT; s.sm+=(s.br-s.sm)*DT*7; b=s.b; b[3]+=s.G*DT; b[0]+=b[2]*DT; b[1]+=b[3]*DT; v=hypot(b[2],b[3]) or 1; sp=s.sp+s.br*48
        if v<sp or v>sp*1.5: b[2]*=1+(sp/v-1)*.02; b[3]*=1+(sp/v-1)*.02
        if s.br>=s.K: return
        dx,dy=b[0]-CX,b[1]-CY; q=hypot(dx,dy) or 1e-6; rk=s.rad(s.br)
        if q>rk-b[4]-5:
            d=(atan2(dy,dx)-s.ang(s.br))%(2*pi); 
            if d<1.05:
                if q>rk-6:
                    for i in range(46): a=s.ang(s.br)+1.05+i/46*(2*pi-1.05); s.parts.append([CX+cos(a)*rk,CY+sin(a)*rk,cos(a)*260*s.r.random(),sin(a)*260*s.r.random()-80,1.,hue(s.br/s.K)])
                    s.br+=1; s.hit('break',s.br/s.K)
                    if s.br==s.K: s.done=s.t; s.hit('end')
            else:
                if b[2]*dx+b[3]*dy>0: reflect(b,dx/q,dy/q); a=s.r.uniform(-.12,.12); b[2],b[3]=b[2]*cos(a)-b[3]*sin(a),b[2]*sin(a)+b[3]*cos(a); s.n+=1; s.hit('note',s.br/s.K,.8)
                b[0]=CX+dx/q*(rk-b[4]-5); b[1]=CY+dy/q*(rk-b[4]-5)
    def draw(s,im,tr):
        for k in range(s.br,s.K):
            r=s.rad(k)
            if r<R+30: a=s.ang(k)+1.05; arc(im,r,a,a+2*pi-1.05,hue(k/s.K,min(1,max(0,(R+30-r)/60))),11)
        b=s.b; disc(tr,b[0],b[1],b[4],hue(s.br/s.K+.5,.8)); disc(im,b[0],b[1],b[4],(255,255,255))
    def stat(s): return f"{s.br}/{s.K}",'rings broken'
    def final(s): return f"Free after {s.n} bounces"
MODES=dict(split=Split,grow=Grow,turf=Turf,rings=Rings)
_c={}
def text(im,ls,y,size,box=False,cols=None):
    key=(tuple(ls),y,size,box)
    if key not in _c:
        if len(_c)>60: _c.clear()
        s=C.ImageSurface(C.FORMAT_ARGB32,W,H); c=C.Context(s); c.select_font_face('Poppins',0,1); c.set_font_size(size); lh=size*1.55
        for i,l in enumerate(ls):
            e=c.text_extents(l); x=W/2-e[4]/2; yy=y+i*lh
            if box: q=26; c.new_sub_path(); x0,x1,y0,y1=x-30,x+e[4]+30,yy,yy+lh+(6 if i<len(ls)-1 else 0); c.arc(x1-q,y0+q,q,-pi/2,0); c.arc(x1-q,y1-q,q,0,pi/2); c.arc(x0+q,y1-q,q,pi/2,pi); c.arc(x0+q,y0+q,q,pi,1.5*pi); c.close_path(); c.set_source_rgb(1,1,1); c.fill()
        for i,l in enumerate(ls):
            e=c.text_extents(l); c.move_to(W/2-e[4]/2,y+i*lh+lh*.5+size*.35); c.text_path(l)
            if not box: c.set_source_rgb(.02,.02,.05); c.set_line_width(size*.2); c.set_line_join(1); c.stroke_preserve()
            c.set_source_rgb(*((.05,.05,.1) if box else (1,1,1))); c.fill()
        a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4); ys=np.where(a[...,3].any(1))[0]; y0,y1=ys[0],ys[-1]+1; a=a[y0:y1].copy(); _c[key]=(y0,y1,a[...,2::-1].copy(),a[...,3:].astype(np.uint16))
    y0,y1,rgb,al=_c[key]; im[y0:y1]=(rgb+(im[y0:y1].astype(np.uint16)*(255-al)//255)).astype(np.uint8)
FADE=np.array([max(0,int(i*.88)-1) for i in range(256)],np.uint8)
yy=np.linspace(0,1,H)[:,None,None]; BG=np.broadcast_to((np.array([14,12,34])*(1-yy)+np.array([30,14,48])*yy).astype(np.uint8),(H,W,3)).copy()
def frame(w,tr):
    cv2.LUT(tr,FADE,tr); im=BG.copy(); lay=np.zeros_like(im); w.draw(lay,tr)
    for p in w.parts: disc(lay,p[0],p[1],7*p[4]+1,tuple(int(v*min(1,p[4]+.2)) for v in p[5]))
    sm=cv2.resize(cv2.add(lay,tr),(W//4,H//4),interpolation=cv2.INTER_AREA); gl=cv2.resize(cv2.GaussianBlur(sm,(0,0),9),(W,H)); im=cv2.add(im,cv2.addWeighted(gl,.75,gl,0,0)); im=cv2.add(im,tr); m=lay.max(2)>40; im[m]=np.maximum(lay[m],(im[m]*.25).astype(np.uint8))
    text(im,w.rule,215,58,True); a,b=w.stat(); text(im,[a+' '+b],412,72)
    if w.done and w.t>w.done+.35: text(im,[w.final()],930,84); text(im,["What rule should I try next?"],1090,46)
    return im
def sound(ev,T,out):
    n=int(T*SR); b=np.zeros(n+SR*2); sc=[0,2,4,7,9]; last={}
    def add(t,x,v): i=int(t*SR); x=x[:len(b)-i]; b[i:i+len(x)]+=x*v
    def tone(m,d,k): q=np.arange(int(d*SR))/SR; w=2*pi*440*2**((m-69)/12)*q; return (np.sin(w)+.35*np.sin(3.93*w)*np.exp(-q*30)+.2*np.sin(2*w))*np.exp(-q*k)*np.minimum(1,q*900)
    c=0; mel=[0,2,4,2,5,4,2,4,7,5,4,2]
    for t,k,p,v in ev:
        if t-last.get(k,-1)<.022: continue
        last[k]=t
        if k=='note': d=int(p*14)+mel[c%12]//2; c+=1; add(t,tone(52+12*(d//5)+sc[d%5],.6,8),.17*v)
        elif k=='pop': add(t,tone(76+int(p*10),.18,24),.1*v)
        elif k=='duo': add(t,tone((57,64)[int(p)]+sc[c%5],.5,9),.2); c+=1
        elif k=='clash': add(t,tone(40,.4,9)+np.random.default_rng(1).normal(size=int(.4*SR))*np.exp(-np.arange(int(.4*SR))/SR*40)*.5,.2)
        elif k=='tick': add(t,tone(81,.15,25),.2)
        elif k=='break':
            for i,z in enumerate((0,4,7)): add(t+i*.05,tone(57+int(p*14)+z,.7,6),.16)
        elif k=='end':
            for i,z in enumerate((48,55,60,64,67,72,76)): add(t+i*.07,tone(z,2.,2.2),.17)
            q=np.arange(SR)/SR; add(t,np.sin(2*pi*(70*q-22*q*q))*np.exp(-q*4),.5)
    b=b[:n]; sf.write(out,np.tanh(b*1.5)*.85,SR)
def run(mode,seed,limit=60):
    w=MODES[mode](seed); fr=0
    while fr<limit*F and not(w.done and w.t>w.done+2.6):
        for _ in range(SUB): w.step()
        w.pstep(1/F); fr+=1; yield w,fr
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='scan':
        res=[]
        for sd in range(int(a[2]) if len(a)>2 else 40):
            w=None
            for w,fr in run(a[1],sd,45): pass
            if w.done: res.append((round(w.done,1),sd,w.final()))
        for r in sorted(res): print(*r)
    elif a[0]=='test':
        T=0
        for w,fr in run(a[1],int(a[2])): T=fr
        pick=[int(T*q) for q in (.03,.25,.5,.72,.88,.985)]; tr=np.zeros((H,W,3),np.uint8); o=[]
        for w,fr in run(a[1],int(a[2])):
            im=frame(w,tr) if any(0<=p-fr<14 for p in pick) else None
            if fr in pick: o.append(cv2.resize(im,(360,640),interpolation=cv2.INTER_AREA))
        cv2.imwrite(f'/tmp/{a[1]}.png',np.hstack(o)[...,::-1]); print(T/F)
    else:
        mode,seed,out=a[0],int(a[1]),a[2]; tr=np.zeros((H,W,3),np.uint8); tmp=out+'.v.mp4'
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','20','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',tmp],stdin=subprocess.PIPE)
        for w,fr in run(mode,seed): p.stdin.write(frame(w,tr).tobytes())
        p.stdin.close(); assert p.wait()==0; sound(w.ev,fr/F,out+'.wav')
        subprocess.check_call(['ffmpeg','-y','-v','error','-i',tmp,'-i',out+'.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',out]); os.remove(tmp); os.remove(out+'.wav'); print(out,round(fr/F,1),'s',w.final())
