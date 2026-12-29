import sys,json; sys.path.insert(0,'/home/claude/work/yt')
from common import *
T=[0,3.4,5.2,8.4,11.4,14.6,19.0,23.6,28.0]; E=32.0; D=[]
json.dump({'T':T,'D':D,'END':E},open('e17/time.json','w'))
css='''.sc{inset:0;overflow:hidden;visibility:hidden}.sc>*{position:absolute}
.pp{background:#f3f5fa;color:#131b36}.nv{background:#131b36;color:#fff}.bl{background:#2f54d8;color:#fff}
.b{font-weight:900;letter-spacing:-.055em;line-height:1.1;white-space:nowrap}.y{color:#ffd84d}
.m{font-weight:700;letter-spacing:-.03em;line-height:1.4}
#h2w span{display:inline-block;transform-origin:50% 100%}
.st{position:relative;display:inline-block}.st i{position:absolute;left:-4%;top:52%;height:16px;width:0;background:#ffd84d;border-radius:8px}
.pp .st i{background:#e5484d}
.chip{display:inline-block;background:#ffd84d;color:#131b36;border-radius:26px;padding:16px 40px}
.sl{left:90px;top:300px;width:900px;background:#fff;color:#131b36;border-radius:18px 18px 0 0;padding:64px 60px 0;box-shadow:0 40px 90px rgba(0,0,0,.35)}
.r{display:flex;justify-content:space-between;font-size:58px;font-weight:800;letter-spacing:-.04em;padding:30px 0;border-bottom:3px dashed #ccd3e4}
.br{bottom:0;width:104px;border-radius:14px 14px 0 0;background:#93a7e6;transform-origin:50% 100%}
.ck{left:80px;width:920px;display:flex;align-items:baseline;justify-content:space-between;border-bottom:4px solid #131b36;padding:0 0 26px}
#ai{display:none}#bar{left:0;top:0;height:12px;background:#ffd84d;z-index:9}'''
W='줄어듭니다'
b='<style>'+css+'</style><div class=abs id=bar></div>'
b+='<div class="abs sc pp" id=s0><div class=b style="left:80px;top:250px;font-size:104px" id=h0>연봉은 그대로인데</div><div class=b style="left:80px;top:410px;font-size:196px" id=h1>1월 월급이</div><div class=b style="left:80px;top:640px;font-size:196px" id=h2w>'+''.join(f'<span>{c}</span>' for c in W)+'</div><div id=h3 style="left:80px;top:1010px;transform-origin:0 50%"><span class="chip b" style="font-size:170px;background:#131b36;color:#ffd84d;border-radius:36px;padding:22px 50px 34px">−<span id=hn>11,320</span>원</span></div><div class=m id=h4 style="left:84px;top:1290px;font-size:52px;color:#4b5571">매달, 월급 300만 원 기준</div></div>'
b+='<div class="abs sc nv" id=s1><div class=b id=c0 style="left:80px;top:520px;font-size:170px">범인은</div><div class="b y" id=c1 style="left:70px;top:700px;font-size:460px;line-height:1">3줄</div></div>'
def item(i,cls,name,sub,a,z,amt,fs=190):
    return f'<div class="abs sc {cls}" id=s{i}><div class=b id=n{i} style="left:80px;top:280px;font-size:{fs}px">{name}</div><div class=m id=u{i} style="left:86px;top:{280+int(fs*1.2)+16}px;font-size:54px;opacity:.8">{sub}</div><div class=b style="left:80px;top:760px;font-size:120px" id=a{i}><span class=st>{a}<i id=k{i}></i></span></div><div class=b id=z{i} style="left:70px;top:890px;font-size:{250 if len(z)>5 else 290}px;transform-origin:0 60%">{z}</div><div id=p{i} style="left:80px;top:1290px;transform-origin:0 50%"><span class="chip b" style="font-size:110px">+{amt}원</span></div></div>'
