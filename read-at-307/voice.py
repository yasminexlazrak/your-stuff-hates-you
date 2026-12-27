"""Free natural voices (Kyutai Pocket TTS). Makes several takes of a line, listens back with a speech recogniser, keeps the most accurate one."""
import os,re,difflib,glob,subprocess,tempfile,numpy as np,soundfile as sf
M=os.environ.get('R307_MODELS','/tmp/r307-models'); HERE=os.path.dirname(os.path.abspath(__file__)); SR=24000
VOICES={'nate':'p260_00000','drew':'8230_00000','cole':'1320_00000','mia':'p240_00000','june':'3575_00000','tess':'6829_00000'}   # first three male, last three female
_t=_a=None; _r={}
def load():
    global _t,_a
    import sherpa_onnx as so
    d=M+'/sherpa-onnx-pocket-tts-int8-2026-01-26/'; w=M+'/sherpa-onnx-whisper-base.en/base.en-'
    _t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(pocket=so.OfflineTtsPocketModelConfig(lm_flow=d+'lm_flow.int8.onnx',lm_main=d+'lm_main.int8.onnx',encoder=d+'encoder.onnx',decoder=d+'decoder.int8.onnx',text_conditioner=d+'text_conditioner.onnx',vocab_json=d+'vocab.json',token_scores_json=d+'token_scores.json'),num_threads=2)))
    _a=so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',num_threads=2)
NUM=dict(zip('0 1 2 3 4 5 6 7 8 9 10 11 12 20 30 41 ok'.split(),'zero one two three four five six seven eight nine ten eleven twelve twenty thirty fortyone okay'.split()))
def norm(s): return [NUM.get(w,w) for w in re.sub(r"[^a-z0-9 ]",'',s.lower().replace('forty one','fortyone').replace('-',' ')).split()]
def ref(v):
    if v not in _r: _r[v]=sf.read(_wav(v),dtype='float32')[0]
    return _r[v]
def _wav(v):
    f=f'/tmp/r307_{v}.wav'; subprocess.run(['ffmpeg','-y','-v','error','-i',f'{HERE}/voices/{VOICES[v]}.mp3','-ar','24000','-ac','1',f],check=True); return f
def say(text,voice,speed,log=print):
    import sherpa_onnx as so,sys
    if _t is None: load()
    best=None; want=norm(text)
    for k in range(5):
        g=so.GenerationConfig(); g.reference_audio=ref(voice); g.reference_sample_rate=SR; g.num_steps=6; g.extra['seed']=str(100+k*17)
        r=_t.generate(text,g); y=np.asarray(r.samples,'float32')
        i=np.where(np.abs(y)>.012)[0]
        if len(i)<1000: continue
        y=y[max(0,i[0]-480):i[-1]+1600]; s=_a.create_stream(); s.accept_waveform(SR,np.concatenate([np.zeros(4800,'float32'),y,np.zeros(9600,'float32')])); _a.decode_stream(s); got=norm(s.result.text)
        q=difflib.SequenceMatcher(None,' '.join(want),' '.join(got)).ratio(); rate=len(y)/SR/max(2,len(' '.join(want))); q-=.4*max(0,rate-.13)*10
        if best is None or q>best[0]: best=(q,y,s.result.text)
        if q>.96: break
    q,y,t=best
    if q<.8: log(f'  CHECK LINE "{text}" heard as "{t.strip()}" ({q:.2f})',flush=True)
    a=f'/tmp/r307_{os.getpid()}.wav'; sf.write(a,y,SR); b=a+'.o.wav'; subprocess.run(['ffmpeg','-y','-v','error','-i',a,'-af',f'atempo={speed}',b],check=True); y=sf.read(b,dtype='float32')[0]
    y=y*0.13/np.sqrt((y[np.abs(y)>.02]**2).mean()); y[-600:]*=np.linspace(1,0,600); return y
