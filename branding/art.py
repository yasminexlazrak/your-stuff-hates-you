import sys; sys.path.insert(0,'../engine')
from kit import *
import cairocffi as C
from PIL import Image
def save(s,w,h,n): Image.frombuffer('RGB',(w,h),bytes(s.get_data()),'raw','BGRX',0,1).save(n)
def rays(c,x,y,R,a,b):
    c.set_source_rgb(*hx(a)); c.paint()
    for i in range(18):
        q=i*pi/9; c.move_to(x,y); c.line_to(x+R*cos(q),y+R*sin(q)); c.line_to(x+R*cos(q+pi/18),y+R*sin(q+pi/18)); c.close_path(); c.set_source_rgb(*hx(b)); c.fill()
# profile picture: the gym bag, big enough to read at 40 px inside a circle
s=C.ImageSurface(C.FORMAT_RGB24,800,800); c=C.Context(s); rays(c,400,430,900,'ffd23f','ffc21a')
bag(c,400,640,1.12,0,.25,.5,(0,0),web=False); save(s,800,800,'profile.png')
# banner: 2560x1440, everything important inside the 1546x423 centre (x 507-2053, y 508-931)
s=C.ImageSurface(C.FORMAT_RGB24,2560,1440); c=C.Context(s); rays(c,1280,760,2600,'4a3568','533c76')
c.rectangle(0,915,2560,525); fs(c,'8a5c3c',10)
c.set_source_rgba(0,0,0,.2); c.set_line_width(6)
for k in range(1,6): c.move_to(0,915+k*95); c.line_to(2560,915+k*95); c.stroke()
fridge(c,300,960,.95,0,.1,.45,(.8,0),-1); cheese(c,2170,950,.62,0,.2,(-.8,0)); left(c,2400,950,.6,0,.1,(-.8,-.2),.3)
phone(c,625,925,.56,0,0,(.6,0),.5); bag(c,850,925,.52,0,.15,.5,(.5,0))
sock(c,1722,925,.56,0,.4,(-.6,0)); alarm(c,1928,925,.57,0,'6:59',0,(-.6,0),.3,-1)
txt(c,'YOUR STUFF',1300,630,106,'ffe14d',30); txt(c,'HATES YOU',1300,742,106,'ffffff',30); txt(c,'New Short every day',1300,850,50,'ffffff',16)
save(s,2560,1440,'banner.png')
