import numpy as np, soundfile as sf, json
from scipy.signal import resample_poly
from scipy.ndimage import uniform_filter1d
q=json.load(open('e11/time.json')); T,E,D=q['T'],q['END'],q['D']; sr=44100; N=int(E*sr)+sr; rng=np.random.default_rng(5)
mu=np.zeros(N); vo=np.zeros(N); fx=np.zeros(N)
def add(b,x,t): i=max(0,int(t*sr)); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x
def piano(f,d=1.6):
    t=np.arange(int(d*sr))/sr; s=sum(a*np.sin(2*np.pi*f*h*t) for h,a in [(1,1),(2,.35),(3,.15),(4,.06)]); return s*np.exp(-t*2.2)*np.minimum(1,t*400)
def pad(fs,d):
    t=np.arange(int(d*sr))/sr; s=sum(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.003*t) for f in fs); env=np.minimum(1,t/.8)*np.minimum(1,(d-t)/.8); return s*env/len(fs)
def kick(): t=np.arange(int(.4*sr))/sr; return np.sin(2*np.pi*(48*t+2.5*(1-np.exp(-t*25))))*np.exp(-t*7)
def boom(): t=np.arange(int(1.2*sr))/sr; return np.sin(2*np.pi*(45*t-8*t*t))*np.exp(-t*3)
chords=[[220,261.6,329.6],[174.6,220,261.6],[261.6,329.6,392],[196,246.9,293.7]]  # Am F C G
b=60/76; bar=4*b; t=0; n=0
while t<E:
    ch=chords[n%4]; add(mu,.35*pad([c/2 for c in ch],bar+.4),t)
    arp=[ch[0],ch[1],ch[2],ch[1]*2/1, ch[2],ch[1],ch[0]*2,ch[1]]
    for k,f in enumerate(arp): add(mu,.12*piano(f*2 if k in(3,6) else f),t+k*b/2)
    if t>T[1]-.3: 
        for k in range(4): add(mu,.25*kick(),t+k*b)
    t+=bar; n+=1
for i,x in enumerate(T):
    a,s=sf.read(f'e11/tts/{i}.wav'); a=a.mean(1) if a.ndim>1 else a
    if s!=sr: a=resample_poly(a,sr,s)
    add(vo,a,x)
    if i>0: add(fx,.5*boom(),x-.25)
k=np.arange(N)/sr; duck=np.ones(N)
for i,x in enumerate(T): duck[(k>x-.05)&(k<x+D[i]+.05)]=.55
duck=uniform_filter1d(duck,int(.1*sr))
m=mu*.5*duck+vo+fx*.6; m*=np.clip((E-k)/1.2,0,1); m=m[:int(E*sr)]; m/=max(1,np.abs(m).max()/.92); sf.write('e11/mix.wav',m,sr); print(len(m)/sr)
