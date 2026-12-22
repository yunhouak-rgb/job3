import numpy as np, soundfile as sf, json
from scipy.signal import butter,sosfilt
q=json.load(open('time.json')); T,D,E=q['T'],q['D'],q['END']; sr=44100; N=int(E*sr)+sr//2; rng=np.random.default_rng(3)
v=np.zeros(N); fx=np.zeros(N); mu=np.zeros(N)
def add(b,x,t): i=int(t*sr); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x
for i,t in enumerate(T): a,_=sf.read(f'tts/{i}.wav'); add(v,a,t)
def tone(f,d,dec,h=(1,.35,.12)): t=np.arange(int(d*sr))/sr; return sum(k*np.sin(2*np.pi*f*(j+1)*t) for j,k in enumerate(h))*np.exp(-t*dec)*np.minimum(1,t*400)
def pop(f=520): t=np.arange(int(.12*sr))/sr; return np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*34)
def scr(d):
    n=rng.standard_normal(int(d*sr)); n=sosfilt(butter(2,[2200,7000],'band',fs=sr,output='sos'),n); t=np.arange(len(n))/sr
    return n*(0.35+.65*np.abs(np.sin(2*np.pi*3.7*t+np.sin(t*9))))*np.minimum(1,np.minimum(t*30,(d-t)*30))
def thud(): t=np.arange(int(.3*sr))/sr; return np.sin(2*np.pi*(95*t-60*t*t))*np.exp(-t*16)+.25*rng.standard_normal(len(t))*np.exp(-t*70)
for k in range(6): add(fx,.05*pop(1400),.25+k*.42)
for t in (T[1]-.08,T[2]-.1,T[6]-.1): add(fx,.16*pop(),t)
for k in range(4): add(fx,.14*pop(700+k*90),T[3]+.55+k*.52)
add(fx,.62*thud(),T[4]+D[4]*.60+.12)
for f,t in ((560,T[5]+D[5]*.40),(700,T[5]+D[5]*.72)): add(fx,.18*pop(f),t)
for t,d in ((T[6]+D[6]*.55,2.1),(T[7]+D[7]*.62,1.5),(T[8]+1.55,1.0)): add(fx,.06*scr(d),t)
for j,f in enumerate((659,880,1319)): add(fx,.09*tone(f,.9,5),T[9]-.05+j*.07)
# 배경: 가벼운 마림바 진행 (직접 작곡)
bpm=96; b=60/bpm; ch=[[261.6,329.6,392,493.9],[220,261.6,329.6,392],[174.6,261.6,349.2,440],[196,246.9,293.7,392]]
pat=[0,2,1,3,2,1,3,2]; t=0; n=0
while t<E:
    c=ch[(n//8)%4]; add(mu,.5*tone(c[pat[n%8]]*(2 if n%2 else 1),.5,8,(1,.12,.3)),t+(.02 if n%2 else 0))
    if n%8==0: add(mu,.8*tone(c[0]/2,1.6,2.2,(1,.3,.05)),t)
    if n%4==2: add(mu,.05*rng.standard_normal(int(.05*sr))*np.exp(-np.arange(int(.05*sr))/sr*90),t)
    t+=b/2; n+=1
env=np.convolve(np.abs(v),np.ones(4410)/4410,'same'); duck=1-.62*np.clip(env/.03,0,1); duck=np.convolve(duck,np.ones(6615)/6615,'same')
k=np.arange(N)/sr; fade=np.clip((E-k)/1.0,0,1)
m=v*1.55+fx+mu*.045*duck*fade; m=m[:int(E*sr)]; m/=max(1,np.abs(m).max()/.95); sf.write('mix.wav',m,sr); print(len(m)/sr,np.abs(m).max())
