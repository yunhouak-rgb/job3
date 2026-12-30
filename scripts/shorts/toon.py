"""면접관 속마음 시리즈 공용 엔진: 기존 캐릭터 그림 + 글자 카드 + 효과음. 음성 없음.
ep(d, end, imgs, els, bpm, seed) — imgs:[(파일,t0,줌방향)], els:[dict(h=html,s=css,a=등장,b=퇴장,m=모션,fx=효과음)]"""
import json,os,shutil,sys
sys.path.insert(0,'/home/claude/work/yt')
from common import CSS,JS
import numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d as lp
BASE='''.ph{left:0;top:0;width:1080px;height:1920px;object-fit:cover;visibility:hidden;transform-origin:50% 72%}
.e{position:absolute;visibility:hidden;letter-spacing:-.05em;color:#17181d}.b{font-weight:900;line-height:1.15}.m{font-weight:700;line-height:1.4;letter-spacing:-.035em}
.k{background:#17181d;color:#ffe14d;border-radius:22px;padding:4px 26px 12px;display:inline-block}
.bx{background:#fff;border:7px solid #17181d;border-radius:44px;box-shadow:10px 12px 0 #17181d;padding:34px 44px}
.hy{background:linear-gradient(transparent 56%,#ffe14d 56%)}
.ox{width:300px;height:300px;border-radius:50%;border:9px solid #17181d;background:#fff;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:200px;letter-spacing:0;box-shadow:8px 10px 0 #17181d}
.st{border:13px solid;border-radius:30px;padding:6px 40px 14px;font-weight:900;font-size:120px;background:#ffffffe8;white-space:nowrap}
#ai{display:none}#fl{inset:0;background:#fff;opacity:0;z-index:90}'''
RUN='''
function seek(t){
 var ci=0;IM.forEach(function(m,i){if(t>=m[1])ci=i;});var hit=0;EL.forEach(function(e){if(e.m=='slam'){var q=t-e.a-.12;if(q>0&&q<.35)hit=Math.sin(q*75)*16*(1-q/.35);}});
 IM.forEach(function(m,i){var e=$('p'+i),u=t-m[1],on=i==ci||(i==ci-1&&t-IM[ci][1]<.3);if(!on){sh(e,0);return;}
  if(i==ci){var k=i?eo(p(u,0,.3)):1,d=(i+1<IM.length?IM[i+1][1]:END)-m[1],z=m[2]>0?mix(1.0,1.1,cl(u/d)):mix(1.1,1.0,cl(u/d));e.style.zIndex=2;sh(e,1,'translate('+((1-k)*(i%2?1080:-1080)+hit)+'px,'+hit*.5+'px) scale('+z+')');}
  else{e.style.zIndex=1;sh(e,1,'translateX('+(ci%2?-1:1)*eo(p(t,IM[ci][1],.3))*400+'px) scale('+(m[2]>0?1.1:1)+')');}});
 EL.forEach(function(e,i){var n=$('x'+i),v=p(t,e.a,e.d||.3),o=e.b?1-p(t,e.b-.14,.14):1,r=e.r||0;if(t<e.a||o<=0){if(!(e.a==0&&t==0)){sh(n,0);return;}v=1;}if(e.a==0)v=1;
  var k=eo(v),b=bk(v),tr='rotate('+r+'deg)';
  if(e.m=='pop')tr+=' scale('+mix(.4,1,b)+')';else if(e.m=='slam')tr=' rotate('+(r+(1-k)*-14)+'deg) scale('+mix(2.4,1,k)+')';else if(e.m=='left')tr='translateX('+(1-k)*-900+'px) '+tr;else if(e.m=='right')tr='translateX('+(1-k)*900+'px) '+tr;else if(e.m=='up')tr='translateY('+(1-k)*90+'px) '+tr;
  if(e.pulse){var q=p(t,e.pulse,.35);tr+=' scale('+(1+.12*Math.sin(q*Math.PI))+')';}
  if(e.dim&&t>e.dim)o=Math.min(o,mix(1,.22,p(t,e.dim,.2)));
  sh(n,Math.min(cl(v*4),o),tr);
  if(e.type){var s=n.querySelector('[data-t]'),f=s.dataset.t,c=Math.floor(f.length*p(t,e.a+.25,e.type));s.innerHTML=f.slice(0,c).replace(/\\n/g,'<br>')+(c<f.length?'<span style="opacity:.6">|</span>':'');}
  if(e.ring){var c=n.querySelector('circle.g');c.style.strokeDashoffset=603*p(t,e.a,e.ring);n.querySelector('text').textContent=Math.max(1,Math.ceil(e.ring-(t-e.a)));}
  if(e.strike){var s=n.querySelector('.sk');s.style.width=100*eo(p(t,e.strike,.3))+'%';}});
 var fl=0;FL.forEach(function(a){var q=t-a;if(q>=0&&q<.16)fl=.55*(1-q/.16);});$('fl').style.opacity=fl;
}'''
def ep(d,end,imgs,els,bpm=112,seed=3,flash=()):
    os.makedirs(d,exist_ok=True)
    for f,_,_ in imgs: shutil.copy(f,f"{d}/{f.replace('/','_')}")
    body='<style>'+BASE+'</style>'+''.join(f'<img class="abs ph" id=p{i} src="{f.replace("/","_")}">' for i,(f,_,_) in enumerate(imgs))
    body+=''.join(f'<div class="e {e.get("c","")}" id=x{i} style="z-index:{10+i};{e["s"]}">{e["h"]}</div>' for i,e in enumerate(els))+'<div class=abs id=fl></div><div class=abs style="left:62px;top:84px;font-size:26px;font-weight:600;color:#17181d;opacity:.55;z-index:80">그림은 AI로 만들었습니다</div>'
    J=[{k:v for k,v in e.items() if k not in('h','s','c','fx')} for e in els]
    open(f'{d}/scene.html','w').write('<!doctype html><meta charset=utf-8><style>'+CSS+'</style>'+body+'<script>'+JS+f'var END={end},IM={json.dumps(imgs)},EL={json.dumps(J,ensure_ascii=False)},FL={json.dumps(list(flash))};'+RUN+'seek(0);</script>')
    json.dump({'T':[0],'D':[],'END':end},open(f'{d}/time.json','w'))
    audio(d,end,imgs,els,bpm,seed)
