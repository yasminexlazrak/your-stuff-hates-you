"""Glow Guess maker.  python3 make.py episodes/NNN-slug.json [check | voice | preview 3,20,45]
Reads one episode file, checks it, and renders videos/NNN-slug.mp4 (plus a thumbnail for long ones)."""
import sys,json,os,glob,re,speak
from games import *
E=json.load(open(sys.argv[1])); ID=os.path.basename(sys.argv[1])[:-5]; LONG=E['shape']=='long'; RAIN=E.get('rain',["star","red-heart","doughnut","rocket","pizza","unicorn","rainbow","lollipop","crown","gem-stone","party-popper","strawberry"])
def answers(ep):
    out=[]
    for r in ep['rounds']:
        for q in r['items']:
            k=r['type']; out.append({'rebus':lambda:q[0],'odd':lambda:' '.join(sorted(q[:2])),'memory':lambda:' '.join(sorted(q[0])),'math':lambda:json.dumps(q[0]),'next':lambda:json.dumps(q[0]+[q[1]]),'count':lambda:q[0]+str(q[2]),'pick':lambda:' '.join(sorted((q[1],q[3]))),'shadow':lambda:q[0],'follow':lambda:f'{q[0]} {q[1]} {q[2]}'}[k]()+'|'+k)
    return out
def ev(x): return eval(x.replace('x','*').replace('÷','/'),{'__builtins__':{}})
def check():
    bad=[]; names=set(RAIN)
    for r in E['rounds']:
        names|=set(r.get('icons',[])); k=r['type']
        for q in r['items']:
            if k=='rebus': names|=set(q[1]); 2<=len(q[1])<=3 or bad.append(f'{q[0]}: use 2 or 3 emojis')
            if k=='odd': names|=set(q[:2]); q[2]>=3 or bad.append('odd needs 3+ columns')
            if k=='memory': names|=set(q[0]); 0<=q[1]<len(q[0])<=(8 if LONG else 9) or bad.append(f'memory index/size {q}')
            if k=='next': names|=set(q[0])|set(q[1]); (len(q[1])==3 and len(set(q[1]))==3) or bad.append(f'next needs 3 different options {q}')
            if k=='count': names|={q[0],*q[1]}; q[0] in q[1] and bad.append('count: target is also in the others'); q[2]<q[3]*q[4] or bad.append('count too big')
            if k=='pick': names|={q[0],q[2]}
            if k=='shadow': names.add(q[0])
            if k=='follow': names|=set(q[:2]); (3<=q[2]<=5 and q[3]>=3 and q[4]>=.28) or bad.append(f'follow: 3 to 5 covers, 3+ swaps, .28+ seconds a swap {q}')
            if k=='math':
                em=sorted({t for row in q[0] for t in row if t in ICONS}); q[0][-1][-1]=='?' or bad.append('math: last row must end in ?'); sols=set()
                for t in (t for row in q[0] for t in row if t not in ICONS): re.fullmatch(r'[-+x=?÷0-9]+',t) or bad.append(f'math: unknown token {t}')
                import itertools
                for v in itertools.product(range(0,31),repeat=len(em)):
                    d=dict(zip(em,map(str,v))); f=lambda row:ev(' '.join(d.get(t,t) for t in row[:-2]))
                    try:
                        if all(abs(f(row)-int(row[-1]))<1e-9 for row in q[0][:-1]): sols.add(round(f(q[0][-1]),6))
                    except ZeroDivisionError: pass
                len(sols)==1 and float(q[1])==next(iter(sols)) or bad.append(f'math: answer {q[1]} but solutions are {sorted(sols)[:5]}')
    bad+=[f'no emoji called {n}' for n in sorted(names) if n not in ICONS]
    mine=answers(E); used={}
    for f in glob.glob('episodes/*.json'):
        if os.path.basename(f)[:-5]!=ID: used.update({a:os.path.basename(f) for a in answers(json.load(open(f)))})
    bad+=[f'already used in {used[a]}: {a}' for a in mine if a in used]+[f'twice in this video: {a}' for a in set(mine) if mine.count(a)>1]
    return bad
