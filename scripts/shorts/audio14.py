import numpy as np, soundfile as sf, json
from scipy.signal import resample_poly
from scipy.ndimage import uniform_filter1d
q=json.load(open('e14/time.json')); T,E,D=q['T'],q['END'],q['D']; ev=json.load(open('e14/ev.json'))
sr=44100; N=int(E*sr)+sr; rng=np.random.default_rng(5)
mu=np.zeros(N); vo=np.zeros(N); fx=np.zeros(N)
def add(b,x,t): i=max(0,int(t*sr)); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x
tt=lambda d:np.arange(int(d*sr))/sr
def mar(f,d=.5): t=tt(d); return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*4*t)*np.exp(-t*30))*np.exp(-t*9)*np.minimum(1,t*600)
def pluck(f,d=.35): t=tt(d); return np.sign(np.sin(2*np.pi*f*t))*.3*np.exp(-t*14)+np.sin(2*np.pi*f*t)*np.exp(-t*10)
def pop(): t=tt(.12); return np.sin(2*np.pi*(500+1800*t)*t)*np.exp(-t*30)*.5
def tick(): t=tt(.04); return np.sin(2*np.pi*1500*t)*np.exp(-t*150)*.35
def thud(): t=tt(.4); return (np.sin(2*np.pi*(90*t))*np.exp(-t*12)+uniform_filter1d(rng.standard_normal(len(t)),4)*np.exp(-t*40)*.6)*.9
def chime(): return np.concatenate([mar(1046,.25)[:int(.12*sr)],mar(1318,.25)[:int(.12*sr)],mar(1568,.8)])*.8
C1=[(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7),(164.8,196,246.9)]
C2=[(261.6,329.6,392),(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7)]; b=60/104
def bgm(a,e,vol,C):
    t=a;k=0
    while t<e:
        ch=C[(k//8)%4]; add(mu,vol*mar(ch[[0,2,1,2,0,1,2,1][k%8]]*2),t)
        if k%2==0: add(mu,vol*.8*pluck(ch[0]/2),t)
        t+=b/2;k+=1
bgm(0,T[4]-.2,.18,C1); bgm(T[4]-.2,E,.22,C2)
add(fx,pop(),T[0]-.05)
for i in (1,2,3,4): add(fx,pop(),T[i]-.05)
for c in ev['CL']: add(fx,.7*tick(),c)
for s in ev['STAMPT'][:2]: add(fx,thud(),s)
add(fx,chime(),ev['STAMPT'][2])
for i,x in enumerate(T):
    a,s=sf.read(f'e14/tts/{i}.wav'); a=a.mean(1) if a.ndim>1 else a
    if s!=sr: a=resample_poly(a,sr,s)
    add(vo,a,x)
k=np.arange(N)/sr; duck=np.ones(N)
for i,x in enumerate(T): duck[(k>x-.05)&(k<x+D[i]+.05)]=.5
duck=uniform_filter1d(duck,int(.1*sr))
m=mu*duck+vo+fx*.5; m*=np.clip((E-k)/1.0,0,1); m=m[:int(E*sr)]; m/=max(1,np.abs(m).max()/.92); sf.write('e14/mix.wav',m,sr); print(len(m)/sr)
