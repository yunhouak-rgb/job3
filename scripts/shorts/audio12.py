import numpy as np, soundfile as sf, json
from scipy.signal import resample_poly
from scipy.ndimage import uniform_filter1d
q=json.load(open('e12/time.json')); T,E,D=q['T'],q['END'],q['D']; ev=json.load(open('e12/ev.json'))
sr=44100; N=int(E*sr)+sr; rng=np.random.default_rng(7)
mu=np.zeros(N); vo=np.zeros(N); fx=np.zeros(N)
def add(b,x,t): i=max(0,int(t*sr)); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x
tt=lambda d:np.arange(int(d*sr))/sr
def mar(f,d=.5): t=tt(d); return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*4*t)*np.exp(-t*30))*np.exp(-t*9)*np.minimum(1,t*600)
def pluck(f,d=.35): t=tt(d); return np.sign(np.sin(2*np.pi*f*t))*.3*np.exp(-t*14)+np.sin(2*np.pi*f*t)*np.exp(-t*10)
def click(): t=tt(.03); return rng.standard_normal(len(t))*np.exp(-t*250)*.5+np.sin(2*np.pi*1800*t)*np.exp(-t*300)*.4
def whoosh(): t=tt(.5); n=rng.standard_normal(len(t)); n=uniform_filter1d(n,6); return n*np.sin(np.pi*t/.5)**2*.6
def ding(): t=tt(1.0); return (np.sin(2*np.pi*1318*t)+.6*np.sin(2*np.pi*1760*t)*np.exp(-t*3))*np.exp(-t*4)*.5
def pop(): t=tt(.12); return np.sin(2*np.pi*(600+2000*t)*t)*np.exp(-t*30)*.6
def tick(): t=tt(.05); return np.sin(2*np.pi*2500*t)*np.exp(-t*120)*.5
def sting(): t=tt(1.6); s=sum(np.sign(np.sin(2*np.pi*f*t))*.25+np.sin(2*np.pi*f*t) for f in [110,116.5,164.8]); return s*np.exp(-t*1.8)*.35+np.sin(2*np.pi*(55*t))*np.exp(-t*2.5)*.8
def drone(d): t=tt(d); return (np.sin(2*np.pi*98*t)+np.sin(2*np.pi*103.8*t))*.5*np.minimum(1,t/.6)*np.minimum(1,(d-t)/.4)
# 귀여운 BGM: 마림바+피치카토, 대기 구간엔 멈춤
C=[(261.6,329.6,392),(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7)]; b=60/112
def bgm(a,e,vol):
    t=a;k=0
    while t<e:
        ch=C[(k//8)%4]; f=ch[[0,2,1,2,0,1,2,1][k%8]]
        add(mu,vol*mar(f*2),t)
        if k%2==0: add(mu,vol*.8*pluck(ch[0]/2),t)
        t+=b/2;k+=1
bgm(0,ev['SEND']+.1,.22)
add(mu,.18*drone(ev['DING1']-ev['READ']),ev['READ'])
bgm(ev['DING1']+.2,ev['STING']-.1,.24)
bgm(T[7]+.1,E,.2)
# 효과음
for a,e,s,m in ev['ty']:
    n=len(s); 
    for j in range(n): add(fx,(.35 if m=='t' else .28)*click()*(1 if m=='t' else .8),a+(e-a)*j/n+rng.uniform(-.01,.01))
add(fx,whoosh(),ev['SEND']-.15); add(fx,pop(),ev['SEND']); add(fx,.6*pop(),ev['READ'])
for c in ev['CL']:
    for j in range(4): add(fx,tick(),c+j*.2)
add(fx,ding(),ev['DING1']); add(fx,ding(),ev['DING2']); add(fx,sting(),ev['STING'])
add(fx,.5*mar(1046),T[5]-.1); add(fx,.5*mar(1318,.8),T[5]+.05)  # 안도
for i,x in enumerate(T):
    a,s=sf.read(f'e12/tts/{i}.wav'); a=a.mean(1) if a.ndim>1 else a
    if s!=sr: a=resample_poly(a,sr,s)
    add(vo,a,x)
k=np.arange(N)/sr; duck=np.ones(N)
for i,x in enumerate(T): duck[(k>x-.05)&(k<x+D[i]+.05)]=.5
duck=uniform_filter1d(duck,int(.1*sr))
m=mu*duck+vo+fx*.5; m*=np.clip((E-k)/1.0,0,1); m=m[:int(E*sr)]; m/=max(1,np.abs(m).max()/.92); sf.write('e12/mix.wav',m,sr); print(len(m)/sr)
