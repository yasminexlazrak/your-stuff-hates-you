import sys; sys.path.insert(0,'../../engine')
from audio import *
def cues(at,end,add):
    for k,p in enumerate((76,76,76)): add(at['a1']-.1+k*.12,note(p,.4,8)*.16)
    for id in ('c1','d1','e1','g1','i1'): add(at[id]-.14,thud(.35)); add(at[id]-.06,beep(980,.07,.08))
    for k in range(4): add(at['f1']+.2+k*.33,note(88-k*3,.12,30)*.14)
    for k,p in enumerate((60,64,67,72)): add(at['i1']-.3+k*.08,note(p,.35,8)*.17)
    add(end['k1']+.1,note(38,.8,4)*.4)
build([('a1','dec',XTREE,1.08,"Christmas is over. He's taking me down today.",.15),
('b1','man',HUMAN,1.1,"I'll do it this weekend.",.18),
('b2','baub',BAUBLE,1.1,"He didn't say which weekend.",.3),
('c1','feb',XTREE,1.05,"February. I'm covered in hearts.",.28),
('d1','apr',BAUBLE,1.12,"April. We have ears now.",.28),
('e1','jul',XTREE,1.05,"July. He's drying a towel on me.",.2),
('f1','needle',XTREE,1.1,"And I'm losing needles. I'm plastic.",.3),
('g1','oct',BAUBLE,1.1,"October. What are you?",.15),
('g2','oct2',XTREE,.95,"A ghost.",.4),
('i1','man2',HUMAN,1.08,"Wow, tree's already up. I'm so organized.",.3),
('j1','say',BAUBLE,1.12,"Say something!",.25),
('k1','end',XTREE,.95,"I live here now.",.4)],cues,mute=[('g2','g2'),('k1','k1')])
