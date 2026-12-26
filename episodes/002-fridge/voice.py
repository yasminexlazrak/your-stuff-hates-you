import numpy as np, soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro('../short/k.onnx','../short/v.bin'); SR=24000
FR=('bm_george',.94); CH=('am_puck',1.36); LO=('am_onyx',.88)
L=[('a1','back',FR,1.0,"He's back. Nobody move.",.25),
('b1','cheese1',CH,1.0,"What does he want?",.2),
('b2','count',FR,1.1,"Nothing. He's opened me four times. It's the same food.",.25),
('c1','left1',LO,1.0,"Is it finally my turn? I've been here since October.",.25),
('d1','hand',CH,1.15,"Don't pick me. Don't pick me. Don't pick me!",.45),
('e1','eat',FR,1.0,"He's eating shredded cheese. From the bag. In the dark.",.3),
('f1','bye',LO,.95,"Goodbye, Cheese.",.35),
('g1','leave',FR,1.05,"Finally. He's going to bed.",.55),
('i1','again',FR,1.0,"Oh no.",.3)]
t=.12; out=[]; buf=[]
for id,sc,(v,p),sp,tx,g in L:
    a,_=k.create(tx,voice=v,speed=sp/p,lang='en-gb' if v[0]=='b' else 'en-us'); a=np.asarray(a).squeeze()
    a=np.interp(np.arange(0,len(a)-1,p),np.arange(len(a)),a)
    i=np.where(abs(a)>.012)[0]; a=a[max(0,i[0]-250):i[-1]+900]; a=np.tanh(a/np.sqrt((a**2).mean())*.143)
    d=len(a)/SR; out.append(dict(id=id,scene=sc,text=tx,t0=t,t1=t+d,gap=g)); buf.append((t,a)); t+=d+g
T=t; n=int(T*SR); mix=np.zeros(n+SR)
for s,a in buf: i=int(s*SR); mix[i:i+len(a)]+=a
mix=mix[:n]; f=SR//30; env=[float(np.sqrt((mix[i*f:(i+1)*f]**2).mean())) for i in range(n//f+1)]; m=max(env); env=[min(1,e/m*1.7) for e in env]
at={o['id']:o['t0'] for o in out}; end={o['id']:o['t1'] for o in out}
mus=np.zeros(n); fx=np.zeros(n)
def add(b,s,x):
    i=max(0,int(s*SR)); x=x[:max(0,n-i)]; b[i:i+len(x)]+=x
def note(m,d,k=9,h=.4):
    q=np.arange(int(d*SR))/SR; w=2*np.pi*440*2**((m-69)/12)*q
    return (np.sin(w)+h*np.sin(2*w)+h*.4*np.sin(3*w))*np.exp(-q*k)*np.minimum(1,q*300)
pat=[43,None,50,43,None,49,50,None,46,None,45,None,42,None,45,42]; s=.1; i=0
while s<end['g1']-.1:
    p=pat[i%16]
    if at['d1']<s<end['d1']: add(mus,s,note(55+(i%2),.2,16)*.2)          # tension
    elif at['f1']-.2<s<end['f1']+.2: add(mus,s,note([62,58,55,50][i%4],.8,3)*.13)  # sad
    elif p: add(mus,s,note(p,.4)*.22); add(mus,s,note(p+12,.2,16)*.05)
    s+=.12 if at['d1']<s<end['d1'] else .22; i+=1
q=np.arange(int(.12*SR))/SR; beep=np.sin(2*np.pi*1900*q)*np.sin(np.pi*q/.12)*.13
for j in range(2): add(fx,end['g1']+.12+j*.2,beep)
q=np.arange(int(.25*SR))/SR
for id in ('a1','cheese' if 0 else 'e1'): add(fx,at[id]-.1,np.sin(2*np.pi*(90*q-90*q*q))*np.exp(-q*14)*.5)
add(fx,end['d1']+.05,np.random.default_rng(1).normal(size=6000)*np.exp(-np.arange(6000)/1500)*.16) # grab
add(fx,at['i1']-.1,note(31,.9,4)*.5)
sf.write('audio.wav',np.tanh(mix*1.2+mus*.6+fx)*.95,SR); json.dump(dict(T=T,lines=out,env=env),open('t.json','w'))
for o in out: print(o['id'],round(o['t0'],2),round(o['t1'],2)); 
print(T)
