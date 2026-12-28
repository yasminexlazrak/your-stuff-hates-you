import cv2,numpy as np,math,subprocess,os,random,sys
from sprites import Maker
import audio
FPS=30
PAL={'candy':((214,226,250),(188,202,244),'#5cb2ff','#1270f8','#1f3a73'),'ocean':((206,230,250),(176,212,244),'#5cb2ff','#1270f8','#1f3a73'),'sunset':((236,226,240),(206,208,240),'#5cb2ff','#1270f8','#1f3a73'),'lime':((208,234,240),(178,212,238),'#5cb2ff','#1270f8','#1f3a73'),'grape':((222,220,248),(192,196,242),'#5cb2ff','#1270f8','#1f3a73'),'berry':((234,220,240),(200,200,242),'#5cb2ff','#1270f8','#1f3a73'),'gold':((230,232,248),(196,210,244),'#5cb2ff','#1270f8','#1f3a73')}
def load(f,s=1.0):
    a=cv2.imread(f,-1)
    if s!=1: a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    a=a.astype('float32'); al=a[:,:,3:]/255; return np.dstack([a[:,:,2::-1]*al,a[:,:,3]]).astype('float32')
_sc={}
def put(fr,sp,cx,cy,s=1.0,al=1.0,rot=0):
    if s<=.02 or al<=.01: return
    if rot:
        h,w=sp.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),rot,s); d=int(max(h,w)*s*1.25)+2; M[0,2]+=d/2-w/2; M[1,2]+=d/2-h/2; sp=cv2.warpAffine(sp,M,(d,d),flags=cv2.INTER_LINEAR)
    elif abs(s-1)>.004:
        k=(id(sp),round(s,3))
        if k not in _sc:
            if len(_sc)>160: _sc.clear()
            _sc[k]=cv2.resize(sp,None,fx=round(s,3),fy=round(s,3),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR)
        sp=_sc[k]
    h,w=sp.shape[:2]; x=int(round(cx-w/2)); y=int(round(cy-h/2)); X0=max(0,x); Y0=max(0,y); X1=min(fr.shape[1],x+w); Y1=min(fr.shape[0],y+h)
    if X1<=X0 or Y1<=Y0: return
    p=sp[Y0-y:Y1-y,X0-x:X1-x]; r=fr[Y0:Y1,X0:X1]; a=1-p[:,:,3:]*(al/255); r[:]=np.minimum(255,r*a+p[:,:,:3]*al+.5).astype('uint8')
def back(t): t=min(1,max(0,t)); return 1+2.4*(t-1)**3+1.4*(t-1)**2
def ease(t): t=min(1,max(0,t)); return 1-(1-t)**3
def background(pal,W,H,secs=8):
    a,b=[np.array(c,'float32') for c in PAL[pal][:2]]; w,h=W//2,H//2; Y,X=np.mgrid[0:h,0:w].astype('float32'); rnd=random.Random(pal); n=secs*FPS; out=[]
    S=[(rnd.random()*w,rnd.random()*h,rnd.uniform(.05,.17)*max(w,h),rnd.choice((1,1,2)),rnd.random()*6.28,rnd.uniform(.25,.6)) for _ in range(8)]
    def ball(r):
        r=int(r); yy,xx=np.mgrid[-r:r+1,-r:r+1].astype('float32')/r; d=np.sqrt(xx*xx+yy*yy); m=np.clip((1-d)*r/1.5,0,1); hl=np.exp(-(((xx+.38)/.24)**2+((yy+.50)/.13)**2)); rim=np.clip(d,0,1)**9; low=np.exp(-(((xx-.30)/.35)**2+((yy-.62)/.14)**2)); return m,(.06+.95*hl+.62*rim+.38*low)*m
    B=[ball(s[2]) for s in S]; st=[(rnd.random()*w,rnd.random()*h,rnd.uniform(3,8),rnd.random()*6.28,rnd.choice((1,2,3))) for _ in range(0)]
    for f in range(n):
        p=2*math.pi*f/n; g=(X/w*.5+Y/h*.75)+.10*np.sin(X/w*4+p)+.08*np.cos(Y/h*5-p); g=np.clip(g/1.25,0,1)[:,:,None]; im=a*(1-g)+b*g
        ang=X*.012+Y*.006; im+=(26*np.exp(-(((X/w-.25-.07*np.sin(p))/.30)**2+((Y/h-.2)/.35)**2)))[:,:,None]+np.array((-30,-6,8),'float32')*np.exp(-(((X/w-.82)/.34)**2+((Y/h-.75-.06*np.cos(p))/.36)**2))[:,:,None]+np.array((18,-14,4),'float32')*np.exp(-(((X/w-.12)/.30)**2+((Y/h-.88)/.3)**2))[:,:,None]
        for (x,y,r,k,ph,op),(m,hl) in zip(S,B):
            cx=int(x+22*math.sin(p*k+ph)); cy=int(y+34*math.cos(p*k+ph)); r=int(r); x0=max(0,cx-r); y0=max(0,cy-r); x1=min(w,cx+r+1); y1=min(h,cy+r+1)
            if x1>x0 and y1>y0: q=hl[y0-cy+r:y1-cy+r,x0-cx+r:x1-cx+r,None]*op; im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-q)+255*q
        im=np.clip(im,0,255).astype('uint8')
        for x,y,r,ph,k in st:
            z=max(0,math.sin(p*k+ph)); q=r*z
            if q>1:
                for dx,dy in((1,0),(0,1)): cv2.line(im,(int(x-dx*q),int(y-dy*q)),(int(x+dx*q),int(y+dy*q)),(255,255,255),1,cv2.LINE_AA)
                cv2.circle(im,(int(x),int(y)),max(1,int(q*.28)),(255,255,255),-1,cv2.LINE_AA)
        out.append(im)
    return out
