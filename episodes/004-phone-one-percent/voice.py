import sys; sys.path.insert(0,'../../engine')
from audio import *
def cues(at,end,add):
    add(at['a1']-.1,beep(520,.16,.16)); add(at['a1']+.1,beep(390,.2,.16))
    for id in ('c1','c2'): add(at[id]-.08,note(38,.8,4)*.35)
    add(at['e1']-.05,beep(1500,.1,.1))
    for k,p in enumerate((67,62,58,50)): add(end['g1']+.02+k*.13,note(p,.4,7)*.22)
    for k,p in enumerate((60,64,67)): add(at['j1']-.32+k*.1,note(p,.3,9)*.2)
    add(at['k1']-.1,thud(.8))
build([('a1','one',PHONE,1.0,"One percent. Somebody write this down.",.18),
('b1','chg',CHARGER,1.1,"I'm right here. I'm plugged in.",.18),
('c1','will',PHONE,1.05,"To the laptop, I leave his eighty-seven tabs.",.18),
('c2','will2',PHONE,1.05,"To his mother, eleven missed calls.",.22),
('d1','coming',CHARGER,1.2,"He's coming! He's going to save you!",.2),
('e1','man',HUMAN,1.1,"One percent? That's plenty.",.25),
('f1','bright',PHONE,1.05,"He turned the brightness up.",.18),
('f2','video',CHARGER,1.15,"He's watching a man wash a driveway.",.2),
('g1','die',PHONE,.95,"Tell the alarm clock I always",.75),
('j1','back',CHARGER,1.1,"Welcome back! It's been four minutes.",.15),
('k1','pull',PHONE,1.05,"Why is he unplugging me?",.3),
('k2','loop',PHONE,1.0,"Two percent.",.3)],cues,music_until='f2',mute=[('e1','e1')])
