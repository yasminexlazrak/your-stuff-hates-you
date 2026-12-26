import sys; sys.path.insert(0,'../../engine')
from audio import *
def cues(at,end,add):
    for k in range(14): add(at['c1']-.1+k*.11,beep(2300 if k%2 else 1850,.09,.1))
    for id in ('c1','c2','c3'): add(end[id]+.06,thud(.9))
    for id in ('c2','c3'):
        for k in range(6): add(at[id]-.05+k*.1,beep(2300 if k%2 else 1850,.08,.09))
    add(at['f1']-.12,note(31,.9,4)*.5)
build([('a1','ready',CLOCK,1.1,"One minute. This is it. This is my whole job.",.2),
('b1','phone',PHONE,1.05,"He set nine of me too.",.2),
('b2','proud',CLOCK,1.05,"He believes in us.",.35),
('c1','ring1',CLOCK,1.15,"Wake up! Wake up! Wake up!",.45),
('d1','hurt',CLOCK,.9,"He hit me.",.15),
('d2','phone2',PHONE,1.0,"He does that.",.25),
('c2','ring2',CLOCK,1.2,"Wake up!",.35),
('c3','ring3',CLOCK,1.2,"Wake up!",.35),
('e1','quit',CLOCK,.95,"Fine. Sleep. See if I care.",.4),
('f1','late',HUMAN,1.2,"Why didn't my alarm go off?!",.45),
('g1','rage',CLOCK,.85,"I need a minute.",.7)],cues,music_until='e1',mute=[('c1','c1')])
