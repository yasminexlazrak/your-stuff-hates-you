"""Original game-show music and sound effects, generated from scratch."""
import numpy as np, soundfile as sf
SR=44100; hz=lambda m:440*2**((m-69)/12); rng=np.random.default_rng(5)
def env(n,a=.004,k=8): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t*k)
def lp(x,fc,o=4): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/np.sqrt(1+(f/fc)**o),len(x))
def hp(x,fc,o=4): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR)+1e-9; return np.fft.irfft(X/np.sqrt(1+(fc/f)**o),len(x))
def marimba(m,d=.7): t=np.arange(int(d*SR))/SR; f=hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*4*f*t)*np.exp(-t*22)+.12*np.sin(2*np.pi*9.2*f*t)*np.exp(-t*50))*np.minimum(1,t*500)
def pluck(m,d=.4): t=np.arange(int(d*SR))/SR; f=hz(m); x=sum(((2*((f*(1+e)*t+p)%1)-1)) for e,p in((-.005,.2),(.005,.7)))/2; return lp(x,2600)*np.exp(-t*9)*np.minimum(1,t*400)
def bass(m,d): t=np.arange(int(d*SR))/SR; f=hz(m); return (np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)+.18*np.sin(6*np.pi*f*t))*np.minimum(1,t*300)*np.exp(-t*3.2)*np.minimum(1,(d-t)*60)
def pad(ms,d): t=np.arange(int(d*SR))/SR; x=sum(((hz(m)*(1+e)*t+p)%1)*2-1 for m in ms for e,p in((-.004,.1),(.004,.6))); return lp(x/len(ms),1500)*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.25)
def kick(): t=np.arange(int(.32*SR))/SR; return np.sin(2*np.pi*np.cumsum(48+110*np.exp(-t*32))/SR)*np.exp(-t*10)
def clap(): n=int(.22*SR); x=hp(rng.standard_normal(n),1100); t=np.arange(n)/SR; e=sum(np.exp(-np.maximum(t-d,0)*(130 if d<.02 else 22))*(t>=d) for d in(0,.011,.023)); return x*e*.3
def hat(o=0): n=int((.16 if o else .05)*SR); return hp(rng.standard_normal(n),7000)*np.exp(-np.arange(n)/SR*(18 if o else 80))*.3
def rev(x,s=1.1,mix=.2):
    n=int(s*SR); h=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*5/s); h/=np.sqrt((h**2).sum()); M=1<<int(np.ceil(np.log2(len(x)+n))); return x*(1-mix)+np.fft.irfft(np.fft.rfft(x,M)*np.fft.rfft(h,M),M)[:len(x)]*mix
