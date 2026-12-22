import sys,json,numpy as np,soundfile as sf
from supertonic import TTS
from scipy.signal import resample_poly
V={'n':('M1',.98),'q':('M2',.95),'a':('F1',.98),'b':('M4',.98),'c':('F2',1.0),'d':('M5',.98)}
E={'6':[('n','자소서에 이 문장, 아직 쓰고 있나요?'),
('a','열정을 가지고, 최선을 다했습니다.'),
('n','면접관은 하루에 수십 개의 자소서를 읽습니다. 이런 문장은, 그냥 넘어갑니다.'),
('n','추상적인 말을, 행동과 숫자로 바꾸세요.'),
('a','열정 대신, 3개월간 도서관에서 파이썬을 독학했습니다.'),
('a','소통하는 리더십 대신, 30명의 의견을 표 하나로 정리해, 2주 동안 막힌 회의를 하루 만에 풀었습니다.'),
('n','많이 대신 30명. 크게 대신, 40퍼센트.'),
('n','멋진 말 말고, 면접에서 설명할 수 있는 내 말로 쓰세요.')]}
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
