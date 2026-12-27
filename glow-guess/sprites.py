import json,os,html,hashlib
from playwright.sync_api import sync_playwright
D=json.load(open('node_modules/@iconify-json/fluent-emoji/icons.json')); os.makedirs('spr',exist_ok=True)
F=lambda p:'file://'+os.path.abspath(p)
CSS=f'''@font-face{{font-family:L;font-weight:700;src:url({F('node_modules/@fontsource/fredoka/files/fredoka-latin-700-normal.woff2')})}}@font-face{{font-family:K;font-weight:600;src:url({F('node_modules/@fontsource/fredoka/files/fredoka-latin-600-normal.woff2')})}}
*{{margin:0;box-sizing:border-box}}body{{background:transparent;font-family:L;font-weight:700}}#x{{display:inline-block;padding:46px;white-space:nowrap}}
.big{{position:relative;line-height:1.16;text-align:center;letter-spacing:.012em;filter:drop-shadow(0 .05em .07em rgba(30,60,130,.28))}}
.big i{{font-style:normal;display:block}}.big .o{{color:#fff;-webkit-text-stroke:.17em #fff;stroke-linejoin:round;paint-order:stroke fill}}
.big .g{{position:absolute;inset:0;background:linear-gradient(180deg,#55b0ff 14%,#2f93ff 40%,#146ff5 56%,#0a55d8 84%);-webkit-background-clip:text;color:transparent}}
.big .h{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(255,255,255,.95) 20%,rgba(255,255,255,.30) 47%,rgba(255,255,255,0) 48%);-webkit-background-clip:text;color:transparent;-webkit-mask-image:none;transform:scale(.985,.90) translateY(-.012em);opacity:.42}}
.pill{{position:relative;display:inline-block;border-radius:999px;color:#fff;text-align:center;line-height:1.1;padding:.34em 1em .40em;overflow:hidden;background:linear-gradient(180deg,rgba(92,178,255,.94),rgba(18,112,248,.94) 60%,rgba(40,140,255,.94));box-shadow:0 .16em .40em rgba(20,80,190,.28),inset 0 0 0 .035em rgba(255,255,255,.65),inset 0 .09em .12em rgba(255,255,255,.85),inset 0 -.10em .20em rgba(160,225,255,.75)}}
.pill:before{{content:"";position:absolute;left:4%;right:4%;top:7%;height:40%;border-radius:999px;background:linear-gradient(180deg,rgba(255,255,255,.66),rgba(255,255,255,.05))}}.pill span{{position:relative;text-shadow:0 .04em .08em rgba(0,50,140,.45)}}
.panel{{position:relative;border-radius:84px;overflow:hidden;background:linear-gradient(135deg,rgba(255,255,255,.50),rgba(255,255,255,.20) 45%,rgba(255,255,255,.38));box-shadow:0 30px 70px rgba(40,70,140,.22),inset 0 0 0 2.5px rgba(255,255,255,.75),inset 7px 8px 14px rgba(255,255,255,.95),inset -7px -8px 16px rgba(255,255,255,.60),inset 0 0 70px rgba(255,255,255,.35),inset 0 -26px 60px rgba(120,170,255,.14)}}
.panel:before{{content:"";position:absolute;left:5%;right:5%;top:14px;height:20%;border-radius:70px;background:linear-gradient(180deg,rgba(255,255,255,.75),rgba(255,255,255,0))}}'''
class Maker:
    def __enter__(s):
        s.p=sync_playwright().start(); s.b=s.p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); s.g=s.b.new_page(viewport={'width':2300,'height':1700}); open('b.html','w').write(f'<style>{CSS}</style><div id=x></div>'); s.g.goto(F('b.html')); s.g.wait_for_timeout(300); return s
    def __exit__(s,*a): s.b.close(); s.p.stop()
    def shot(s,key,h):
        f='spr/'+hashlib.md5((key+h).encode()).hexdigest()[:14]+'.png'
        if not os.path.exists(f): s.g.evaluate('h=>document.getElementById("x").innerHTML=h',h); s.g.evaluate('document.fonts.ready'); s.g.locator('#x').screenshot(path=f,omit_background=True)
        return f
    def emoji(s,n,px=420):
        i=D['icons'][n]; w=i.get('width',D.get('width',32)); h=i.get('height',D.get('height',32))
        return s.shot('e',f'<svg style="display:block;filter:drop-shadow(0 {px//28}px {px//24}px rgba(50,50,90,.24))" width={px} height={px} viewBox="0 0 {w} {h}">{i["body"]}</svg>')
    def big(s,t,px,stroke): return s.shot('b',f'<div class=big style="font-size:{px}px"><i class=o>{t}</i><i class=g>{t}</i><i class=h>{t}</i></div>')
    def pill(s,t,px,a,b): return s.shot('p',f'<div class=pill style="font-size:{px}px;--a:{a};--b:{b}"><span>{t}</span></div>')
    def panel(s,w,h): return s.shot('n',f'<div class=panel style="width:{w}px;height:{h}px"></div>')
