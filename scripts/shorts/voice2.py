import sys,json,numpy as np,soundfile as sf
from supertonic import TTS
from scipy.signal import resample_poly
V={'n':('M1',.98),'q':('M2',.95),'a':('F1',.98),'b':('M4',.98),'c':('F2',1.0),'d':('M5',.98)}
E={'2':[('q','본인의 단점은 뭔가요?'),('a','제 단점은 완벽주의입니다.'),('b','완벽주의요.'),('c','저도 완벽주의입니다.'),('d','완벽주의가 단점입니다.'),
('n','면접관 노트에는 이렇게 적힙니다. 또 완벽주의.'),
('n','단점은 장점처럼 포장하는 자리가 아닙니다. 고치고 있는지를 보는 자리죠.'),
('n','그래서 순서는 이겁니다. 단점, 불편했던 순간, 지금 쓰는 방법.'),
('a','저는 부탁을 잘 거절하지 못합니다. 그러다 일정이 겹친 적이 있습니다.'),
('a','지금은 답하기 전에, 마감일부터 확인합니다.'),
('n','단점을 말했는데, 일하는 방식이 보입니다.')],
'3':[('n','면접이 끝나고, 면접관은 지원자를 이렇게 기억합니다.'),
('n','음, 누구였죠?'),
('n','마지막으로 하고 싶은 말. 여기서 다들 이렇게 끝냅니다.'),
('a','뽑아 주시면 열심히 하겠습니다. 감사합니다.'),
('n','나쁜 말은 아닌데, 이름표에 적을 말이 없습니다.'),
('n','새로운 이야기를 하지 마세요. 처음에 한 자기소개, 그 한 줄을 다시 말하세요.'),
('b','오늘 저를, 기록하는 사람이라고 소개했습니다.'),
('b','입사하면, 맡은 거래처 현황표부터 만들어 보여 드리겠습니다.'),
('n','이제 이 사람은, 기록하는 사람으로 남습니다.')]}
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
