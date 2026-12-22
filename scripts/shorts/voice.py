from supertonic import TTS
import numpy as np, json, soundfile as sf
L=[('n','면접관이 아무것도 안 적는 답변이 있습니다.'),
('q','왜 우리 회사에 지원했나요?'),
('a','귀사의 비전에 공감했고, 함께 성장하고 싶어 지원했습니다.'),
('n','여기서 회사 이름만 바꿔 보세요.'),
('n','어디에 내도 말이 되죠? 그래서 적을 게 없습니다.'),
('n','딱 두 가지만 넣어 보세요. 이 회사가 하는 일 하나, 내가 해 본 일 하나.'),
('a','이 회사는 작은 매장에도 다음 날 납품합니다.'),
('a','저는 카페에서 일하며, 납품이 늦으면 어떤 일이 생기는지 겪어 봤습니다.'),
('n','이제 면접관이 적기 시작합니다. 더 물어볼 게 생겼거든요.'),
('n','면접에서 막힌 질문이 있다면, 프로필 링크에서 고쳐 보세요.')]
V={'n':('M1',0.98),'q':('M2',0.95),'a':('F1',0.98)}
t=TTS(auto_download=True); out=[]
for i,(w,x) in enumerate(L):
    wav,d=t.synthesize(x,voice_style=t.get_voice_style(voice_name=V[w][0]),lang='ko',speed=V[w][1],total_steps=12) if True else None
    a=np.asarray(wav).squeeze(); sr=t.sample_rate
    # 앞뒤 무음 제거
    e=np.abs(a)>0.012; k=np.where(e)[0]; a=a[max(0,k[0]-int(.03*sr)):k[-1]+int(.09*sr)]
    a=a/np.sqrt(np.mean(a**2))*0.09; a=np.clip(a,-.97,.97)
    sf.write(f'tts/{i}.wav',a,sr); out.append({'w':w,'x':x,'d':round(len(a)/sr,3)}); print(i,w,round(len(a)/sr,2),x)
json.dump(out,open('lines.json','w'),ensure_ascii=False); print(sr,sum(o['d'] for o in out))
