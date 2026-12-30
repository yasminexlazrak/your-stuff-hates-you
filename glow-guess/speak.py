"""Free quiz-host voice: Supertonic 3 (runs here, no account). Says each line up to 5 times, listens back with a speech recogniser and keeps the clearest.
VOICES: f1 to f5 are women, m1 to m5 are men. HOST is the channel's voice; every video uses the same one."""
import os,re,hashlib,difflib,numpy as np,soundfile as sf
HOST='f2'; SPEED=1.05; VOICES={f'{g}{i+1}':i+5*j for j,g in enumerate('fm') for i in range(5)}
M=os.environ.get('GLOW_MODELS','/tmp/glow-models'); C='/tmp/glow-voice'; os.makedirs(C,exist_ok=True); _t=_a=None; SR=44100
WORDS='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TENS='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def num(n): n=int(n); return WORDS[n] if n<20 else TENS[n//10]+('' if n%10==0 else '-'+WORDS[n%10]) if n<100 else str(n)
def nice(t):
    """Screen text in capitals -> a sentence"""
    import re
    t=re.sub(r'\d+',lambda m:num(m[0]),t.strip().lower()); t=re.sub(r"\bi\b","I",t); t=t[:1].upper()+t[1:]; return t if t[-1] in '.!?' else t+'!'
def many(n):
    n=n.replace('-face','').replace('-',' ')
    if n.endswith('fish') or n in('sheep','deer','squid','shrimp'): return n
    irr={'ewe':'sheep','goose':'geese','mouse':'mice','luggage':'suitcases','bus':'buses','minibus':'minibuses','cactus':'cactuses','octopus':'octopuses'}
    if n in irr: return irr[n]
    if n.endswith('s') and not n.endswith('ss'): return n
    if n=='wolf': return 'wolves'
    if n.endswith('man'): return n[:-3]+'men'
    return n[:-1]+'ies' if n[-1]=='y' and n[-2] not in 'aeiou' else n+'es' if n.endswith(('ss','sh','ch','x')) else n+'s'
def an(x): return x if x.endswith('s') and not x.endswith(('ss','us')) else ('an ' if x[0] in 'aeiou' else 'a ')+x
def best(*texts):
    """Says the first wording that the speech recogniser hears correctly. Returns (words, sound)."""
    for t in texts:
        y=say(t)
        if not os.path.exists(path(t)+'.bad'): return t,y
    print('  CHECK LINE',texts,'heard as',open(path(texts[0])+'.bad').read(),flush=True); return texts[0],say(texts[0])
def path(text): return f'{C}/{hashlib.md5(f"{text}|{HOST}|{SPEED}|s3".encode()).hexdigest()}.wav'
def load():
    global _t,_a
    import sherpa_onnx as so
    d=M+'/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'; w=M+'/sherpa-onnx-whisper-base.en/base.en-'
    _t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=d+'duration_predictor.int8.onnx',text_encoder=d+'text_encoder.int8.onnx',vector_estimator=d+'vector_estimator.int8.onnx',vocoder=d+'vocoder.int8.onnx',tts_json=d+'tts.json',unicode_indexer=d+'unicode_indexer.bin',voice_style=d+'voice.bin'),num_threads=2)))
    _a=so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',num_threads=2)
def norm(t): return ''.join(re.sub(r'[^a-z ]','',re.sub(r'\d+',lambda m:num(m[0]),t.lower()).replace('-',' ').replace('okay','ok').replace('all right','alright')).split())
def hear(y,sr):
    s=_a.create_stream(); s.accept_waveform(sr,np.concatenate([np.zeros(sr//5,'float32'),y,np.zeros(sr//2,'float32')])); _a.decode_stream(s); return s.result.text.strip()
def say(text):
    """Returns the sound (mono, 44100). Made once, then kept. A .bad file beside it means it was misheard."""
    f=path(text)
    if not os.path.exists(f):
        if _t is None: load()
        import sherpa_onnx as so
        top=None
        for k in range(5):
            g=so.GenerationConfig(); g.sid=VOICES[HOST]; g.num_steps=16; g.speed=SPEED; g.extra['lang']='en'; r=_t.generate(text,g); y=np.asarray(r.samples,'float32'); i=np.where(np.abs(y)>.01)[0]
            if len(i)<1000: continue
            y=y[max(0,i[0]-800):i[-1]+3000]; h=hear(y,r.sample_rate); q=difflib.SequenceMatcher(None,norm(text),norm(h)).ratio()
            if top is None or q>top[0]: top=(q,y,h)
            if q>.96: break
        q,y,h=top; y=y*.13/np.sqrt((y[np.abs(y)>.02]**2).mean()); y[-1200:]*=np.linspace(1,0,1200)
        if q<.85: open(f+'.bad','w').write(f'"{h}"')
        sf.write(f,y,SR)
    return sf.read(f,dtype='float32')[0]