bad=check()
if bad: print('FIX THESE:\n'+'\n'.join(bad)); sys.exit(1)
if len(sys.argv)>2 and sys.argv[2]=='check': print('ok',len(answers(E)),'puzzles'); sys.exit()
def rain(s,fr,t):
    for i in range(14): u=(i*.618%1); x=(u*.30 if i%2 else 1-u*.30)*s.W; y=((i*.37+t*.16*(1+(i%3)*.3))%1.25-.12)*s.H; put(fr,s.E(RAIN[i%len(RAIN)],120),x,y,1,.95,rot=25*math.sin(t*1.6+i))
def vo(s,at,*texts):
    """The host says the first clear wording at that second. Returns when it ends."""
    w,y=speak.best(*texts); s.vo.append((at,y)); said.append((round(at,1),w)); return at+len(y)/speak.SR
said=[]; SPOT=['There it is!','Did you spot it?','Right there!','Got it?']; turn=lambda n,*x:x[n%len(x)]
def scene(s,r,q,l,n):
    k=r['type']; pal=r.get('pal','candy'); t0=s.t; rev={'rebus':1.8 if LONG else 1.4,'odd':2.0 if LONG else 1.5,'memory':2.0 if LONG else 1.5,'math':2.2,'next':2.0,'count':2.4,'shadow':1.9,'pick':.35,'follow':2.0}[k]
    T=s.SHOW+q[3]*q[4]+q[5] if k=='follow' else q[2]+q[3] if k=='memory' else q[2] if k=='math' else q[-1]; m=int(n.split()[0]); low=lambda x:speak.nice(x)[:-1].lower()
    if k=='pick': vo(s,t0+.25,speak.nice(q[1])[:-1]+', or '+low(q[3])+'?')
    if k=='count': X=speak.many(q[0]); vo(s,t0+.15,turn(m,f'Okay, how many {X}?',f'How many {X} can you see?',f'Quick, count the {X}!',f'Now, how many {X}?'),f'How many {X}?')
    if k=='memory': vo(s,t0+.15,turn(m,'Okay, look closely.','Remember these!','Ready? Take a good look.','Now try to remember these.')); vo(s,t0+q[2]+.1,turn(m,"What's missing?","So, what's gone?",'Which one disappeared?'))
    if k=='follow': X=low(q[0].replace('-face','').replace('-',' ')); vo(s,t0+.15,turn(m,f'Follow the {X}!',f'Watch the {X}!',f'Eyes on the {X}!'),f'Follow the {X}.'); vo(s,t0+T-q[5]+.05,turn(m,'Where is it now?','Okay, where is it?','So, where did it go?'),'Where is it?')
    A={'rebus':lambda:(speak.nice(q[0]),f'The answer is {low(q[0])}.',f"It's {low(q[0])}!"),'shadow':lambda:(turn(m,f"It's {speak.an(low(q[1]))}!",speak.nice(q[1]),f"Yep, {speak.an(low(q[1]))}!"),f'That is {speak.an(low(q[1]))}!',f'The answer is {low(q[1])}.'),'odd':lambda:(SPOT[m%4],),
       'memory':lambda:(lambda x:(turn(m,f"It's the {x}!",f'It was the {x}!',f'The {x} is gone!'),f'The answer is {x}.'))(q[0][q[1]].replace('-face','').replace('-',' ')),'math':lambda:(turn(m,f"It's {speak.num(q[1])}!",f'The answer is {speak.num(q[1])}!',f'That makes {speak.num(q[1])}!'),f'The answer is {speak.num(q[1])}.'),'next':lambda:(turn(m,f"It's {'ABC'[q[2]]}!",f"The answer is {'ABC'[q[2]]}!"),f"The answer is {'ABC'[q[2]]}."),
       'follow':lambda:(lambda x:(turn(m,f"It's {x}!",f'The answer is {x}!'),f'The answer is {x}.'))('ABCDE'[follow_plan(*q[:4])[2]]),
       'count':lambda:(turn(m,f'It was {speak.num(q[2])}!',f'There are {speak.num(q[2])} {speak.many(q[0])}!',f'{speak.num(q[2]).capitalize()} {speak.many(q[0])}!'),f'{speak.num(q[2]).capitalize()} {speak.many(q[0])}!',f'The answer is {speak.num(q[2])}.')}.get(k)
    if A: rev=max(rev,vo(s,t0+T+.22,*A())-t0-T+.3)
    if k=='rebus': s.rebus(q[0],q[1],q[2],l,n,pal,rev)
    elif k=='odd': s.odd(q[0],q[1],q[2],q[3],q[4],l,n,pal,rev)
    elif k=='memory': s.memory(q[0],q[1],l if LONG else '',n if LONG else '',pal,q[2],q[3],rev)
    elif k=='math': s.math(q[0],str(q[1]),q[2],l,n,pal,rev)
    elif k=='next': s.next(q[0],q[1],q[2],q[3],l,n,pal,rev)
    elif k=='count': s.count(q[0],q[1],q[2],q[3],q[4],q[5],l,n,pal,rev)
    elif k=='pick': s.pick(q[0],q[1],q[2],q[3],q[4],l,n,pal)
    elif k=='follow': s.follow(q[0],q[1],q[2],q[3],q[4],q[5],l,n,pal,rev)
    elif k=='shadow': s.shadow(q[0],q[1],q[2],l,n,pal,rev)
