#!/usr/bin/env python3
"""Text-story Short maker.   python3 make.py stories/1_landlord.json [--bg my_gameplay.mp4] [--bg-start 30]
Story file: threads -> messages as [who, "text on screen", "optional different spoken text"]; who = me | them | time."""
import json,sys,os,re,html,hashlib,argparse,subprocess
import numpy as np, soundfile as sf
HERE=os.path.dirname(os.path.abspath(__file__)); SR=24000; FPS=30; W,H=1080,1920
CARD_W=880; CARD_X=70; CARD_Y=230; CHAT_H=690        # stays clear of the Shorts buttons and title area
ap=argparse.ArgumentParser(); ap.add_argument('story'); ap.add_argument('--bg'); ap.add_argument('--bg-start',type=float,default=None)
ap.add_argument('--out'); ap.add_argument('--no-voice',action='store_true'); ap.add_argument('--audio-only',action='store_true'); ap.add_argument('--stills',default='')
A=ap.parse_args(); S=json.load(open(A.story)); LONG=S.get('long',False)
if A.bg_start is None: A.bg_start=int(hashlib.md5(A.story.encode()).hexdigest(),16)%60
if LONG: W,H,CARD_X,CARD_Y=1920,1080,170,97
name=os.path.splitext(os.path.basename(A.story))[0]
work=os.path.join(HERE,'cache'); os.makedirs(work,exist_ok=True); os.makedirs(os.path.join(HERE,'videos'),exist_ok=True)
def tts(text,voice,speed):
    import voice as V
    f=os.path.join(work,hashlib.md5(f'{text}|{voice}|{speed}'.encode()).hexdigest()+'.wav')
    if not os.path.exists(f): sf.write(f,V.say(text,voice,speed),SR)
    return sf.read(f,dtype='float32')[0]
def pop(up):
    # original sounds in the spirit of a phone's in-chat send and receive sounds (Apple's own files are copyrighted)
    r=np.random.default_rng(3); n=int(.42*SR); t=np.arange(n)/SR; o=np.zeros(n)
    if up:                                   # sent: soft airy swoop up, closing on a round bubble
        f=300+820*(1-np.exp(-t*17)); o=.9*np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t*45)*np.exp(-np.maximum(t-.07,0)*30)
        w=r.standard_normal(n); w=np.convolve(w,np.ones(5)/5,'same')-np.convolve(w,np.ones(40)/40,'same'); o+=.45*w*np.exp(-((t-.06)/.038)**2)
    else:                                    # received: one low then one higher rounded marimba-like drop
        for st,f0,g in((0,523.3,.75),(.085,784,1)):
            u=np.maximum(t-st,0); f=f0*(1+.10*np.exp(-u*90)); o+=g*(t>=st)*(np.sin(2*np.pi*np.cumsum(f*(t>=st))/SR)+.16*np.sin(2*np.pi*f0*4*u)*np.exp(-u*55))*np.exp(-u*17)*np.minimum(1,u*350)
    e=np.zeros(n); e[int(.031*SR):]+=.16*o[:-int(.031*SR)]; e[int(.053*SR):]+=.10*o[:-int(.053*SR)]
    return (.21*(o+e)*np.minimum(1,(n-np.arange(n))/900)).astype('float32')
def sting():
    t=np.arange(int(1.3*SR))/SR
    return (.42*np.sin(2*np.pi*np.cumsum(38+70*np.exp(-t*9))/SR)*np.exp(-t*3.2)).astype('float32')
# ---- timeline
ev=[]; clips=[]; t=0.0
for ti,th in enumerate(S['threads']):
    if ti: t+=.45
    for mi,m in enumerate(th['messages']):
        who,txt=m[0],m[1]; say=m[2] if len(m)>2 else txt
        say=re.sub(r'[^\w\s.,!?\'%$:-]','',say).strip()
        if who=='time' or len(m)<=2: say=re.sub(r'\b[A-Z]{2,}\b',lambda x:x.group().lower() if x.group() not in('TV',) else x.group(),say)
        if say and not re.search(r'[.!?]$',say): say+='.'
        ev.append((t,ti,mi))
        typing=not re.search(r'\w',txt)
        if mi==0 and th.get('sting'): clips.append((t,sting()))
        if not typing and who!='time': clips.append((t,pop(who=='me')))
        if re.search(r'\w',say):
            rec=os.path.join(HERE,'voices',name,f'{ti}_{mi}.wav'); a=sf.read(rec,dtype='float32')[0] if os.path.exists(rec) else tts(say,*th['voices'][who]); clips.append((t+.04,a*(0 if A.no_voice else 1))); t+=.04+len(a)/SR+(.35 if who=='time' else .07)
        else: t+=.95
