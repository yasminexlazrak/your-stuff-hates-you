"""Free natural quiz-host voice. Uses ../read-at-307/voice.py (Kyutai Pocket TTS, which listens back and keeps the clearest take)."""
import os,sys,hashlib,subprocess,importlib.util,soundfile as sf
HERE=os.path.dirname(os.path.abspath(__file__)); C='/tmp/glow-voice'; os.makedirs(C,exist_ok=True); _v=None; SR=44100
WORDS='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TENS='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def num(n): n=int(n); return WORDS[n] if n<20 else TENS[n//10]+('' if n%10==0 else '-'+WORDS[n%10]) if n<100 else str(n)
def nice(t):
    """Screen text in capitals -> a sentence"""
    import re
    t=re.sub(r'\d+',lambda m:num(m[0]),t.strip().lower()); t=re.sub(r"\bi\b","I",t); t=t[:1].upper()+t[1:]; return t if t[-1] in '.!?' else t+'!'
def many(n):
    n=n.replace('-face','').replace('-',' ')
    if n.endswith('fish') or n in('sheep','deer','squid','shrimp'): return n
    if n in('goose','mouse'): return {'goose':'geese','mouse':'mice'}[n]
    if n.endswith('s') and not n.endswith('ss'): return n
    if n=='wolf': return 'wolves'
    if n.endswith('man'): return n[:-3]+'men'
    return n[:-1]+'ies' if n[-1]=='y' and n[-2] not in 'aeiou' else n+'es' if n.endswith(('ss','sh','ch','x')) else n+'s'
def an(x): return x if x.endswith('s') and not x.endswith('ss') else ('an ' if x[0] in 'aeiou' else 'a ')+x
def best(*texts):
    """Says the first wording that the speech recogniser hears correctly. Returns (words, sound)."""
    for t in texts:
        y=say(t)
        if not os.path.exists(path(t)+'.bad'): return t,y
    print('  CHECK LINE',texts,'heard as',open(path(texts[0])+'.bad').read(),flush=True); return texts[0],say(texts[0])
def path(text,who='mia',speed=1.05): return f'{C}/{hashlib.md5(f"{text}|{who}|{speed}".encode()).hexdigest()}.wav'
def say(text,who='mia',speed=1.05):
    """Returns the sound (mono, 44100). Made once, then kept. A .bad file beside it means it was misheard."""
    global _v
    f=path(text,who,speed)
    if not os.path.exists(f):
        if _v is None: sp=importlib.util.spec_from_file_location('host_voice',HERE+'/../read-at-307/voice.py'); _v=importlib.util.module_from_spec(sp); sp.loader.exec_module(_v); _v.NUM.update({str(i):num(i).replace('-',' ') for i in range(100)})
        sf.write(f+'.a.wav',_v.say(text,who,speed,log=lambda m,**k:open(f+'.bad','w').write(m)),_v.SR); subprocess.run(['ffmpeg','-y','-v','error','-i',f+'.a.wav','-ar',str(SR),'-ac','1',f+'.b.wav'],check=True); os.replace(f+'.b.wav',f); os.remove(f+'.a.wav')
    return sf.read(f,dtype='float32')[0]