def audio(d,E,imgs,els,bpm,seed):
    sr=44100;N=int(E*sr);mu=np.zeros(N);fx=np.zeros(N);rng=np.random.default_rng(seed);tt=lambda x:np.arange(int(x*sr))/sr
    def add(b,x,t):
        i=int(max(0,t)*sr);x=x[:max(0,N-i)];b[i:i+len(x)]+=x
    def kick(): t=tt(.22);return np.sin(2*np.pi*(50*t+80/30*(1-np.exp(-t*30))))*np.exp(-t*15)
    def clap(): t=tt(.14);n=rng.standard_normal(len(t));return (n-lp(n,20))*np.exp(-t*32)*.4
    def hat(): t=tt(.04);n=rng.standard_normal(len(t));return (n-lp(n,4))*np.exp(-t*110)*.3
    def mar(f): t=tt(.35);return (np.sin(2*np.pi*f*t)+.25*np.sin(2*np.pi*f*4*t)*np.exp(-t*30))*np.exp(-t*11)
    def bass(f,x): t=tt(x);return np.tanh(1.3*np.sin(2*np.pi*f*t))*np.minimum(1,t*200)*np.minimum(1,(x-t)*50)
    def wh(): t=tt(.35);n=rng.standard_normal(len(t));return (lp(n,5)-lp(n,40))*np.sin(np.pi*t/.35)**2
    F={'pop':lambda:np.sin(2*np.pi*(620*tt(.12)+1500*tt(.12)**2))*np.exp(-tt(.12)*30)*.6,
       'boom':lambda:(np.sin(2*np.pi*(40*tt(.5)+75/18*(1-np.exp(-tt(.5)*18))))*np.exp(-tt(.5)*8))*1.1,
       'tick':lambda:np.sin(2*np.pi*1400*tt(.05))*np.exp(-tt(.05)*90)*.5,
       'no':lambda:np.sign(np.sin(2*np.pi*150*tt(.32)))*np.exp(-tt(.32)*6)*.28,
       'yes':lambda:sum(np.where(tt(.6)>=k*.09,np.sin(2*np.pi*f*np.maximum(0,tt(.6)-k*.09))*np.exp(-np.maximum(0,tt(.6)-k*.09)*8),0) for k,f in enumerate((784,988,1318)))*.35,
       'key':lambda:(rng.standard_normal(int(.02*sr)))*np.exp(-tt(.02)*200)*.25}
    P=[[0,4,7,12,7,4],[-3,0,4,9,4,0],[5,9,12,17,12,9],[7,11,14,19,14,11]];s=60/bpm/2;n=0;t=0
    while t<E:
        q=P[(n//8)%4];k=n%8
        if k%4==0:add(mu,.5*kick(),t)
        if k%4==2:add(mu,.35*clap(),t)
        add(mu,.2*hat(),t)
        if k in(0,1,3,4,6):add(mu,.13*mar(523.25*2**(q[[0,2,0,3,1,0,2,0][k]]/12)),t)
        if k in(0,3,6):add(mu,.2*bass(65.4*2**(q[0]/12)*(1 if q[0]<5 else .5)*1.0,s*1.4),t)
        t+=s;n+=1
    for _,a,_ in imgs[1:]:add(fx,.8*wh(),a-.08)
    for e in els:
        for x in ([e['fx']] if isinstance(e.get('fx'),str) else e.get('fx',[])): add(fx,.7*F[x](),e['a']+(.1 if x in('boom','no','yes') else 0))
        if e.get('ring'):
            for j in range(int(e['ring']*2)):add(fx,F['tick'](),e['a']+j*.5)
        if e.get('type'):
            for j in range(int(e['type']*13)):add(fx,F['key'](),e['a']+.25+j/13)
    m=np.tanh(mu*.8+fx*.9);m*=np.clip((E-np.arange(N)/sr)/.25,0,1);m/=np.abs(m).max()/.89;sf.write(f'{d}/mix.wav',np.stack([m,m],1),sr)
