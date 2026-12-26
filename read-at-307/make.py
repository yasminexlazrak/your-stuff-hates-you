"""Read at 3:07 maker. python3 make.py stories/NNN-slug.json test  -> /tmp/r307.png | python3 make.py stories/NNN-slug.json videos/NNN-slug.mp4
Story json: contact, seed, voices {them, me} as [kokoro voice, pitch, speed], lines [[side, text, gap_after, sound or null, spoken text or null], ...]"""
import sys, json, math, random, subprocess, os, numpy as np, cv2, soundfile as sf, cairocffi as C
from math import pi, sin, cos
S=json.load(open(sys.argv[1])); L=S['lines']; LONG=S.get('long',False)  # long: 1920x1080, 190 s or more
W,H,F,SR=(1920,1080,30,24000) if LONG else (1080,1920,30,24000)
# ---------- sound
def tone(f,d,k): q=np.arange(int(d*SR))/SR; return np.sin(2*pi*f*q)*np.exp(-q*k)*np.minimum(1,q*600)
def fx(n):
    rg=np.random.default_rng(3)
    if n=='doorbell': a=np.zeros(int(1.5*SR)); x=tone(660,1.2,3)+.4*tone(1320,1.2,5); y=tone(523,1.1,3)+.4*tone(1046,1.1,5); a[:len(x)]+=x; o=int(.38*SR); a[o:o+len(y)]+=y; return a*.3
    if n=='knock': a=np.zeros(SR); [a.__setitem__(slice(int(i*.2*SR),int(i*.2*SR)+int(.1*SR)),(tone(110,.1,45)+rg.normal(size=int(.1*SR))*np.exp(-np.arange(int(.1*SR))/SR*90)*.3)) for i in range(3)]; return a*.7
    if n=='buzz': q=np.arange(int(.5*SR))/SR; return np.sign(np.sin(2*pi*150*q))*(np.sin(2*pi*11*q)>-.4)*np.minimum(1,(.5-q)*20)*.09
    if n=='hit': q=np.arange(int(1.6*SR))/SR; return (np.sin(2*pi*(58*q-9*q*q))*np.exp(-q*2.4)+rg.normal(size=len(q))*np.exp(-q*16)*.15)*.6
    if n=='creak': q=np.arange(int(.9*SR))/SR; return np.sign(np.sin(2*pi*np.cumsum(38+30*np.sin(q*5))/SR))*np.sin(2*pi*820*q)*np.sin(pi*q/.9)*.07
    return np.zeros(1)
def audio():
    from kokoro_onnx import Kokoro
    M=os.environ.get('YSH_MODELS','/tmp/ysh-models'); k=Kokoro(f'{M}/k.onnx',f'{M}/v.bin'); t=.15; ev=[]; buf=[]
    for side,tx,gap,sn,say in L:
        v,p,sp=S['voices'][side]; a,_=k.create(say or tx,voice=v,speed=sp/p,lang='en-gb' if v[0]=='b' else 'en-us'); a=np.asarray(a).squeeze(); a=np.interp(np.arange(0,len(a)-1,p),np.arange(len(a)),a)
        i=np.where(abs(a)>.012)[0]; a=a[max(0,i[0]-300):i[-1]+900]; a=np.tanh(a/np.sqrt((a**2).mean())*.14)
        if sn and sn[0]=='<': x=fx(sn[1:]); buf.append((t,x)); t+=min(1.2,len(x)/SR)
        ev.append(t); buf.append((t,tone(1250 if side=='me' else 880,.12,38)*.16)); buf.append((t+.06,a)); 
        if sn and sn[0]!='<': buf.append((t+.06,fx(sn)))
        t+=.06+len(a)/SR+gap
    T=t+.5; n=int(T*SR); m=np.zeros(n+3*SR); [m.__setitem__(slice(int(s*SR),int(s*SR)+len(a)),m[int(s*SR):int(s*SR)+len(a)]+a) for s,a in buf]; m=m[:n]
    q=np.arange(n)/SR; dr=sum(np.sin(2*pi*f*q+3*np.sin(2*pi*r*q)) for f,r in ((55,.07),(82.4,.05),(110.6,.03)))*(.012+.022*q/T)
    g=.23; s=0; i=0
    while s<T-.3: x=tone([220,261.6,329.6,311.1,220,246.9,329.6,293.7][i%8]*2,.5,7)*.022; j=int(s*SR); x=x[:n-j]; dr[j:j+len(x)]+=x; s+=g*2; i+=1
    sf.write('/tmp/r307.wav',np.tanh((m+dr)*1.25)*.95,SR); return ev,T
