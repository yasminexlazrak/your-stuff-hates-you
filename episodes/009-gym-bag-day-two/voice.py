import sys; sys.path.insert(0,'../../engine')
from audio import *
def cues(at,end,add):
    for k,p in enumerate((60,64,67,72)): add(at['a2']-.05+k*.08,note(p,.35,8)*.2)
    add(at['c1']-.3,note(38,.7,5)*.3)
    for k,p in enumerate((64,67,72,76)): add(at['e1']-.05+k*.08,note(p,.35,8)*.2)
    for k,p in enumerate((62,57,52,45)): add(at['e2']-.1+k*.1,note(p,.45,7)*.22)
    add(end['f1']+.16,thud(.9)); add(end['f1']+.3,beep(700,.05,.07))
build([('a1','arrive',HUMAN,1.1,"Day two!",.2),
('a2','arrive',BAG,1.12,"He came back. He actually came back!",.15),
('b1','locker',LOCKER,1.0,"Relax. It's January.",.2),
('b2','locker',BAG,1.06,"No, he's serious this time.",.15),
('b3','locker',LOCKER,1.0,"So are they.",.15),
('b4','many',BAG2,1.1,"He's serious this time!",.06),
('b5','many',BAG3,1.1,"Mine bought new shoes!",.35),
('c1','old',BOTTLE,.98,"Excuse me. What year is it?",.25),
('c2','pair',BAG,1.06,"Who are you?",.15),
('c3','pair',BOTTLE,1.0,"His water bottle. From last January.",.4),
('d1','man',HUMAN,1.1,"There you are! I missed you!",.15),
('e1','reach',BAG,1.12,"He missed me!",.2),
('e2','take',BOTTLE,1.08,"He missed me!",.35),
('f1','leave',HUMAN,1.1,"Great workout.",.55),
('g1','dark',BAG,.98,"He'll be back.",.35),
('g2','dark',LOCKER,.95,"Sure. Next January.",1.0)],cues,mute=[('g1','g2')])