CC=[(60,145,255),(150,200,255),(255,255,255),(255,200,110)]
class Conf:
    def __init__(s,seed,W,H,cx,cy,n=38):
        r=random.Random(seed); s.p=[(cx+r.uniform(-W*.25,W*.25),cy,r.uniform(-1,1)*W*.42,-r.uniform(.35,1.15)*H*.95,r.choice(CC),r.uniform(9,19),r.random()*6,r.uniform(4,11)) for _ in range(n)]; s.H=H
    def draw(s,fr,t):
        for x,y,vx,vy,c,z,ph,sp in s.p:
            px=x+vx*t; py=y+vy*t+.9*s.H*t*t
            if py>s.H+20: continue
            a=ph+sp*t; w=z*abs(math.cos(a*1.3))+2; box=cv2.boxPoints(((px,py),(w,z*.62),math.degrees(a))).astype(int); cv2.fillConvexPoly(fr,box,c,cv2.LINE_AA)
class Show:
    """Queue scenes, then render. Works for landscape and vertical."""
    def __init__(s,W,H,m): s.W,s.H,s.m=W,H,m; s.V=H>W; s.sc=[]; s.sfx=[]; s.vo=[]; s.t=0; s.sp={}
    def E(s,n,px):
        k=('e',n,px)
        if k not in s.sp: s.sp[k]=load(s.m.emoji(n),px/420)
        return s.sp[k]
    def big(s,t,px,c): return s._t(('b',t,px,c),lambda:s.m.big(t,px,c))
    def pill(s,t,px,pal): return s._t(('p',t,px,pal),lambda:s.m.pill(t,px,PAL[pal][2],PAL[pal][3]))
    def panel(s,w,h): return s._t(('n',w,h),lambda:s.m.panel(w,h))
    def _t(s,k,f):
        if k not in s.sp: s.sp[k]=load(f())
        return s.sp[k]
    def fit(s,sp,w): return min(1,w/(sp.shape[1]-92))
    def add(s,dur,pal,draw,sfx=()): 
        n=round(dur*FPS); s.sc.append((n,pal,draw)); s.sfx+=[(s.t+a,b,g) for a,b,g in sfx]; s.t+=n/FPS
    def timer(s,fr,t,T,y,w):
        k=max(0,1-t/T); x0=int(s.W/2-w/2); h=30 if not s.V else 34; c=(38,132,255) if k>.28 else (255,92,110)
        def bar(x,y0,ww,hh,col): 
            r=hh//2; ww=max(hh,ww); cv2.circle(fr,(x+r,y0+r),r,col,-1,cv2.LINE_AA); cv2.circle(fr,(x+ww-r,y0+r),r,col,-1,cv2.LINE_AA); cv2.rectangle(fr,(x+r,y0),(x+ww-r,y0+hh),col,-1)
        bar(x0-7,y-7,w+14,h+14,(255,255,255)); bar(x0,y,w,h,(214,225,246)); ww=int(w*k)
        if ww>h: bar(x0,y,ww,h,c); bar(x0+8,y+5,max(h//3,ww-16),h//3,tuple(int(v+(255-v)*.55) for v in c))
        left=T-t; n=math.ceil(left)
        if n<=3 and left>0: fz=left-math.floor(left) if left%1 else 1; put(fr,s.big(str(n),150 if s.V else 130,'#2b2d5b'),x0+w+(78 if not s.V else 66),y+h/2,.62+.30*max(0,(fz-.6)/.4))
    def tag(s,fr,l,r,pal,t0=1):
        y=62 if not s.V else 215; e=back(t0)
        if s.V: put(fr,s.pill(l,54,pal),s.W/2,y,e); 
        else: a=s.pill(l,46,pal); b=s.pill(r,46,pal); put(fr,a,a.shape[1]/2+4,y,e); put(fr,b,s.W-b.shape[1]/2-4,y,e)
        if s.V: put(fr,s.pill(r,44,pal),s.W/2,y+112,e)
    def ticks(s,T): return [(i,'hurry' if T-i<=3 else ('tick' if i%2==0 else 'tock'),.8) for i in range(math.ceil(T))]
    def intro(s,no,title,sub,pal,icons,dur=3.1):
        W,H=s.W,s.H; A=s.pill(no,64 if not s.V else 72,pal); B=s.big(title,170 if not s.V else 128,PAL[pal][4]); C=s.big(sub,66 if not s.V else 60,PAL[pal][4])
        def d(fr,t):
            out=1-ease((t-dur+.25)/.25)
            for i,n in enumerate(icons): x=W*(i+.5)/len(icons); put(fr,s.E(n,210),x,H*(.86 if not s.V else .78)+16*math.sin(t*5+i),back((t-.3-i*.07)/.4)*out,rot=8*math.sin(t*4+i))
            put(fr,A,W/2,H*.2 if not s.V else H*.27,back(t/.35)*out); put(fr,B,W/2,H*.41,back((t-.12)/.4)*s.fit(B,W*.92)*out); put(fr,C,W/2,H*.60 if not s.V else H*.53,back((t-.35)/.4)*s.fit(C,W*.9)*out)
        s.add(dur,pal,d,[(0,'intro',1)])
    def rebus(s,ans,ems,T,l,r,pal,rev=1.9):
        W,H=s.W,s.H; n=len(ems); pw,ph=(1500,560) if not s.V else (960,(620 if n<3 else 560)); P=s.panel(pw,ph); cy=H*.44 if not s.V else H*.42; e=(360 if n<3 else 330) if not s.V else (330 if n<3 else 262)
        E=[s.E(x,e) for x in ems]; gap=(560 if n<3 else 455) if not s.V else (440 if n<3 else 306); plus=s.big('+',150 if not s.V else 110,PAL[pal][4]); A=s.pill(ans,112 if not s.V else 100,pal); fa=s.fit(A,W*.9); D=T+rev; C=Conf(ans,W,H,W/2,H*.80 if not s.V else H*.66)
        def d(fr,t):
            i=back(t/.38); o=ease((t-D+.2)/.2); dx=-W*1.05*o; s.tag(fr,l,r,pal); put(fr,P,W/2+dx,cy,.7+.3*i,min(1,t/.12)); rv=t-T
            for k,sp in enumerate(E):
                x=W/2+(k-(n-1)/2)*gap+dx; j=0 if rv<0 else -46*abs(math.sin(min(rv,.9)*7))*(1-min(rv,.9)/.9); put(fr,sp,x,cy+9*math.sin(t*3.4+k*1.3)+j,back((t-.1-k*.1)/.35),rot=3.5*math.sin(t*2.6+k*2))
                if k<n-1: put(fr,plus,x+gap/2,cy,back((t-.2-k*.1)/.3)*.9)
            ty=int(H*.84) if not s.V else int(H*.665)
            if rv<0: s.timer(fr,t,T,ty,1100 if not s.V else 760)
            else: C.draw(fr,rv); put(fr,A,W/2+dx,ty+12,back(rv/.32)*fa)
        s.add(D,pal,d,[(0,'whoosh',.7),(.12,'pop',.6),(.24,'pop',.6)]+s.ticks(T)+[(T,'ding',1)])
    def odd(s,a,b,cols,rows,T,l,r,pal,rev=2.0):
        W,H=s.W,s.H; pw,ph=(1560,800) if not s.V else (980,1130); P=s.panel(pw,ph); cy=H*.505 if not s.V else H*.485; c=min((pw-90)/cols,(ph-60)/rows); e=int(c*.86); A,B=s.E(a,e),s.E(b,e); q=random.Random(a+b+str(cols)); ox,oy=q.randrange(1,cols-1),q.randrange(rows); base=s.panel(pw,ph); lay=None; D=T+rev; ty=int(H*.935) if not s.V else int(H*.80)
        full=np.zeros((H,W,4),'float32')
        def paste(sp,cx,cyy):
            h,w=sp.shape[:2]; x=int(cx-w/2); y=int(cyy-h/2); f=full[y:y+h,x:x+w]; f[:]=sp+f*(1-sp[:,:,3:]/255)
        for i in range(cols):
            for j in range(rows): paste(B if (i,j)==(ox,oy) else A,W/2+(i-(cols-1)/2)*c,cy+(j-(rows-1)/2)*c)
        X,Y=W/2+(ox-(cols-1)/2)*c,cy+(oy-(rows-1)/2)*c; C=Conf(a,W,H,X,Y,34); F=s.pill('FOUND IT!',84 if not s.V else 92,pal)
        def d(fr,t):
            i=back(t/.38); s.tag(fr,l,r,pal); put(fr,P,W/2,cy,.75+.25*i,min(1,t/.12)); rv=t-T; g=ease((t-.12)/.3)
            put(fr,full,W/2,H/2,.9+.1*back((t-.08)/.35),g if rv<0 else max(.22,1-rv*5))
            if rv<0: s.timer(fr,t,T,ty,1100 if not s.V else 760)
            else:
                k=1.25+.45*abs(math.sin(min(rv,1.2)*5)); rad=int(c*.62*k); cv2.circle(fr,(int(X),int(Y)),rad+9,(255,255,255),12,cv2.LINE_AA); cv2.circle(fr,(int(X),int(Y)),rad,(20,116,250),11,cv2.LINE_AA); put(fr,s.E(b,int(e*1.0)),X,Y,k*.92); C.draw(fr,rv); put(fr,F,W/2,ty,back(rv/.3))
        s.add(D,pal,d,[(0,'whoosh',.7),(.1,'pop',.6)]+s.ticks(T)+[(T,'ding',1)])
    def memory(s,ems,miss,l,r,pal,look=4.0,T=5.0,rev=2.0):
        W,H=s.W,s.H; n=len(ems); q=random.Random(str(ems)); rest=[x for i,x in enumerate(ems) if i!=miss]; q.shuffle(rest); pw,ph=(1560,640) if not s.V else (960,900); P=s.panel(pw,ph); cy=H*.49 if not s.V else H*.46; perrow=(4 if n>5 else 5) if not s.V else (2 if n<=4 else 3)
        def pos(m):
            rows=math.ceil(m/perrow); R=[]
            for k in range(m): a=k//perrow; cnt=min(perrow,m-a*perrow); R.append((W/2+(k%perrow-(cnt-1)/2)*((330 if cnt<5 else 285) if not s.V else (400 if perrow==2 else 296)),cy+(a-(rows-1)/2)*(290 if not s.V else 285)))
            return R
        e=250 if not s.V else 240; p1,p2=pos(n),pos(n-1); D=look+T+rev; ty=int(H*.87) if not s.V else int(H*.745); A=s.big('REMEMBER THESE!',84 if not s.V else 92,PAL[pal][4]); B=s.big("WHAT'S MISSING?",84 if not s.V else 92,PAL[pal][4]); hy=H*.135 if not s.V else H*.2; mi=s.E(ems[miss],420); C=Conf(str(ems),W,H,W/2,H*.7); name=s.pill(ems[miss].replace('-',' ').replace(' face','').upper(),92,pal)
        def d(fr,t):
            s.tag(fr,l,r,pal) if not s.V else None; put(fr,P,W/2,cy,.75+.25*back(t/.38),min(1,t/.12)); u=t-look; rv=u-T
            put(fr,A if u<0 else B,W/2,hy if not s.V else H*.17,back((t if u<0 else u)/.35)*s.fit(A,W*.9))
            for (x,y),nm,k in ([(p,m,i) for i,(p,m) in enumerate(zip(p1,ems))] if u<.18 else [(p,m,i) for i,(p,m) in enumerate(zip(p2,rest))]):
                z=back((t-.08-k*.05)/.32) if u<0 else (1-ease(u/.18) if u<.18 else back((u-.2-k*.03)/.3)); put(fr,s.E(nm,e),x,y+7*math.sin(t*3+k),z,1 if rv<0 else max(.25,1-rv*4))
            if u<0: s.timer(fr,t,look,ty,1100 if not s.V else 760)
            elif rv<0: s.timer(fr,u,T,ty,1100 if not s.V else 760)
            else: put(fr,mi,W/2,cy-10,back(rv/.35)*(1+.04*math.sin(rv*9))); C.draw(fr,rv); put(fr,name,W/2,ty+10,back((rv-.08)/.32)*s.fit(name,W*.88))
        s.add(D,pal,d,[(0,'whoosh',.7)]+[(.08+i*.05,'pop',.35) for i in range(n)]+[(look,'whoosh',.9)]+[(look+a,b,g) for a,b,g in s.ticks(T)]+[(look+T,'ding',1)])
    def render(s,out,songs,vol=.42,preview=None,sound=False):
        """songs: list of (start_time, song index)"""
        W,H=s.W,s.H; N=sum(n for n,_,_ in s.sc)
        if preview:
            for i,tt in enumerate(preview):
                a=0
                for n,pal,dr in s.sc:
                    if tt<(a+n)/FPS: fr=cv2.resize(background(pal,W,H,1)[0],(W,H)); dr(fr,tt-a/FPS); cv2.imwrite(f'pv_{os.path.basename(out)}_{i}.jpg',fr[:,:,::-1]); break
                    a+=n
            return
        if sound: s.mixdown(out,songs,vol,N); return
        dm=np.zeros((H,W,3),'uint8')
        for n,_,dr in s.sc:                       # draw a few moments of every scene once, so all art is loaded before forking
            for k in list(range(0,n,14))+[n-1]: dr(dm,k/FPS)
        _sc.clear(); groups=[]
        for i,(n,pal,dr) in enumerate(s.sc):
            if not groups or groups[-1][0]!=pal or sum(s.sc[j][0] for j in groups[-1][1])>1500: groups.append((pal,[]))
            groups[-1][1].append(i)
        starts=np.cumsum([0]+[n for n,_,_ in s.sc]); cv2.setNumThreads(1); todo=list(range(len(groups))); run={}
        def work(gi):
            pal,ids=groups[gi]; f=f'part_{os.path.basename(out)}_{gi:02d}.mp4'; bg=background(pal,W,H)
            enc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','23','-preset','veryfast','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-threads','1',f],stdin=subprocess.PIPE); g=int(starts[ids[0]])
            for i in ids:
                n,_,dr=s.sc[i]
                for k in range(n): fr=cv2.resize(bg[g%len(bg)],(W,H),interpolation=cv2.INTER_LINEAR); dr(fr,k/FPS); enc.stdin.write(fr.tobytes()); g+=1
            enc.stdin.close(); assert enc.wait()==0
        while todo or run:
            while todo and len(run)<2:
                gi=todo.pop(0); pid=os.fork()
                if pid==0:
                    try: work(gi); os._exit(0)
                    except BaseException:
                        import traceback; traceback.print_exc(); os._exit(1)
                run[pid]=gi
            pid,st=os.wait(); gi=run.pop(pid); assert st==0,gi; print('part',gi,'done',flush=True)
        open('l.txt','w').write(''.join(f"file 'part_{os.path.basename(out)}_{g:02d}.mp4'\n" for g in range(len(groups))))
        s.mixdown(out,songs,vol,N)
        subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','l.txt','-i',out+'.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5,aresample=192000,alimiter=limit=0.80:level=disabled,aresample=48000','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out+'.tmp.mp4'],check=True); os.replace(out+'.tmp.mp4',out)
        print('saved',out,round(N/FPS,1),'s')
    def mixdown(s,out,songs,vol,N):
        import soundfile as sf
        SR=audio.SR; mix=np.zeros((int(N/FPS*SR)+SR*3,2),'float32'); ends=[a for a,_ in songs[1:]]+[N/FPS]
        for (a,k),b in zip(songs,ends):
            x=sf.read(f'song{k}.wav',dtype='float32')[0]; n=int((b-a)*SR); y=np.resize(x,(n,2)).copy(); q=int(.35*SR); y[:q]*=np.linspace(0,1,q)[:,None]; y[-q:]*=np.linspace(1,0,q)[:,None]; i=int(a*SR); mix[i:i+n]+=y*vol
        F=audio.fx()
        for t,k,g in s.sfx: i=int(t*SR); x=F[k]*g; mix[i:i+len(x)]+=x[:len(mix)-i,None]
        VO=np.zeros(len(mix),'float32')           # the host's voice; music and effects dip under it
        for t,y in s.vo: i=int(t*SR); y=y[:len(VO)-i]; VO[i:i+len(y)]+=y
        if s.vo:
            w=int(.12*SR); on=np.convolve(np.abs(VO[::100])>.01,np.ones(w//50),'same')>0; g=np.convolve(np.where(on,.25,1.0),np.ones(w//100)/(w//100),'same'); g[:w//100]=np.where(on[:w//100],.25,1); mix*=np.interp(np.arange(len(mix)),np.arange(len(g))*100,g).astype('float32')[:,None]; mix+=VO[:,None]*2.3
        mix=np.tanh(mix*1.1)[:int(N/FPS*SR)]; sf.write(out+'.wav',mix,SR)
