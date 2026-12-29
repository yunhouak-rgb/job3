import numpy as np, soundfile as sf, json
from scipy.ndimage import uniform_filter1d
q=json.load(open('e17/time.json')); T,E=q['T'],q['END']; sr=44100; N=int(E*sr)
mu=np.zeros(N); fx=np.zeros(N); rng=np.random.default_rng(7); tt=lambda d:np.arange(int(d*sr))/sr
def add(b,x,t): i=int(t*sr); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x
def lp(x,k): return uniform_filter1d(x,k)
def kick(): t=tt(.28); return np.sin(2*np.pi*(48*t+ 90/28*(1-np.exp(-t*28))))*np.exp(-t*12)
def clap(): t=tt(.18); n=rng.standard_normal(len(t)); n=n-lp(n,18); return n*np.exp(-t*26)*.5
def hat(o=0): t=tt(.12 if o else .05); n=rng.standard_normal(len(t)); return (n-lp(n,4))*np.exp(-t*(30 if o else 90))*.35
def bass(f,d): t=tt(d); x=np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.15*np.sin(6*np.pi*f*t); return np.tanh(1.6*x)*np.minimum(1,t*200)*np.minimum(1,(d-t)*60)
def stab(fs,d=.22): t=tt(d); return sum(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.2*np.sin(6*np.pi*f*t) for f in fs)*np.exp(-t*13)*np.minimum(1,t*600)
def wh(d=.42): t=tt(d); n=rng.standard_normal(len(t)); a=lp(n,5)-lp(n,40); return a*np.sin(np.pi*t/d)**2
def boom(): t=tt(.6); n=lp(rng.standard_normal(len(t)),30); return np.sin(2*np.pi*(38*t+70/16*(1-np.exp(-t*16))))*np.exp(-t*6)+n*np.exp(-t*20)
def pop(f=880): t=tt(.11); return np.sin(2*np.pi*f*t)*np.exp(-t*42)
def ding(f=1318): t=tt(.7); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.5*t))*np.exp(-t*7)
b=60/118; s=b/4; ch=[([220,261.6,329.6],55),([174.6,220,261.6],43.65),([196,246.9,293.7],49),([164.8,207.7,246.9],41.2)]
n=0;t=0
while t<E:
    c,f=ch[(n//16)%4]; k=n%16; full=t>=T[1]
    if k in(0,4,8,12): add(mu,.62*kick(),t)
    if full and k in(4,12): add(mu,.42*clap(),t)
    if full or n%2==0: add(mu,.22*hat(k%4==2),t)
    if k in(0,3,6,8,11,14): add(mu,.2*bass(f,s*1.7),t)
    if k in(2,7,10,15) : add(mu,.055*stab(c),t)
    t+=s;n+=1
for x in T[1:]: add(fx,.9*wh(),x-.12)
for x in (1.4,T[1]+.6): add(fx,.55*boom(),x)
for i in(2,3,4): add(fx,.6*boom(),T[i]+1.36); add(fx,.35*pop(700),T[i]+.95); add(fx,.22*ding(1175+i*120),T[i]+1.8)
for i in range(3): add(fx,.4*pop(760+i*120),T[5]+.75+i*.42); add(fx,.4*pop(700+i*110),T[7]+.75+i*.38)
add(fx,.5*boom(),T[5]+2.6)
for i in range(8): add(fx,.35*pop(440*2**(i/7)),T[6]+.95+i*.17)
add(fx,.32*ding(1568),T[8]+1.7)
k=np.arange(N)/sr; m=np.tanh((mu*.9+fx*.8)*1.1); m*=np.clip((E-k)/1.0,0,1); m/=np.abs(m).max()/.89
sf.write('e17/mix.wav',np.stack([m,m],1),sr)
