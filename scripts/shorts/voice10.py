import sys,json,numpy as np,soundfile as sf
from supertonic import TTS
from scipy.signal import resample_poly
V={'t':('M2',1.0),'s':('F1',1.05)}
L=[('t','자, 편하게 얘기해 봐요.'),
('t','아, 이거 급한 거 아니에요.'),
('t','음, 한번 고민해 볼게요.'),
('t','그건 다음 주에 얘기합시다.'),
('s','넵! 알겠습니다!')]
t=TTS(auto_download=True)
from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8')
out=[]
for i,(w,x) in enumerate(L):
    a=np.asarray(t.synthesize(x,voice_style=t.get_voice_style(voice_name=V[w][0]),lang='ko',speed=V[w][1],total_steps=12)[0]).squeeze(); sr=t.sample_rate
    k=np.where(np.abs(a)>.012)[0]; a=a[max(0,k[0]-int(.03*sr)):k[-1]+int(.09*sr)]; a=np.clip(a/np.sqrt(np.mean(a**2))*.09,-.97,.97)
    sf.write(f'e10/tts/{i}.wav',a,sr); out.append({'w':w,'x':x,'d':round(len(a)/sr,3)})
    s,_=m.transcribe(resample_poly(a,160,441).astype(np.float32),language='ko'); print(i,round(len(a)/sr,2),x,'→',' '.join(q.text for q in s))
json.dump(out,open('e10/lines.json','w'),ensure_ascii=False); print(sum(o['d'] for o in out))
