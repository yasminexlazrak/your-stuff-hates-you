"""Original background music, generated from scratch (no samples, no copied melodies)."""
import numpy as np, soundfile as sf
SR=24000; L=62; N=L*SR; rng=np.random.default_rng(307); hz=lambda m:440*2**((m-69)/12)
def add(o,t,x,g=1):
    i=int(t*SR); x=x[:max(0,N-i)]; o[i:i+len(x)]+=g*x
def rev(x,sec=2.2,mix=.35):
    n=int(sec*SR); h=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*(5.5/sec)); h=np.convolve(h,np.ones(6)/6,'same'); h/=np.sqrt((h**2).sum())
    M=1<<int(np.ceil(np.log2(len(x)+n))); y=np.fft.irfft(np.fft.rfft(x,M)*np.fft.rfft(h,M),M)[:len(x)]; return x*(1-mix)+y*mix
def lp(x,fc):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/np.sqrt(1+(f/fc)**6),len(x))
def bell(m,d=2.2):
    t=np.arange(int(d*SR))/SR; f=hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*2.6)+.35*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*6)+.12*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*11))*np.minimum(1,t*600)
def pluck(m,d=.35,k=11):
    t=np.arange(int(d*SR))/SR; f=hz(m); return sum(np.sin(2*np.pi*f*h*t)/h**1.3*np.exp(-t*(k+h*3)) for h in range(1,7))*np.minimum(1,t*500)
def saw(m,d,det=.006):
    t=np.arange(int(d*SR))/SR; return sum(2*((hz(m)*(1+e)*t+p)%1)-1 for e,p in((-det,.1),(0,.5),(det,.8)))/3
def tick(d=.05,f=2600):
    t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*f*t)*np.exp(-t*90)
def kick():
    t=np.arange(int(.3*SR))/SR; return np.sin(2*np.pi*np.cumsum(45+55*np.exp(-t*35))/SR)*np.exp(-t*13)
T=np.arange(N)/SR
def creepy():
    d=lp(saw(33,L)+.7*saw(40,L)+.5*saw(45,L,.011),260)*(.6+.25*np.sin(2*np.pi*T/9)); m=np.zeros(N); b=60/76
    seq=[81,None,76,None,77,None,72,None,79,76,None,None,74,None,71,None, 81,None,84,None,83,None,76,None,77,None,74,None,68,None,None,None]
    for i in range(int(L/b)):
        s=seq[i%32]
        if s: add(m,i*b+rng.uniform(0,.02),bell(s),.5)
    a=lp(rng.standard_normal(N),500)*(.05+.18*np.clip((T-18)/28,0,1)); return rev(m,3,.5)+.55*d+a
def sneaky():
    o=np.zeros(N); b=60/112/2; bass=[40,None,47,None,43,None,46,45, 40,None,47,None,48,47,None,None]; top=[None,None,None,64,None,None,67,None,None,66,None,None,63,None,64,None]
    for i in range(int(L/b)):
        s=bass[i%16]; bar=i//16; sh=(0,0,5,0)[bar%4]
        if s: add(o,i*b,pluck(s+sh,.45,7),.75)
        u=top[i%16]
        if u and bar>=2: add(o,i*b,pluck(u+sh+12,.22,16),.32)
        if i%4==2: add(o,i*b,tick(.05,1900),.22)
        if i%2==1 and bar>=1: add(o,i*b,tick(.03,5200),.06)
        if i%8==0 and bar>=2: add(o,i*b,kick(),.5)
    return rev(o,1.0,.2)
def tense():
    o=np.zeros(N); p=np.zeros(N); b=60/96/2; ch=[(45,(57,60,64)),(41,(57,60,65)),(38,(57,62,65)),(40,(56,59,64))]
    for i in range(int(L/b)):
        c=ch[(i//16)%4]; add(o,i*b,lp(saw(c[0],b*.9)*np.exp(-np.arange(int(b*.9*SR))/SR*7),700),.8 if i%4==0 else .5)
        if i%16==0:
            n=int(16*b*SR); e=np.minimum(1,np.arange(n)/SR/1.2)*np.minimum(1,(n-np.arange(n))/SR/.8)
            for k in c[1]: add(p,i*b,lp(saw(k,16*b)[:n]*e[:len(saw(k,16*b)[:n])],900),.28)
        if i%8 in(0,1): add(o,i*b,kick(),.8 if i%8==0 else .45)
        if i%2==0 and i*b>14: add(o,i*b,tick(.04,3300),.12)
    return rev(p,2.4,.45)+rev(o,.8,.12)
if __name__=='__main__':
    for n,f in(('creepy',creepy),('sneaky',sneaky),('tense',tense)):
        x=f(); x=lp(x-x.mean(),7000); x/=np.sqrt((x**2).mean()); x=np.tanh(x*.32)/.32; x*=.05/np.sqrt((x**2).mean()); x[:SR//4]*=np.linspace(0,1,SR//4); sf.write(f'music/{n}.wav',x.astype('float32'),SR); print(n,round(float(np.abs(x).max()),2))
