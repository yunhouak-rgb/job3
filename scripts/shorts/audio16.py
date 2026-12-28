import numpy as np, soundfile as sf, json
from scipy.ndimage import uniform_filter1d
q=json.load(open('/home/claude/work/yt/e16/time.json')); T,E=q['T'],q['END']; sr=44100; N=int(E*sr)
mu=np.zeros(N); fx=np.zeros(N); rng=np.random.default_rng(5)
tt=lambda d:np.arange(int(d*sr))/sr
def add(b,x,t): i=int(t*sr); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x
def pl(f,d=.5): t=tt(d); return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*2*f*t))*np.exp(-t*9)*np.minimum(1,t*800)
def kick(): t=tt(.25); return np.sin(2*np.pi*(55+70*np.exp(-t*30))*t)*np.exp(-t*14)
def wh(): t=tt(.5); n=uniform_filter1d(rng.standard_normal(len(t)),6); return n*np.sin(np.pi*t/.5)**2*.6
def pop(): t=tt(.12); return np.sin(2*np.pi*(900-3000*t)*t)*np.exp(-t*40)
C=[(293.7,370,440),(246.9,311.1,370),(329.6,415.3,493.9),(277.2,349.2,415.3)]; b=60/108
t=0;k=0
while t<E:
    ch=C[(k//8)%4]; add(mu,.11*pl(ch[[0,1,2,1,2,1,0,2][k%8]]*2,.4),t)
    if k%4==0: add(mu,.35*kick(),t)
    t+=b/2;k+=1
for x in T[1:]: add(fx,wh(),x-.25)
for s,a in ((2,T[2]),(3,T[3])):
    for i in range(5): add(fx,.5*pop(),a+.5+i*.45)
add(fx,.5*pop(),T[1]+1.2); add(fx,.5*pop(),T[1]+1.8); add(fx,.6*pop(),T[4]+1.4)
k=np.arange(N)/sr; m=mu+fx*.5; m*=np.clip((E-k)/1.2,0,1); m/=np.abs(m).max()/.9
sf.write('/home/claude/work/yt/e16/mix.wav',m,sr)