# ---------- endless block run
R=random.Random(S.get('seed',7)); TOP=[(74,120,92),(88,78,132),(126,92,70),(70,104,138)]; SIDE=(74,58,66)
class Track:
    def __init__(s,n=150 if not LONG else 1300):
        s.p=[]; z=0.; x=0.; y=0.
        for i in range(n): w=R.choice([2,2,3]); l=R.choice([2,3,3,4,5]); s.p.append((x,y,z,w,l,TOP[(i//9)%4])); z+=l+R.choice([1.6,2.2,2.6]); x+=R.uniform(-1.9,1.9); y+=R.choice([-.5,0,0,.5,.5])
        q=[];c=[]
        def quad(a,b,cc,d,col,sh): j=R.uniform(.86,1.1); q.append((a,b,cc,d)); c.append([min(255,v*sh*j) for v in col])
        def box(x0,y0,z0,w,h,l,top,side,glow=1.):
            nx,nz,ny=max(1,round(w)),max(1,round(l)),max(1,round(h)); dx,dz,dy=w/nx,l/nz,h/ny
            for i in range(nx):
                for k in range(nz): a,b=x0+i*dx,z0+k*dz; quad((a,y0,b),(a+dx,y0,b),(a+dx,y0,b+dz),(a,y0,b+dz),top,1.*glow)
                for m in range(ny): a,b=x0+i*dx,y0-m*dy; quad((a,b,z0),(a+dx,b,z0),(a+dx,b-dy,z0),(a,b-dy,z0),top if m==0 and h>1.5 else side,.62*glow)
            for k in range(nz):
                for m in range(ny):
                    b,e=y0-m*dy,z0+k*dz
                    for a,sh in ((x0,.45),(x0+w,.8)): quad((a,b,e),(a,b,e+dz),(a,b-dy,e+dz),(a,b-dy,e),side,sh*glow)
        for i,(x,y,z,w,l,col) in enumerate(s.p):
            box(x-w/2,y,z,w,2,l,col,SIDE)
            for sd in (-1,1):
                bx=x+sd*R.uniform(5,12); by=y+R.uniform(-4,1.5); bw=R.choice([2,3,4]); box(bx-bw/2,by,z,bw,3,bw,col,SIDE)
                if R.random()<.55: box(bx-.4,by+3,z+.6,.8,3,.8,(92,66,52),(92,66,52)); box(bx-1.5,by+5,z-.4,3,2.2,3,TOP[(i//9+1)%4],TOP[(i//9+1)%4])
                elif R.random()<.6: box(bx-.2,by+2.4,z+.8,.4,2.4,.4,(60,60,76),(60,60,76)); box(bx-.45,by+3.2,z+.55,.9,.8,.9,(255,206,110),(255,206,110),1.5)
        s.q=np.array(q,np.float32); s.c=np.array(c,np.float32); s.zm=s.q[...,2].mean(1)
    def cam(s,z):
        for i,(x,y,z0,w,l,_) in enumerate(s.p[:-1]):
            nx=s.p[i+1]
            if z<nx[2]:
                e=z0+l-.35
                if z<=e: u=0
                else: u=(z-e)/(nx[2]+.35-e); u=min(1,u)
                f=max(0,min(1,(z-z0)/(nx[2]-z0))); f=f*f*(3-2*f); return x+(nx[0]-x)*f, y+(nx[1]-y)*u+4*1.25*u*(1-u)
        return x,y
TR=Track(); st=[(R.randrange(W),R.randrange(min(H,1200)),R.choice([1,2,2,3])) for _ in range(120)]
g=np.linspace(0,1,H)[:,None,None]; SKY=np.broadcast_to(np.array([11,12,34])*(1-g)+np.array([64,44,92])*g,(H,W,3)).astype(np.uint8).copy()
for x,y,r in st: cv2.circle(SKY,(x,y),r,(200,205,235),-1,cv2.LINE_AA)
FOG=np.array([40,32,68],np.float32)
def world(t):
    z=1+t*6.4; x,y=TR.cam(z); xa,ya=TR.cam(z+7); yaw=math.atan2(xa-x,7)*.8; y+=1.75+abs(sin(t*8.5))*.05; roll=sin(t*1.3)*.02; pit=-.20
    im=SKY.copy(); mx=int(W*.7-yaw*900); my=int(H*.427); cv2.circle(im,(mx,my),74,(236,232,214),-1,cv2.LINE_AA); cv2.circle(im,(mx+24,my-14),60,tuple(int(v) for v in SKY[my-14,0]),-1,cv2.LINE_AA)
    m=(TR.zm>z-.5)&(TR.zm<z+62); q=TR.q[m]-np.array([x,y,z],np.float32); c=TR.c[m]
    cy,sy=cos(yaw),sin(yaw); X=q[...,0]*cy-q[...,2]*sy; Z=q[...,0]*sy+q[...,2]*cy; cp,sp=cos(pit),sin(pit); Y=q[...,1]*cp-Z*sp; Z=q[...,1]*sp+Z*cp
    ok=(Z>.12).all(1); X,Y,Z,c=X[ok],Y[ok],Z[ok],c[ok]; f=1050; U=W/2+f*X/Z; V=H*.52-f*Y/Z; cr,sr=cos(roll),sin(roll); U,V=(U-W/2)*cr-(V-H/2)*sr+W/2,(U-W/2)*sr+(V-H/2)*cr+H/2
    vis=(U.max(1)>0)&(U.min(1)<W)&(V.max(1)>0)&(V.min(1)<H); U,V,Z,c=U[vis],V[vis],Z[vis],c[vis]; d=np.sqrt((X[vis]**2+Y[vis]**2+Z**2)).mean(1); o=np.argsort(-d); fg=np.clip((d-10)/50,0,1)[:,None]; bright=c.max(1,keepdims=True)>240; c=np.where(bright,c*(1-fg*.4),c*(1-fg)+FOG*fg)
    P=np.stack([np.clip(U,-4000,5000),np.clip(V,-4000,6000)],2).astype(np.int32)
    for i in o: cv2.fillConvexPoly(im,P[i],c[i].tolist(),cv2.LINE_AA)
    return im
# ---------- chat card
def wrap(c,s,w):
    o=[];cur=''
    for a in s.split():
        if c.text_extents((cur+' '+a).strip())[4]>w and cur: o.append(cur); cur=a
        else: cur=(cur+' '+a).strip()
    return o+[cur]
def rr(c,x,y,w,h,r): c.new_sub_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path()
def card(i):
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H); c=C.Context(s); fn=lambda b,z:(c.select_font_face('Inter',0,b),c.set_font_size(z)); X,Y,CWD=(W//2-450,70,900) if LONG else (90,215,900)
    show=[j for j in (i-1,i) if j>=0]; blocks=[]; fn(0,47)
    for j in show: ls=wrap(c,L[j][1],560); blocks.append((L[j][0],ls,max(c.text_extents(l)[4] for l in ls)+64,len(ls)*59+36))
    hh=250; tot=hh+sum(b[3]+22 for b in blocks)+34
    c.set_source_rgba(0,0,0,.35); rr(c,X+4,Y+12,CWD,tot,54); c.fill(); c.set_source_rgb(1,1,1); rr(c,X,Y,CWD,tot,54); c.fill(); c.set_source_rgb(.965,.965,.975); rr(c,X,Y,CWD,190,54); c.fill(); c.rectangle(X,Y+100,CWD,90); c.fill(); c.set_source_rgb(.85,.85,.87); c.rectangle(X,Y+189,CWD,2); c.fill()
    c.set_source_rgb(.56,.58,.66); c.arc(W/2,Y+66,48,0,2*pi); c.fill(); fn(1,48); e=c.text_extents(S['contact'][0]); c.move_to(W/2-e[4]/2,Y+83); c.set_source_rgb(1,1,1); c.show_text(S['contact'][0]); fn(0,31); e=c.text_extents(S['contact']); c.move_to(W/2-e[4]/2,Y+160); c.set_source_rgb(.1,.1,.12); c.show_text(S['contact'])
    c.set_source_rgb(.1,.48,1); c.set_line_width(8); c.set_line_cap(1); c.set_line_join(1); c.move_to(X+58,Y+60); c.line_to(X+36,Y+86); c.line_to(X+58,Y+112); c.stroke()
    fn(1,27); tx='Today 3:07 AM'; e=c.text_extents(tx); c.move_to(W/2-e[4]/2,Y+230); c.set_source_rgb(.55,.55,.6); c.show_text(tx); y=Y+hh+4
    for n,(sd,ls,w,h) in enumerate(blocks):
        x=X+30 if sd=='them' else X+CWD-30-w; old=n<len(blocks)-1; col=(.91,.91,.93) if sd=='them' else (.13,.5,1); al=.5 if old else 1
        c.set_source_rgba(*col,al); rr(c,x,y,w,h,36); c.fill(); fn(0,47); c.set_source_rgba(*((.05,.05,.07) if sd=='them' else (1,1,1)),.55 if old else 1)
        for k,l in enumerate(ls): c.move_to(x+32,y+18+k*59+45); c.show_text(l)
        y+=h+22
    a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4); b=int(Y+tot+20); return a[:b,:,2::-1].astype(np.float32).copy(),a[:b,:,3:].astype(np.float32)/255,b
cc={}
def frame(t,ev,T):
    im=world(t); i=max([j for j,e in enumerate(ev) if e<=t] or [0]); u=t-ev[i]
    if i not in cc: cc.clear(); cc[i]=card(i)
    a,al,b=cc[i]; dy=int(16*math.exp(-u*16)) if u>=0 else 0; top=im[dy:b].astype(np.float32); k=b-dy; im[dy:b]=(a[:k]+top*(1-al[:k])).astype(np.uint8)
    if t>T-.35: im=(im*max(0,(T-t)/.35)).astype(np.uint8)
    return im
if __name__=='__main__':
    ev,T=audio(); n=int(T*F); print('length',round(T,1),'messages',len(L))
    if sys.argv[2]=='test':
        cv2.imwrite('/tmp/r307.png',np.vstack([np.hstack([cv2.resize(frame(min(T-.4,(ev[int(q*(len(ev)-1))]+.5)),ev,T),(640,360) if LONG else (360,640),interpolation=cv2.INTER_AREA) for q in r]) for r in ((0,.12,.25,.37,.5),(.6,.7,.8,.9,1))])[...,::-1])
    else:
        out=sys.argv[2]; tmp=out+'.v.mp4'
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','25','-maxrate','3500k','-bufsize','7000k','-preset','faster','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',tmp],stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(frame(i/F,ev,T).tobytes())
        p.stdin.close(); assert p.wait()==0
        subprocess.check_call(['ffmpeg','-y','-v','error','-i',tmp,'-i','/tmp/r307.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out]); os.remove(tmp); print(out,os.path.getsize(out)//1000,'KB')