b+=item(2,'bl','국민연금','월급에서 떼는 비율','4.75%','5%','7,500',220)
b+=item(3,'pp','장기요양보험','건강보험료에 붙는 비율','13.14%','13.90%','820',160)
b+=item(4,'nv','고용보험','12월 29일 국무회의 의결','0.9%','1.0%','3,000',220)
rows=[('국민연금','+7,500원'),('장기요양','+820원'),('고용보험','+3,000원')]
b+='<div class="abs sc bl" id=s5><div class=sl id=sl><div class=b style="font-size:76px;margin-bottom:26px">1월에 더 빠지는 돈</div>'+''.join(f'<div class=r id=r{i}><span>{x}</span><span>{y}</span></div>' for i,(x,y) in enumerate(rows))+'<div id=tot style="padding:44px 0 56px"><div class=m style="font-size:50px;color:#4b5571">한 달에</div><div class=b style="font-size:176px;color:#2f54d8"><span id=tn>0</span>원</div></div></div><div id=yr style="left:90px;top:1330px;transform-origin:0 50%"><span class="chip b" style="font-size:92px">1년이면 약 13만 6천 원</span></div></div>'
R=[9.5,10,10.5,11,11.5,12,12.5,13]
b+='<div class="abs sc pp" id=s6><div class=b id=g0 style="left:80px;top:230px;font-size:128px;line-height:1.16">국민연금은<br>2027년이<br><span style="color:#2f54d8">끝이 아닙니다</span><i id=kg></i></div><div id=gb style="left:80px;top:760px;width:920px;height:640px">'+''.join(f'<div class="abs br" id=b{i} style="left:{i*117}px;height:{120+(r-9.5)*138:.0f}px;{"background:#2f54d8" if i in (1,7) else ""}"></div><div class="abs b" id=v{i} style="left:{i*117-20}px;width:144px;text-align:center;bottom:{136+(r-9.5)*138:.0f}px;font-size:{52 if i in(1,7) else 40}px;color:{"#2f54d8" if i in(1,7) else "#4b5571"};letter-spacing:-.03em">{r:g}{"%" if i in(1,7) else ""}</div><div class="abs m" id=w{i} style="left:{i*117-20}px;width:144px;text-align:center;bottom:-66px;font-size:36px;color:#4b5571">{26+i}년</div>' for i,r in enumerate(R))+'</div><div class=m id=gs style="left:84px;top:1500px;font-size:42px;color:#4b5571">회사 부담분을 합친 보험료율, 2033년 13%</div></div>'
ck=[('국민연금','5%'),('장기요양','건보료의 13.90%'),('고용보험','1.0%')]
b+='<div class="abs sc" id=s7 style="background:#ffd84d;color:#131b36"><div class=b id=q0 style="left:80px;top:250px;font-size:150px;line-height:1.14">1월 명세서<br>이 세 줄만<br>보세요</div>'+''.join(f'<div class=ck id=e{i} style="top:{860+i*190}px"><span class=b style="font-size:84px">{x}</span><span class=b style="font-size:{84 if len(y)<6 else 66}px;color:#2445b4">{y}</span></div>' for i,(x,y) in enumerate(ck))+'<div class=m id=q1 style="left:84px;top:1440px;font-size:44px;line-height:1.45">다르면 급여 담당자에게 물어보면 됩니다</div></div>'
b+='<div class="abs sc nv" id=s8><div class=b id=t0 style="left:80px;top:330px;font-size:190px;line-height:1.12">내 월급은<br>얼마나<br><span class=y id=t1 style="display:inline-block;transform-origin:0 100%">줄까?</span></div><div class=m id=t2 style="left:84px;top:1060px;font-size:58px;line-height:1.45">연봉만 넣으면<br>2027년 실수령액이 바로 나옵니다</div><div id=t3 style="left:80px;top:1310px;transform-origin:0 50%"><span class="chip b" style="font-size:84px;padding:26px 48px">jobok.co.kr에서 계산</span></div></div>'
js='''
var DIR=[0,'L','U','R','U','L','U','R','U'];
function f(n){return Math.round(n).toLocaleString('en-US');}
function up(id,t,s,d,y){var k=eo(p(t,s,d||.4));sh($(id),k,'translateY('+(1-k)*(y||70)+'px)');}
function slam(id,t,s){var x=p(t,s,.26),k=eo(x);sh($(id),x>0?1:0,'scale('+mix(1.9,1,k)+') rotate('+mix(-5,0,k)+'deg)');}
function shake(t,s,a){var q=t-s;return q>0&&q<.35?Math.sin(q*70)*a*(1-q/.35):0;}
function seek(t){
 for(var i=0;i<9;i++){var e=$('s'+i),a=T[i],n=i<8?T[i+1]:END+1,on=t>=a-.001&&t<n+.42;e.style.visibility=on?'visible':'hidden';e.style.zIndex=i;if(!on)continue;
  var k=i?eo(p(t,a,.38)):1,r=(1-k)*100,out=i<8?eo(p(t,n,.38)):0;
  e.style.clipPath=DIR[i]=='L'?'inset(0 0 0 '+r+'%)':DIR[i]=='R'?'inset(0 '+r+'% 0 0)':'inset('+r+'% 0 0 0)';
  var dx=0,dy=0;if(i<8){var q=DIR[i+1];if(q=='L')dx=-out*260;else if(q=='R')dx=out*260;else dy=-out*260;}
  e.style.transform='translate('+dx+'px,'+dy+'px)';}
 var hs=$('h2w').children;for(var i=0;i<5;i++){var z=mix(1,1-.13*i,1);var w=p(t,.7+i*.07,.5);var bnc=Math.sin(w*Math.PI)*.12;hs[i].style.transform='scale('+(z+bnc)+')';hs[i].style.marginRight=(-196*.94*(1-z)*.92)+'px';}
 var pu=Math.sin(p(t,1.4,.4)*Math.PI);$('h3').style.transform='scale('+(1+.07*pu)+') translateX('+shake(t,1.4,10)+'px)';$('hn').textContent=t<1.3?'11,320':f(mix(0,11320,eo(p(t,1.3,.8))));
 $('s0').style.backgroundPositionX=t+'px';
 up('c0',t,T[1]+.12,.3);slam('c1',t,T[1]+.42);if(t>T[1]&&t<T[2])$('s1').style.transform+=' translate('+shake(t,T[1]+.6,16)+'px,'+shake(t,T[1]+.6,10)+'px)';
 [2,3,4].forEach(function(i){var a=T[i];up('n'+i,t,a+.1,.35);up('u'+i,t,a+.25,.35,40);up('a'+i,t,a+.45,.3,40);$('k'+i).style.width=108*eo(p(t,a+.95,.28))+'%';$('a'+i).style.opacity=Math.min(+$('a'+i).style.opacity,mix(1,.8,p(t,a+1.1,.3)));
  slam('z'+i,t,a+1.15);var q=bk(p(t,a+1.75,.4));sh($('p'+i),cl(q*3),'translateX('+(1-q)*-160+'px)');
  if(t>a+1&&t<T[i+1])$('s'+i).style.transform+=' translateY('+shake(t,a+1.36,14)+'px)';});
 var a=T[5],sk=eo(p(t,a+.1,.6));$('sl').style.transform='translateY('+mix(900,0,sk)+'px) rotate('+mix(6,-1.6,sk)+'deg)';
 for(var i=0;i<3;i++){var q=eo(p(t,a+.7+i*.42,.3));$('r'+i).style.opacity=q;$('r'+i).style.transform='translateX('+(1-q)*-90+'px)';}
 var S=[0,7500,8320,11320],n=0;for(var i=0;i<3;i++)n+=(S[i+1]-S[i])*eo(p(t,a+.8+i*.42,.35));$('tn').textContent=f(n);
 var q=bk(p(t,a+2.5,.42));sh($('yr'),cl(q*3),'scale('+mix(.6,1,q)+') rotate('+mix(4,1.5,cl(q))+'deg)');
 a=T[6];up('g0',t,a+.1,.4);$('kg').style.width=108*eo(p(t,a+.8,.3))+'%';
 for(var i=0;i<8;i++){var q=bk(p(t,a+.9+i*.17,.4));$('b'+i).style.transform='scaleY('+Math.max(0,q)+')';$('v'+i).style.opacity=cl(p(t,a+1.1+i*.17,.2));$('w'+i).style.opacity=cl(p(t,a+.7,.3));}
 up('gs',t,a+2.6,.4,30);
 a=T[7];up('q0',t,a+.1,.4);for(var i=0;i<3;i++){var q=eo(p(t,a+.7+i*.38,.32));sh($('e'+i),q,'translateX('+(1-q)*220+'px)');}up('q1',t,a+2.1,.35,30);
 a=T[8];up('t0',t,a+.1,.4);var s=p(t,a+.9,1.1);$('t1').style.transform='scale('+(1-.32*(s<.6?eo(s/.6):1-0*(s))+(s>=1?0:0))+')';
 up('t2',t,a+1.0,.4,40);var q=bk(p(t,a+1.6,.42)),lp=1+.025*Math.sin(Math.max(0,t-a-2.1)*5);sh($('t3'),cl(q*3),'scale('+mix(.7,1,q)*lp+')');
 var ci=0;for(var i=0;i<9;i++)if(t>=T[i])ci=i;$('bg').style.background=['#f3f5fa','#131b36','#2f54d8','#f3f5fa','#131b36','#2f54d8','#f3f5fa','#ffd84d','#131b36'][ci];$('bar').style.width=(1080*cl(t/END))+'px';
}'''
out('e17','#f3f5fa',b,js,T,D,E)