SONGS=[(124,0,[(0,4,7,11),(9,12,16,19),(5,9,12,16),(7,11,14,17)],[[16,None,19,None,21,19,None,16,None,14,16,None,12,None,None,None],[12,None,16,None,19,None,21,None,19,16,None,14,16,None,None,None],[21,None,19,None,17,None,16,17,None,19,None,16,None,None,12,None],[14,None,16,17,None,19,None,23,None,21,19,None,17,None,14,None]]),
(128,2,[(9,12,16,19),(5,9,12,16),(0,4,7,11),(7,11,14,17)],[[21,None,None,19,None,16,None,None,21,None,24,None,21,19,None,None],[17,None,None,16,None,12,None,None,17,None,21,None,19,17,None,None],[16,None,19,None,None,24,None,23,None,19,None,16,None,None,None,None],[14,None,17,None,19,None,23,None,None,21,None,19,None,17,None,14]]),
(118,5,[(0,4,7,14),(5,9,12,16),(9,12,16,19),(7,11,14,17)],[[24,None,19,None,16,None,19,None,24,None,None,26,None,24,None,None],[21,None,17,None,21,None,24,None,None,21,None,17,None,None,None,None],[19,None,16,None,21,None,19,None,16,None,None,12,None,14,None,16],[19,None,23,None,26,None,None,23,None,19,None,17,None,14,None,None]])]
def song(k,bars=32):
    bpm,key,ch,mel=SONGS[k]; b=60/bpm; s=b/4; N=int(bars*4*b*SR); L=np.zeros(N+SR); R=np.zeros(N+SR); D=np.zeros(N+SR); B=np.zeros(N+SR); P=np.zeros(N+SR); cache={}
    def add(o,t,x,g):
        i=int(t*SR); x=x[:len(o)-i]; o[i:i+len(x)]+=x*g
    def c(f,*a):
        if (f,a) not in cache: cache[(f,a)]=f(*a)
        return cache[(f,a)]
    for bar in range(bars):
        t0=bar*4*b; C=ch[bar%4]; sec=bar//8
        add(P,t0,c(pad,tuple(60+key+n-(12 if n>12 else 0) for n in C),4*b),.13)
        for q in range(4):
            add(D,t0+q*b,c(kick),.62)
            if q%2: add(D,t0+q*b,c(clap),.55)
            add(D,t0+q*b+b/2,c(hat,1),.34)
        for i in range(16):
            sw=s*.10 if i%2 else 0; t=t0+i*s+sw
            add(D,t,c(hat,0),.20 if i%2 else .30)
            if i in(0,3,6,10,12,14): add(B,t,c(bass,36+key+C[0]+(12 if i in(6,14) else 0),s*1.7),.40)
            n=C[[0,2,1,3,2,1,3,2][i%8]]
            if sec%2==1 or i%4!=0: add(L if i%2 else R,t,c(pluck,72+key+n),.085)
            m=mel[bar%4][i]
            if m is not None and sec%4!=3 or (m is not None and i%4==0): g=.30; add(L,t,c(marimba,60+key+m+(12 if sec==2 else 0)),g); add(R,t+.012,c(marimba,60+key+m+(12 if sec==2 else 0)),g)
    q=int(b*SR); sc=np.tile(1-.42*np.exp(-np.arange(q)/SR*9),N//q+3)[:N+SR]
    L=rev(L,1.0,.2); R=rev(R,1.0,.2); out=np.stack([(L+P+B)*sc+D,(R+P+B)*sc+D],1)
    out[:SR]+=out[N:N+SR]; out=out[:N]; out=np.tanh(out*1.15)/1.1; return (out/np.abs(out).max()*.8).astype('float32')
def fx():
    f={}; T=lambda d:np.arange(int(d*SR))/SR
    def mix(L,d):
        o=np.zeros(int(d*SR))
        for t,x in L: i=int(t*SR); x=x[:len(o)-i]; o[i:i+len(x)]+=x
        return o
    f['tick']=.20*marimba(84,.12); f['tock']=.20*marimba(79,.12); f['hurry']=.34*marimba(91,.2)
    f['ding']=rev(mix([(i*.055,.42*marimba(m,.9)) for i,m in enumerate((72,76,79,84))]+[(.22,.30*marimba(88,1.1))],1.5),1.2,.28)
    t=T(.38); n=lp(hp(rng.standard_normal(len(t)),400),5000); f['whoosh']=.5*n*np.exp(-((t-.15)/.075)**2)
    t=T(.12); f['pop']=.42*np.sin(2*np.pi*np.cumsum(380+3600*t)/SR)*np.exp(-t*32)
    f['intro']=rev(mix([(i*.09,.40*marimba(m,1)) for i,m in enumerate((67,72,76,79,84,88))]+[(.54,.35*marimba(m,1.4)) for m in(72,76,79,84,91)]+[(.54,.7*kick()),(.54,1.1*clap())],2.2),1.6,.3)
    f['win']=rev(mix([(t0,.36*marimba(m,1.2)) for t0,m in((0,72),(.12,76),(.24,79),(.36,84),(.6,79),(.72,84),(.72,88),(.72,91),(.72,76))]+[(.72,1.2*clap())],2.8),1.6,.3)
    return {k:np.asarray(v,'float32') for k,v in f.items()}
if __name__=='__main__':
    for k in range(3): x=song(k); sf.write(f'song{k}.wav',x,SR); print(k,round(len(x)/SR,1),'s rms',round(float(np.sqrt((x**2).mean())),3))
PROG=[(0,9,5,7),(9,5,0,7),(5,0,7,9),(0,5,9,7),(0,7,9,5),(5,7,0,9),(9,0,5,7)]; QUAL={0:(0,4,7,11),9:(9,12,16,19),5:(5,9,12,16),7:(7,11,14,17)}
RH=["x.x.x.xx.x..x...","x..x..x.x..x.x..","x.xx.x..x.x.x...","x...x.x.x.x..x..","x.x..xx.x..x..x."]
def make_song(seed,out):
    """A new original loop for this seed: own tempo, key, chords and tune."""
    import random
    r=random.Random('song'+str(seed)); pr=r.choice(PROG); ch=[QUAL[p] for p in pr]; penta=[12,14,16,19,21,24,26]; ra,rb=r.sample(RH,2); mel=[]; pos=r.randrange(2,5)
    for b in range(4):
        tones=[i for i,n in enumerate(penta) if n%12 in [c%12 for c in ch[b]]]; line=[]
        for i,c in enumerate(ra if b%2==0 else rb):
            if c=='.': line.append(None); continue
            pos=min(6,max(0,pos+r.choice((-2,-1,-1,1,1,2))))
            if i%4==0: pos=min(tones,key=lambda q:abs(q-pos))
            line.append(penta[pos])
        mel.append(line)
    mel[2]=mel[0][:8]+mel[2][8:]
    SONGS.append((r.randrange(116,131),r.randrange(-3,6),ch,mel)); x=song(len(SONGS)-1); sf.write(out,x,SR)