total=t+.7; N=int(total*FPS); mix=np.zeros(int(N/FPS*SR)+SR,'float32')
for s,a in clips: i=int(s*SR); mix[i:i+len(a)]+=a
if S.get('music','creepy'):                            # music sits low and dips further while someone speaks
    mu=sf.read(os.path.join(HERE,'music',S.get('music','creepy')+'.wav'),dtype='float32')[0]; mu=np.resize(mu,len(mix)); w=int(.18*SR)
    env=np.sqrt(np.convolve(mix**2,np.ones(w)/w,'same')); mix+=mu*S.get('music_gain',.62)*(1-.5*np.clip(env/.09,0,1))
mix=np.tanh(mix*1.25)[:int(N/FPS*SR)]; wav=os.path.join(work,name+'.wav'); sf.write(wav,mix,SR)
print(f'{name}: {total:.1f}s, {len(ev)} messages',flush=True)
if A.audio_only: sys.exit()
# ---- chat card drawn in a headless browser
CSS=f'''*{{box-sizing:border-box;margin:0}}body{{width:{CARD_W+80}px;background:transparent;font-family:Inter,"Noto Color Emoji",sans-serif}}
#card{{margin:40px;width:{CARD_W}px;border-radius:46px;background:#fff;overflow:hidden;box-shadow:0 14px 34px rgba(0,0,0,.40)}}
#hd{{height:196px;background:#f7f7f8;border-bottom:2px solid #dcdce0;position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:9px}}
#av{{width:104px;height:104px;border-radius:50%;color:#fff;font-weight:600;font-size:48px;display:flex;align-items:center;justify-content:center;background:linear-gradient(#a9aebb,#858a98)}}
#nm{{font-size:29px;color:#111;letter-spacing:-.01em;display:flex;align-items:center;gap:7px}}
#bk{{position:absolute;left:30px;top:70px}}#vd{{position:absolute;right:34px;top:76px}}
#ch{{padding:20px 30px 26px;display:flex;flex-direction:column;overflow:hidden}}
.d{{align-self:center;font-size:25px;color:#8a8a8f;padding:0 0 14px;font-weight:500}}
.w{{position:relative;isolation:isolate;max-width:78%;margin-top:5px}}.w.nw{{margin-top:17px}}.w.f{{margin-top:0}}
.b{{padding:15px 29px 17px;border-radius:40px;font-size:44px;line-height:1.22;letter-spacing:-.018em;overflow-wrap:break-word;text-wrap:pretty}}
.w.me{{align-self:flex-end;transform-origin:100% 100%}}.me .b{{background:linear-gradient(#2b96ff,#0a7cff);color:#fff}}
.w.them{{align-self:flex-start;transform-origin:0 100%}}.them .b{{background:#e9e9eb;color:#000}}
.tl{{position:absolute;bottom:0;z-index:-1;width:60px;height:34px}}.me .tl{{right:-11px}}.them .tl{{left:-11px;transform:scaleX(-1)}}
.rd{{align-self:flex-end;font-size:24px;color:#8a8a8f;font-weight:500;padding:7px 8px 0}}
.time{{align-self:center;font-size:36px;font-weight:700;color:#55555c;letter-spacing:.05em;padding:20px 0 6px}}
.ty{{display:flex;gap:11px;padding:25px 30px}}.ty i{{width:19px;height:19px;border-radius:50%;background:#8e8e93}}'''
import cv2
from playwright.sync_api import sync_playwright
# a "page" of messages holds as many as fit in CHAT_H, then the card clears
TAIL='<svg class=tl viewBox="0 0 60 34"><path d="M49 8 C49 19 52 28 60 33 C50 35 41 32 35 27 C27 33 16 34 6 34 V0Z" fill="%s"/></svg>'
def isty(m): return m[0]!='time' and not re.search(r'\w',m[1])
def markup(th,items,scale,first=False,ph=0):
    out='<div class=d>Today '+th.get('time','3:07 AM')+'</div>' if first else ''
    for j,m in enumerate(items):
        if isty(m) and j<len(items)-1: continue           # typing dots vanish when the next message lands
        last=j==len(items)-1
        if m[0]=='time': out+=f'<div class=time>{html.escape(m[1])}</div>'; continue
        prev=items[j-1][0] if j else None; nxt=items[j+1][0] if not last else None
        st=f' style="transform:scale({scale});opacity:{min(1,scale*1.1)}"' if last and scale!=1 else ''
        body='<div class="b ty">'+''.join(f'<i style="opacity:{.35+.65*max(0,1-abs((ph-k)%3-0)):.2f}"></i>' for k in range(3))+'</div>' if isty(m) else f'<div class=b>{html.escape(m[1])}</div>'
        tail=TAIL%('#0a7cff' if m[0]=='me' else '#e9e9eb') if nxt!=m[0] else ''
        out+=f'<div class="w {m[0]} {"nw" if prev!=m[0] else ""} {"f" if j==0 else ""}"{st}>{body}{tail}</div>'
        if last and m[0]=='me' and not isty(m) and scale==1: out+='<div class=rd>Delivered</div>'
    return f'<style>{CSS}</style><div id=card><div id=hd><svg id=bk width=30 height=52 viewBox="0 0 30 52"><path d="M25 4 L5 26 L25 48" fill=none stroke="#0a7cff" stroke-width=6 stroke-linecap=round stroke-linejoin=round /></svg><svg id=vd width=60 height=40 viewBox="0 0 60 40"><rect x=3 y=4 width=37 height=32 rx=9 fill=none stroke="#0a7cff" stroke-width=5 /><path d="M44 16 L56 8 V32 L44 24Z" fill="#0a7cff"/></svg><div id=av>{html.escape(th["name"][0])}</div><div id=nm>{html.escape(th["name"])} <svg width=12 height=20 viewBox="0 0 12 20"><path d="M2 2 L10 10 L2 18" fill=none stroke="#b4b4ba" stroke-width=3 stroke-linecap=round /></svg></div></div><div id=ch>{out}</div></div>'
