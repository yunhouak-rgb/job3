import sys,json,numpy as np,soundfile as sf
from supertonic import TTS
from scipy.signal import resample_poly
V={'n':('M1',.98),'a':('F1',.98)}
L=[('a','자소서를 열 번 고쳤는데, 또 떨어졌어요.'),
('n','막힌 곳이, 자소서가 아닐 수 있습니다.'),
('n','취업 준비는 다섯 칸입니다.'),
('n','자기 이해. 기업과 직무. 자소서. 면접. 그리고 멘탈.'),
('n','한 칸이 비어 있으면, 나머지를 아무리 채워도 같은 데서 막힙니다.'),
('n','고치기 전에, 어디가 비었는지부터 보세요.'),
('n','사십 문항, 십 분이면 점수와 먼저 채울 칸이 나옵니다.'),
('n','취업 준비도 진단, 프로필 링크에 있습니다.')]
t=TTS(auto_download=True)
from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8')
out=[]
for i,(w,x) in enumerate(L):
    a=np.asarray(t.synthesize(x,voice_style=t.get_voice_style(voice_name=V[w][0]),lang='ko',speed=V[w][1],total_steps=12)[0]).squeeze(); sr=t.sample_rate
    k=np.where(np.abs(a)>.012)[0]; a=a[max(0,k[0]-int(.03*sr)):k[-1]+int(.09*sr)]; a=np.clip(a/np.sqrt(np.mean(a**2))*.09,-.97,.97)
    sf.write(f'e7/tts/{i}.wav',a,sr); out.append({'w':w,'x':x,'d':round(len(a)/sr,3)})
    s,_=m.transcribe(resample_poly(a,160,441).astype(np.float32),language='ko'); print(i,round(len(a)/sr,2),x,'→',' '.join(q.text for q in s))
json.dump(out,open('e7/lines.json','w'),ensure_ascii=False); print(sum(o['d'] for o in out))
