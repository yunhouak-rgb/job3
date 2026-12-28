import numpy as np, soundfile as sf, json
from scipy.signal import resample_poly
from scipy.ndimage import uniform_filter1d
q=json.load(open('/home/claude/work/yt/L1/time.json')); T,D,E=q['T'],q['D'],q['END']
v,s=sf.read('/home/claude/work/yt/L1/voice.wav'); sr=44100; v=resample_poly(v,sr,s)
N=int(E*sr); mu=np.zeros(N); fx=np.zeros(N); rng=np.random.default_rng(2)
def add(b,x,t): i=max(0,int(t*sr)); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x
tt=lambda d:np.arange(int(d*sr))/sr
def mar(f,d=.6): t=tt(d); return (np.sin(2*np.pi*f*t)+.25*np.sin(2*np.pi*f*4*t)*np.exp(-t*30))*np.exp(-t*7)*np.minimum(1,t*600)
def pad(f,d): t=tt(d); return sum(np.sin(2*np.pi*f*k*t)/k for k in (1,2,3))*np.minimum(1,t/.8)*np.minimum(1,(d-t)/.8)
def whoosh(): t=tt(.6); n=uniform_filter1d(rng.standard_normal(len(t)),8); return n*np.sin(np.pi*t/.6)**2*.5
C=[(261.6,329.6,392),(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7)]; b=60/96
t=0;k=0
while t<E:
    ch=C[(k//8)%4]; add(mu,.12*mar(ch[[0,2,1,2,0,1,2,1][k%8]]*2),t)
    if k%8==0:
        for f in ch: add(mu,.035*pad(f/2,b*4),t)
    t+=b/2;k+=1
for x in T[1:]: add(fx,whoosh(),x-.6)
vv=np.zeros(N); vv[:min(N,len(v))]=v[:N]
k=np.arange(N)/sr; duck=np.where(np.abs(uniform_filter1d(np.abs(vv),int(.2*sr)))>.004,.45,1.0); duck=uniform_filter1d(duck,int(.3*sr))
m=mu*duck+vv+fx*.4; m*=np.clip((E-k)/1.5,0,1); m/=max(1,np.abs(m).max()/.92)
sf.write('/home/claude/work/yt/L1/mix.wav',m,sr); print(len(m)/sr)