POP=[.62,.88,1.045,1.015]; shots={}; states=[]
def launch(p):
    try: return p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']) if os.path.exists('/usr/bin/google-chrome') else p.chromium.launch()
    except Exception: return p.chromium.launch(channel='chrome')
with sync_playwright() as p:
    pg=launch(p).new_page(viewport={'width':CARD_W+80,'height':CHAT_H+380})
    start=0; last=-1
    for (tt,ti,mi) in ev:
        th=S['threads'][ti]; ms=th['messages']
        if ti!=last: start=0; last=ti
        pg.set_content(markup(th,ms[start:mi+1],1,start==0))
        if pg.evaluate("document.getElementById('ch').scrollHeight")>CHAT_H :
            start=mi
        fr=[]
        for ph,sc in ([(k//5,1) for k in range(30)] if isty(ms[mi]) else [(0,x) for x in POP+[1]]):
            pg.set_content(markup(th,ms[start:mi+1],sc,start==0,ph))
            fr.append(pg.screenshot(omit_background=True))   # kept as PNG, opened when needed
        states.append((round(tt*FPS),fr))
def prep(im):
    a=im[:,:,3:4].astype('uint16'); return (im[:,:,2::-1].astype('uint16')*a),(255-a)
_now=(-1,{})
def compose(bg,n):
    global _now
    k=max(i for i,s in enumerate(states) if s[0]<=n); f,fr=states[k]; j=min(n-f,len(fr)-1)
    if _now[0]!=k: _now=(k,{})
    if j not in _now[1]: _now[1].clear(); _now[1][j]=prep(cv2.imdecode(np.frombuffer(fr[j],'uint8'),cv2.IMREAD_UNCHANGED))
    c,ia=_now[1][j]; y,x=CARD_Y-40,CARD_X-40; h,w=c.shape[:2]; h=min(h,bg.shape[0]-y); r=bg[y:y+h,x:x+w]; r[:]=((r*ia[:h]+c[:h]+127)//255).astype('uint8'); return bg
bgf=A.bg or os.path.join(HERE,S.get('background','backgrounds/minecraft_real.mp4'))
VF=f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}' if not LONG else f'fps={FPS},split[a][b];[a]scale=160:284,gblur=6,scale={W}:-2:flags=bilinear,crop={W}:{H},eq=brightness=-.10[c];[b]scale=608:1080[d];[c][d]overlay=1180:0'
def reader(ss): return subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(ss),'-i',bgf,'-vf',VF,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
def rd(p): return np.frombuffer(p.stdout.read(W*H*3),'uint8').reshape(H,W,3).copy()
if A.stills:
    for s in A.stills.split(','):
        p=reader(A.bg_start+float(s)); im=compose(rd(p),int(float(s)*FPS)); p.kill(); cv2.imwrite(os.path.join(work,f'{name}_{s}.jpg'),im[:,:,::-1])
    sys.exit()
out=A.out or os.path.join(HERE,'videos',name+'.mp4'); tmp=out[:-4]+'.part.mp4'; p=reader(A.bg_start)
enc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-af','loudnorm=I=-14:TP=-1.5,aresample=192000,alimiter=limit=0.80:level=disabled,aresample=48000','-c:v','libx264','-crf','20',*(['-maxrate','2200k','-bufsize','4400k'] if LONG else []),'-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',tmp],stdin=subprocess.PIPE)
for n in range(N): enc.stdin.write(compose(rd(p),n).tobytes())
enc.stdin.close(); assert enc.wait()==0; p.kill(); os.replace(tmp,out); print('saved',out)
