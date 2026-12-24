import numpy as np, soundfile as sf, json
from scipy.signal import resample_poly
q=json.load(open('e10/time.json')); T,E=q['T'],q['END']; sr=44100; N=int(E*sr)+sr; rng=np.random.default_rng(3)
mu=np.zeros(N); vo=np.zeros(N); fx=np.zeros(N)
def add(b,x,t): i=max(0,int(t*sr)); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x
def kick(): t=np.arange(int(.3*sr))/sr; return np.sin(2*np.pi*(52*t+3*(1-np.exp(-t*30))))*np.exp(-t*10)
def hat(): n=np.diff(rng.standard_normal(int(.05*sr)),prepend=0); return n*np.exp(-np.arange(len(n))/sr*80)
def pluck(f,d=.25): t=np.arange(int(d*sr))/sr; return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*12)
def ding(): t=np.arange(int(.9*sr))/sr; return (np.sin(2*np.pi*1318*t)+.5*np.sin(2*np.pi*1976*t))*np.exp(-t*5)
def whoosh(): n=rng.standard_normal(int(.3*sr)); t=np.arange(len(n))/sr; env=np.sin(np.pi*t/.3)**2; return np.convolve(n,np.ones(30)/30,'same')*env
def thump(): t=np.arange(int(.35*sr))/sr; return np.sin(2*np.pi*(70*t-30*t*t))*np.exp(-t*12)*1.2
b=60/118; notes=[523,659,784,659,587,698,880,698]; t=0;n=0
while t<E:
    if n%2==0: add(mu,.7*kick(),t)
    add(mu,.10*hat(),t+b/4)
    add(mu,.18*pluck(notes[n%8]),t)
    t+=b/2;n+=1
for i,x in enumerate(T):
    a,s=sf.read(f'e10/tts/{i}.wav')
    if a.ndim>1:a=a.mean(1)
    if s!=sr: a=resample_poly(a,sr,s)
    add(vo,a*1.0,x)
    add(fx,.35*whoosh(),x+1.55); add(fx,.6*thump(),x+1.75); add(fx,.25*ding(),x+1.78)
add(fx,.4*ding(),E-2.6)
k=np.arange(N)/sr
duck=np.ones(N)
for i,x in enumerate(T):
    duck[(k>x-.05)&(k<x+1.4)]=.45
from scipy.ndimage import uniform_filter1d
duck=uniform_filter1d(duck,int(.08*sr))
m=mu*.35*duck+vo*1.0+fx*.7
m*=np.clip((E-k)/.6,0,1); m=m[:int(E*sr)]; m/=max(1,np.abs(m).max()/.92); sf.write('e10/mix.wav',m,sr); print(len(m)/sr)
