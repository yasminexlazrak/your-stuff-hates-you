import sys; sys.path.insert(0,'../../engine')
from audio import *
def cues(at,end,add):
    for k in range(3): add(end['a2']-.35+k*.09,thud(.25))
    add(at['d1']-.12,beep(980,.08,.13)); add(at['d1']+.02,beep(1250,.08,.13))
    for k,p in enumerate((60,64,67,72,76)): add(at['f1']-.05+k*.09,note(p,.35,8)*.2)
    for k in range(3): add(at['g1']-.42+k*.13,beep(900+k*250,.09,.16))
    q=np.arange(int((end['j1']+.4-end['g1'])*SR))/SR; w=np.convolve(np.random.default_rng(4).normal(size=len(q)),np.ones(14)/14,'same')
    add(end['g1'],w*.10*np.minimum(1,q*3)*np.minimum(1,(q[-1]-q)*4))
    for k,p in enumerate((62,57,52,45)): add(end['k1']+.02+k*.1,note(p,.45,7)*.22)
    add(end['j1']+.04,thud(.6))
build([('a1','home',MILL,1.06,"I was built for marathons.",.08),
('a2','home',MILL,1.0,"I hold towels.",.32),
('b1','shirt',SHIRT,1.1,"Cute closet! Why does it have a screen?",.15),
('b2','shirt',MILL,1.08,"I'm a treadmill.",.12),
('b3','shirt',SHIRT,1.05,"Sure you are, closet.",.3),
('d1','miles',MILL,1.06,"I have gone zero point two miles.",.15),
('d2','ship',MILL,1.02,"That was the delivery truck.",.42),
('e1','man',HUMAN,1.1,"New year. I'm using the treadmill!",.15),
('f1','clear',MILL,1.12,"He's moving the towels. It's happening!",.5),
('g1','start',MILL,1.12,"He pressed start!",.35),
('k1','fan',HUMAN,1.08,"Nice. The fan works.",.5),
('i1','dry',SHIRT,1.05,"Congratulations.",.12),
('j1','dry',SHIRT,1.0,"You're a dryer.",.4)],cues,mute=[('j1','j1')])
