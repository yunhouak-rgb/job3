import numpy as np, soundfile as sf, json
q=json.load(open('e5/time.json')); T,D,E=q['T'],q['D'],q['END']; sr=44100; N=int(E*sr)+sr//2; rng=np.random.default_rng(7)
v=np.zeros(N); fx=np.zeros(N); mu=np.zeros(N)
def add(b,x,t): i=max(0,int(t*sr)); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x
for i,t in enumerate(T): a,_=sf.read(f'e5/tts/{i}.wav'); add(v,a,t)
def kick(): t=np.arange(int(.35*sr))/sr; return np.sin(2*np.pi*(55*t+90*(1-np.exp(-t*30))/30*1.0+0*t))*np.exp(-t*9)+np.sin(2*np.pi*(150*t-200*t*t))*np.exp(-t*40)*.5
def hat(): n=rng.standard_normal(int(.06*sr)); n=np.diff(n,prepend=0); return n*np.exp(-np.arange(len(n))/sr*70)
def snap(): n=rng.standard_normal(int(.18*sr)); t=np.arange(len(n))/sr; return (n*.6+np.sin(2*np.pi*190*t))*np.exp(-t*22)
def bass(f,d): t=np.arange(int(d*sr))/sr; return np.tanh(2*np.sin(2*np.pi*f*t))*np.exp(-t*3)*np.minimum(1,t*300)
def hit(): t=np.arange(int(.25*sr))/sr; return np.sin(2*np.pi*(80*t-40*t*t))*np.exp(-t*14)+.3*rng.standard_normal(len(t))*np.exp(-t*60)
bpm=112; b=60/bpm; roots=[55,55,43.65,49]; t=0; n=0
while t<E:
    if n%2==0: add(mu,.9*kick(),t)
    if n%4==2: add(mu,.35*snap(),t)
    add(mu,.12*hat(),t+b/4)
    if n%2==0: add(mu,.35*bass(roots[(n//8)%4],b*.9),t)
    t+=b/2; n+=1
for i in range(1,10): add(fx,.5*hit(),T[i]-.06)
env=np.convolve(np.abs(v),np.ones(4410)/4410,'same'); duck=1-.55*np.clip(env/.03,0,1); duck=np.convolve(duck,np.ones(6615)/6615,'same')
k=np.arange(N)/sr; fade=np.clip((E-k)/1.0,0,1)*np.clip(k/.05,0,1)
m=v*1.55+fx*.5+mu*.16*duck*fade; m=m[:int(E*sr)]; m/=max(1,np.abs(m).max()/.95); sf.write('e5/mix.wav',m,sr); print(len(m)/sr,np.abs(m).max())
