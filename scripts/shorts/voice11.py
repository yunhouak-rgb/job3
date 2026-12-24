import sys,json,numpy as np,soundfile as sf
from supertonic import TTS
from scipy.signal import resample_poly
V={'n':('M1',.94)}
L=[('n','직원이 회사에 정이 떨어지는 순간.'),
('n','열심히 일한 사람보다, 정치 잘하는 사람이 승진할 때.'),
('n','성과는 상사의 몫, 실수는 부하의 몫일 때.'),
('n','능력 있는 동료가 떠나는데, 아무도 붙잡지 않을 때.'),
('n','불합리한 일을 이야기했는데, 예민한 사람이 될 때.'),
('n','회사의 어려움은 함께 나누고, 성과는 함께 나누지 않을 때.'),
('n','직원은 하루아침에 회사를 떠나지 않습니다.')]
t=TTS(auto_download=True)
from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8')
out=[]
for i,(w,x) in enumerate(L):
    a=np.asarray(t.synthesize(x,voice_style=t.get_voice_style(voice_name=V[w][0]),lang='ko',speed=V[w][1],total_steps=12)[0]).squeeze(); sr=t.sample_rate
    k=np.where(np.abs(a)>.012)[0]; a=a[max(0,k[0]-int(.03*sr)):k[-1]+int(.09*sr)]; a=np.clip(a/np.sqrt(np.mean(a**2))*.09,-.97,.97)
    sf.write(f'e11/tts/{i}.wav',a,sr); out.append({'w':w,'x':x,'d':round(len(a)/sr,3)})
    s,_=m.transcribe(resample_poly(a,160,441).astype(np.float32),language='ko'); print(i,round(len(a)/sr,2),x,'→',' '.join(q.text for q in s))
json.dump(out,open('e11/lines.json','w'),ensure_ascii=False); print(sum(o['d'] for o in out))
