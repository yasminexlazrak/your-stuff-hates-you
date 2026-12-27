import sys; sys.path.insert(0,'../../engine')
from audio import *
V=dict(man=HUMAN,sock=SOCK,bag=BAG,phone=PHONE,box=BOX,fridge=FRIDGE,cheese=CHEESE,left=LEFTOVERS,alarm=CLOCK,olda=OLDBOX,oldb=OLDBOX2)
# scene, speaker, speed, line, gap. Scene = stage or stage|speaker for a close-up.
S=[l.split('|',4) for l in '''
intro|man|1.05|New year, new me. I'm getting rid of everything I don't use.|.35
clos.sock|sock|.95|Everything he doesn't use?|.2
clos.bag|bag|1.0|That's me. That's my whole personality.|.25
clos|phone|1.05|Relax. He says things. I've read his notes app.|.25
clos|phone|1.05|It's mostly lies and one soup recipe.|.4
drop|box|1.1|Hi everybody! I'm the donation box!|.3
drop|sock|.95|Why is it smiling?|.25
drop.box|box|1.1|It's so simple! There's stuff he uses, and there's stuff that leaves with me.|.25
drop.bag|bag|.95|Leaves with you to where?|.25
drop.box|box|1.05|You know, nobody has ever come back to tell me.|.45
drop.sock|sock|1.05|I'm one sock. I'm half of a product!|.25
drop.box|box|1.1|He starts tomorrow at noon. Sleep well!|.6
kit|fridge|1.0|Why is there laundry in my kitchen?|.25
kit.bag|bag|1.0|Emergency meeting. He bought a donation box.|.25
kit.fridge|fridge|1.0|He can't donate me. I came with the apartment.|.35
in.cheese|cheese|1.05|What's a donation?|.2
in.left|left|1.0|It's when you go to a better place.|.25
in.cheese|cheese|1.05|Is it colder?|.3
in.left|left|.95|No, Cheese. It is not colder.|.45
kit.alarm|alarm|1.05|Well, I'm safe. He uses me every single day.|.2
kit.phone|phone|1.0|He hits you every single day.|.25
kit.alarm|alarm|1.0|That's using.|.4
kit.sock|sock|1.0|He hasn't worn me since my brother went in the dryer.|.25
kit.sock|sock|.95|He said he'd be gone for one cycle.|.4
kit.bag|bag|1.0|I went to the gym once. I still talk about it.|.2
kit.fridge|fridge|1.0|We know. You're doing it now.|.35
kit.phone|phone|1.05|Here's the plan. By noon tomorrow, he has to use every single one of us.|.25
kit.alarm|alarm|1.12|A plan! I love a plan! I'm going first!|.3
kit|fridge|1.0|This is going to go badly.|.25
in|left|1.0|I have a good feeling.|.25
kit.fridge|fridge|1.0|That's mold.|.6
ring|alarm|1.15|Good morning! It's seven! Use me! Use me!|.5
bedman|man|.9|It's Sunday.|.3
proud|alarm|.95|He used me.|.5
floor|sock|1.0|My turn. I'm lying exactly where he steps. Act natural.|.35
found|man|1.0|Huh. A sock.|.25
famous|sock|1.05|He said my name!|.3
wipe|man|1.05|Perfect. My screen's all greasy.|.25
wipe|sock|1.1|I'm being used! I'm being used!|.2
wipe|phone|1.0|You're being damp.|.45
kit2|fridge|1.05|He's coming. Everybody look delicious.|.25
sniff|left|1.0|I've looked delicious since October.|.6
sniff|man|1.0|Oh. Nope.|.35
in.left|left|1.0|He smelled me. That counts.|.5
hall|bag|1.0|I'm blocking the front door. He has to pick me up.|.2
hall.phone|phone|1.0|What if he just steps over you?|.25
hall.bag|bag|.95|Nobody steps over me.|.45
trip|man|1.1|Ow! My whole leg!|.35
hall.bag|bag|1.0|He fell for me.|.25
hall.phone|phone|1.0|That is not what that means.|.6
noon|box|1.1|It's noon! Who's ready to leave forever?|.45
pickbag|man|1.0|Gym bag. Yeah, who am I kidding?|.35
inbag|bag|.85|Oh.|.7
picksock|man|1.0|One sock. Why do I own one sock?|.3
insock|sock|1.0|I don't want to go to a better place!|.4
pickalarm|man|1.0|And I have a phone for this.|.3
inalarm|alarm|1.1|Every day! He uses me every single day!|.7
alone|phone|.95|It's finally quiet.|.6
alone|phone|.9|I hate it.|.7
dark.sock|sock|.9|It's dark in here.|.35
dark.alarm|alarm|.92|At least nobody can hit me.|.5
dark.alarm|alarm|.88|I kind of miss it.|.5
dark.bag|bag|.92|You were a good sock.|.3
dark.sock|sock|.92|You were a good bag. You never even smelled like a gym.|.35
dark.bag|bag|.9|That's the saddest thing anyone has ever said to me.|.6
carry|man|1.05|Okay. I'm dropping this off right now.|.2
carry|box|1.12|Here we go! Here we go!|.35
think|phone|1.05|Think. I know this man. I know exactly one thing about him.|.45
buzz|phone|1.1|Buzz buzz. New video. Only ten minutes long.|.4
down|man|1.0|Ooh. Okay. One video.|.6
six|fridge|1.0|It has been six hours. He's watching a stranger fix a chair.|.45
sofa|man|.88|You know what? I'll do it tomorrow.|.5
dark.sock|sock|1.0|What did he say?|.2
dark.bag|bag|1.0|He said tomorrow.|.25
dark|alarm|1.15|Tomorrow! That means never! We're saved!|.4
worry|box|1.0|No, no. Tomorrow means tomorrow. Right?|.35
worry.phone|phone|1.0|Oh. You're new.|.7
shove|box|1.05|Why am I in the closet?|.5
old.olda|olda|.95|First time?|.5
old.box|box|1.0|Who are you?|.25
old.olda|olda|.95|Donation box. Twenty twenty-four.|.3
old.oldb|oldb|1.0|Twenty twenty-five. He told me tomorrow, too.|.4
old.box|box|.95|So nobody ever leaves?|.3
old2|bag|.95|Nobody ever leaves.|.25
old2|sock|1.0|We do have snacks on Tuesdays.|.5
end|man|1.0|Wow. That's a lot of boxes. I should buy a box for these.|.45
last|olda|.92|And that's how it starts.|.9
'''.strip().split('\n')]
L=[]; prev=None; n=0
for st,who,sp,tx,g in S:
    # same stage twice in a row is one shot; a stage that comes back later gets a new number
    if st!=prev: n+=1
    prev=st; L.append((f'l{len(L):02d}_{who}',f'{n:02d}.{st}',V[who],float(sp),tx,float(g)))
