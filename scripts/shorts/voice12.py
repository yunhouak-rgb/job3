import sys,json,numpy as np,soundfile as sf
from supertonic import TTS
from scipy.signal import resample_poly
V={'f':('F1',1.0),'n':('M1',.95)}
L=[('f','오늘은 진짜 말한다. 연차 쓴다고.'),
('f','혹시 괜찮으시면… 아니야. 쓰겠습니다… 이건 너무 세.'),
('f','에라, 모르겠다. 전송!'),
('f','읽었다. 근데… 답이 없어.'),
('f','내가 뭘 잘못했나? 지금 바쁜 시기였나? 설마 찍혔나?'),
('f','살았다…'),
('f','…네?'),
('n','여러분 회사도 이래요?')]
t=TTS(auto_download=True)
from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8')
out=[]
for i,(w,x) in enumerate(L):
    a=np.asarray(t.synthesize(x,voice_style=t.get_voice_style(voice_name=V[w][0]),lang='ko',speed=V[w][1],total_steps=12)[0]).squeeze(); sr=t.sample_rate
    k=np.where(np.abs(a)>.012)[0]; a=a[max(0,k[0]-int(.03*sr)):k[-1]+int(.09*sr)]; a=np.clip(a/np.sqrt(np.mean(a**2))*.09,-.97,.97)
    sf.write(f'e12/tts/{i}.wav',a,sr); out.append({'w':w,'x':x,'d':round(len(a)/sr,3)})
    s,_=m.transcribe(resample_poly(a,160,441).astype(np.float32),language='ko'); print(i,round(len(a)/sr,2),x,'→',' '.join(q.text for q in s))
json.dump(out,open('e12/lines.json','w'),ensure_ascii=False); print(sum(o['d'] for o in out))