with Maker() as m:
    s=Games(*((1920,1080) if LONG else (1080,1920)),m); W,H=s.W,s.H; tot=len(answers(E)); n=0; songs=[(0,0)]; chap=[]; a,b=E['hook'][:2]
    if LONG:
        A=s.big(a,150,INK); B=s.big(b,280,INK); Cc=s.pill(E['hook'][2],74,'grape')
        def op(fr,t): rain(s,fr,t); put(fr,A,W/2,H*.25,back(t/.35)*s.fit(A,W*.9)); put(fr,B,W/2,H*.52,back((t-.25)/.4)*(1+.03*math.sin(t*6))*s.fit(B,W*.9)); put(fr,Cc,W/2,H*.82,back((t-.6)/.4))
        d0=max(3.8,vo(s,.5,speak.nice(a)+' '+speak.nice(b),speak.nice(b))+.4); s.add(d0,'candy',op,[(0,'intro',1)]); chap.append((0,E['title']))
    else:
        A=s.big(a,150,INK); B=s.big(b,190,INK); ic=E['rounds'][0]['icons'][:4]; du=max(1.8,vo(s,.1,E.get('say_hook') or speak.nice(a+' '+b))+.3)
        def hk(fr,t):
            o=1-ease((t-du+.2)/.2)
            for i,x in enumerate(ic): put(fr,s.E(x,300),W*(.27 if i%2==0 else .73),H*(.24 if i<2 else .72)+14*math.sin(t*6+i),(.85+.15*back(t/.3))*o,rot=9*math.sin(t*5+i))
            put(fr,A,W/2,H*.40,(.8+.2*back(t/.3))*s.fit(A,W*.92)*o); put(fr,B,W/2,H*.52,(.8+.2*back((t-.1)/.3))*s.fit(B,W*.92)*o)
        s.add(du,E['rounds'][0].get('pal','candy'),hk,[(0,'intro',.9)])
    for i,r in enumerate(E['rounds']):
        if LONG:
            if i: songs.append((s.t,i%3))
            no='FINAL ROUND' if i==len(E['rounds'])-1 else f'ROUND {i+1}'; chap.append((s.t,f'{no.title()}: {r["title"].title()}')); s.intro(no,r['title'],r['sub'],r.get('pal','candy'),r['icons'],max(2.8,vo(s,s.t+.3,speak.nice(no)[:-1]+'. '+speak.nice(r['title']),speak.nice(r['title']))-s.t+.4))
        for q in r['items']: n+=1; scene(s,r,q,r['label'],f'{n} / {tot}')
    if LONG:
        T1=s.big('WHAT DID YOU SCORE?',140,INK); c=[0,tot//3,2*tot//3,tot-4]; rk=E.get('ranks',['WARMING UP','SHARP','EMOJI GENIUS','LEGEND']); Rw=[(s.pill(f'{c[i]+(i>0)} - {(c+[tot])[i+1]}   {rk[i]}',84,'candy'),e) for i,e in enumerate(('fire','eyes','brain','crown'))]; songs.append((s.t,0))
        def sc(fr,t):
            put(fr,T1,W/2,H*.13,back(t/.35))
            for i,(p,e) in enumerate(Rw): z=back((t-.5-i*.35)/.35); put(fr,p,W/2+60,H*(.33+i*.17),z); put(fr,s.E(e,170),W/2+60-(p.shape[1]-92)/2-90,H*(.33+i*.17),z,rot=6*math.sin(t*4+i))
        vo(s,s.t+.3,'What did you score?'); s.add(6,'gold',sc,[(0,'win',1)]+[(.5+i*.35,'pop',.7) for i in range(4)]); E1=s.big('COMMENT YOUR SCORE!',120,INK); E2=s.pill('NEW GAMES EVERY DAY',70,'grape')
        def en(fr,t): rain(s,fr,t); put(fr,E1,W/2,H*.14,back(t/.35)); put(fr,E2,W/2,H*.90,back((t-.3)/.35))
        vo(s,s.t+.3,'Comment your score!','Tell me your score!'); s.add(9,'candy',en,[(0,'whoosh',.8)])
    else:
        A2=s.big(E['end'],120,INK); B2=s.pill('NEW GAMES EVERY DAY',72,'candy')
        def en(fr,t): put(fr,s.E(E.get('end_icon','trophy'),420),W/2,H*.30,back(t/.35),rot=6*math.sin(t*5)); put(fr,A2,W/2,H*.50,back((t-.1)/.35)*s.fit(A2,W*.92)); put(fr,B2,W/2,H*.62,back((t-.25)/.35))
        s.add(max(2.0,vo(s,s.t+.2,speak.nice(E['end']))-s.t+.4),'candy',en,[(0,'win',1)])
    print(ID,round(s.t,1),'seconds',tot,'puzzles')
    if LONG: open(f'episodes/{ID}.chapters.txt','w').write('\n'.join(f'{int(t)//60}:{int(t)%60:02d} {x}' for t,x in chap)+'\n')
    if sys.argv[2:]==['voice']:
        [print(*x) for x in said]; [audio.make_song(ID+str(k),f'song{k}.wav') for k in range(3 if LONG else 1)]; s.render(ID,songs,sound=True); print('sound in',ID+'.wav'); sys.exit()
    if len(sys.argv)>2: s.render(ID,songs,preview=[float(x) for x in sys.argv[3].split(',')]); sys.exit()
    os.makedirs('videos',exist_ok=True)
    for k in range(3 if LONG else 1): audio.make_song(ID+str(k),f'song{k}.wav')
    s.render(ID+'.mp4',songs); os.replace(ID+'.mp4','videos/'+ID+'.mp4'); [os.remove(f) for f in glob.glob('part_'+ID+'*')+[ID+'.mp4.wav']]
    if LONG: os.system(f'ffmpeg -y -v error -ss 3 -i videos/{ID}.mp4 -frames:v 1 -vf scale=1280:-1 -q:v 3 videos/{ID}.jpg')
