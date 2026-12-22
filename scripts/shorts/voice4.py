import sys,json,numpy as np,soundfile as sf
from supertonic import TTS
from scipy.signal import resample_poly
V={'n':('M1',.98),'q':('M2',.95),'a':('F1',.98),'b':('M4',.98),'c':('F2',1.0),'d':('M5',.98)}
E={'4':[('q','다른 의견 있습니까?'),
('n','회의실이 조용합니다. 다들 동의한 걸까요?'),
('n','아닙니다. 말하기가 불편한 겁니다.'),
('n','구글이 백팔십 개가 넘는 팀을 분석했습니다.'),
('n','잘하는 팀의 조건 다섯 가지 중, 가장 중요한 건 심리적 안전감이었습니다.'),
('n','말해도 괜찮다는, 팀의 믿음입니다.'),
('n','그러니 팀장이 바꿀 건, 질문 하나입니다.'),
('n','다른 의견 있습니까, 대신.'),
('q','이 계획에서, 가장 걱정되는 점은 뭡니까?'),
('n','다음 회의에서, 바로 써 보세요.')]}
t=TTS(auto_download=True)
from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8')
for e,L in E.items():
    out=[]
    for i,(w,x) in enumerate(L):
        a=np.asarray(t.synthesize(x,voice_style=t.get_voice_style(voice_name=V[w][0]),lang='ko',speed=V[w][1],total_steps=12)[0]).squeeze(); sr=t.sample_rate
        k=np.where(np.abs(a)>.012)[0]; a=a[max(0,k[0]-int(.03*sr)):k[-1]+int(.09*sr)]; a=np.clip(a/np.sqrt(np.mean(a**2))*.09,-.97,.97)
        sf.write(f'e{e}/tts/{i}.wav',a,sr); out.append({'w':w,'x':x,'d':round(len(a)/sr,3)})
        s,_=m.transcribe(resample_poly(a,160,441).astype(np.float32),language='ko'); print(e,i,round(len(a)/sr,2),x,'→',' '.join(q.text for q in s))
    json.dump(out,open(f'e{e}/lines.json','w'),ensure_ascii=False); print(sum(o['d'] for o in out))
