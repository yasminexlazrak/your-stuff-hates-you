import sys; sys.path.insert(0,'../../engine')
from audio import *
def cues(at,end,add):
    q=np.arange(int(1.6*SR))/SR; add(at['a1']-.1,np.random.default_rng(2).normal(size=len(q))*.03*np.minimum(1,q*3)*np.minimum(1,(1.6-q)*3))
    for k in range(9): add(at['c1']+.1+k*.13,beep(700+k*70,.06,.1))
    for k,p in enumerate((72,76,79,76,84,79)): add(at['d1']-.2+k*.24,note(p,.35,7)*.15)
    add(at['f1']+.5,beep(1200,.09,.16)); add(at['g1']-.1,beep(880,.14,.14)); add(end['g1']-.25,thud(.4))
    for k,p in enumerate((64,57,50,38)): add(end['g2']+.05+k*.1,note(p,.45,7)*.25)
    for k,p in enumerate((60,64,67,72)): add(at['j1']-.3+k*.08,note(p,.3,9)*.18)
    for k in range(7): add(end['j1']+.02+k*.05,beep(600+k*120,.05,.11))
    add(end['k1']+.05,thud(.6))
build([('a1','hot',LAPTOP,1.05,"Eighty-seven tabs. My fan is screaming.",.12),
('b1','three',TAB,1.1,"I'm tab three. He opened me in March.",.2),
('b2','soup',TAB,1.1,"I'm a soup recipe. He bought soup.",.28),
('c1','shoes',LAPTOP,1.05,"Nine of these are the same shoe.",.25),
('d1','music',TAB,1.1,"One of us is playing music.",.15),
('d2','music2',LAPTOP,1.0,"Nobody knows who.",.35),
('e1','man',HUMAN,1.1,"Why is my laptop so slow?",.12),
('f1','new',LAPTOP,1.02,"He opened a new tab to look it up.",.2),
('g1','update',HUMAN,1.12,"Update? Remind me tomorrow.",.2),
('g2','years',LAPTOP,1.12,"He's said that for two years.",.5),
('i1','dark',TAB,1.0,"It's so quiet. Are we free?",.25),
('j1','restore',HUMAN,1.1,"Ooh! Restore all tabs.",.3),
('k1','end',LAPTOP,.95,"Eighty-eight.",.35)],cues,mute=[('i1','i1'),('k1','k1')])
