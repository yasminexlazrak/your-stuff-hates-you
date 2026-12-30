"""Adds an animated subscribe card to the end of a finished video.
python3 cta.py CHANNEL in.mp4 out.mp4 "Line one" "Line two" [seconds, default 3, glow 1.9 so it never covers the last answer]
CHANNEL: ysh, r307, glow, snitch, rule. Line one up to 26 letters, line two up to 34. Works for tall and wide videos."""
import sys,subprocess,json,os
try: import cairocffi as C, PIL
except ImportError:
    subprocess.check_call([sys.executable,'-m','pip','install','--break-system-packages','-q','cairocffi','pillow']); import cairocffi as C
for F in ('Poppins','Inter'):
    if F not in subprocess.check_output(['fc-match',F]).decode(): print('CHECK FONT: missing',F,'- run setup.sh in the repository root')
from math import pi
ch,src,out,a,b=sys.argv[1:6]; D=float(sys.argv[6]) if len(sys.argv)>6 else (1.9 if ch=='glow' else 3.0); H0=os.path.dirname(os.path.abspath(__file__))
assert len(a)<=26 and len(b)<=34,'line too long'
pic,bg,ink,btn=dict(ysh=('branding/profile.png','ffffff','1a1426','e2453c'),r307=(None,'ffffff','14161c','2f7bff'),glow=('glow-guess/branding/icon.png','ffffff','4a3aa8','7b5cff'),snitch=(None,'ffffff','10323f','12b5cb'),rule=('one-rule/profile.png','16122e','ffffff','ff3b6b'))[ch]
h=lambda s:tuple(int(s[i:i+2],16)/255 for i in (0,2,4))
i=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height:format=duration','-of','json',src])); W,H=i['streams'][0]['width'],i['streams'][0]['height']; T=float(i['format']['duration'])
k=W/1080 if H>W else H/1080; cw,chh=960,196; x0=(W/k-cw)/2; y0=1395 if H>W else 850
def rr(c,x,y,w,hh,r): c.new_sub_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+hh-r,r,0,pi/2); c.arc(x+r,y+hh-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path()
def card(done,fn):
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H); c=C.Context(s); c.scale(k,k)
    c.set_source_rgba(0,0,0,.35); rr(c,x0+4,y0+10,cw,chh,58); c.fill(); c.set_source_rgb(*h(bg)); rr(c,x0,y0,cw,chh,58); c.fill()
    cx,cy,r=x0+98,y0+chh/2,70; c.save(); c.arc(cx,cy,r,0,2*pi); c.clip()
    if pic:
        from PIL import Image; im=Image.open(os.path.join(H0,pic)).convert('RGBA').resize((280,280)); im.save('/tmp/_cta.png'); p=C.ImageSurface.create_from_png('/tmp/_cta.png'); c.translate(cx-r,cy-r); c.scale(2*r/280,2*r/280); c.set_source_surface(p,0,0); c.paint()
    else:
        z,o=('BS',(1,1,1)) if ch=='snitch' else ('3:07',(.36,.6,1)); c.set_source_rgb(*((.07,.71,.8) if ch=='snitch' else (.05,.06,.16))); c.paint(); c.select_font_face('Inter',0,1); c.set_font_size(50); c.set_source_rgb(*o); e=c.text_extents(z); c.move_to(cx-e[2]/2-e[0],cy+18); c.show_text(z)
    c.restore(); bw=250; tx=x0+192; mx=cw-192-bw-52
    def line(t,z,y,al):
        c.select_font_face('Poppins',0,1); c.set_font_size(z); w=c.text_extents(t)[4]; c.set_font_size(z*min(1,mx/w)); c.set_source_rgba(*h(ink),al); c.move_to(tx,y); c.show_text(t)
    line(a,42,y0+90,1); line(b,31,y0+138,.66)
    bx=x0+cw-bw-28; by=y0+(chh-92)/2; c.set_source_rgb(*((.86,.86,.89) if done else h(btn))); rr(c,bx,by,bw,92,46); c.fill(); t='Subscribed' if done else 'Subscribe'; c.set_font_size(36); c.set_source_rgb(*((.25,.25,.3) if done else (1,1,1))); e=c.text_extents(t); c.move_to(bx+bw/2-e[2]/2-e[0],by+58); c.show_text(t); s.write_to_png(fn)
card(0,'/tmp/_c0.png'); card(1,'/tmp/_c1.png'); S=max(0,T-D); M=S+D*.6; cv='format=rgba,scale=out_color_matrix=bt709:out_range=tv,format=yuva420p'
f=f"[1]{cv}[a];[2]{cv}[b];[0][a]overlay=0:'{int(420*k)}*pow(max(0,1-(t-{S:.3f})/0.28),3)':enable='between(t,{S:.3f},{M:.3f})':format=yuv420[v];[v][b]overlay=0:0:enable='gte(t,{M:.3f})':format=yuv420,format=yuv420p"
subprocess.check_call(['ffmpeg','-y','-v','error','-i',src,'-loop','1','-i','/tmp/_c0.png','-loop','1','-i','/tmp/_c1.png','-filter_complex',f,'-t',f'{T:.3f}','-c:v','libx264','-crf','20','-maxrate','8M','-bufsize','16M','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','copy','-movflags','+faststart',out])
print(out,round(T,1),'s')
