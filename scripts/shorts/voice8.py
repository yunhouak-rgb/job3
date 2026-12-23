import sys,json,numpy as np,soundfile as sf
from supertonic import TTS
from scipy.signal import resample_poly
V={'n':('M1',.98),'a':('F1',.98)}
L=[('n','내 취업 준비, 지금 몇 점일까요?'),
('n','가입 없이, 사십 문항에 답하면 됩니다.'),
('n','문항마다 지금 내 상태에 가까운 답을 고르면 끝.'),
('n','오 분에서 십 분이면 결과가 바로 나옵니다.'),
('n','점수와 등급, 다음 등급까지 몇 점 남았는지 보여 주고.'),
('n','다섯 영역 중 어디가 강하고, 어디부터 채울지 짚어 줍니다.'),
('n','가장 약한 영역의 원인과 지금 할 일까지, 무료로 확인할 수 있습니다.'),
('n','취업 준비도 진단, 프로필 링크에 있습니다.')]
t=TTS(auto_download=True)
from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8')
out=[]
for i,(w,x) in enumerate(L):
    a=np.asarray(t.synthesize(x,voice_style=t.get_voice_style(voice_name=V[w][0]),lang='ko',speed=V[w][1],total_steps=12)[0]).squeeze(); sr=t.sample_rate
    k=np.where(np.abs(a)>.012)[0]; a=a[max(0,k[0]-int(.03*sr)):k[-1]+int(.09*sr)]; a=np.clip(a/np.sqrt(np.mean(a**2))*.09,-.97,.97)
    sf.write(f'e8/tts/{i}.wav',a,sr); out.append({'w':w,'x':x,'d':round(len(a)/sr,3)})
    s,_=m.transcribe(resample_poly(a,160,441).astype(np.float32),language='ko'); print(i,round(len(a)/sr,2),x,'→',' '.join(q.text for q in s))
json.dump(out,open('e8/lines.json','w'),ensure_ascii=False); print(sum(o['d'] for o in out))
