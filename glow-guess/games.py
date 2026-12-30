"""More game types on top of engine.Show. Same glass look."""
from engine import *
import json
ICONS=json.load(open('node_modules/@iconify-json/fluent-emoji/icons.json'))['icons']
INK='#1f3a73'
class Games(Show):
    def math(s,rows,ans,T,l,r,pal,rev=2.2):
        """rows: lists of tokens; an emoji name, or text like + = 12 ?"""
        W,H=s.W,s.H; n=len(rows); pw,ph=(1300,720) if not s.V else (980,850); P=s.panel(pw,ph); cy=H*.47 if not s.V else H*.437; rh=(ph-70)/n; m=max(len(x) for x in rows); cw=min((pw-90)/m,210); e=int(min(rh*.80,cw*1.02)); ty=int(H*.915) if not s.V else int(H*.745); D=T+rev; A=s.pill(ans,104,pal); C=Conf(str(rows),W,H,W/2,ty-60)
        sp=[[s.E(t,e) if t in ICONS else s.big(t,int(e*.80),INK) for t in x] for x in rows]
        def d(fr,t):
            s.tag(fr,l,r,pal); put(fr,P,W/2,cy,.75+.25*back(t/.38),min(1,t/.12)); rv=t-T
            for j,row in enumerate(sp):
                for i,q in enumerate(row): put(fr,q,W/2+(i-(len(row)-1)/2)*cw,cy+(j-(n-1)/2)*rh,back((t-.08-j*.22-i*.03)/.3))
            if rv<0: s.timer(fr,t,T,ty,1100 if not s.V else 760)
            else: C.draw(fr,rv); put(fr,A,W/2,ty,back(rv/.32))
        s.add(D,pal,d,[(0,'whoosh',.7)]+[(.08+j*.22,'pop',.6) for j in range(n)]+s.ticks(T)+[(T,'ding',1)])
    def next(s,seq,opts,ans,T,l,r,pal,rev=2.0):
        """What comes next? opts: 3 emoji names, ans: index of the right one"""
        W,H=s.W,s.H; n=len(seq)+1; pw,ph=(1560,330) if not s.V else (980,560); P=s.panel(pw,ph); cy=H*.33 if not s.V else H*.34; per=n if not s.V else math.ceil(n/2); cw=(pw-80)/per; e=int(min(210,cw*.86)); Q=s.big('?',int(e*.9),INK); ty=int(H*.915) if not s.V else int(H*.745); oy=H*.665 if not s.V else H*.60; ow=360 if not s.V else 310; O=s.panel(ow-30,ow-60); L=[s.pill(x,54,pal) for x in 'ABC']; D=T+rev; C=Conf(str(seq),W,H,W/2,oy)
        def xy(i): return W/2+(i%per-(per-1)/2)*cw,cy+((i//per-.5)*250 if s.V and n>per else 0)
        def d(fr,t):
            s.tag(fr,l,r,pal); put(fr,P,W/2,cy,.75+.25*back(t/.38),min(1,t/.12)); rv=t-T
            for i,x in enumerate(seq): put(fr,s.E(x,e),*xy(i),back((t-.08-i*.08)/.3))
            put(fr,Q if rv<0 else s.E(opts[ans],e),*xy(n-1),back((t-.1-n*.08)/.3)*(1+.07*math.sin(t*6)) if rv<0 else back(rv/.35)*1.12)
            for i,x in enumerate(opts):
                X=W/2+(i-1)*ow; z=back((t-.35-i*.08)/.3); a=1 if rv<0 or i==ans else max(.25,1-rv*4); put(fr,O,X,oy,z,a); put(fr,s.E(x,170),X,oy-10,z*(1.12 if rv>=0 and i==ans else 1),a); put(fr,L[i],X,oy+(ow-60)/2-8,z,a)
            if rv<0: s.timer(fr,t,T,ty,1100 if not s.V else 760)
            else: C.draw(fr,rv); put(fr,s.pill('ANSWER: '+'ABC'[ans],88,pal),W/2,ty,back(rv/.3))
        s.pill('ANSWER: '+'ABC'[ans],88,pal); s.add(D,pal,d,[(0,'whoosh',.7)]+[(.08+i*.08,'pop',.45) for i in range(n)]+s.ticks(T)+[(T,'ding',1)])
    def count(s,target,others,k,cols,rows,T,l,r,pal,rev=2.4):
        """How many of target are in the grid? k is the true number"""
        W,H=s.W,s.H; pw,ph=(1560,700) if not s.V else (980,900); P=s.panel(pw,ph); cy=H*.535 if not s.V else H*.505; c=min((pw-80)/cols,(ph-50)/rows); e=int(c*.80); q=random.Random(target+str(k)+str(cols)); cells=[(i,j) for i in range(cols) for j in range(rows)]; q.shuffle(cells); D=T+rev; ty=int(H*.935) if not s.V else int(H*.765); hy=H*.15 if not s.V else H*.228
        full=np.zeros((H,W,4),'float32'); hit=[]
        for a,(i,j) in enumerate(cells):
            nm=target if a<k else others[a%len(others)]; X=W/2+(i-(cols-1)/2)*c+q.uniform(-.06,.06)*c; Y=cy+(j-(rows-1)/2)*c+q.uniform(-.06,.06)*c; sp=s.E(nm,e); h,w=sp.shape[:2]; x,y=int(X-w/2),int(Y-h/2); f=full[y:y+h,x:x+w]; f[:]=sp+f*(1-sp[:,:,3:]/255)
            if a<k: hit.append((X,Y))
        A=s.big('HOW MANY',84,INK); I=s.E(target,130); F=s.pill(str(k),130,pal); C=Conf(target,W,H,W/2,ty-60); hit.sort()
        def d(fr,t):
            s.tag(fr,l,r,pal); put(fr,P,W/2,cy,.75+.25*back(t/.38),min(1,t/.12)); rv=t-T; g=ease((t-.12)/.3); z=back(t/.35); f=s.fit(A,W*.6); aw=(A.shape[1]-92)*f
            if s.V: put(fr,A,W/2-80,hy,z*f); put(fr,I,W/2-80+aw/2+90,hy,z)
            else: put(fr,A,W/2-80,hy-H*.03,z*f); put(fr,I,W/2-80+aw/2+90,hy-H*.03,z)
            put(fr,full,W/2,H/2,.9+.1*back((t-.08)/.35),g if rv<0 else max(.35,1-rv*4))
            if rv<0: s.timer(fr,t,T,ty,1100 if not s.V else 760)
            else:
                for i,(X,Y) in enumerate(hit):
                    z=back((rv-i*.9/max(1,k))/.2)
                    if z>.05: put(fr,s.E(target,e),X,Y,z*1.08); cv2.circle(fr,(int(X),int(Y)),max(1,int(c*.50*z)),(20,116,250),6,cv2.LINE_AA)
                C.draw(fr,rv); put(fr,F,W/2,ty,back((rv-.1)/.3))
        s.add(D,pal,d,[(0,'whoosh',.7),(.1,'pop',.6)]+s.ticks(T)+[(T+i*.9/max(1,k),'pop',.3) for i in range(k)]+[(T,'ding',1)])
    def pick(s,a,ta,b,tb,T,l,r,pal,rev=.35):
        """Would you rather: two choices, no right answer"""
        W,H=s.W,s.H; pw,ph=(820,620) if not s.V else (940,500); P=s.panel(pw,ph); pos=[(W*.27,H*.50),(W*.73,H*.50)] if not s.V else [(W/2,H*.33),(W/2,H*.63)]; ty=int(H*.915) if not s.V else int(H*.79); tx=[s.pill(x,66,pal) for x in(ta,tb)]; OR=s.big('OR',120,INK); D=T+rev
        def d(fr,t):
            o=1-ease((t-T)/.3); s.tag(fr,l,r,pal)
            for i,(n,(x,y)) in enumerate(zip((a,b),pos)): z=back((t-i*.15)/.38)*o; put(fr,P,x,y,z); put(fr,s.E(n,300),x,y-50,z,rot=4*math.sin(t*3+i*2)); put(fr,tx[i],x,y+ph/2-90,z*s.fit(tx[i],pw*.92))
            put(fr,OR,W/2,(pos[0][1]+pos[1][1])/2,back((t-.3)/.3)*o); 
            if t<T: s.timer(fr,t,T,ty,1100 if not s.V else 760)
        s.add(D,pal,d,[(0,'whoosh',.7),(.15,'pop',.6)]+s.ticks(T))
    def shadow(s,nm,ans,T,l,r,pal,rev=1.9):
        """Guess the emoji from its dark shape"""
        W,H=s.W,s.H; pw,ph=(1100,640) if not s.V else (900,860); P=s.panel(pw,ph); cy=H*.46 if not s.V else H*.43; e=500 if not s.V else 640; I=s.E(nm,e); D=T+rev; C=Conf('shadow'+nm,W,H,W/2,H*.7); A=s.pill(ans,112 if not s.V else 104,pal); fa=s.fit(A,W*.9); ty=int(H*.875) if not s.V else int(H*.705); k=('shadow',nm,e)
        if k not in s.sp: a=I[:,:,3:]; s.sp[k]=np.dstack([a/255*c for c in (31,58,115)]+[a]).astype('float32')
        S=s.sp[k]
        def d(fr,t):
            s.tag(fr,l,r,pal); put(fr,P,W/2,cy,.75+.25*back(t/.38),min(1,t/.12)); rv=t-T; y=cy+8*math.sin(t*3)
            if rv<0: put(fr,S,W/2,y,back((t-.1)/.4),rot=2.5*math.sin(t*2.4)); s.timer(fr,t,T,ty,1100 if not s.V else 760)
            else: put(fr,S,W/2,cy,1,1-ease(rv/.2)); put(fr,I,W/2,cy,1+.12*math.sin(min(rv,.4)/.4*math.pi),ease(rv/.15)); C.draw(fr,rv); put(fr,A,W/2,ty+10,back(rv/.32)*fa)
        s.add(D,pal,d,[(0,'whoosh',.7),(.12,'pop',.6)]+s.ticks(T)+[(T,'ding',1)])

    SHOW=2.1
    def follow(s,prize,cover,cups,swaps,sp,T,l,r,pal,rev=2.0):
        """Shell game: a prize hides under one of the covers, they swap places, where is it? sp: seconds per swap. The shuffle is the same every time."""
        W,H=s.W,s.H; pw,ph=(1560,640) if not s.V else (980,860); P=s.panel(pw,ph); cy=H*.535 if not s.V else H*.505; ty=int(H*.935) if not s.V else int(H*.765); hy=H*.135 if not s.V else H*.228; gap=min((pw-60)/cups,380); e=int(min(gap*.88,280)); by=cy+(60 if not s.V else 90); up=e*.95; ts=s.SHOW; ta=ts+swaps*sp; D=ta+T+rev; start,mv,end=follow_plan(prize,cover,cups,swaps)
        X=lambda i:W/2+(i-(cups-1)/2)*gap
        A=s.big('FOLLOW THE',84,INK); I=s.E(prize,130); B=s.big('WHERE IS IT?',92,INK); L=[s.pill(x,54,pal) for x in 'ABCDE'[:cups]]; F=s.pill('ANSWER: '+'ABCDE'[end],88,pal); Pz=s.E(prize,int(e*.86)); Cv=s.E(cover,e); C=Conf(prize+cover+str(cups),W,H,X(end),by)
        order=[list(range(cups))]                                    # order[k][slot] = which cover stands there after k swaps
        for a,b in mv: o=order[-1][:]; o[a],o[b]=o[b],o[a]; order.append(o)
        def d(fr,t):
            s.tag(fr,l,r,pal); put(fr,P,W/2,cy,.75+.25*back(t/.38),min(1,t/.12)); rv=t-ta-T
            if t<ta: f=s.fit(A,W*.6); w=(A.shape[1]-92)*f; put(fr,A,W/2-80,hy,back(t/.35)*f); put(fr,I,W/2-80+w/2+90,hy,back(t/.35))
            else: put(fr,B,W/2,hy,back((t-ta)/.3))
            if t<ts or t>=ta:                                        # standing still: lifted at the start and at the answer
                for i in range(cups):
                    lift=0
                    if t<ts: lift=1-ease((t-1.35)/.35) if i==start or t>1.35 else 1
                    elif rv>=0 and i==end: lift=ease(rv/.3)
                    show=(t<ts and i==start and lift>.02) or (rv>=0 and i==end)
                    if show: put(fr,Pz,X(i),by+e*.05,back((t-.15)/.35) if t<ts else 1+.05*math.sin(rv*9))
                    a=1 if rv<0 or i==end else max(.35,1-rv*4); put(fr,Cv,X(i),by-up*lift,back((t-.1-i*.06)/.32),a)
                    if t>=ta: put(fr,L[i],X(i),by+e/2+50,back((t-ta-i*.05)/.3),a)
            else:
                k=min(swaps-1,int((t-ts)/sp)); u=min(1,((t-ts)/sp-k)/.92); u=u*u*(3-2*u); a,b=mv[k]; z=math.sin(u*math.pi); amp=min(150,70+abs(a-b)*28)
                put(fr,Cv,X(b)+(X(a)-X(b))*u,by-amp*z,1-.10*z)
                for i in range(cups):
                    if i not in(a,b): put(fr,Cv,X(i),by)
                put(fr,Cv,X(a)+(X(b)-X(a))*u,by+amp*.55*z,1+.10*z)
            if t>=ta:
                if rv<0: s.timer(fr,t-ta,T,ty,1100 if not s.V else 760)
                else: C.draw(fr,rv); put(fr,F,W/2,ty,back(rv/.3))
        s.add(D,pal,d,[(0,'whoosh',.7),(.15,'pop',.6),(1.6,'pop',.8)]+[(ts+k*sp,'whoosh',.45) for k in range(swaps)]+[(ta+a,b,g) for a,b,g in s.ticks(T)]+[(ta+T,'ding',1)])
def follow_plan(prize,cover,cups,swaps):
    """Start slot, list of swaps, end slot. The prize takes part in at least half of the swaps and never ends where it began."""
    q=random.Random(prize+cover+str(cups)+str(swaps))
    while True:
        p=start=q.randrange(cups); mv=[]; hit=0
        while len(mv)<swaps:
            a,b=q.sample(range(cups),2)
            if mv and {a,b}==set(mv[-1]): continue
            mv.append((a,b))
            if p in(a,b): p=b if p==a else a; hit+=1
        if p!=start and hit>=swaps/2: return start,mv,p
