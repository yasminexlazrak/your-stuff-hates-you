"""Voices, music bed and lip-sync data. build(lines, cues) writes audio.wav and t.json in the current folder.
line = (id, scene, VOICE, speed, text, gap_after). Ids must not start with 'h'. cues = function(at, end, add, fx tools) for extra sounds."""
import numpy as np, soundfile as sf, json, os
from kokoro_onnx import Kokoro
M=os.environ.get('YSH_MODELS','/tmp/ysh-models'); SR=24000
BAG=('am_onyx',.95); SOCK=('am_puck',1.28); PHONE=('bf_emma',1.0); HUMAN=('am_michael',1.04)
FRIDGE=('bm_george',.94); CHEESE=('am_puck',1.36); LEFTOVERS=('am_onyx',.88); CLOCK=('am_puck',1.12); CHARGER=('af_bella',1.1); BOX=('af_heart',1.12); OLDBOX=('bm_lewis',.84); OLDBOX2=('bf_isabella',.88); XTREE=('bf_alice',.93); BAUBLE=('am_liam',1.3); LAPTOP=('bm_fable',.96); TAB=('af_sky',1.3); MILL=('am_fenrir',.96); SHIRT=('af_nova',1.2); LOCKER=('bm_daniel',.84); BOTTLE=('bf_lily',1.02); BAG2=('am_eric',1.2); BAG3=('af_bella',1.18)
def note(m,d,k=9,h=.4):
    q=np.arange(int(d*SR))/SR; w=2*np.pi*440*2**((m-69)/12)*q
    return (np.sin(w)+h*np.sin(2*w)+h*.4*np.sin(3*w))*np.exp(-q*k)*np.minimum(1,q*300)
def thud(v=.7): q=np.arange(int(.25*SR))/SR; return (np.sin(2*np.pi*(120*q-150*q*q))*np.exp(-q*16)+np.random.default_rng(1).normal(size=len(q))*np.exp(-q*50)*.4)*v
def beep(f=1900,d=.12,v=.13): q=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*f*q)*np.sin(np.pi*q/d)*v
def build(L,cues=None,music_until=None,mute=()):
    k=Kokoro(f'{M}/k.onnx',f'{M}/v.bin'); t=.12; out=[]; buf=[]
    for id,sc,(v,p),sp,tx,g in L:
        a,_=k.create(tx,voice=v,speed=sp/p,lang='en-gb' if v[0]=='b' else 'en-us'); a=np.asarray(a).squeeze()
        a=np.interp(np.arange(0,len(a)-1,p),np.arange(len(a)),a); i=np.where(abs(a)>.012)[0]; a=a[max(0,i[0]-250):i[-1]+900]; a=np.tanh(a/np.sqrt((a**2).mean())*.143)
        dd=len(a)/SR; out.append(dict(id=id,scene=sc,text=tx,t0=t,t1=t+dd,gap=g)); buf.append((t,a)); t+=dd+g
    T=t; n=int(T*SR); mix=np.zeros(n+SR); mus=np.zeros(n); fx=np.zeros(n)
    for s,a in buf: i=int(s*SR); mix[i:i+len(a)]+=a
    mix=mix[:n]; f=SR//30; env=[float(np.sqrt((mix[i*f:(i+1)*f]**2).mean())) for i in range(n//f+1)]; m=max(env)
    at={o['id']:o['t0'] for o in out}; end={o['id']:o['t1'] for o in out}
    def add(b,s,x): i=max(0,int(s*SR)); x=x[:max(0,n-i)]; b[i:i+len(x)]+=x
    pat=[43,None,50,43,None,49,50,None,46,None,45,None,42,None,45,42]; s=.1; i=0; stop=(end[music_until] if music_until else T)-.1
    while s<stop:
        p=pat[i%16]
        if p and not any(at[a]-.2<s<end[b]+.1 for a,b in mute): add(mus,s,note(p,.4)*.22); add(mus,s,note(p+12,.2,16)*.05)
        s+=.22; i+=1
    if cues: cues(at,end,lambda s,x:add(fx,s,x))
    sf.write('audio.wav',np.tanh(mix*1.2+mus*.6+fx)*.95,SR); json.dump(dict(T=T,lines=out,env=[min(1,e/m*1.7) for e in env]),open('t.json','w'))
    for o in out: print(o['id'],round(o['t0'],2),round(o['t1'],2),o['text'])
    print('length',round(T,2))
