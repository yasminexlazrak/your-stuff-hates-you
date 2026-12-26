import numpy as np, soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro('../short/k.onnx','../short/v.bin'); SR=24000
BAG=('am_onyx',.95); SOCK=('am_puck',1.28); PH=('bf_emma',1.0); HU=('am_michael',1.04)
# id scene (voice,pitch) speed text gap
L=[('a1','hook',HU,1.1,"New year, new me!",.45),
('b1','sock1',SOCK,.9,"Did he just say it?",.2),
('b2','bag1',BAG,.95,"He said it.",.2),
('b3','phone1',PH,1.05,"He says it every year.",.3),
('c1','gym',BAG,1.12,"Last January, he took me to the gym.",.3),
('c2','gym',BAG,.95,"Once.",.35),
('d1','selfie',BAG,1.12,"He took a selfie.",.12),
('d2','smoothie',BAG,1.12,"Then he bought a smoothie.",.25),
('e1','phone2',PH,1.05,"I still have the selfie. He used nine filters.",.3),
('f1','sock2',SOCK,.85,"But what if this time is different?",.55),
('g1','lift',BAG,.95,"Wait. He's picking me up.",.15),
('g2','fly',BAG,1.15,"He's picking me up! I'm going to the gym!",.75),
('i1','nachos',BAG,.85,"These are nachos.",.6),
('j1','end',PH,1.0,"See you next year.",.7)]
t=.12; out=[]; buf=[]
for id,sc,(v,p),sp,tx,g in L:
    a,_=k.create(tx,voice=v,speed=sp/p,lang='en-gb' if v[0]=='b' else 'en-us'); a=np.asarray(a).squeeze()
    a=np.interp(np.arange(0,len(a)-1,p),np.arange(len(a)),a)
    i=np.where(abs(a)>.012)[0]; a=a[max(0,i[0]-250):i[-1]+900]; a=a/np.sqrt((a**2).mean())*.13; a=np.tanh(a*1.1)
    if id=='a1': a=np.convolve(a,np.ones(5)/5,'same')
    d=len(a)/SR; out.append(dict(id=id,scene=sc,text=tx,t0=t,t1=t+d,gap=g)); buf.append((t,a)); t+=d+g
T=t; n=int(T*SR); mix=np.zeros(n+SR)
for s,a in buf: i=int(s*SR); mix[i:i+len(a)]+=a
mix=mix[:n]
f=SR//30; env=[float(np.sqrt((mix[i*f:(i+1)*f]**2).mean())) for i in range(n//f+1)]; m=max(env); env=[min(1,e/m*1.7) for e in env]
at={o['id']:o['t0'] for o in out}; end={o['id']:o['t1'] for o in out}
mus=np.zeros(n); fx=np.zeros(n); rng=np.random.default_rng(2)
def add(b,s,x):
    i=max(0,int(s*SR)); x=x[:max(0,n-i)]; b[i:i+len(x)]+=x
def note(m,d,k=9,h=.4):
    q=np.arange(int(d*SR))/SR; w=2*np.pi*440*2**((m-69)/12)*q
    return (np.sin(w)+h*np.sin(2*w)+h*.4*np.sin(3*w))*np.exp(-q*k)*np.minimum(1,q*300)
# sneaky pizzicato, then fanfare, then silence
pat=[45,None,52,None,51,None,48,47]; s=at['b1']-.1; i=0
while s<at['g1']-.3:
    p=pat[i%8]
    if p: add(mus,s,note(p,.4)*.22); 
    if i%4==2: add(mus,s,note(p+12 if p else 64,.25,14)*.08)
    s+=.23; i+=1
s=at['g2']-.1; i=0; ar=[60,64,67,72,76,72,67,64]; ch=[0,5,7,0]
while s<at['i1']-.42:
    b=ch[(i//8)%4]; add(mus,s,note(ar[i%8]+b,.35,6)*.14)
    if i%4==0: add(mus,s,note(36+b,.5,5)*.3)
    if i%4==2: add(mus,s,rng.normal(size=2500)*np.exp(-np.arange(2500)/500)*.1)
    s+=.107; i+=1
q=np.arange(int(.9*SR))/SR
add(fx,at['g1']-.45,np.sin(2*np.pi*(180*q+260*q**2))*np.sin(np.pi*q/.9)*.1)     # riser
q=np.arange(int(.3*SR))/SR; add(fx,at['i1']-.42,np.sign(np.sin(2*np.pi*(900*q-1300*q*q)))*np.exp(-q*8)*.09) # scratch
for r in range(3): # cricket
    for j in range(3):
        q=np.arange(int(.035*SR))/SR; add(fx,end['i1']+.12+r*.0+j*.06+r*.25,np.sin(2*np.pi*4300*q)*np.sin(np.pi*q/.035)*.07)
for id in ('b1','b2','b3','d1','d2','e1','f1'):
    q=np.arange(int(.09*SR))/SR; add(fx,at[id]-.07,np.sin(2*np.pi*(300*q+2600*q*q))*np.exp(-q*25)*.2)
add(fx,at['c2']-.05,note(33,.6,6)*.4)
for o in (.0,.35,.6): # fireworks
    q=np.arange(int(.5*SR))/SR; add(fx,at['j1']+.5+o,rng.normal(size=len(q))*np.exp(-q*9)*.08)
sf.write('audio.wav',np.tanh(mix*1.2+mus*.6+fx)*.95,SR)
json.dump(dict(T=T,lines=out,env=env),open('t.json','w'))
for o in out: print(o['id'],round(o['t0'],2),round(o['t1'],2))
print(T)