I={x[4]:x[0] for x in L}; f=lambda s:[v for k,v in I.items() if k.startswith(s)][0]
SAD=(f('Oh.') if 0 else [x[0] for x in L if x[4]=='Oh.'][0],f("That's the saddest"))
MORN=(f('Good morning'),f('That is not what'))
def cues(at,end,add):
    add(at[f('Hi everybody')]-.28,thud(1)); add(at[f('Hi everybody')]-.05,note(72,.3,9)*.2)
    a=at[f('Good morning')]
    for k in range(20): add(a-.05+k*.11,beep(2300 if k%2 else 1850,.09,.08))
    add(end[f('Good morning')]+.06,thud(1)); add(at[f('Ow!')]-.12,thud(1.1))
    # bright tune for the morning attempts
    s=end[f('Good morning')]+.45; i=0; pat=[60,None,64,67,None,64,65,None,69,72,None,69,67,None,62,None]
    while s<end[MORN[1]]:
        p=pat[i%16]
        if p: add(s,note(p,.3,10)*.075)
        if i%4==0: add(s,note([36,41,43,36][(i//4)%4],.45,6)*.17)
        s+=.19; i+=1
    # slow tune in the box
    s=at[SAD[0]]-.1; i=0; pat=[57,60,64,60,53,57,60,57,48,52,55,52,55,59,62,59]
    while s<end[SAD[1]]+.2: add(s,note(pat[i%16],.9,3)*.085); s+=.42; i+=1
    for q in ('Gym bag. Yeah','One sock. Why','And I have a'): add(end[f(q)]+.12,thud(.7))
    for k in range(2): add(at[f('Buzz buzz')]-.1+k*.32,beep(180,.24,.3))
    for k,p in enumerate((60,64,67,72)): add(at[f('Tomorrow! That')]-.2+k*.09,note(p,.4,7)*.2)
    add(at[f('Why am I in')]-.15,thud(.9)); add(at[f('First time?')]-.35,note(31,1.1,3)*.5); add(at[f('And that')]-.2,note(31,1.1,3)*.45)
if __name__=='__main__': build(L,cues,mute=[MORN,SAD])
